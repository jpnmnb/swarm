#!/usr/bin/env python3
"""Shared message board for a swarm of agents. Standard library only."""
import argparse
import contextlib
import json
import os
import re
import sys
import time
from pathlib import Path

COORD = "orchestrator"
EVERYONE = {"all", "todos"}
NAME = re.compile(r"[a-z0-9][a-z0-9_-]*")
MENTION = re.compile(r"(?<![\w.@/])@([A-Za-z0-9][A-Za-z0-9_-]*)")


def die(msg):
    sys.exit(f"error: {msg}")


@contextlib.contextmanager
def lock(folder):
    """Exclusive lock file: several agents post at the same time."""
    path = folder / ".lock"
    deadline = time.time() + 15
    while True:
        try:
            os.close(os.open(path, os.O_CREAT | os.O_EXCL))
            break
        except (FileExistsError, PermissionError):
            if time.time() > deadline:
                die(f"board is locked; if no agent is using it, delete {path}")
            time.sleep(0.02)
    try:
        yield
    finally:
        path.unlink(missing_ok=True)


def load(folder):
    try:
        return json.loads((folder / "board.json").read_text(encoding="utf-8"))
    except FileNotFoundError:
        die(f"no board in {folder}; run init first")


def save(folder, board):
    tmp = folder / "board.json.tmp"
    tmp.write_text(json.dumps(board, ensure_ascii=False, indent=1), encoding="utf-8")
    os.replace(tmp, folder / "board.json")


def check(board, name):
    if name not in board["read"]:
        die(f"'{name}' is not on the team: {', '.join(board['read'])}")


def valid(name):
    if not NAME.fullmatch(name) or name in EVERYONE | {COORD}:
        die(f"invalid name: '{name}' (use plain lowercase letters, digits, - or _)")


def show(messages):
    for m in messages:
        print(f"#{m['id']} [{m['time']}] {m['from']}: {m['text']}")


def main():
    for stream in (sys.stdin, sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)
    c = {n: sub.add_parser(n) for n in ("init", "join", "post", "read", "pending", "show")}
    for s in c.values():
        s.add_argument("folder", type=Path)
    c["init"].add_argument("--agents", required=True, help="comma-separated names")
    c["init"].add_argument("--task", required=True)
    c["join"].add_argument("--name", required=True)
    c["post"].add_argument("--from", dest="sender", required=True)
    c["post"].add_argument("text", help="message, or - to read standard input")
    c["read"].add_argument("--as", dest="reader", required=True)
    a = p.parse_args()

    if a.cmd == "init":
        names = [n.strip() for n in a.agents.split(",") if n.strip()]
        for n in names:
            valid(n)
        if not names or len(set(names)) != len(names):
            die("give names, without repeats")
        a.folder.mkdir(parents=True, exist_ok=True)
        with lock(a.folder):
            if (a.folder / "board.json").exists():
                die(f"a board already exists in {a.folder}; use another folder")
            save(a.folder, {"task": a.task, "read": {n: 0 for n in [COORD, *names]}, "messages": []})
        print(f"board created in {a.folder}")
        return

    if not a.folder.is_dir():
        die(f"no board in {a.folder}; run init first")

    if a.cmd == "join":
        valid(a.name)
        with lock(a.folder):
            board = load(a.folder)
            if a.name in board["read"]:
                die(f"'{a.name}' is already on the team")
            board["read"][a.name] = 0
            save(a.folder, board)
        print(f"{a.name} joined the team")
    elif a.cmd == "post":
        text = (sys.stdin.read() if a.text == "-" else a.text).strip()
        if not text:
            die("empty message")
        with lock(a.folder):
            board = load(a.folder)
            check(board, a.sender)
            found = {m.lower() for m in MENTION.findall(text)}
            to = set(board["read"]) if found & EVERYONE else found & set(board["read"])
            unknown = found - EVERYONE - set(board["read"])
            msg = {"id": len(board["messages"]) + 1, "time": time.strftime("%H:%M:%S"),
                   "from": a.sender, "to": sorted(to - {a.sender}), "text": text}
            board["messages"].append(msg)
            save(a.folder, board)
        print(f"posted #{msg['id']}" + (f", notifies {', '.join(msg['to'])}" if msg["to"] else ""))
        if unknown:
            print(f"warning: not on the team, nobody was notified: {', '.join(sorted(unknown))}", file=sys.stderr)
    elif a.cmd == "read":
        with lock(a.folder):
            board = load(a.folder)
            check(board, a.reader)
            new = [m for m in board["messages"][board["read"][a.reader]:] if m["from"] != a.reader]
            board["read"][a.reader] = len(board["messages"])
            save(a.folder, board)
        show(new)
        if not new:
            print("nothing new")
    elif a.cmd == "pending":
        board = load(a.folder)
        waiting = {n: [m["id"] for m in board["messages"][seen:] if n in m["to"]]
                   for n, seen in board["read"].items()}
        waiting = {n: ids for n, ids in waiting.items() if ids}
        for n, ids in waiting.items():
            print(f"{n}: " + ", ".join(f"#{i}" for i in ids))
        if not waiting:
            print("nobody pending")
    else:
        board = load(a.folder)
        print(f"Task: {board['task']}\nTeam: {', '.join(board['read'])}\n")
        show(board["messages"])


if __name__ == "__main__":
    main()
