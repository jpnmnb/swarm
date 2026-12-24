# How to start agents in each tool

Contents: [Mode 1, native](#mode-1-native) · [Mode 2, processes](#mode-2-processes) · [Mode 3, open sessions](#mode-3-sessions-opened-by-the-person) · [Board without Python](#board-without-python)

These tools change quickly. Treat the names below as a starting point: what counts is what appears in your session or in the program's `--help`.

## Mode 1: native

Look among your tools for one that starts another agent. Find out four things before launching the team: whether it accepts several in the same reply, how the model is chosen, how an agent is resumed and how many run together.

| Tool | Start | Model for each agent | Resume or message |
|---|---|---|---|
| Claude Code | `Agent` (formerly `Task`), in the background | `model` parameter: `haiku` basic, `sonnet` intermediate, `opus` advanced, `fable` only for the exceptionally hard | `SendMessage` with the name or id; `TaskStop` ends it |
| Codex | `spawn_agent`, when enabled | Set in the agent or in the configuration | Message and wait tools from the same family |
| Cursor | Several `Task` calls in the same message | Configured in each subagent | See whether the call accepts resuming |
| GitHub Copilot CLI | `task`; `/fleet` runs parts in parallel | Value in the call, in the agent file or in `/subagents` | `write_agent` for one that is running; `read_agent` checks on it |
| Gemini CLI | Each subagent is a tool with its own name | `model` field in the agent file (`.gemini/agents/`) | Not documented; start another |
| OpenCode | `task` | `model` field of the agent, as `provider/model` | Child sessions; see whether the call accepts resuming |
| Antigravity | Its own subagents | Level in the agent file: `inherit`, `flash` or `pro` | See in the session |

Antigravity already has its own `/swarm`. If the person types `/swarm` there, its command may be the one that answers; to use this skill, they can ask "use the swarm skill".

**When the model can only be chosen in an agent file:** use the agents that already exist or the available models. Creating configuration files in the project or in the personal folder changes the person's environment, so ask first. If they do not want that, go on with the default model or use mode 2.

**Concurrency limit:** many tools have a ceiling, sometimes a low one. Launch up to the ceiling and fill each slot that opens.

**Subagents that cannot create subagents** are common. That is why only the orchestrator starts agents.

## Mode 2: processes

Each agent is a process of the command-line program, launched from the terminal.

| Program | Run a task | Model | Resume |
|---|---|---|---|
| Claude Code | `claude -p` | `--model` | `--resume <id>` |
| Codex | `codex exec` | `-m` | `codex exec resume <id>` |
| Gemini CLI | `gemini -p` | `-m` | `--resume <id>` |
| GitHub Copilot CLI | `copilot -p` | `--model` | `--resume` |
| OpenCode | `opencode run` | `-m provider/model` | `--session <id>` |

Check with `--help` first: options change between versions. Write each agent's instructions to a file and launch them all at once:

```bash
for name in api interface tests; do
  codex exec -m "$(cat "$DIR/$name.model")" "$(cat "$DIR/$name.instructions.md")" \
    > "$DIR/$name.output.md" 2> "$DIR/$name.error.txt" &
done
wait
```

Precautions:

- **Tell the person before the first use.** Separate processes may use another account or billing.
- **Test with just one** before launching twelve: a missing login or a wrong model name brings them all down the same way.
- **Permissions:** with nobody there to approve, the process may refuse or hang. Allow only what the task requires, by the tool's normal means. Do not use options that turn off protection or approve everything; if there is no other way, stop and ask the person.
- **`wait` holds you** until the last one finishes. If you want to correct during the work, launch in the background and follow each one through its output file.
- **If a process ends with an error,** read the error file before relaunching.

## Mode 3: sessions opened by the person

For tools where the person opens a folder and creates the agents by hand, and also for combining different brands.

1. Create the board inside the project folder (`.swarm/`), which every session can see.
2. Save each agent's instructions in `.swarm/instructions/<name>.md`.
3. Give the person one line to paste in each session, with the suggested model: `Read .swarm/instructions/api.md and follow it.`
4. Ask them to tell you when an agent finishes, because you do not get that notice. Then read the board and say who needs to continue: `There are messages for you on the board; read them and continue.`

The verifier is also a new session, so that it stays independent.

## Board without Python

If there is no Python, or if the agents cannot run commands, use one file per agent. Since each writes only to its own, nobody erases anyone else's message.

- Each agent appends lines to `<folder>/<name>.jsonl`, one per message: `{"n": 1, "from": "api", "to": ["interface"], "text": "the route changed to /v2"}`
- To read, it opens its colleagues' files and looks for its own name, or `all`, in `to`.
- The orchestrator plays the part of `pending`: it reads them all and calls whoever has an unanswered message.
