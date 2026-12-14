# 🎓 Relatório Técnico — Tarefa 4: Desenvolvimento do MVP e Garantia de Qualidade

> **Disciplina:** SM262208 - 134498 - Projeto de Extensão de Computação Avançada
> **Projeto:** SGFrotas — Sistema Integrado de Gestão de Frotas e Operações de Campo
> **Alunos:**
>
> - Marcio da Silva Eduardo | Matrícula: 2017101545
> - Antônio Costa Gomes da Silva | Matrícula: 2024201078
>   **Status:** ✅ MVP Consolidado na Raiz, 100% Supabase (Zero Mocks/Fallbacks), Higienizado (LGPD) e Validado (`49/49` testes Pytest + Build React `1.550` módulos + `5/5` migrações SQL + `docker compose config`)

---

## 📌 1. Objetivo & Escopo do MVP

Dando continuidade às entregas das **Tarefas 1, 2 e 3**, esta etapa consolida a construção, higienização LGPD e verificação de qualidade da primeira versão funcional (**Mínimo Produto Viável — MVP**) do **SGFrotas**, priorizando a resolução das dores operacionais mapeadas na empresa parceira (*VeloceTech*):

1. **Governança de Frota & Custódia Imutável:** Controle centralizado de estado operacional dos veículos (`DISPONIVEL`, `EM_USO`, `MANUTENCAO`, `SINISTRADO`, `DEVOLVIDO`) com travas automáticas de alocação contra condutores inativos/desligados, CNH vencida ou pontuação $\ge 20$ pontos, além de bloqueio de posse dupla e odômetro regressivo.
2. **Motor Anti-NIC & Prevenção de Multas (Art. 257 do CTB):** Cruzamento temporal automático por placa e data/hora da infração contra o histórico de custódias (`GET /api/v1/multas/identificar-condutor`), listagem priorizada por prazo fatal e registro formal de indicação do condutor infrator.
3. **Monitoramento de Manutenções Preventivas (Ciclos 10.000 km):** Cálculo automático da quilometragem restante e classificação de criticidade (`REVISAO_VENCIDA`, `ALERTA_CRITICO`, `PROGRAMAR_REVISAO`, `REGULAR`).
4. **Auditoria de Combustível 100% Persistida no Supabase:** Integração estruturada para transações, cartões, limites, motoristas, faturamento e estornos, com motor anti-fraude em 5 regras (tanque excedente, inversão de odômetro, desvio de eficiência, custódia divergente e valor unitário suspeito). Todas as consultas lêem exclusivamente do PostgreSQL gerenciado no **Supabase** (`HTTP 503` explícito quando o banco estiver indisponível).
5. **Conformidade LGPD, Autenticação Real e Zero Mocks:** Todos os fallbacks em memória e dados mock locais foram removidos (`mockData.js`, `contingencia.py`, `DEMO_PROFILES`, `MULTAS_PLANILHA_REAL`, fallback de 300 veículos). A autenticação RBAC consulta `tb_usuarios` com hash PBKDF2-SHA256 diretamente no Supabase, utilizando exclusivamente entidades fictícias (*VeloceTech*, `BOP-01` a `BOP-17`, placas `VLC*`) via migrações `V4` e `V5`.

---

## 🌿 2. Repositório Remoto & Estratégia de Branching

### 2.1 Link do Repositório de Código

* **Link do Repositório (Pessoal / Acadêmico):** `https://github.com/marcio-eduardo/SGFrotas-Faculdade` (`git@github.com:marcio-eduardo/SGFrotas-Faculdade.git`)
* **Visibilidade:** Privado / Público (histórico limpo `--orphan`, sem exposição de `.env`, planilhas ou dados corporativos sensíveis).

### 2.2 Estratégia de Ramificação (*Branching Model*)

Foi adotado o modelo **GitFlow Simplificado (Feature-Branch Workflow)**:

```mermaid
gitGraph
    commit id: "chore: setup inicial e migracoes"
    branch develop
    checkout develop
    branch feature/mvp-backend-core
    checkout feature/mvp-backend-core
    commit id: "feat(api): auth, veiculos e cautela"
    commit id: "feat(anti-nic): motor temporal multas"
    checkout develop
    merge feature/mvp-backend-core
    branch feature/mvp-combustivel
    checkout feature/mvp-combustivel
    commit id: "feat(valecard): auditoria e contingencia"
    checkout develop
    merge feature/mvp-combustivel
    branch feature/mvp-frontend-react
    checkout feature/mvp-frontend-react
    commit id: "feat(ui): layouts VeloceTech e mocks LGPD"
    checkout develop
    merge feature/mvp-frontend-react
    branch test/qa-suite
    checkout test/qa-suite
    commit id: "test: 48 testes pytest e lint de tokens"
    checkout develop
    merge test/qa-suite
    checkout main
    merge develop tag: "v1.0.0-mvp"
```

| Branch                  | Papel                         | Regra de Governança                                                                                                     |
| :---------------------- | :---------------------------- | :----------------------------------------------------------------------------------------------------------------------- |
| **`main`**      | Produção / Entrega Estável | Recebe apenas merges validados da `develop` após aprovação dos testes e build.                                      |
| **`develop`**   | Integração Contínua        | Concentra a integração das funcionalidades concluídas do MVP.                                                         |
| **`feature/*`** | Novas Funcionalidades         | Branches curtos por módulo (`feature/mvp-backend-core`, `feature/mvp-combustivel`, `feature/mvp-frontend-react`). |
| **`test/*`**    | Garantia de Qualidade         | Adição e manutenção de casos de teste automatizados e validações de contrato.                                      |
| **`docs/*`**    | Documentação & Relatórios  | Atualizações de relatórios acadêmicos, `docs/` e `walkthrough/`.                                                 |

---

## ⚙️ 3. Funcionalidades Essenciais Implementadas no MVP

### 3.1 Arquitetura da API REST (FastAPI — 48 Endpoints Mapeados)

| Módulo / Prefixo                                           | Rotas Principais                                                                                                                                                                                             | Responsabilidade no MVP                                                                                                                                                        |
| :---------------------------------------------------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Healthcheck** (`/`)                               | `GET /`, `GET /health`                                                                                                                                                                                   | Verificação de disponibilidade da API e metadados do serviço.                                                                                                               |
| **Autenticação & RBAC** (`/api/v1/auth`)          | `POST /login`, `GET /me`, `POST /logout`, `GET /health`                                                                                                                                              | Autenticação com 3 perfis (`TI_ADMIN`, `GESTOR_SUPERVISOR`, `TECNICO_OPERACIONAL`), expiração de sessão de 15 min (`900s`) e mensagens neutras anti-enumeração. |
| **Torre de Controle** (`/api/v1/veiculos`)          | `GET /dashboard-analytics`, `GET /kpis`, `GET ""`, `GET /{placa}`                                                                                                                                    | KPIs executivos, analytics consolidados, listagem paginada com filtros por status/base/busca e ficha técnica completa do ativo.                                               |
| **Cautela Ativa** (`/api/v1/cautela`)               | `GET /meu-veiculo`, `POST /alocar`, `POST /devolver`                                                                                                                                                   | Consulta da viatura cautelada pelo técnico e transferência de custódia com trava de posse única e bloqueio de condutor irregular.                                          |
| **Manutenções** (`/api/v1/manutencoes`)           | `GET /alertas-preventivos`                                                                                                                                                                                 | Monitoramento de revisões preventivas em ciclos de 10.000 km via view `vw_frota_alertas_manutencao`.                                                                        |
| **Central Anti-NIC** (`/api/v1/multas`)             | `GET /pendentes-indicacao`, `GET /identificar-condutor`, `POST /{id_multa}/indicar-condutor`                                                                                                           | Cruzamento temporal placa + data/hora para identificar condutor infrator (ou pátio da base), ordenação por prazo fatal e protocolo de indicação.                          |
| **Condutores** (`/api/v1/tecnicos`)                 | `GET /aptos-cautela`, `GET ""`                                                                                                                                                                           | Validação automática de aptidão (status ativo, validade da CNH e pontuação < 20) e consulta histórica.                                                                  |
| **Combustível & Anti-Fraude** (`/api/v1/valecard`) | 29 rotas (`/status-conexao`, `/transacoes/*`, `/alertas/*`, `/cartoes/*`, `/limites/*`, `/motoristas/*`, `/veiculos/*`, `/vinculos`, `/responsaveis`, `/faturamento/*`, `/estornos/*`) | Sincronização de transações, gestão de cartões/limites, conciliação financeira e detecção de anomalias diretamente no Supabase (`HTTP 503` se offline).            |

