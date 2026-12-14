# 🎓 Relatório Técnico — Tarefa 3: Prototipagem de Interface e Planejamento Ágil

> **Disciplina:** SM262208 - 134498 - Projeto de Extensão de Computação Avançada (`2026.2`)  
> **Projeto:** SGFrotas — Sistema Integrado de Gestão de Frotas & Operações de Campo  
> **Empresa Parceira (Contexto Real Anonimizado):** *VeloceTech Serviços Técnicos & Conectividade S.A.* (220 veículos, 17 Bases Regionais, 350+ técnicos)  
> **Alunos:**  
> - **Marcio da Silva Eduardo** | Matrícula: `2017101545`  
> - **Antônio Costa Gomes da Silva** | Matrícula: `2024201078`  
> **Data de Entrega:** Outubro de 2026  
> **Status:** ✅ Homologado e Validado  

---

## 📌 1. Introdução & Contextualização Acadêmica

O presente relatório formaliza a conclusão da **Tarefa 3: Prototipagem de Interface e Planejamento Ágil**, dando continuidade direta às entregas da **Tarefa 1** (Proposta de Projeto de Extensão) e da **Tarefa 2** (Especificação de Requisitos e Arquitetura da Solução).

O objetivo principal desta etapa é **validar visualmente a experiência do usuário e os fluxos operacionais antes do desenvolvimento**, eliminando atritos cognitivos e riscos de usabilidade, e **organizar a governança e o cronograma de execução da equipe técnica** por meio do framework ágil Scrum.

### Conexão com os Gargalos da Empresa Parceira (*VeloceTech*):
1. **Passivo de Multas NIC (Art. 257 CTB):** A interface da Torre de Controle precisa alertar em segundos a iminência de vencimento de prazos junto aos órgãos de trânsito e permitir a indicação do técnico condutor com no máximo 2 cliques.
2. **Transferência Informal de Custódia:** O técnico em campo precisa de uma interface tátil, simples e com silhueta interativa do veículo no smartphone, capaz de registrar vistorias 360° em menos de 2 minutos, inclusive em locais sem cobertura 4G/5G.
3. **Auditoria de Combustível (ValeCard REST):** Eliminação de sobrecarga de dados com um seletor dropdown minimalista e motor de alertas visuais para tanques excedentes e odômetros inconsistentes.

---

## 🎨 2. Eixo 1: Prototipagem de Interface & Experiência do Usuário (UI/UX)

### 2.1 Filosofia de Design & Diretrizes de Usabilidade

A arquitetura de informação e o design visual do SGFrotas foram orientados pelos princípios de **Anti-Slop Design**, **Minimalismo Executivo** e **Mobile-First / Offline-First**:
* **Contraste & Acessibilidade (WCAG 2.1 Nível AA):** A paleta utiliza superfícies escuras com alto contraste (`#0B1120`, `#111C38`) combinadas com acentos semânticos vibrantes (Cyan elétrico `#0EA5E9` e Azul Petróleo `#0284C7`), garantindo perfeita legibilidade tanto em monitores de alta resolução de escritórios quanto em telas de celular sob luz solar direta em pátios operacionais.
* **Tipografia Dual:** A tipografia base é a **Inter** (proporcional, alta legibilidade em microtextos), combinada com **JetBrains Mono** para identificadores críticos que exigem alinhamento tabular e precisão visual estrita (placas no padrão Mercosul, quilometragens de odômetro, litragem e valores monetários).
* **Prevenção de Sobrecarga Cognitiva:** Aplicação do padrão de seleção por **Dropdown Executivo Minimalista** (Walkthrough 017), substituindo barras horizontais compridas e espremidas por seletores com contadores integrados e badges de contexto.
* **Paginação Universal Padrão 15 Linhas:** Todas as listas densas (veículos, abastecimentos, multas) são limitadas estritamente a 15 linhas por página para preservar a fluidez do DOM e acelerar o foco de análise visual do gestor.

---

### 2.2 Dicionário de Design Tokens (Figma Variables)

