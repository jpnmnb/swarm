# Como funciona o swarm

[English](flowchart.md) | **Português**

![Fluxograma do swarm](fluxograma.png)

## Passo a passo

1. **Você digita `/swarm` e descreve a tarefa.** A conversa vira o maestro da equipe.
2. **O maestro entende o pedido.** Só pergunta algo se faltar uma informação indispensável.
3. **Avalia se dá para dividir.** Se a tarefa for pequena, usa a equipe mínima: um executor e o verificador.
4. **Monta e prepara a orquestra.** Define quantos agentes, o papel e o modelo de cada um, e diz o que fazer, de que maneira e qual resultado espera.
5. **Todos começam juntos.** Eles podem dividir o trabalho em partes ou competir, fazendo versões da mesma peça. Se compensar, há também personalidades, como o agente do contra.
6. **Os agentes conversam pelo quadro.** Quem precisa de algo avisa o colega com uma @menção e segue trabalhando com a suposição mais razoável.
7. **O maestro ouve o conjunto.** O que não atende ao que ele pediu volta para o agente, até duas vezes. Depois disso, ele troca o agente por um modelo mais avançado ou assume a parte.
8. **Integra as partes,** ou mescla a melhor das versões.
9. **O verificador independente julga.** Ele é o público: vê só o pedido e o resultado, diz se ficou bom e testa fatos, contas ou código.
10. **Se reprovar, volta para correção.** São até duas rodadas, e uma terceira só se restar problema grave e a anterior tiver ajudado. No limite, a entrega sai com as pendências à vista.
11. **Você recebe um resultado só,** com quem fez o quê e o que foi conferido.

Antes de apagar, publicar, enviar ou gastar algo, a equipe espera o seu aval, em qualquer etapa.

## Fluxograma em texto (Mermaid)

O GitHub e o Obsidian transformam o código abaixo em desenho.

```mermaid
flowchart TD
    A(["Você digita /swarm e descreve a tarefa"]) --> B["O maestro entende o pedido"]
    B --> C{"Dá para dividir?"}
    C -- "Não" --> D["Equipe mínima<br/>um só executor"]
    C -- "Sim" --> E["Monta e prepara a orquestra<br/>quantos agentes, papel, modelo e resultado esperado"]
    E --> F
    subgraph F["Todos começam juntos: 3, 12, 20 ou mais agentes"]
        F1["Dividir<br/>cada um faz uma parte"]
        F2["Competir<br/>versões da mesma peça"]
        F3["Personalidades<br/>do contra, cético (opcional)"]
        Q["Quadro de mensagens com @menções"]
        F1 <--> Q
        F2 <--> Q
        F3 <--> Q
    end
    F --> G["O maestro ouve o conjunto<br/>confere cada entrega e corrige"]
    G --> H{"Atende ao que ele pediu?"}
    H -- "Não, até 2 devoluções" --> F
    H -- "Sim" --> I["Integra as partes<br/>ou mescla a melhor das versões"]
    I --> J["Verificador independente<br/>o público: não participou, julga e testa"]
    D --> J
    J --> K{"Aprovado?"}
    K -- "Não, até 2 rodadas" --> F
    K -- "Limite atingido" --> L["Entrega com pendências<br/>avisa o que ficou em aberto"]
    K -- "Sim" --> M(["Resultado único"])
    L --> M
```
