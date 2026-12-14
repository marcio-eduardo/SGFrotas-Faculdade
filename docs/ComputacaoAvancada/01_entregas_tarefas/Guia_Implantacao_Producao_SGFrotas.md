# 🚀 Guia de Implantação Local Documentada — SGFrotas (Produção Docker + Supabase)

> **Disciplina:** SM262208 - 134498 - Projeto de Extensão de Computação Avançada  
> **Projeto:** SGFrotas — Sistema Integrado de Gestão de Frotas e Operações de Campo  
> **Alunos:** Marcio da Silva Eduardo (`2017101545`) • Antônio Costa Gomes da Silva (`2024201078`)  
> **Repositório:** `https://github.com/marcio-eduardo/SGFrotas-Faculdade`

---

## 1. Arquitetura de Produção Local

O ambiente de produção empacota toda a aplicação em containers Docker isolados (`sgfrotas-facul-prod`) conectados diretamente ao **Supabase PostgreSQL**:

- **`frontend` (`sgfrotas_facul_prod_frontend` — Nginx 1.27 Alpine na porta `8082`):**
  - Serve o bundle otimizado gerado pelo `vite build` (`dist/`), aplica compressão Gzip, cache de ativos e faz proxy reverso de `/api/`, `/health`, `/docs` e `/openapi.json` para o container `backend` (eliminando erros de CORS).
- **`backend` (`sgfrotas_facul_prod_backend` — FastAPI + Uvicorn em modo produção):**
  - Roda com `UVICORN_RELOAD=false` e `UVICORN_WORKERS=2`, conectando ao Supabase via `psycopg2` com SSL obrigatório (`POSTGRES_SSLMODE=require`).
- **`flyway` (`flyway/flyway:10-alpine`, perfil `tools`):**
  - Aplica as migrações idempotentes `V1` a `V5` no schema `public` do Supabase.

---

## 2. Pré-requisitos

1. **Docker Desktop** (com Docker Compose v2 instalado).
2. **Projeto Supabase ativo** (com acesso à Internet e Session Pooler IPv4 caso a rede local não utilize IPv6).
3. Clonar o repositório:
   ```powershell
   git clone https://github.com/marcio-eduardo/SGFrotas-Faculdade.git
   cd SGFrotas-Faculdade
   ```

---

## 3. Configuração do Ambiente (`.env`)

Copie o modelo `.env.example` para `.env`:

```powershell
Copy-Item .env.example .env
```

Preencha os parâmetros obtidos em **Supabase Dashboard → Connect → Direct (Connection string) → Session pooler** (ou *Direct connection* se houver IPv6):

```env
POSTGRES_HOST=aws-0-<regiao>.pooler.supabase.com
POSTGRES_PORT=5432
POSTGRES_DB=postgres
POSTGRES_USER=postgres.<SEU_PROJECT_REF>
POSTGRES_PASSWORD=<SUA_SENHA_DO_BANCO>
POSTGRES_SCHEMA=public
POSTGRES_SSLMODE=require
```

> **Importante:** Nunca versione o arquivo `.env` no Git (ele já está protegido pelo `.gitignore`). Caso o projeto gratuito no Supabase fique inativo por mais de 7 dias, acesse o painel e clique em **Restore / Resume project** antes de iniciar os containers.

---

## 4. Execução das Migrações no Supabase (Primeira Implantação)

Execute o Flyway pelo perfil `tools` para criar tabelas (`V1`, `V2`), views (`V3`) e carga inicial sintética (`V4`, `V5`):

```powershell
docker compose -f docker-compose.prod.yml --profile tools run --rm flyway
```

Saída esperada: `Successfully applied 5 migrations to schema "public", now at version v5`.

---

## 5. Subida do Ambiente de Produção

```powershell
docker compose -f docker-compose.prod.yml up --build -d
```

Verifique se ambos os containers estão saudáveis:

```powershell
docker compose -f docker-compose.prod.yml ps
```

### URLs de Acesso em Produção
- **Aplicação Web (Torre de Controle & PWA):** `http://localhost:8082`
- **Documentação Interativa da API (Swagger):** `http://localhost:8082/docs`
- **Healthcheck da API:** `http://localhost:8082/health`

---

## 6. Verificação Pós-Implantação (Smoke Test)

```powershell
Invoke-RestMethod http://localhost:8082/health
Invoke-RestMethod http://localhost:8082/api/v1/valecard/status-conexao
```

Confirme `status: "healthy"` e `banco_conectado: True`.

---

## 7. Operação, Atualização e Rollback

- **Parar o ambiente:**
  ```powershell
  docker compose -f docker-compose.prod.yml down
  ```
- **Visualizar logs:**
  ```powershell
  docker compose -f docker-compose.prod.yml logs -f backend frontend
  ```
- **Rollback de código:** voltar ao commit/tag estável (`git checkout v1.0.0-mvp`) e executar novamente `docker compose -f docker-compose.prod.yml up --build -d`.