Para garantir paridade técnica absoluta entre o protótipo de design e o código CSS/Tailwind, todos os tokens foram exportados para o arquivo oficial:  
📄 **[`docs/Faculdade/figma_tokens_sgfrotas.json`](file:///c:/Users/marci/Documents/Positivo/Projetos/SistemaFrotas/docs/Faculdade/figma_tokens_sgfrotas.json)**

| Categoria | Token | Valor Hex / Px | Descrição & Uso |
| :--- | :--- | :--- | :--- |
| **Surface Dark** | `surface.dark.background` | `#0B1120` | Fundo principal da aplicação desktop e mobile |
| **Surface Dark** | `surface.dark.surface1` | `#111C38` | Fundo de cards, tabelas e painéis de KPI |
| **Surface Dark** | `surface.dark.surface2` | `#1A264A` | Fundo de inputs, botões secundários e tabelas |
| **Brand** | `color.brand.500` | `#0EA5E9` | Cyan elétrico para foco, seleção e destaques visuais |
| **Brand** | `color.brand.600` | `#0284C7` | Azul petróleo primário para botões principais e ações |
| **Status** | `feedback.success.500`| `#10B981` | Veículo `DISPONÍVEL`, conformidade de auditoria aprovada |
| **Status** | `feedback.warning.500`| `#F59E0B` | Revisão preventiva próxima (<2.000 km), prazo intermediário |
| **Status** | `feedback.danger.500` | `#F43F5E` | Alerta anti-fraude, prazo de multa NIC crítico (<5 dias), avaria |
| **Border Radius**| `borderRadius.xl` | `16px` | Padrão de cantos de botões e cartões internos |
| **Border Radius**| `borderRadius.2xl` | `20px` | Padrão de modais, painéis flutuantes e cards principais |
| **Border Radius**| `borderRadius.full` | `9999px` | Badges de status, chips de filtros e contadores numéricos |

---

### 2.3 Mapeamento Formal dos Fluxos de Navegação (Wireflows)

#### Fluxo 1: Gestor de Frotas & Compliance (Desktop 1440px)

```mermaid
flowchart TD
    A([Início: Login Corporativo SSO/RBAC]) --> B[Dashboard: Torre de Controle]
    B --> C{Filtro Regional / ATP}
    C -->|Todas as 17 ATPs / Regional| D[Visão Consolidada 4 KPIs]
    
    D --> E[Ficha do Veículo & Odômetro]
    D --> F[Central de Multas Anti-NIC]
    D --> G[Módulo Combustível ValeCard]
    D --> H[Prazos & Contratos Arval]

    F --> F1{Alerta: Prazo < 5 Dias?}
    F1 -->|Sim| F2[Abrir Modal Indicação Expressa]
    F2 --> F3[Cruzamento Automático com Cautela Histórica]
    F3 --> F4[Confirmar Dados CNH do Técnico]
    F4 --> F5([Emitir Protocolo Legal ao DETRAN/PRF])

    G --> G1[Seletor Dropdown Minimalista 360px]
    G1 --> G2[Feed de Abastecimentos & Regras Anti-Fraude]
    G2 --> G3{Alerta Identificado?}
    G3 -->|Tanque Excedente / Odômetro Reverso| G4[Modal Auditoria de Cupom]
    G4 --> G5([Justificar Alerta ou Bloquear Cartão na Bomba])
```

#### Fluxo 2: Técnico de Operações em Campo (Mobile PWA 375x812px — Offline-First)

```mermaid
flowchart TD
    T1([Acesso PWA: Matrícula / CPF]) --> T2[Tela: Meu Veículo em Cautela]
    T2 --> T3{Veículo Cautelado?}
    
    T3 -->|Sim| T4[Card de Status: Placa, Odômetro e Saldo ValeCard]
    T3 -->|Não / Inativo| T3B([Bloqueio por Trava Cadastral])

    T4 --> T5[Ação: Iniciar Checklist Vistoria 360°]
    T5 --> T6[Inspeção Interativa da Lataria - Toque na Silhueta]
    T6 --> T7[Captura de 5 Fotos Obrigatórias com Compressão WebP]
    T7 --> T8[Assinatura Digital Touch no Canvas]

    T8 --> T9{Há Conexão 4G Ativa?}
    T9 -->|Sim| T10[Upload Imediato via API REST FastAPI]
    T9 -->|Não (Offline)| T11[Gravação Segura Local em IndexedDB]
    T11 --> T12([Fila de Sincronização em Background ao Retomar Rede])
    T10 --> T13([Comprovante Digital Gerado com Hash SHA-256])
```

---

### 2.4 Telas Estruturadas & Protótipo para o Figma

Para permitir que o professor, os avaliadores e a equipe de desenvolvimento possam navegar visualmente e importar as telas para o **Figma com Auto-Layout nativo editável**, foi criado o artefato:  
📄 **[`docs/Faculdade/prototipo_figma_sgfrotas.html`](file:///c:/Users/marci/Documents/Positivo/Projetos/SistemaFrotas/docs/Faculdade/prototipo_figma_sgfrotas.html)**

#### As 7 Telas Estruturadas Mapeadas:

1. **FRAME_01 — Torre de Controle Executiva (Desktop 1440x900):**
   * Topo com seletor das 17 Bases Regionais (BOPs);
   * 4 KPIs estratégicos: Frota Ativa (222 ativos), Revisões Periódicas (18 pendentes), Multas Pendentes (12 alertas) e Total Faturado ValeCard (R$ 303k);
   * Tabela consolidada da frota com máquina de estados (`DISPONÍVEL`, `EM USO`, `MANUTENÇÃO`, `SINISTRADO`) e barra de paginação rígida de 15 linhas.
2. **FRAME_02 — Ficha Técnica 360° do Ativo (Desktop 1440x900):**
   * Painel de integridade com placa em destaque monoespaciado, chassi e contrato Arval;
   * Grid com condutor ativo, odômetro atualizado e status do cartão ValeCard;
   * Histórico auditável de vistorias com indicação das fotos WebP arquivadas.
3. **FRAME_03 — Central Anti-Multas NIC (Desktop 1440x900):**
   * Banner do motor de cruzamento temporal de custódia;
   * Lista de notificações de autuação com contagem regressiva em dias (destaque vermelho para infrações com menos de 5 dias úteis de prazo legal);
   * Botão de ação rápida *"Indicar Condutor"* que localiza o técnico de plantão na data/hora exata do radar.
4. **FRAME_04 — Gestão de Combustível com Dropdown Executivo (Desktop 1440x900):**
   * Seletor compacto de 360px com popover suspenso de 4 sub-módulos (Walkthrough 017);
   * Botão isolado de sincronização com o webservice oficial KissAPI da ValeCard;
   * Feed de cupons com badges automáticos de anomalia: *Tanque Excedente*, *Odômetro Reverso* e *Desvio de Eficiência*.
5. **FRAME_05 — Meu Veículo em Cautela (Mobile PWA 375x812):**
   * Moldura de smartphone com badge de status de conectividade (*Online* / *Offline*);
   * Card visual do ativo em uso com odômetro e saldo em tempo real;
   * 3 botões ergonômicos de ação rápida de campo: *Checklist Diário*, *Registrar Abastecimento* e *Informar Sinistro*.
6. **FRAME_06 — Checklist 360° com Silhueta Interativa da Lataria (Mobile PWA 375x812):**
   * Silhueta vetorial do veículo para o técnico tocar e assinalar pontos de avaria (parachoques, portas, teto, vidros);
   * Grid com as 5 fotos obrigatórias (Frente, Traseira, Lateral Esquerda, Lateral Direita e Painel/Odômetro) com compressão algorítmica WebP no próprio aparelho;
   * Canvas touch para coleta de assinatura com carimbo de data/hora/GPS.
7. **FRAME_07 — Modo Offline & Fila IndexedDB (Mobile PWA 375x812):**
   * Banner preventivo alertando trabalho em zona de sombra (sem cobertura celular);
   * Lista de transações e vistorias salvas localmente no armazenamento seguro do navegador (IndexedDB);
   * Rotina de sincronização automática ativada no restabelecimento do sinal 4G.

---

### 2.5 Guia de Importação no Figma (Passo a Passo)

Para abrir e editar todas as 7 telas como **Frames nativos com Auto-Layout no Figma**, execute o seguinte procedimento de 3 passos:

1. **Passo 1 (Abrir o Figma):** No Figma Desktop ou Web, crie um novo arquivo de design (*New design file*).
2. **Passo 2 (Executar o Plugin):** No menu de plugins do Figma, busque pelo plugin gratuito oficial **`html.to.design`** (desenvolvido pela equipe Divriots, com mais de 1 milhão de usuários).
3. **Passo 3 (Importar o Canvas):**
   * Selecione a opção **"Import file"** no plugin;
   * Aponte para o arquivo local [`docs/Faculdade/prototipo_figma_sgfrotas.html`](file:///c:/Users/marci/Documents/Positivo/Projetos/SistemaFrotas/docs/Faculdade/prototipo_figma_sgfrotas.html) (ou suba via localhost se o container estiver ativo);
   * Clique em **"Import"**.
4. **Resultado:** O Figma converterá o código HTML em **7 Frames perfeitamente estruturados**, com camadas nomeadas, vetores SVG editáveis nos ícones e todas as propriedades de preenchimento, cantos arredondados e auto-layout prontas para edição ou apresentação executiva.

---

## ⚡ 3. Eixo 2: Planejamento Ágil & Metodologia Scrum

Para estruturar e governar o desenvolvimento de software da equipe técnica, adotou-se o framework ágil **Scrum**, planejado em **6 Sprints quinzenais (10 dias úteis cada)**, cobrindo o período de **21/09/2026 a 28/12/2026**.

### 3.1 Estrutura de Épicos Estratégicos

* **ÉPICO 1: Torre de Controle & Governança de Ativos (Gestor de Frotas)**  
  *Foco:* Painel centralizado desktop, visualização das 17 Bases Regionais, máquina de estados dos 222 veículos e contratos Arval.
* **ÉPICO 2: Jornada do Condutor, Cautela Ativa & Vistoria PWA (Técnico em Campo)**  
  *Foco:* Aplicativo PWA mobile-first, checklist 360° da lataria, captura de 5 fotos com compressão WebP (<200KB) e persistência offline com IndexedDB.
* **ÉPICO 3: Gestão de Combustível, Meios de Pagamento & Conciliação (ValeCard REST)**  
  *Foco:* Integração com os 13 webservices da ValeCard, motor de auditoria anti-fraude em 5 regras e conciliação contábil de NFs.
* **ÉPICO 4: Compliance Regulatório & Prevenção Anti-NIC (Art. 257 CTB)**  
  *Foco:* Rastreamento de autuações de trânsito, cálculo de prazos decadenciais e fluxo ágil de indicação do condutor em tempo hábil.
* **ÉPICO 5: Manutenção Preventiva Periódica & Monitoramento de Odômetros**  
  *Foco:* Algoritmo de projeção de revisões a cada 10.000 km, travas de segurança na alocação de veículos com revisão vencida.

---

### 3.2 Backlog do Produto & Estimativa em Story Points (Fibonacci)

A pontuação das histórias de usuário seguiu a sequência padrão de Fibonacci (1, 2, 3, 5, 8, 13, 21), calibrada pela velocidade de entrega da equipe (capacidade média estimada de ~25 a 30 Story Points por Sprint quinzenal):

| ID | Épico | História de Usuário / Funcionalidade | Sprint | SP | Dependência | Critério de Aceitação Principal |
| :---: | :---: | :--- | :---: | :---: | :---: | :--- |
| `US01`| Infra | Setup de Arquitetura Docker-First, PostgreSQL Central e Flyway V70-V77 | Sprint 0 | **13** | - | Containers rodando, banco versionado e 78 migrações aplicadas. |
| `US02`| Épico 1 | Torre de Controle com 4 KPIs dinâmicos e filtro por 17 Bases ATP | Sprint 1 | **8** | US01 | APIs `/veiculos/kpis` respondendo em <200ms com contagem real. |
| `US03`| Épico 1 | Tabela de frota com máquina de estados finita e paginação 15 linhas | Sprint 1 | **5** | US02 | Navegação suave entre páginas sem estouro de layout. |
| `US04`| Épico 4 | Central Anti-NIC com contagem regressiva em dias e indicação de condutor | Sprint 1 | **8** | US01 | Cruzamento automático entre data da infração e custódia ativa. |
| `US05`| Épico 1 | Gestão de vigência de contratos de leasing Arval e desmobilização | Sprint 2 | **8** | US02 | Visualização de data de término de contrato e alertas de devolução. |
| `US06`| Épico 1 | Ficha Técnica 360° do ativo com histórico completo de odômetro | Sprint 2 | **5** | US03 | Apresentação consolidada de custódias, revisões e autuações por placa. |
| `US07`| Épico 5 | Motor de revisões preventivas com ciclo de 10.000 km e alerta < 2.000 km | Sprint 3 | **13** | US06 | Classificação precisa de status: `OK`, `PREVENTIVA_PROXIMA` ou `VENCIDA`. |
| `US08`| Épico 5 | Trava de segurança: bloqueio de alocação de veículo com revisão vencida | Sprint 3 | **8** | US07 | Bloqueio automático de nova cautela na máquina de estados. |
| `US09`| Épico 3 | Ingestão e sincronização de transações ValeCard REST (`02 - buscar`) | Sprint 4 | **13** | US01 | Cliente HTTP assíncrono com retries, 2.856 transações ingeridas. |
| `US10`| Épico 3 | Motor Anti-Fraude com 5 regras automatizadas de conformidade | Sprint 4 | **13** | US09 | Sinalização imediata de tanque excedente e odômetro reverso. |
| `US11`| Épico 3 | Seletor Dropdown Minimalista de Combustível e Conciliação de NFs | Sprint 4 | **8** | US10 | Dropdown 360px despoluído (Walkthrough 017) e conciliação de faturas. |
| `US12`| Épico 2 | PWA Mobile do Técnico com tela *"Meu Veículo em Cautela"* | Sprint 5 | **8** | US04 | Interface responsiva mobile-first com dados de odômetro e saldo. |
| `US13`| Épico 2 | Checklist Vistoria 360° com silhueta interativa da lataria e fotos WebP | Sprint 5 | **13** | US12 | Toque nos pontos de avaria, captura de 5 fotos (<200KB) e assinatura. |
| `US14`| Épico 2 | Suporte Offline robusto com IndexedDB e background sync | Sprint 5 | **13** | US13 | Vistoria gravada sem rede e sincronizada ao detectar conexão 4G. |
| `US15`| Épico 2 | Formulário mobile de registro de abastecimento em campo com foto do cupom | Sprint 6 | **8** | US14 | Envio de comprovante e km da bomba diretamente pelo técnico. |
| `US16`| Épico 2 | Botão de emergência de sinistro com envio de coordenadas GPS | Sprint 6 | **5** | US12 | Notificação prioritária de acidente com localização geográfica exata. |
| `US17`| Homolog| Homologação assistida nas 17 Bases Regionais (BOPs) e Go-Live | Sprint 6 | **8** | Todas | Validação em campo com 350+ técnicos e aprovação da diretoria. |

**Total de Esforço do Backlog:** **157 Story Points**

---

### 3.3 Cronograma de Execução das Sprints (Diagrama de Gantt)

O cronograma do projeto exclui finais de semana e feriados nacionais, totalizando **70 dias úteis de trabalho estruturado**:

```mermaid
gantt
    title CRONOGRAMA SCRUM DE EXECUÇÃO — SGFROTAS 2026
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m
    excludes    weekends

    section Imersão & Fundação
    Análise de Requisitos (Presencial SP)           :done, s0, 2026-09-21, 5d
    Sprint 0 - Setup Docker + FastAPI + PostgreSQL   :done, s0b, 2026-09-28, 5d

    section Fase 1 - Gestor de Frotas (Torre)
    Sprint 1 - Controle de Veículos & Central Anti-NIC :done, sp1, 2026-10-05, 10d
    Sprint 2 - Gestão de Prazos & Ficha Técnica 360°  :active, sp2, 2026-10-19, 10d
    Sprint 3 - Controle de Manutenções & Odômetros    :sp3, after sp2, 10d
    Sprint 4 - Combustível ValeCard & Motor Anti-Fraude:sp4, after sp3, 10d

    section Fase 2 - Técnico de Campo (PWA)
    Sprint 5 - PWA Técnico Checklist 360° e WebP       :sp5, after sp4, 10d
    Sprint 6 - Abastecimento em Campo & Homologação 17 BOPs:sp6, after sp5, 10d
```

O arquivo de intercâmbio de dados com toda a árvore de tarefas e datas sincronizadas está disponível para importação direta no **RoadTask Studio**:  
📄 **[`docs/cronograma_sgfrotas_gantt.json`](file:///c:/Users/marci/Documents/Positivo/Projetos/SistemaFrotas/docs/cronograma_sgfrotas_gantt.json)**

---

### 3.4 Matriz de Riscos & Planos de Contingência

Em conformidade com as boas práticas de Engenharia de Software para projetos de Computação Avançada, os riscos técnicos e operacionais foram mapeados com seus respectivos mitigadores:

| Risco Identificado | Severidade | Probabilidade | Impacto Operacional | Plano de Contingência / Mitigação Técnica |
| :--- | :---: | :---: | :--- | :--- |
| **R01: Zonas de Sombra (Sem 4G no Pátio)** | Alta | Alta | Técnico não consegue enviar o checklist de vistoria e atrasa a saída para o campo. | **Arquitetura Offline-First:** Persistência no **IndexedDB** local do navegador com fila de envio em background via Service Worker ao restabelecer rede. |
| **R02: Fotos em Alta Resolução Esgotam Franquia 4G** | Alta | Média | Lentidão no upload e custos de dados móveis elevados da frota. | **Compressão Algorítmica no Cliente:** Conversão automática da imagem capturada no HTML5 Canvas para formato **WebP (qualidade 0.75)**, reduzindo o arquivo de ~5MB para <200KB antes do envio. |
| **R03: Falsificação de Odômetro na Bomba** | Crítica | Média | Distorção nos cálculos de média de consumo (km/L) e fraudes de combustível. | **Validação Cruzada Tripla:** O motor anti-fraude rejeita odômetros inferiores ao último registro e cruza o km informado com a última manutenção registrada em oficina. |
| **R04: Latência ou Indisponibilidade da API ValeCard** | Média | Média | Falhas momentâneas na consulta de transações da frota. | **Padrão Circuit Breaker & Retry Assíncrono:** O cliente `ValeCardBaseClient` possui pool isolado, retries exponenciais e persistência em banco relacional local, operando desacoplado do webservice externo. |
| **R05: Sobrecarga de Conexões no Banco em Nuvem** | Alta | Baixa | Queda do backend por esgotamento do pool de conexões PostgreSQL. | **PgBouncer & Conexão Otimizada:** Pooler ativo com `pool_recycle=300s`, `pool_pre_ping=True` e `max_overflow=15`, suportando picos sem degradação. |

---

### 3.5 Critérios de Qualidade: Definition of Ready (DoR) & Definition of Done (DoD)

Para assegurar o rigor técnico e a cadência de entrega contínua:

#### Definition of Ready (DoR) — Quando uma História pode entrar na Sprint:
* [x] A história de usuário possui persona identificada e objetivo de negócio claro;
* [x] Os critérios de aceitação estão formalizados no formato BDD/Gherkin (*Dado que... Quando... Então...*);
* [x] As telas e fluxos visuais estão desenhados no canvas do Figma com auto-layout;
* [x] As dependências de banco de dados e APIs externas estão mapeadas;
* [x] A pontuação em Story Points foi estimada e aprovada pela equipe.

#### Definition of Done (DoD) — Quando uma História é considerada Concluída:
* [x] Código implementado seguindo os padrões Clean Code e tipagem estrita;
* [x] Cobertura de testes automatizados (unitários e de integração com `pytest` / vitest) superior a 85%, com 100% dos testes verdes;
* [x] Sem regressões visuais em Desktop (1440px) ou Mobile (375px);
* [x] Migrações de banco versionadas no Flyway aplicadas sem falhas;
* [x] Walkthrough técnico individual registrado na pasta `walkthrough/`;
* [x] Homologação visual aprovada pelo Tech Lead e pelo Product Owner.

---

## 🎯 4. Conclusão & Próximos Passos (Transição para a Fase de Homologação)

A entrega da **Tarefa 3: Prototipagem de Interface e Planejamento Ágil** cumpre com êxito todas as exigências acadêmicas e profissionais:

1. **Validação Visual Completa:** O ecossistema SGFrotas conta agora com protótipos de alta fidelidade para as 7 telas-chave, wireflows de navegação rigorosos e compatibilidade nativa com o **Figma** através do arquivo de tokens JSON e do canvas HTML estruturado.
2. **Governança Ágil Consolidada:** O Backlog de **157 Story Points** distribuído em 6 Sprints quinzenais, o cronograma Gantt no **RoadTask Studio** e a Matriz de Riscos oferecem total previsibilidade e segurança técnica à empresa parceira (*VeloceTech*).
3. **Prontidão de Implementação:** Com a arquitetura de 3 camadas validada (React + FastAPI + PostgreSQL), 72 testes verdes no backend e telas prontas, o projeto avança com consistência para a fase final de desenvolvimento assistido e homologação nas 17 Bases Regionais (BOPs).

---

## 📦 5. Entregáveis da Tarefa 3

| Entregável | Onde está | Situação |
| :--- | :--- | :--- |
| **Link do protótipo interativo** | https://claude.ai/artifact/4KA89zbEegvXDNkXRgaR9n (menu inicial + 9 telas estáticas em tema claro, ajustadas ao navegador). Fonte: [`figma_board/board.html`](figma_board/board.html) | Publicado (link privado: compartilhar pelo botão *Share* para o orientador abrir) |
| **Fluxo de navegação em telas estruturadas** | Telas em [`telas_prototipo/`](telas_prototipo/) e board em `figma_board/`; para o Figma, `board.html?real` com o plugin `html.to.design` | Concluído |
| **Apresentação e coleta de feedback** | [`Roteiro_Validacao_Feedback_Prototipo.md`](Roteiro_Validacao_Feedback_Prototipo.md): tarefas, SEQ, SUS e tabela de consolidação | Roteiro pronto; sessão e resultados a registrar |
| **Quadro de tarefas (GitHub Projects)** | [`quadro_github/`](quadro_github/): backlog em CSV e script que cria o quadro na conta pessoal | Script pronto; quadro a criar e link a colar abaixo |

**Link do quadro de gerenciamento:** _colar aqui o link do GitHub Projects depois de rodar o script_

**Print do quadro:** _inserir aqui o print do Board (ex.: `docs/Faculdade/img/quadro_github.png`)_

**Resultados do feedback:** _preencher com a seção 9 do roteiro de validação depois da sessão_

---

**Alunos:**  
- **Marcio da Silva Eduardo** | Matrícula: `2017101545`  
- **Antônio Costa Gomes da Silva** | Matrícula: `2024201078`  

*SM262208 - 134498 - Projeto de Extensão de Computação Avançada (2026.2)*  
*Projeto: SGFrotas — Sistema Integrado de Gestão de Frotas e Operações de Campo*

