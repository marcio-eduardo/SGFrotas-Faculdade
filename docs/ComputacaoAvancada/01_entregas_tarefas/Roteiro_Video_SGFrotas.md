# 🎬 Roteiro de Vídeo Demonstrativo (Screen-Share — 4 min)

> **Disciplina:** SM262208 - 134498 - Projeto de Extensão de Computação Avançada  
> **Projeto:** SGFrotas — Sistema Integrado de Gestão de Frotas e Operações de Campo  
> **Alunos:** Marcio da Silva Eduardo (`2017101545`) • Antônio Costa Gomes da Silva (`2024201078`)  
> **Link do Vídeo Publicado (Google Drive):** `https://drive.google.com/drive/folders/1hStrTn7nmkwmBawV96XfN_2gHn7N5Uog?usp=sharing`  
> **Duração Alvo:** ~4 minutos (resolução recomendada: 1080p, navegador em `http://localhost:8082`)

---

## Pré-checklist antes de gravar
- Containers de produção rodando: `docker compose -f docker-compose.prod.yml up -d`
- Terminal visível em uma aba (para mostrar rapidamente o `docker compose ps` e os containers ativos)
- Navegador aberto em `http://localhost:8082` (sem dados pessoais ou abas corporativas abertas — conformidade LGPD)

---

## Cena 1 — Abertura e Problema Resolvido (0:00 – 0:40)
- **Tela:** Apresentar `http://localhost:8082` na tela de Login (alternar rapidamente Light/Dark se desejar) e mostrar o terminal com `docker compose -f docker-compose.prod.yml ps`.
- **Fala sugerida:**  
  *"Olá, somos Marcio Eduardo e Antônio Costa, alunos de Projeto de Extensão de Computação Avançada. Apresentamos o SGFrotas, desenvolvido para resolver gargalos reais na gestão de veículos alugados em operações de campo: controle de custódia, prevenção de multas NIC, revisões de 10 mil km e auditoria de combustível. A aplicação roda em containers Docker de produção com Nginx e FastAPI, persistindo 100% dos dados em nuvem no Supabase PostgreSQL, utilizando dados sintéticos anonimizados da empresa fictícia VeloceTech em conformidade com a LGPD."*

## Cena 2 — Autenticação Real RBAC no Supabase (0:40 – 1:15)
- **Ação na tela:** Clicar no acesso rápido `Supervisor de Frotas` (`supervisor.frota@velocetech.com.br`). Mostrar o carregamento direto da API.
- **Fala sugerida:**  
  *"O login valida usuário e senha com hash PBKDF2-SHA256 diretamente na tabela `tb_usuarios` do Supabase, sem mocks locais em memória. Se o banco estiver indisponível, o sistema retorna HTTP 503 de forma explícita."*

## Cena 3 — Torre de Controle / Dashboard Executivo (1:15 – 2:00)
- **Ação na tela:** Percorrer os cards do Dashboard: Mapa Regional das 17 bases (`BOP-01` a `BOP-17`), card de Revisões Preventivas, card de Combustível e os KPIs operacionais. Clicar em **Gestão de frotas → Status** para exibir os veículos cadastrados (`VLC0A01`–`VLC0A05`) e abrir a ficha técnica de um deles.
- **Fala sugerida:**  
  *"Na Torre de Controle, o gestor visualiza em tempo real os indicadores calculados diretamente nas views SQL do Supabase: utilização dos veículos, proximidade de revisões no ciclo de 10.000 km e situação de cada base operacional."*

## Cena 4 — Prevenção de Multas NIC e Auditoria de Combustível (2:00 – 3:05)
- **Ação na tela:**
  1. Abrir **Multas** e destacar o auto `AIT-VLC-2026-001` (`VLC0A01`) pendente de indicação com contagem regressiva de prazo.
  2. Abrir **http://localhost:8082/docs** (Swagger) e executar rapidamente `GET /api/v1/multas/identificar-condutor` informando `placa=VLC0A01` e `data_hora=2026-11-10T14:35:00Z`, mostrando a identificação temporal automática do condutor pela custódia ativa.
  3. Voltar ao sistema e abrir **Combustível**, exibindo as transações e os alertas anti-fraude pendentes (como `TANQUE_EXCEDENTE` de 74 L no veículo `VLC0A02`).
- **Fala sugerida:**  
  *"Um dos diferenciais de Computação Avançada é o motor temporal Anti-NIC: cruzando a placa e a data/hora exata da infração com a tabela `tb_frota_custodias` indexada por B-Tree composta, o sistema aponta quem dirigia o veículo naquele instante e evita a dobra do valor da multa por não indicação. No módulo de combustível, regras heurísticas isolam automaticamente abastecimentos acima da capacidade do tanque ou com desvio de eficiência."*

## Cena 5 — Diagnóstico de TI & Encerramento (3:05 – 4:00)
- **Ação na tela:** Sair (`Logout`), entrar como **TI Admin** (`ti.admin@velocetech.com.br`) e abrir **Configurações → Painel TI**, clicando em **Reverificar Conexão** para mostrar `SELECT 1 OK` no Supabase em tempo real.
- **Fala sugerida:**  
  *"Por fim, o perfil Administrador de TI possui acesso ao Painel de Infraestrutura com diagnóstico ao vivo da API FastAPI e do banco Supabase. Todos os testes automatizados, o guia de implantação Docker e o código-fonte anonimizado estão publicados no GitHub para reprodutibilidade completa. Obrigado!"*
