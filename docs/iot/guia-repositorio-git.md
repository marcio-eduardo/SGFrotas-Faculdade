# Guia do Repositório Git e Publicação Limpa — SGFrotas IoT

> [!NOTE]
> **Por que exportar um repositório limpo?**
> O workspace original da disciplina contém materiais de outras frentes (`docs/CienciaDados`, `docs/Faculdade`, `Entrega/`) e pastas pesadas/sensíveis (`node_modules/`, `.env`). Para que o professor avalie apenas a entrega de **Internet das Coisas** com histórico claro, utilizamos o script `scripts/exportar_repo_iot.ps1` para montar um repositório limpo e criar **commits incrementais organizados por marco técnico**.

---

## Passo 1 — Gerar a Pasta Limpa de Entrega

No terminal PowerShell, a partir da raiz do projeto atual:

```powershell
.\scripts\exportar_repo_iot.ps1
```

Por padrão, o script cria a pasta irmã `..\SGFrotas-IoT-Entrega`.
Caso queira especificar outro caminho ou sobrescrever uma exportação anterior:

```powershell
.\scripts\exportar_repo_iot.ps1 -Destino "..\SGFrotas-IoT-Entrega" -Force
```

### O que o script garante automaticamente
- **Inclui:** `backend/`, `db/`, `firmware/`, `src/`, `public/`, `scripts/`, `docs/iot/`, `package.json`, `package-lock.json`, `vite.config.js`, `tailwind.config.js`, `postcss.config.js`, `index.html`, `docker-compose.yml`, `Dockerfile*`, `.env.example`, `.gitignore` e `README_IOT.md`.
- **Exclui:** `docs/CienciaDados`, `docs/Faculdade`, `docs/Analise de requisitos`, `Entrega/`, `.env`, `node_modules/`, `dist/`, `.git/`, `__pycache__/`, `.pytest_cache/`, `.pio/`, `.ag-kit-backups/`, `.temp_ag_kit/`.
- **Ajusta o `.gitignore` exportado** para que `README_IOT.md`, `README.md`, `firmware/README.md` e `docs/iot/*.md` sejam versionados normalmente.

---

## Passo 2 — Inicializar o Repositório Git no Destino

Entre na pasta exportada e inicialize a branch `main`:

```powershell
cd ..\SGFrotas-IoT-Entrega
git init -b main
```

*(Opcional) Renomear `README_IOT.md` para `README.md` na pasta exportada para que apareça na página inicial do GitHub:*

```powershell
Copy-Item README_IOT.md README.md -Force
```

Verifique se **nenhum segredo** foi copiado:

```powershell
git status --ignored
Test-Path .env            # deve retornar False
Test-Path firmware\include\config.h  # deve retornar False
```

---

## Passo 3 — Criar Histórico Incremental por Marco Técnico

> [!TIP]
> Evite fazer um único commit gigante (`"projeto pronto"`). Os 5 commits incrementais abaixo demonstram evolução técnica limpa e organizada para a inspeção do professor.

### Marco 1 — Infraestrutura Base e Banco de Dados (`Migration V6`)
```powershell
git add .gitignore .env.example docker-compose.yml Dockerfile* db/
git commit -m "feat(db): adiciona migration V6 para dispositivos ESP32, telemetria e alertas IoT"
```

### Marco 2 — Firmware ESP32 e Circuito Wokwi
```powershell
git add firmware/
git commit -m "feat(firmware): implementa firmware ESP32 não-bloqueante, failsafe local, LWT e circuito Wokwi"
```

### Marco 3 — Backend FastAPI, Worker MQTT e API REST/SSE
```powershell
git add backend/app/ backend/run.py backend/requirements.txt backend/Dockerfile
git commit -m "feat(backend): adiciona worker MQTT 3.1.1, fallback resiliente e endpoints REST/SSE /api/v1/iot"
```

### Marco 4 — Dashboard React, Sparklines e Controle Bidirecional
```powershell
git add index.html package.json package-lock.json postcss.config.js tailwind.config.js vite.config.js public/ src/ scripts/check-design-tokens.mjs
git commit -m "feat(frontend): implementa TelemetriaIotPage com SSE em tempo real e comandos remotos"
```

### Marco 5 — Testes Automatizados, Scripts e Documentação IoT
```powershell
git add backend/tests/ scripts/ docs/iot/ README_IOT.md
# Se você copiou README_IOT.md para README.md, inclua também:
git add README.md -ErrorAction SilentlyContinue
git commit -m "test(docs): adiciona suíte pytest IoT, script de exportação limpa e documentação técnica"
```

Confira o histórico gerado:

```powershell
git log --oneline --graph
```

---

## Passo 4 — Publicar no GitHub (Repositório Público)

1. Crie um repositório **Público** no GitHub (ex.: `sgfrotas-iot`), **sem** inicializar com README/license (pois já temos os commits locais).
2. Conecte o remoto e envie:

```powershell
git remote add origin https://github.com/SEU_USUARIO/sgfrotas-iot.git
git push -u origin main
```

3. **Validação Final no Navegador (Aba Anônima):**
   - Abra `https://github.com/SEU_USUARIO/sgfrotas-iot` em janela anônima para confirmar que o repositório está **público**.
   - Verifique que `README.md` (ou `README_IOT.md`), `firmware/src/main.cpp`, `firmware/diagram.json`, `backend/app/api/v1/endpoints/iot.py`, `db/migrations/V6__iot_telemetria_e_dispositivos.sql` e `docs/iot/` estão visíveis.
   - Verifique que **não existe** `.env` nem pastas de outras disciplinas.
