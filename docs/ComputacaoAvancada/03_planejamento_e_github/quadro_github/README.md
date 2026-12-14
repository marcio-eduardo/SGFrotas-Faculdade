# Quadro Scrum no GitHub Projects (conta pessoal)

Cria o quadro de tarefas do SGFrotas a partir do backlog da Tarefa 3: 17 histórias, 157 Story Points, 7 sprints.

| Arquivo | Para quê |
| :-- | :-- |
| `backlog_sgfrotas.csv` | Backlog completo (épico, sprint, SP, dependência, critério e cenário BDD). Também serve para importar no Trello ou no Jira. |
| `criar_quadro_github.ps1` | Cria labels, milestones, o GitHub Project (campos *Story Points*, *Sprint*, *Épico*) e uma issue por história. |

## Antes de rodar

1. Instale o gh CLI e entre na **conta pessoal**: `winget install GitHub.cli` e depois `gh auth login`.
2. Crie, na conta pessoal, um repositório para receber as issues (ex.: `sgfrotas-backlog`, pode ser privado).
3. O repositório do projeto (`origin`) está em `iaservicos/Sistema-Frotas`. O script **recusa** rodar se o repositório informado não pertencer à conta logada no gh.

## Rodar

```powershell
cd docs\ComputacaoAvancada\03_planejamento_e_github\quadro_github

# 1) Simulação: lista o que seria criado, sem acessar o GitHub
.\criar_quadro_github.ps1 -Repo SEU-USUARIO/sgfrotas-backlog -DryRun

# 2) Criação de verdade (pede confirmação mostrando a conta e o repositório)
.\criar_quadro_github.ps1 -Repo SEU-USUARIO/sgfrotas-backlog
```

O script pode pedir o escopo `project` do gh (abre o navegador uma vez).

## Depois de rodar

1. Abra o link impresso no final (`https://github.com/users/SEU-USUARIO/projects/N`).
2. Crie as visões pela interface (o gh CLI não cria visões): **Board** agrupado por *Status*, **Tabela** agrupada por *Sprint* e **Roadmap**.
3. Tire o print do Board para o entregável da Tarefa 3 e cole o link do quadro em `Tarefa_3_Prototipagem_Interface_Planejamento_Agil_SGFrotas.md`, seção 5.

## Observações

- Só a US01 (setup Docker/Flyway) entra como *Done*, conforme o `tasks.md`. Ajuste a coluna `Status` do CSV antes de rodar se outras histórias já estiverem concluídas.
- As datas de fim dos milestones seguem o cronograma da Tarefa 3. A Sprint 6 vence em 28/12/2026, como no texto da Tarefa 3.
- Os campos *Sprint* e *Épico* aparecem tanto como milestone/label nas issues quanto como campos do projeto, para filtrar nos dois lugares.
- O script não foi executado contra o GitHub neste ambiente (sem `gh` instalado). O modo `-DryRun` foi testado e lista as 17 histórias e os 157 SP.
