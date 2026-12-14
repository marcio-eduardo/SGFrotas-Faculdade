# Roteiro de Validação do Protótipo e Coleta de Feedback — SGFrotas

> **Projeto:** SGFrotas · **Tarefa 3** — Prototipagem de Interface e Planejamento Ágil
> **Protótipo interativo:** https://claude.ai/artifact/4KA89zbEegvXDNkXRgaR9n
> **Fonte local:** `docs/Faculdade/figma_board/board.html` (menu + 9 telas estáticas, tema claro)

> O link acima é privado. Compartilhe pelo botão *Share* da página para que o orientador consiga abrir.
> As tabelas de resultado abaixo estão em branco: preencha com o que for observado na sessão.

---

## 1. Objetivo da sessão

Validar se os dois fluxos do SGFrotas são compreensíveis e rápidos de usar **antes** de desenvolver as telas:

- **Gestor de Frotas** (desktop): Torre de Controle, Ficha 360°, Central Anti-NIC e Combustível ValeCard.
- **Técnico em campo** (PWA mobile): Meu Veículo, Checklist 360°, Registro de Abastecimento e Modo Offline.

Duração prevista: **20 a 30 minutos** por participante.

## 2. Como abrir e navegar no protótipo

1. Abra o link. O menu inicial mostra as 9 telas em cartões; clique em um cartão para abri-lo em tela cheia.
2. Dentro de uma tela: `←` / `→` trocam de tela, `Esc` volta ao menu, as teclas `1`–`9` pulam direto para uma tela. Em celular, deslize para o lado.
3. As telas são **estáticas**: botões e campos não respondem. O participante descreve em voz alta o que faria e onde clicaria; quem conduz anota.

## 3. Perfil dos participantes

| Participante | Perfil (gestor, técnico, orientador, outro) | Experiência com sistemas de frota | Dispositivo usado |
| :-- | :-- | :-- | :-- |
| P1 | | | |
| P2 | | | |
| P3 | | | |

## 4. Roteiro de tarefas (pensar em voz alta)

Leia a situação, sem dizer onde clicar. Registre se o participante concluiu, quanto tempo levou e onde hesitou.

| # | Perfil | Situação apresentada | Tela | Sucesso quando | Meta |
| :-: | :-- | :-- | :-- | :-- | :-- |
| T1 | Gestor | "Você acabou de entrar. Descubra quantos veículos estão em manutenção." | 01 → 02 | Aponta o KPI de revisões ou o status MANUTENÇÃO na tabela | até 30 s |
| T2 | Gestor | "Chegou uma multa com prazo curto. Indique quem estava conduzindo o veículo." | 04 | Chega ao modal de indicação e confirma os dados do condutor | até 2 cliques (Tarefa 3, §1) |
| T3 | Gestor | "Quero ver o histórico completo do veículo SWN7F22." | 02 → 03 | Encontra a Ficha 360° pela tabela | até 30 s |
| T4 | Gestor | "Encontre os abastecimentos com alguma irregularidade." | 05 | Abre o seletor de combustível e identifica os selos de anomalia | até 45 s |
| T5 | Técnico | "Você vai sair com o carro. Registre a vistoria do veículo." | 06 → 07 | Entende a silhueta, as 5 fotos e a assinatura | até 2 min (Tarefa 3, §1) |
| T6 | Técnico | "Você abasteceu na estrada. Registre o abastecimento." | 06 → 08 | Encontra o formulário e a foto do cupom | até 1 min |
| T7 | Técnico | "Está sem sinal no pátio. O que acontece com os seus registros?" | 09 | Explica que ficam na fila e sincronizam ao voltar o sinal | até 30 s |

### Registro por participante e tarefa

Marque **C** (concluiu sem ajuda), **A** (concluiu com ajuda) ou **N** (não concluiu).

| Tarefa | P1 resultado | P1 tempo | P1 observações | P2 resultado | P2 tempo | P2 observações |
| :-: | :-: | :-: | :-- | :-: | :-: | :-- |
| T1 | | | | | | |
| T2 | | | | | | |
| T3 | | | | | | |
| T4 | | | | | | |
| T5 | | | | | | |
| T6 | | | | | | |
| T7 | | | | | | |

## 5. Pergunta após cada tarefa (SEQ)

> "No geral, esta tarefa foi: **1** muito difícil … **7** muito fácil?"

| Tarefa | P1 | P2 | P3 | Média |
| :-: | :-: | :-: | :-: | :-: |
| T1 | | | | |
| T2 | | | | |
| T3 | | | | |
| T4 | | | | |
| T5 | | | | |
| T6 | | | | |
| T7 | | | | |

## 6. Questionário final de usabilidade (SUS)

Para cada afirmação: **1** = discordo totalmente … **5** = concordo totalmente.

| # | Afirmação | P1 | P2 | P3 |
| :-: | :-- | :-: | :-: | :-: |
| 1 | Acho que gostaria de usar este sistema com frequência. | | | |
| 2 | Achei o sistema desnecessariamente complexo. | | | |
| 3 | Achei o sistema fácil de usar. | | | |
| 4 | Acho que precisaria de ajuda de uma pessoa técnica para usar este sistema. | | | |
| 5 | Achei que as várias funções do sistema estão bem integradas. | | | |
| 6 | Achei que há muita inconsistência neste sistema. | | | |
| 7 | Imagino que a maioria das pessoas aprenderia a usar este sistema rapidamente. | | | |
| 8 | Achei o sistema muito complicado de usar. | | | |
| 9 | Senti-me muito confiante usando o sistema. | | | |
| 10 | Precisei aprender muitas coisas antes de conseguir usar o sistema. | | | |

**Cálculo do SUS:** itens ímpares contribuem com (nota − 1); itens pares com (5 − nota). Some os 10 valores e multiplique por 2,5. O resultado vai de 0 a 100; a referência usual de usabilidade aceitável é **68**.

| | P1 | P2 | P3 | Média |
| :-- | :-: | :-: | :-: | :-: |
| Pontuação SUS | | | | |

## 7. Perguntas abertas

1. O que foi mais fácil de entender?
2. O que causou dúvida ou hesitação? Em qual tela?
3. Falta alguma informação que você precisa ver nesta tela?
4. Alguma palavra, cor ou ícone não ficou claro?
5. No celular: os botões estão grandes o bastante para usar em campo, com uma mão?
6. Se pudesse mudar uma coisa agora, qual seria?

## 8. Consolidação do feedback

Cada observação vira um item de melhoria. Se alterar o escopo, abra uma issue no quadro (`quadro_github/`) ligada à história de usuário.

| # | Observação | Tela | Quem relatou | Severidade (1 baixa … 3 alta) | Ação proposta | História (US) | Decisão |
| :-: | :-- | :-: | :-- | :-: | :-- | :-: | :-- |
| 1 | | | | | | | |
| 2 | | | | | | | |
| 3 | | | | | | | |

**Critério de decisão sugerido:** problemas de severidade 3, ou que impeçam concluir T2 ou T5 (as duas metas da Tarefa 3), entram na Sprint 1 ou 2. Os demais viram melhorias priorizadas no backlog.

## 9. Resumo para o relatório da Tarefa 3

Preencha ao final da sessão:

- Participantes: ___ (perfis: ___)
- Tarefas concluídas sem ajuda: ___ de ___
- SUS médio: ___
- Principais achados: ___
- Mudanças decididas: ___