### 3.2 Interface Web & Camada de Dados (`src/` e `db/`)

* **Frontend React + Vite + Tailwind CSS (`src/`):** Páginas `LoginPage`, `DashboardPage`, `ControleVeiculosPage`, `CombustivelPage`, `MultasPage` e `PainelTiPage`, com identidade visual **SGFrotas • VeloceTech**, suporte Light/Dark e tratamento explícito de erro de conectividade com o Supabase (zero dados locais/mock).
* **Migrações SQL Versionadas (`db/migrations/`):** `V1__init_frota_e_auth_core.sql` a `V3__frota_views_analiticas.sql` (schema e views) + `V4__seed_sintetico_velocetech.sql` (perfis, usuários PBKDF2-SHA256, bases, técnicos, custódias, veículos e multas sintéticas) e `V5__valecard_seed_contingencia.sql` (carga inicial de combustível no Supabase).

---

## 🧪 4. Relatório de Testes e Garantia de Qualidade

### 4.1 Resumo Executivo das Verificações Executadas (na Raiz `SistemaFrotas/`)

Todas as verificações abaixo foram executadas após a arquitetura **100% Supabase** e higienização LGPD em **21/11/2026**:

| Camada Testada                                   | Ferramenta / Comando                     | Escopo Executado                                                                                                                                                                                                                                                    | Resultado Observado                      |   Tempo   |
| :----------------------------------------------- | :--------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | :--------------------------------------- | :-------: |
| **Unitário, Contrato & Rotas Principais** | `pytest` (`5` suítes isoladas)      | Auth Supabase (`test_auth.py`), Contratos & `503` estrito (`test_valecard_contracts.py`), Frota Supabase Estrita (`test_frota_supabase_strict.py`), Analytics BI (`test_dashboard_analytics.py`), Rotas Principais MVP (`test_mvp_rotas_principais.py`) | **49 / 49 PASSED (100%)**          | `0.56s` |
| **Integridade de Banco (SQL)**             | `python db/etl/validate_migrations.py` | Migrações Flyway `V1` a `V5` (schema + seeds VeloceTech)                                                                                                                                                                                                      | **5 / 5 scripts válidos (100%)**  | `< 1s` |
| **Design Tokens (Frontend)**               | `npm run lint:tokens`                  | Auditoria estática de tokens visuais em `src/`                                                                                                                                                                                                                   | **51 arquivos OK (0 violações)** | `< 1s` |
| **Build de Produção (Frontend)**         | `npm run build` (`vite build`)       | Transpilação e empacotamento SPA React                                                                                                                                                                                                                            | **1.550 módulos compilados**      | `3.38s` |
| **Orquestração Docker Compose**          | `docker compose config -q`             | Validação do `docker-compose.yml` (`name: sgfrotas-facul`, sem banco local)                                                                                                                                                                                   | **Válido (exit code 0)**          | `< 1s` |

### 4.2 Matriz de Cobertura das Rotas Principais Testadas

