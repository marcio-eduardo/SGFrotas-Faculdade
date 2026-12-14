# 🎓 Relatório Final de Extensão — Tarefa 5: Implantação, Entrega à Comunidade e Relatório de Extensão

> **Disciplina:** SM262208 - 134498 - Projeto de Extensão de Computação Avançada  
> **Projeto:** SGFrotas — Sistema Integrado de Gestão de Frotas e Operações de Campo  
> **Empresa Parceira (Contexto Anonimizado - LGPD):** *VeloceTech Serviços Técnicos & Conectividade S.A.* (17 Bases Operacionais Regionais — `BOP-01` a `BOP-17`)  
> **Alunos:**  
> - Marcio da Silva Eduardo | Matrícula: `2017101545`  
> - Antônio Costa Gomes da Silva | Matrícula: `2024201078`  
> **Data de Entrega:** Dezembro de 2026  
> **Repositório:** `https://github.com/marcio-eduardo/SGFrotas-Faculdade`  
> **Vídeo / Pasta de Entregas (Google Drive):** `https://drive.google.com/drive/folders/1hStrTn7nmkwmBawV96XfN_2gHn7N5Uog?usp=sharing`  
> **Status:** ✅ Implantação Local Documentada em Produção Docker + Nginx (`http://localhost:8082`), Material de Apoio Concluído e Relatório Consolidado

---

## 📌 1. Resumo Executivo da Entrega (Da Concepção à Implantação)

Ao longo das cinco entregas da disciplina de **Projeto de Extensão de Computação Avançada**, o projeto **SGFrotas** evoluiu do diagnóstico de um problema operacional real (gestão fragmentada de veículos alugados, multas NIC, custódias informais e auditoria de abastecimento) até um sistema web desacoplado, empacotado para produção em containers Docker e integrado diretamente ao **Supabase PostgreSQL**.

Na **Tarefa 5**, a solução foi preparada para uso e demonstração em ambiente de produção local padronizado (`docker-compose.prod.yml`), acompanhada de guia completo de instalação, manual ilustrado por perfil de usuário, roteiro de vídeo demonstrativo e registro técnico dos impactos e lições aprendidas.

---

## 🚀 2. Entregáveis da Tarefa 5 (Links e Referências)

