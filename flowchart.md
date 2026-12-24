# How the swarm works

**English** | [Português](fluxograma.md)

![Swarm flowchart](flowchart.png)

## Step by step

1. **You type `/swarm` and describe the task.** The conversation becomes the team's conductor.
2. **The conductor understands the request.** It asks something only if indispensable information is missing.
3. **It assesses whether the task can be divided.** If the task is small, it uses the minimum team: one executor and the verifier.
4. **It assembles and prepares the orchestra.** It defines how many agents, the role and model of each, and says what to do, how to do it and what result it expects.
5. **Everyone starts together.** They can divide the work into parts or compete, making versions of the same piece. If it pays off, there are also personalities, such as the contrarian.
6. **The agents talk on the board.** Whoever needs something notifies the colleague with an @mention and keeps working on the most reasonable assumption.
7. **The conductor listens to the whole.** Whatever does not meet the request goes back to the agent, up to twice. After that, it replaces the agent with a more advanced model or takes over the part.
8. **It integrates the parts,** or merges the best of the versions.
9. **The independent verifier judges.** It is the audience: it sees only the request and the result, says whether it is good and tests facts, calculations or code.
10. **If rejected, the work goes back for fixes.** There are up to two rounds, and a third only if a serious problem remains and the previous one helped. At the limit, the delivery goes out with the open issues in plain sight.
11. **You receive one single result,** with who did what and what was checked.

Before deleting, publishing, sending or spending anything, the team waits for your approval, at any step.

## Flowchart as text (Mermaid)

GitHub and Obsidian turn the code below into a drawing.

```mermaid
flowchart TD
    A(["You type /swarm and describe the task"]) --> B["The conductor understands the request"]
    B --> C{"Can it be divided?"}
    C -- "No" --> D["Minimum team<br/>a single executor"]
    C -- "Yes" --> E["Assembles and prepares the orchestra<br/>how many agents, role, model and expected result"]
    E --> F
    subgraph F["Everyone starts together: 3, 12, 20 or more agents"]
        F1["Divide<br/>each one does a part"]
        F2["Compete<br/>versions of the same piece"]
        F3["Personalities<br/>contrarian, skeptic (optional)"]
        Q["Message board with @mentions"]
        F1 <--> Q
        F2 <--> Q
        F3 <--> Q
    end
    F --> G["The conductor listens to the whole<br/>checks each delivery and corrects"]
    G --> H{"Does it meet the request?"}
    H -- "No, up to 2 returns" --> F
    H -- "Yes" --> I["Integrates the parts<br/>or merges the best of the versions"]
    I --> J["Independent verifier<br/>the audience: took no part, judges and tests"]
    D --> J
    J --> K{"Approved?"}
    K -- "No, up to 2 rounds" --> F
    K -- "Limit reached" --> L["Delivers with open issues<br/>says what is still unresolved"]
    K -- "Yes" --> M(["One single result"])
    L --> M
```