| Rota / Fluxo Principal                                                                                           |   Status de Verificação   | Suíte / Evidência                                                                                  |
| :--------------------------------------------------------------------------------------------------------------- | :-------------------------: | :--------------------------------------------------------------------------------------------------- |
| `GET /`, `GET /health`                                                                                       |         ✅ Aprovado         | `test_mvp_rotas_principais.py` (`200 OK`)                                                        |
| `POST /api/v1/auth/login`, `GET /me`, `POST /logout`, `GET /health`                                      |         ✅ Aprovado         | `test_auth.py` (`9/9 PASSED`, incluindo `401` e `503` se Supabase offline)                   |
| `GET /api/v1/veiculos/kpis`, `/dashboard-analytics`, `""`, `/{placa}`                                    |         ✅ Aprovado         | `test_frota_supabase_strict.py`, `test_dashboard_analytics.py`, `test_mvp_rotas_principais.py` |
| `GET /api/v1/cautela/meu-veiculo`, `POST /alocar`, `POST /devolver`                                        |         ✅ Aprovado         | `test_mvp_rotas_principais.py` (fluxo + 6 bloqueios `422`)                                       |
| `GET /api/v1/manutencoes/alertas-preventivos`                                                                  |         ✅ Aprovado         | `test_mvp_rotas_principais.py` (`200 OK`)                                                        |
| `GET /api/v1/multas/pendentes-indicacao`, `GET /identificar-condutor`, `POST /{id_multa}/indicar-condutor` |         ✅ Aprovado         | `test_mvp_rotas_principais.py` (`200 OK` / `404`)                                              |
| `GET /api/v1/tecnicos/aptos-cautela`, `GET /api/v1/tecnicos`                                                 |         ✅ Aprovado         | `test_mvp_rotas_principais.py` (`200 OK`)                                                        |
| `GET /api/v1/valecard/*` (12 GETs + `/status-conexao` + `POST /transacoes/sync` + `ValeCardAuditEngine`) |         ✅ Aprovado         | `test_valecard_contracts.py` (`19/19`) + `test_mvp_rotas_principais.py`                        |
| Frontend React (`Login`, `Dashboard`, `Veículos`, `Combustível`, `Multas`, `TI`)                   | ✅ Build & Tokens Aprovados | `npm run lint:tokens` (`51` arquivos) + `vite build` (`1.550` módulos)                      |

> As demais suítes em `backend/tests/` (`test_api_endpoints.py` e `test_valecard_*` com fixture `db_session` real e `pytest-asyncio`) destinam-se à execução integrada contra uma instância Supabase ativa.

---

## 📦 5. Entregáveis da Tarefa 4

| Entregável                                         | Local / Referência                                                                           | Situação                                                    |
| :-------------------------------------------------- | :-------------------------------------------------------------------------------------------- | :------------------------------------------------------------ |
| **Código-fonte do MVP 100% Supabase + LGPD** | `backend/`, `src/`, `db/migrations/V1..V5`, `docker-compose.yml` (`sgfrotas-facul`) | ✅ Implementado e validado                                    |
| **Estratégia de Branching e Commits**        | Seção 2 deste relatório (`main`, `develop`, `feature/*`, `test/*`, `docs/*`)     | ✅ Definida (comandos `--orphan` prontos para push pessoal) |
| **Relatório de Testes (Rotas Principais)**   | Seção 4 deste relatório + `backend/tests/test_mvp_rotas_principais.py`                   | ✅ `49/49` testes aprovados (`0.56s`)                     |
| **Link do Repositório Remoto**               | `https://github.com/marcio-eduardo/SGFrotas-Faculdade`                                   | ✅ Publicado (`main` e `develop` em `644311b`)               |

---

**Alunos:**

- **Marcio da Silva Eduardo** | Matrícula: `2017101545`
- **Antônio Costa Gomes da Silva** | Matrícula: `2024201078`

*SM262208 - 134498 - Projeto de Extensão de Computação Avançada*
*Projeto: SGFrotas — Sistema Integrado de Gestão de Frotas e Operações de Campo*
