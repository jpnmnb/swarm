# Swarm

**English** | [Português](#português)

<p align="center"><img src="flowchart.png" alt="Concert-style slide: the request reaches the conductor, who leads an orchestra of agents playing at the same time; the audience, which is the independent verifier, approves or sends the work back for fixes; one single result comes out at the end" width="900"></p>

A skill that turns your AI tool into the conductor of a team of agents. It is written to work in Claude Code, Codex, Cursor, Gemini CLI, GitHub Copilot CLI, OpenCode, Antigravity and other tools that read skills in the `SKILL.md` format. You type `/swarm`, describe the task, and it splits the work, picks a model for each agent and sets them all to work at the same time. It answers in the language you write in.

## What it solves

A single agent does one thing at a time and checks its own work. Here, several agents play different parts in parallel, exchange messages while they work, and the one who gives the final verdict took no part in producing the result.

## The conductor, the orchestra and the audience

| Role | Who it is | What it does |
|---|---|---|
| **Conductor** | The conversation where you type `/swarm` | Prepares each agent, listens to the whole, corrects along the way and has the last word |
| **Orchestra** | The agents created for the task | Work at the same time and listen to their colleagues |
| **Audience** | An independent verifier | Receives only the request and the result, says whether it is good and tests it |

The conductor never plays the audience, not even in a simple task.

## What it does

1. **Understands the request** and splits it into side-by-side tasks, with none waiting for another.
2. **Decides the team size.** One agent per independent part: 3, 12, 20 or more.
3. **Chooses each agent's model.** Smaller for mechanical work, larger for complex work.
4. **Chooses how to work.** Divide into parts, or have agents make versions of the same piece and merge the best.
5. **Starts everyone together,** talking through a message board.
6. **Checks each delivery** and sends back whatever does not meet the request.
7. **Calls the independent verifier** before delivering.
8. **Delivers one single result,** with who did what, what was checked and what is still open.

When it pays off, the conductor also creates personalities to raise quality, such as a contrarian, a skeptical customer or a demanding editor.

See the [step-by-step explanation](flowchart.md), with every path and decision.

## Two ways to work

**Divide.** Each agent does a different part, from start to finish. This is the most common case. In a program, for example, one handles the front end, several handle the back end (data, authentication, each group of functions, libraries) and one handles only the wiring: whether each function exists, is called and receives what it expects.

**Compete and merge.** Two or more agents do the same piece, with different approaches and without seeing each other's work. The conductor compares the versions with your request, starts from the strongest and brings from the other only what improves it. It works well for short texts, titles, theses and solution design.

Both can appear in the same task.

## How the agents talk

They all use a message board, a JSON file managed by [`scripts/board.py`](scripts/board.py). An agent writes `@name` to notify a colleague or `@all` to notify the team. If it needs something from someone, it makes the most reasonable assumption, says so and carries on instead of standing still.

An agent that has finished its turn does not read new messages by itself. The conductor sees who has pending messages and calls back only those who need to act.

## Back-and-forth limits

| Between | Limit | After that |
|---|---|---|
| Conductor and an agent | 2 returns of the same part | Switches to a larger model, or the conductor takes over the part |
| Verifier and team | 2 rounds; a 3rd only if a serious problem remains and the previous one helped | Delivers with the open issues in plain sight |
| Two agents arguing | 2 rounds without progress | The conductor decides |

If the same problem comes back unchanged, the team stops earlier and changes its approach.

## How models are chosen

| Level | Type of task |
|---|---|
| **Basic** | Mechanical: format, extract, list |
| **Intermediate** | Known path: bounded research, code already specified |
| **Advanced** | Judgment and creation: thesis, main writing, architecture |

The conductor translates each level into the models your tool offers. In Claude Code, for example, they are Haiku, Sonnet and Opus.

## Which tools it works in

The skill finds out what the tool allows and chooses the mode:

| Mode | When it is used | How the agents are created |
|---|---|---|
| **Native** | The tool has subagents | The tool itself starts them all |
| **Processes** | It does not, but there is a command-line program such as `codex exec` or `gemini -p` | One process per agent, at the same time |
| **Open sessions** | You create the agents by hand, in windows or tabs | The conductor writes each one's instructions, you paste them, and they meet on the board |
| **Sequential** | None of the above is available | One part at a time, with a warning that the check is not independent |

Because the board is just a file, agents from different brands can work together in the same folder. The [guide per tool](references/tools.md) has the commands and precautions.

## Usage examples

| Area | Request | How the team might organize itself |
|---|---|---|
| Short text | "Write the opening of my website." | Two writers compete and the conductor merges |
| Blog | "Write a 1,500-word post on this topic, with sources." | One agent per section, another for title and promotion |
| Programming | "Build a booking system." | One on the front end, several on the back end and one just for the wiring between functions |
| Research | "Compare these 8 competitors." | One agent per competitor, all using the same template |

## When not to use it

The skill is activated only when you ask. For quick questions and one-step tasks it does not pay off: each agent uses up its own share of your usage limit. In a test with 4 agents, each one consumed 74,000 to 94,000 tokens per turn.

## What it does not do

- **It does not activate itself.** It was written to act only when you ask.
- **It does not ask for approval to assemble the team.** It shows who does what and starts. If you want to see the plan first, say so in your request.
- **It does not take risky actions on its own.** It is instructed to wait for your approval before deleting data, publishing, sending messages or spending money.
- **It does not save usage.** The gain is in speed and quality, not in consumption.
- **It does not guarantee that everyone runs at once.** If the tool limits how many agents work together, the rest join as slots open.
- **It does not guarantee an error-free result.** The verifier reduces mistakes but can also be wrong. Check before using the result for something important.
- **It does not work the same way in every tool.** Some do not let you choose each agent's model, resume an agent or run many together. In those cases the skill adapts and tells you.

## Files

| File | What it is for |
|---|---|
| [`SKILL.md`](SKILL.md) | The instructions the AI follows, in English |
| [`scripts/board.py`](scripts/board.py) | The message board between the agents |
| [`references/tools.md`](references/tools.md) | How to start agents in each tool |
| [`flowchart.md`](flowchart.md) | The step-by-step explanation ([in Portuguese](fluxograma.md)) |
| [`flowchart.png`](flowchart.png) | The slide that opens this page ([in Portuguese](fluxograma.png)) |

## How to install

Copy the [`SKILL.md`](SKILL.md) file and the [`scripts`](scripts) and [`references`](references) folders into a folder named `swarm`, in the place your tool reads:

| Tool | This project only | All projects |
|---|---|---|
| Claude Code | `.claude/skills/swarm/` | `~/.claude/skills/swarm/` |
| Gemini CLI, GitHub Copilot CLI | `.agents/skills/swarm/` | `~/.agents/skills/swarm/` |
| Codex, Cursor, OpenCode, Windsurf | `.agents/skills/swarm/` | See the tool's documentation |
| Antigravity | `.agents/skills/swarm/` | `~/.gemini/config/skills/swarm/` |

On Windows, `~` is your user folder (`%USERPROFILE%`). If the tool does not read skills, ask it: "read the SKILL.md file in this folder and follow it for this task".

The board uses Python 3, with nothing else to install. Without Python, there is a manual mode described in the guide.

## How to use

```text
/swarm Write a 600-word blog post about home solar power, with sources, a title and 3 social media posts.
```

If your tool has no slash commands for skills, write "use the swarm skill" and describe the task. Do the same in Antigravity, which already has its own `/swarm`.

## Credits

This skill was partly inspired by the [`/swarm`](https://antigravity.google/docs/swarm/) command in Google Antigravity: a coordinator, agents working in parallel, a message board and a verifier. The concert metaphor, the competition between versions, the choice of models and the correction limits were defined for this skill, without copying Antigravity's, and may differ from them.

The text and code are original. This project is not affiliated with Google.

---

# Português

[English](#swarm) | **Português**

<p align="center"><img src="fluxograma.png" alt="Slide em forma de concerto: o pedido chega ao maestro, que rege uma orquestra de agentes tocando ao mesmo tempo; o público, que é o verificador independente, aprova ou devolve para correção; no fim sai um resultado único" width="900"></p>

Uma skill que transforma a sua ferramenta de IA no maestro de uma equipe de agentes. Foi escrita para funcionar no Claude Code, Codex, Cursor, Gemini CLI, GitHub Copilot CLI, OpenCode, Antigravity e outras que leem skills no formato `SKILL.md`. Você digita `/swarm`, descreve a tarefa, e ele divide o trabalho, escolhe o modelo de cada agente e põe todos para trabalhar ao mesmo tempo. Ela responde no idioma em que você escreve.

## O que ela resolve

Um agente sozinho faz uma coisa por vez e confere o próprio trabalho. Aqui, vários agentes tocam partes diferentes em paralelo, trocam mensagens enquanto trabalham, e quem dá o veredito no final não participou da produção.

## O maestro, a orquestra e o público

| Papel | Quem é | O que faz |
|---|---|---|
| **Maestro** | A conversa em que você digita `/swarm` | Prepara cada agente, ouve o conjunto, corrige durante o trabalho e dá a última palavra |
| **Orquestra** | Os agentes criados para a tarefa | Trabalham ao mesmo tempo e escutam os colegas |
| **Público** | Um verificador independente | Recebe só o pedido e o resultado, diz se ficou bom e testa |

O maestro nunca faz o papel do público, nem em tarefa simples.

## O que ela faz

1. **Entende o pedido** e separa em tarefas lado a lado, sem uma esperar a outra.
2. **Decide o tamanho da equipe.** Um agente por parte independente: 3, 12, 20 ou mais.
3. **Escolhe o modelo de cada agente.** Menor para trabalho mecânico, maior para trabalho complexo.
4. **Escolhe a forma de trabalho.** Dividir em partes, ou pôr agentes para fazer versões da mesma peça e mesclar o melhor.
5. **Põe todos para começar juntos,** conversando por um quadro de mensagens.
6. **Confere cada entrega** e devolve o que não atende ao pedido.
7. **Chama o verificador independente** antes de entregar.
8. **Entrega um resultado só,** com quem fez o quê, o que foi conferido e o que ficou pendente.

Quando compensa, o maestro também cria personalidades para melhorar a qualidade, como um agente do contra, um cliente cético ou um editor exigente.

Veja a [explicação passo a passo](fluxograma.md), com todos os caminhos e decisões.

## Duas formas de trabalhar

**Dividir.** Cada agente faz uma parte diferente, do começo ao fim. É o caso mais comum. Num programa, por exemplo, um cuida do front-end, vários cuidam do back-end (dados, autenticação, cada grupo de funções, bibliotecas) e um cuida só das ligações: se cada função existe, é chamada e recebe o que espera.

**Competir e mesclar.** Dois ou mais agentes fazem a mesma peça, com abordagens diferentes e sem ver o trabalho um do outro. O maestro compara as versões com o seu pedido, parte da mais forte e traz da outra só o que melhora. Funciona bem para textos curtos, títulos, teses e desenho de soluções.

As duas formas podem aparecer na mesma tarefa.

## Como os agentes conversam

Todos usam um quadro de mensagens, um arquivo JSON controlado por [`scripts/board.py`](scripts/board.py). Um agente escreve `@nome` para avisar um colega ou `@all` (ou `@todos`) para avisar a equipe. Se falta algo de alguém, ele adota a suposição mais razoável, avisa e continua, em vez de ficar parado.

Um agente que terminou sua vez não lê mensagens novas sozinho. O maestro vê quem tem recados pendentes e chama de volta só quem precisa agir.

## Limites das idas e voltas

| Entre quem | Limite | Depois disso |
|---|---|---|
| Maestro e um agente | 2 devoluções da mesma parte | Troca por um modelo maior ou o maestro assume a parte |
| Verificador e equipe | 2 rodadas; a 3ª só se restar problema grave e a anterior tiver ajudado | Entrega com as pendências à vista |
| Dois agentes discutindo | 2 rodadas sem avanço | O maestro decide |

Se o mesmo problema voltar igual, a equipe para antes e muda a abordagem.

## Como os modelos são escolhidos

| Nível | Tipo de tarefa |
|---|---|
| **Básico** | Mecânica: formatar, extrair, listar |
| **Intermediário** | Caminho conhecido: pesquisa delimitada, código já especificado |
| **Avançado** | Julgamento e criação: tese, redação principal, arquitetura |

O maestro traduz cada nível para os modelos que a sua ferramenta oferece. No Claude Code, por exemplo, são Haiku, Sonnet e Opus.

## Em que ferramentas funciona

A skill descobre o que a ferramenta permite e escolhe o modo:

| Modo | Quando é usado | Como os agentes são criados |
|---|---|---|
| **Nativo** | A ferramenta tem subagentes | A própria ferramenta inicia todos |
| **Processos** | Não tem, mas há um programa de linha de comando, como `codex exec` ou `gemini -p` | Um processo por agente, ao mesmo tempo |
| **Sessões abertas** | Você cria os agentes à mão, em janelas ou abas | O maestro escreve a instrução de cada um, você cola, e eles se encontram no quadro |
| **Sequencial** | Nada disso está disponível | Uma parte por vez, com aviso de que a conferência não é independente |

Como o quadro é só um arquivo, agentes de marcas diferentes podem trabalhar juntos na mesma pasta. O [guia por ferramenta, em inglês,](references/tools.md) traz os comandos e cuidados.

## Exemplos de uso

| Área | Pedido | Como a equipe pode se organizar |
|---|---|---|
| Texto curto | "Escreva a abertura do meu site." | Dois redatores competem, e o maestro mescla |
| Blog | "Faça um post de 1.500 palavras sobre o tema, com fontes." | Um agente por seção, outro para título e divulgação |
| Programação | "Crie um sistema de agendamento." | Um no front-end, vários no back-end e um só para as ligações entre as funções |
| Pesquisa | "Compare estes 8 concorrentes." | Um agente por concorrente, todos com a mesma ficha |

## Quando não usar

A skill só é ativada quando você pede. Em perguntas rápidas e tarefas de um passo só, ela não compensa: cada agente gasta o seu próprio limite de uso. Num teste com 4 agentes, cada um consumiu de 74 a 94 mil tokens por turno.

## O que ela não faz

- **Não se ativa sozinha.** Ela foi escrita para entrar em ação só quando você pede.
- **Não pede aprovação para montar a equipe.** Ela mostra quem faz o quê e começa. Se quiser ver o plano antes, diga isso no pedido.
- **Não faz ações arriscadas por conta própria.** A orientação é esperar o seu aval antes de apagar dados, publicar, enviar mensagens ou gastar dinheiro.
- **Não economiza limite de uso.** O ganho é em velocidade e qualidade, não em consumo.
- **Não garante que todos rodem ao mesmo tempo.** Se a ferramenta limitar quantos agentes trabalham juntos, os demais entram conforme abrem vagas.
- **Não garante resultado sem erro.** O verificador reduz falhas, mas também pode errar. Confira antes de usar em algo importante.
- **Não funciona igual em todas as ferramentas.** Algumas não deixam escolher o modelo de cada agente, retomar um agente ou rodar muitos juntos. Nesses casos a skill se adapta e avisa.

## Arquivos

| Arquivo | Para que serve |
|---|---|
| [`SKILL.md`](SKILL.md) | As instruções que a IA segue, em inglês |
| [`scripts/board.py`](scripts/board.py) | O quadro de mensagens entre os agentes |
| [`references/tools.md`](references/tools.md) | Como iniciar agentes em cada ferramenta |
| [`fluxograma.md`](fluxograma.md) | A explicação passo a passo |
| [`fluxograma.png`](fluxograma.png) | O slide que abre esta página |

## Como instalar

Copie o arquivo [`SKILL.md`](SKILL.md) e as pastas [`scripts`](scripts) e [`references`](references) para uma pasta chamada `swarm`, no lugar que a sua ferramenta lê:

| Ferramenta | Só neste projeto | Em todos os projetos |
|---|---|---|
| Claude Code | `.claude/skills/swarm/` | `~/.claude/skills/swarm/` |
| Gemini CLI, GitHub Copilot CLI | `.agents/skills/swarm/` | `~/.agents/skills/swarm/` |
| Codex, Cursor, OpenCode, Windsurf | `.agents/skills/swarm/` | Veja a documentação da ferramenta |
| Antigravity | `.agents/skills/swarm/` | `~/.gemini/config/skills/swarm/` |

No Windows, `~` é a sua pasta de usuário (`%USERPROFILE%`). Se a ferramenta não lê skills, peça a ela: "leia o arquivo SKILL.md desta pasta e siga para esta tarefa".

O quadro usa Python 3, sem instalar mais nada. Sem Python, há um modo manual descrito no guia.

## Como usar

```text
/swarm Escreva um post de blog de 600 palavras sobre energia solar em casa, com fontes, título e 3 posts de divulgação.
```

Se a sua ferramenta não tiver comandos com barra para skills, escreva "use a skill swarm" e descreva a tarefa. Faça o mesmo no Antigravity, que já tem um `/swarm` próprio.

## Créditos

Esta skill foi inspirada, em parte, no comando [`/swarm`](https://antigravity.google/docs/swarm/) do Google Antigravity: um coordenador, agentes trabalhando em paralelo, um quadro de mensagens e um verificador. A metáfora do concerto, a competição entre versões, a escolha de modelos e os limites de correção foram definidos para esta skill, sem copiar os do Antigravity, e podem ser diferentes dos dele.

O texto e o código são próprios. Este projeto não tem ligação com o Google.