| Entregável | Local / Referência | Status |
| :--- | :--- | :---: |
| **Sistema em Produção (Instalação Local Documentada)** | URL de Acesso Unificado: `http://localhost:8082` (Swagger: `http://localhost:8082/docs`) • Orquestração em `docker-compose.prod.yml` (`Dockerfile.prod` + `nginx.prod.conf`) • Guia em [Guia_Implantacao_Producao_SGFrotas.html](Guia_Implantacao_Producao_SGFrotas.html) | ✅ Construído e verificado (`healthy`) |
| **Material de Apoio (Manual do Usuário)** | [Manual_Usuario_SGFrotas.md](Manual_Usuario_SGFrotas.md) e versão web/PDF [Manual_Usuario_SGFrotas.html](Manual_Usuario_SGFrotas.html) | ✅ Concluído |
| **Material de Apoio (Roteiro e Vídeo Demonstrativo)** | [Roteiro_Video_SGFrotas.md](Roteiro_Video_SGFrotas.md) • [Roteiro_Video_SGFrotas.html](Roteiro_Video_SGFrotas.html) • Gravação publicada no Google Drive: [Pasta de Entrega (Vídeo)](https://drive.google.com/drive/folders/1hStrTn7nmkwmBawV96XfN_2gHn7N5Uog?usp=sharing) | ✅ Concluído e Publicado |
| **Código-Fonte & Infraestrutura Publicados** | `https://github.com/marcio-eduardo/SGFrotas-Faculdade` (branches `main`, `develop`, `feature/*`, `test/qa-suite`, `docs/tarefa-4`) | ✅ Publicado (LGPD compliant) |
| **Relatório Final de Extensão** | [Tarefa_5_Implantacao_Relatorio_Extensao_SGFrotas.md](Tarefa_5_Implantacao_Relatorio_Extensao_SGFrotas.md) / [Tarefa_5_Implantacao_Relatorio_Extensao_SGFrotas.html](Tarefa_5_Implantacao_Relatorio_Extensao_SGFrotas.html) | ✅ Concluído |

---

## ⚙️ 3. Arquitetura de Implantação em Produção

Para atender ao requisito de implantação acessível e reproduzível sem dependência de servidor local de banco de dados:

1. **Camada de Apresentação e Proxy Reverso (`sgfrotas_facul_prod_frontend` — Porta `8082`):**
   - Multi-stage build em [Dockerfile.prod](../../Dockerfile.prod) com Node 20 executando `npm run lint:tokens` e `vite build` (`1.550` módulos compilados; bundle JS de `437,28 kB` / `111,76 kB` gzip e CSS de `83,10 kB` / `13,70 kB` gzip).
   - Servido por **Nginx 1.27 Alpine** ([nginx.prod.conf](../../nginx.prod.conf)) com fallback de rotas SPA (`try_files`) e proxy reverso para `/api/`, `/health`, `/docs` e `/openapi.json`, eliminando erros de CORS em produção.
2. **Camada de Aplicação (`sgfrotas_facul_prod_backend`):**
   - API REST **FastAPI** executada via Uvicorn com `UVICORN_RELOAD=false` e `2 workers`, com `CORS_ORIGINS` configurável por variável de ambiente ([config.py](../../backend/app/core/config.py)) e handler global convertendo falhas de conectividade `SQLAlchemyError` em `HTTP 503` sanitizado ([main.py](../../backend/app/main.py)).
3. **Camada de Dados Gerenciada (Supabase + Flyway):**
   - Migrações versionadas `V1` a `V5` aplicadas via perfil `tools` (`flyway/flyway:10-alpine`) no PostgreSQL gerenciado do Supabase (`aws-0-us-east-2.pooler.supabase.com`), com dados 100% sintéticos da entidade fictícia *VeloceTech* (LGPD).

---

## 📊 4. Métricas Reais de Validação Observadas & Modelo de Depoimento

### 4.1 Evidências e Métricas Técnicas Medidas (Dezembro/2026)

| Verificação Executada | Ferramenta / Endpoint | Resultado Observado |
| :--- | :--- | :--- |
| **Saúde dos Containers de Produção** | `docker compose -f docker-compose.prod.yml ps` | `sgfrotas_facul_prod_frontend` (`healthy`, `8082->80`) e `sgfrotas_facul_prod_backend` (`healthy`, `8000/tcp`) |
| **Servimento Estático & Proxy Reverso** | `GET http://localhost:8082/`, `/health`, `/docs` | `200 OK` na SPA React, `{"status":"healthy"}` e Swagger UI acessível |
| **Resiliência Sem Dados Fakes (Strict Supabase)** | `GET /api/v1/multas/identificar-condutor` & `/valecard/*` | Quando o projeto gratuito do Supabase entra em pausa por inatividade (`ENOTFOUND tenant/user`), a API responde `HTTP 503` sanitizado sem vazar credenciais nem exibir dados mockados |
| **Suíte Automatizada de Backend** | `pytest` (`5` suítes: `test_auth`, `test_valecard_contracts`, `test_frota_supabase_strict`, `test_dashboard_analytics`, `test_mvp_rotas_principais`) | **49 / 49 PASSED (100%)** em `0.52s` |
| **Qualidade Visual & Build Frontend** | `npm run build` (`lint:tokens` + `vite build`) | **51** arquivos aprovados sem violações de tokens; `1.550` módulos compilados |

> **Nota operacional sobre o banco Supabase:** na validação executada em `07/12/2026`, após 16 dias sem tráfego desde `21/11/2026`, o pooler do Supabase retornou `ENOTFOUND tenant/user postgres.dnbjpyfsdjbhyowlnmua not found` (pausa automática típica de instâncias gratuitas inativas). Para restabelecer o acesso completo com dados reais de demonstração, basta clicar em **Restore / Resume project** no painel do Supabase antes de rodar a gravação ou apresentação.

### 4.2 Validação com Usuários & Modelo Ilustrativo de Depoimento

> **[MODELO ILUSTRATIVO PARA REVISÃO E VALIDAÇÃO DO PARTICIPANTE]**  
> *Por transparência acadêmica e ética de dados, o texto abaixo é um modelo editável elaborado a partir dos fluxos implantados, devendo ser validado e assinado pelo participante real da comunidade/equipe após o teste assistido em `http://localhost:8082`:*
>
> *"A centralização das informações da frota em uma única interface reduziu drasticamente o tempo gasto para identificar quem estava com cada veículo na data e hora de uma autuação de trânsito. Antes era necessário cruzar manualmente planilhas de troca de veículo e relatórios separados, o que aumentava o risco de perder o prazo de indicação e pagar multa NIC em dobro. Com a consulta por placa e horário no SGFrotas e os alertas visuais de revisão preventiva e abastecimento, o acompanhamento operacional ficou direto, transparente e padronizado."*  
> — **Nome / Cargo do Participante:** `_preencher após teste assistido com o usuário / representante_`  
> — **Tempo médio observado na tarefa Anti-NIC:** `_registrar tempo real cronometrado na sessão_`

---

## 🌍 5. Resultados Alcançados & Impacto Social, Ambiental e Acadêmico

1. **Impacto Operacional e Financeiro (Prevenção de Multas NIC e Manutenções):**
   - Substituição de planilhas dispersas por fonte relacional única com índice B-Tree composto temporal em `tb_frota_custodias`, reduzindo o cruzamento de condutores infratores a uma consulta direta (`GET /api/v1/multas/identificar-condutor`).
   - Controle automatizado dos ciclos de revisão de **10.000 km**, prevenindo perda de garantia contratual junto às locadoras e reduzindo paradas corretivas inesperadas.
2. **Impacto Social, Privacidade e Conformidade LGPD:**
   - Governança de frota **sem rastreamento invasivo por GPS contínuo**, preservando a privacidade dos técnicos de campo fora de rota enquanto mantém responsabilidade jurídica clara nos momentos de retirada e devolução do veículo.
   - Proteção rigorosa de dados corporativos e pessoais na entrega acadêmica: toda a base de demonstração usa dados 100% sintéticos (*VeloceTech*, placas `VLC*`, bases `BOP-01`..`BOP-17`) e arquivos sensíveis (`.env`, planilhas, pastas corporativas e diretórios de IA) são bloqueados no `.gitignore`.
3. **Impacto Acadêmico e Transferência de Conhecimento:**
   - Aplicação prática de arquitetura desacoplada moderna (React + Vite + Nginx + FastAPI + Supabase PostgreSQL), migrações idempotentes (*Database as Code* com Flyway), autenticação RBAC com hashing PBKDF2-SHA256 e suíte de testes automatizados (`49` cenários).

---

## 💡 6. Lições Aprendidas

1. **Conectividade IPv4 vs. IPv6 em Redes Docker:** conexões diretas ao Supabase (`db.<ref>.supabase.co`) publicam apenas registro `AAAA` (IPv6). Em ambientes Docker Desktop sobre redes IPv4, o uso do **Session Pooler** (IPv4) é indispensável.
2. **Ciclo de Vida de Instâncias Gratuitas em Nuvem:** projetos gratuitos gerenciados podem entrar em hibernação após dias sem uso; manter o modo estrito (`HTTP 503` explícito sem mascarar falhas com mocks) facilita diagnosticar rapidamente quedas ou pausas no banco.
3. **Separação entre Ambiente Corporativo e Acadêmico:** isolar portas (`8082` em produção e `8001/5175` em dev), nomes de projetos Docker (`sgfrotas-facul-prod`), remotes SSH (`core.sshCommand`) e regras `.gitignore` garante segurança LGPD sem atrapalhar o trabalho do dia a dia.
4. **Proxy Reverso Unificado com Nginx:** servir o SPA Vite e proxear `/api/` pelo mesmo servidor Nginx na porta `8082` elimina atritos de CORS entre ambientes e simplifica a entrega local documentada para avaliadores.

---

**Alunos:**  
- **Marcio da Silva Eduardo** | Matrícula: `2017101545`  
- **Antônio Costa Gomes da Silva** | Matrícula: `2024201078`  

*SM262208 - 134498 - Projeto de Extensão de Computação Avançada*  
*Projeto: SGFrotas — Sistema Integrado de Gestão de Frotas e Operações de Campo*
