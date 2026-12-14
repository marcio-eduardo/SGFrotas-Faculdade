# 🎓 Relatório Técnico — Tarefa 2: Especificação de Requisitos e Arquitetura da Solução

> **Disciplina:** SM262208 - 134498 - Projeto de Extensão de Computação Avançada (`2026.2`)  
> **Projeto:** SGFrotas — Sistema Integrado de Gestão de Frotas & Veículos Alugados  
> **Empresa Parceira (Contexto Real Anonimizado):** *VeloceTech Serviços Técnicos & Conectividade S.A.*  
> **Alunos:**  
> - **Marcio da Silva Eduardo** | Matrícula: `2017101545`  
> - **Antônio Costa Gomes da Silva** | Matrícula: `2024201078`  
> **Data da Entrega:** Outubro de 2026  

---

## 📌 1. Transposição do Problema Real

Na **Tarefa 1 (Proposta de Projeto de Extensão)**, devidamente estruturada e homologada, foi diagnosticado o cenário operacional da **VeloceTech Serviços Técnicos & Conectividade S.A.**, empresa privada de engenharia de campo e infraestrutura de telecomunicações que opera em escala nacional com **17 Bases Operacionais Regionais (BOPs)**.

A companhia gerencia uma frota de **220 veículos leves utilitários alugados** (modelo de *leasing operacional*, ex.: Arval) para atender a rotina diária de mais de **350 técnicos de suporte em campo**. A ausência de um repositório centralizado e a dependência histórica de controles manuais e planilhas dispersas geravam quatro gargalos críticos:

1. **Passivo Financeiro Crítico de Multas NIC (Não Indicação do Condutor - Art. 257 do CTB):** Atrasos na busca manual de quem conduzia o veículo locado no momento da infração provocavam a expiração do prazo legal junto ao DETRAN/PRF, acarretando a multa punitiva NIC cujo valor dobra a cada reincidência para Pessoas Jurídicas.
2. **Falta de Governança na Transferência de Custódia:** Trocas frequentes de condutores entre técnicos (férias, escalas e manutenções) sem termo digital padronizado e sem registro fotográfico auditável de entrega/devolução, gerando custos de funilaria repassados pela locadora à empresa por incapacidade de comprovação jurídica do responsável.
3. **Perda de Prazos de Revisão Preventiva (Ciclos de 10.000 km):** Dificuldade no controle de odômetro, resultando em perda de garantia de fábrica junto à locadora e custos elevados de manutenção corretiva.
4. **Desvios e Inconsistências de Combustível:** Lançamentos manuais sem conferência algorítmica de capacidade volumétrica de tanque e sem validação da progressão do odômetro.

A presente **Tarefa 2** formaliza a transposição desse problema em especificações técnicas rigorosas de engenharia de software: mapeia os perfis de usuários (personas), elicita os requisitos funcionais e não funcionais, detalha o backlog de histórias de usuário (BDD/Gherkin), estabelece e justifica a stack tecnológica adotada e projeta a arquitetura do sistema em conformidade com as diretrizes de Computação Avançada.

---

## 👥 2. Perfis de Usuários (Arquétipos Abstratos de Personas)

Em engenharia de requisitos e design centrado no usuário para sistemas corporativos complexos, a modelagem de personas deve focar na **abstração de padrões comportamentais, papéis organizacionais, modelos mentais e restrições de contexto**, em vez de personificações biográficas individualizadas.

A solução SGFrotas atende a três perfis arquetípicos que operam em camadas distintas da organização:

### 2.1 Perfil Arquetípico 1: Gestão Central de Frotas & Compliance (Perfil Estratégico / Matriz)

* **Papel no Ecossistema:** Responsável pela governança macro dos 220 ativos veiculares corporativos, conformidade jurídica com o Código de Trânsito Brasileiro (CTB), relacionamento contratual com as locadoras (leasing Arval), gestão de fornecedores de combustível (ValeCard) e auditoria de custos operacionais.
* **Contexto Operacional & Ambiente Tecnológico:**
  * Estações de trabalho desktop com monitores amplos e alta resolução;
  * Conectividade contínua, estável e de alta velocidade em escritórios corporativos;
  * Navegação via browsers modernos (Chrome/Edge);
  * Interação contínua com planilhas densas, faturas e relatórios contábeis.
* **Modelo Mental & Relação com a Tecnologia:**
  * Usuário com alta proficiência em ferramentas de ERP, auditoria e BI;
  * Prioriza agregação de dados em painel único (Torre de Controle), visualização de tendências e alertas preventivos em tempo real;
  * Intolerante a retrabalhos de digitação, inconsistências matemáticas ou dados dispersos.
* **Objetivos Primários:**
  * Eliminar o passivo financeiro de multas punitivas NIC (Art. 257 do CTB) por meio de indicação ágil e tempestiva do condutor infrator;
  * Garantir o cumprimento de 100% dos cronogramas de revisão preventiva periódica (ciclos de 10.000 km) para preservar garantias contratuais de fábrica;
  * Manter a rastreabilidade imutável de quem detinha a posse de cada veículo em qualquer instante histórico.
* **Dores, Riscos & Restrições:**
  * Sobrecarga cognitiva gerada pela busca manual em fontes não integradas;
  * Risco de desvios financeiros por fraudes em notas de abastecimento e distorção de odômetros;
  * Fragilidade jurídica em disputas de avarias com locadoras ao término de contratos de leasing.

### 2.2 Perfil Arquetípico 2: Técnico de Operações em Campo / Condutor (Perfil Operacional / Field Service)

* **Papel no Ecossistema:** Responsável pela execução direta de serviços técnicos de campo e condução diária dos utilitários leves alugados. Custodiante temporário do ativo veicular durante sua jornada operacional.
* **Contexto Operacional & Ambiente Tecnológico:**
  * Dispositivos móveis corporativos (smartphones Android/iOS);
  * Uso prioritariamente externo (ruas, rodovias, pátios de bases operacionais);
  * Condições adversas de conectividade (sinal 4G oscilante, garagens subterrâneas ou zonas de sombra sem cobertura de rede);
  * Operação sob sol intenso, exigindo elevado contraste de tela e alvos de toque amplos.
* **Modelo Mental & Relação com a Tecnologia:**
  * Usuário pragmático, focado na produtividade de campo e no atendimento de chamados técnicos;
  * Rejeita formulários extensos, cadastros complexos ou sistemas que exijam múltiplos passos burocráticos;
  * Necessita de fluxos táteis intuitivos com digitação reduzida ao mínimo estrito (checklists visuais, botões grandes e câmera com guias).
* **Objetivos Primários:**
  * Resguardar sua segurança jurídica e sua pontuação na CNH, assegurando que infrações ou danos provocados por terceiros não sejam atribuídos à sua matrícula;
  * Realizar as vistorias obrigatórias de retirada e devolução de forma ultra-rápida (menos de 2 minutos);
  * Ter a garantia de que os dados preenchidos não serão perdidos caso o celular perca sinal no meio da vistoria.
* **Dores, Riscos & Restrições:**
  * Risco de receber penalidades administrativas indevidas em sua habilitação por falta de comprovação de custódia;
  * Frustração com aplicativos que travam ou exigem recarregamento em locais sem internet;
  * Preocupação com o consumo excessivo da franquia de dados móveis no envio de mídias pesadas.

### 2.3 Perfil Arquetípico 3: Liderança Operacional de Base Regional (Perfil Tático / Supervisão de Polo - BOP)

* **Papel no Ecossistema:** Responsável pela coordenação local da equipe técnica (15 a 25 condutores) e gestão operacional dos veículos vinculados a uma das 17 Bases Operacionais Regionais (BOPs). Atua como elo entre as diretrizes da Matriz e a rotina do pátio.
* **Contexto Operacional & Ambiente Tecnológico:**
  * Ambiente de trabalho híbrido: alternância entre computadores na administração da base e dispositivos móveis (tablets/smartphones) em inspeções no pátio físico;
  * Conexão Wi-Fi local na base, com eventuais transições para rede móvel no pátio externo.
* **Modelo Mental & Relação com a Tecnologia:**
  * Foco na prontidão da frota e na continuidade das operações diárias;
  * Demanda visibilidade imediata da máquina de estados dos veículos sob sua circunscrição geográfica sem ruído visual de outras unidades regionais;
  * Valoriza alertas acionáveis (ex.: "Veículo X atingiu limite de km para revisão").
* **Objetivos Primários:**
  * Garantir que 100% dos técnicos sob sua liderança realizem os termos de custódia e vistorias digitais em momentos de transição de posse;
  * Programar com antecedência o encaminhamento de veículos para oficinas credenciadas sem desfalcar o atendimento técnico aos clientes;
  * Obter pronta resposta sobre a disponibilidade de veículos reservas em casos de sinistro ou paradas prolongadas.
* **Dores, Riscos & Restrições:**
  * Dificuldade em controlar trocas informais de veículos realizadas diretamente entre os técnicos no pátio;
  * Falta de clareza imediata sobre se um veículo estacionado na base está apto para rodar (`DISPONÍVEL`) ou com pendência mecânica impeditiva (`MANUTENÇÃO`);
  * Pressão por parte da Matriz para justificar autos de infração que chegam sem indicação de condutor.

---

## 📋 3. Levantamento e Especificação de Requisitos

### 3.1 Requisitos Funcionais (RF)

| ID             | Nome do Requisito                                      | Descrição Técnica & Operacional                                                                           | Entrada / Gatilho                                                                                                       | Processamento / Regras de Negócio                                                                                                                                                                                                               | Saída / Efeito                                                                                        |
| -------------- | ------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------ |
| **RF01** | Cadastro Mestre & Máquina de Estados da Frota         | Manter o ciclo de vida dos 220 veículos com transições de estados estritas.                               | Dados cadastrais do ativo (Placa, Chassi, Renavam, Modelo, Odômetro, Locadora, Contrato).                              | Máquina de estados finita:`DISPONÍVEL`, `EM_USO`, `MANUTENÇÃO`, `SINISTRADO`, `DEVOLVIDO_LOCADORA`. Bloqueio de alocação para veículos fora de `DISPONÍVEL`.                                                                 | Veículo persistido no banco com estado atualizado e histórico de transições.                       |
| **RF02** | Governança de Condutores & Bases                      | Gerenciar o cadastro de condutores vinculados às 17 Bases Operacionais Regionais (BOPs).                    | CPF, Matrícula funcional, CNH (número, categoria, validade), BOP de lotação.                                        | Validação de status do técnico. Condutores inativos ou com CNH vencida são impedidos de receber custódia de novos veículos.                                                                                                                | Técnico registrado e apto/inapto para condução.                                                     |
| **RF03** | Termo Digital de Transferência de Custódia           | Registrar formalmente o início e término da responsabilidade de um condutor sobre um veículo específico. | Seleção de veículo, seleção de condutor, data/hora e tipo de movimentação (Retirada / Devolução).              | Trava de posse única: um veículo não pode ter duas custódias ativas simultâneas. A custódia aberta registra data de início e mantém data de fim nula até a devolução.                                                                 | Termo digital imutável gerado na tabela`tb_frota_custodias`.                                        |
| **RF04** | Vistoria Digital com Silhueta Interativa 360°         | Permitir a inspeção visual do automóvel marcando avarias pré-existentes na lataria.                      | Interação touch sobre vetor gráfico da silhueta (Frente, Traseira, Lateral Esquerda, Lateral Direita, Teto, Vidros). | O sistema mapeia os pontos de avaria, categorizando por severidade (Risco, Amassado, Trinca, Quebra) e gera coordenadas vetoriais normalizadas.                                                                                                  | Relatório de avarias anexado ao laudo da custódia.                                                   |
| **RF05** | Captura & Otimização de Mídias WebP                 | Capturar 5 perspectivas obrigatórias do veículo em momentos específicos de governança.                   | 5 fotografias via câmera do celular (Frente, Traseira, Lat. Esquerda, Lat. Direita, Painel/Odômetro).                 | Compressão algorítmica no navegador (Canvas API) convertendo para formato WebP com teto de 200KB por imagem. Upload autenticado para Object Storage.                                                                                           | URLs perenes gravadas no laudo e imagens protegidas em nuvem.                                          |
| **RF06** | Motor Anti-NIC de Cruzamento Temporal de Multas        | Identificar de forma automática e imediata o condutor infrator com base na data/hora do auto de infração. | Cadastro de auto de infração (AIT, Órgão autuador, Placa, Data/Hora da infração, Valor).                          | Consulta em$O(\log n)$ via índice temporal B-Tree no PostgreSQL: $\text{data\_retirada} \le \text{data\_infracao} \le \text{coalesce}(\text{data\_devolucao}, \infty)$.                                                                     | Identificação exata do técnico e pré-preenchimento do Formulário de Indicação do DETRAN/PRF.    |
| **RF07** | Monitoramento de Revisões Preventivas (Ciclos 10k km) | Acompanhar a progressão do odômetro e alertar sobre revisões de garantia da locadora.                     | Atualização do odômetro (via vistoria, abastecimento ou lançamento).                                                | Cálculo de quilometragem restante para o próximo múltiplo de 10.000 km. Disparo de alertas em 2.000 km e 500 km restantes. Bloqueio automático de estado ao ultrapassar limite de tolerância (+1.000 km).                                   | Alertas destacados na Torre de Controle e status transicionado para`MANUTENÇÃO`.                   |
| **RF08** | Auditoria de Abastecimento & Motor Anti-Fraude         | Registrar e auditar transações de combustível integradas ou lançadas em campo.                           | Litros abastecidos, valor financeiro, tipo de combustível, odômetro na bomba, foto do comprovante.                    | Motor heurístico de validação: 1)`Litros > Capacidade do Tanque` $\rightarrow$ Bloqueio/Alerta; 2) `Odômetro na bomba < Último odômetro` $\rightarrow$ Erro de inversão; 3) Desvio de $Km/L > 30\%$ $\rightarrow$ Quarentena. | Transação auditada e consolidada no histórico de consumo do ativo.                                  |
| **RF09** | Reporte de Sinistros & Abertura de Chamado de Oficina  | Permitir a notificação imediata de colisão, quebra mecânica ou necessidade de guincho/carro reserva.     | Descrição do evento, fotos do sinistro, envolvimento de terceiros, localização pontual no momento do envio.         | Geração de ocorrência na tabela`tb_frota_sinistros`, alteração automática do status do carro para `SINISTRADO` e abertura de protocolo com a Arval.                                                                                    | Protocolo de sinistro aberto e notificação enviada à Torre de Controle.                             |
| **RF10** | Torre de Controle Executiva & KPIs                     | Apresentar visão holística da operação com indicadores gerenciais e filtros regionais.                   | Acesso autenticado à interface Web Desktop.                                                                            | Agregação em tempo real através de views analíticas SQL (`vw_frota_painel_geral`, `vw_frota_alertas_manutencao`, etc.).                                                                                                                  | Dashboard com cartões de KPIs (Frota Ativa, Pátio, Multas a Vencer, Revisões) e tabelas dinâmicas. |

---

### 3.2 Requisitos Não Funcionais (RNF)

| Categoria                     | ID              | Requisito Não Funcional                               | Especificação Técnica & Métrica de Aceitação                                                                                                                                                                                                                                                                                   |
| ----------------------------- | --------------- | ------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Desempenho**          | **RNF01** | Busca Temporal Anti-NIC Sub-segundo                    | As consultas de cruzamento temporal de multas contra o histórico de custódias devem responder em tempo**inferior a 50 milissegundos ($<50\text{ms}$)** no PostgreSQL, garantido por índice composto B-Tree `(veiculo_id, data_retirada, data_devolucao)`.                                                               |
| **Resiliência**        | **RNF02** | Operação Mobile Offline-First                        | O módulo mobile de vistorias deve operar integralmente em modo offline (subsolos/garagens), persistindo formulários, silhuetas e fotos comprimidas em**IndexedDB**, sincronizando automaticamente em segundo plano via **Service Workers** assim que o sinal 4G/Wi-Fi for restabelecido.                               |
| **Segurança & LGPD**   | **RNF03** | Proteção Criptográfica & Controle RBAC              | Todo o tráfego de dados deve ser cifrado com**TLS 1.3/HTTPS**. Senhas e credenciais devem utilizar hashing seguro. Os dados cadastrais de condutores (CPF, CNH) devem ser mascarados e protegidos por controle de acesso baseado em papéis (Role-Based Access Control - RBAC).                                               |
| **Eficiência de Rede** | **RNF04** | Compressão Algorítmica de Mídia no Cliente          | As imagens capturadas na vistoria não devem ser enviadas no formato bruto original. O cliente móvel deve comprimir as fotos via**HTML5 Canvas API** para o formato **WebP**, garantindo payload máximo de **200KB por imagem** (redução superior a 90% no tráfego de dados móveis).                         |
| **Integridade**         | **RNF05** | Persistência Transacional ACID Estrita                | O banco de dados deve assegurar consistência transacional ACID estrita. Operações que envolvam custódia, alocação e manutenção devem ser atômicas. É estritamente vedada a exclusão física (*hard delete*) de registros de custódia e infrações; deve ser adotado *soft delete* e trilha de auditoria perene.     |
| **Privacidade**         | **RNF06** | Diretriz Anti-Vigilância Invasiva (Sem GPS Contínuo) | O sistema**não implementará telemetria ou rastreamento por satélite/GPS contínuo**, respeitando a privacidade dos técnicos e eliminando custos de infraestrutura de chips e hardware veicular. A geolocalização será capturada exclusivamente como carimbo pontual no envio de vistorias, sinistros ou abastecimentos. |
| **Disponibilidade**     | **RNF07** | Arquitetura Stateless de Alta Disponibilidade          | O backend FastAPI deve ser completamente stateless, permitindo escalabilidade horizontal com tempo de resposta$P95 < 200\text{ms}$ para requisições de API e disponibilidade contratual calculada $\ge 99.5\%$.                                                                                                                |
| **Usabilidade**         | **RNF08** | Ergonomia Touch & Acessibilidade Mobile                | O aplicativo PWA deve aderir às diretrizes de interface móvel tátil, estabelecendo alvos de toque (*touch targets*) com dimensão mínima de **$48 \times 48\text{px}$** e contraste elevado para visualização em ambientes com luz solar direta.                                                                     |

---

## 🎯 4. Backlog de Histórias de Usuário (User Stories — BDD / Gherkin)

Para conectar o escopo funcional aos critérios de aceitação ágeis, foram estruturadas as histórias de usuário centrais do sistema:

### US01 — Resolução Imediata de Multa e Prevenção de Multa NIC

* **Como** Gestor de Frotas & Compliance (Perfil Estratégico),
* **Quero** cadastrar um auto de infração de trânsito recebido pelo DETRAN e obter instantaneamente o condutor responsável,
* **Para que** a empresa protocole a indicação tempestivamente e elimine o passivo de multas NIC (valor dobrado para PJ).

> **Cenário 1: Indicação de condutor com custódia unívoca**
> **Dado** que recebi uma Notificação de Autuação da PRF para a placa `ABC-1D23` referente a uma infração cometida em `15/10/2026 às 14h35`,
> **Quando** eu registrar essa infração na Central de Multas informando a placa e a data/hora exata,
> **Então** o sistema deve realizar a busca temporal no índice B-Tree em tempo sub-segundo,
> **E** exibir os dados funcionais do condutor que detinha a custódia ativa registrada no momento exato da autuação,
> **E** disponibilizar o botão de download do "Formulário de Indicação do Condutor DETRAN" com os dados do condutor e do veículo devidamente preenchidos.

> **Cenário 2: Veículo sob custódia de pátio na Base Regional**
> **Dado** que a infração foi lançada em data/hora onde o veículo constava no estado `DISPONÍVEL` na Base Operacional `BOP-03 Curitiba`,
> **Quando** a busca for executada,
> **Então** o sistema deve apontar como responsável a Supervisão da BOP-03, impedindo autuação indevida de qualquer técnico de campo.

---

### US02 — Vistoria Guiada 360° com Compressão de Imagens WebP

* **Como** Técnico de Operações em Campo / Condutor (Perfil Operacional),
* **Quero** realizar a vistoria digital de transferência de custódia pelo meu smartphone marcando avarias na silhueta do carro e anexando 5 fotos comprimidas,
* **Para que** eu comprove o estado real do utilitário no momento em que o assumi, sem gastar todo o meu plano de dados móveis.

> **Cenário 1: Realização de vistoria completa e upload otimizado**
> **Dado** que estou assumindo a posse de um veículo utilitário na base regional,
> **Quando** eu acessar o fluxo de vistoria, marcar um risco na porta esquerda na silhueta 360° e tirar as 5 fotos obrigatórias (Frente, Traseira, Lat. Esquerda, Lat. Direita e Painel/KM),
> **Então** o navegador deve processar e comprimir cada foto em formato WebP para menos de 200KB no próprio aparelho,
> **E** enviar o laudo completo para o Supabase Storage em menos de 5 segundos em conexão 4G normal,
> **E** registrar a minha assinatura digital com carimbo de data, hora e coordenadas de envio.

---

### US03 — Alertas Preventivos de Revisão de Garantia (Ciclos de 10.000 km)

* **Como** Liderança Operacional de Base Regional (Perfil Tático),
* **Quero** receber alertas automáticos de proximidade de revisão periódica de 10.000 km dos veículos da minha base,
* **Para que** eu possa agendar a manutenção preventiva na concessionária credenciada sem perder a garantia de fábrica e sem deixar o carro parar por defeito grave.

> **Cenário 1: Notificação de proximidade de revisão (Marcador 2.000 km)**
> **Dado** que um veículo utilitário da minha base está com odômetro em `28.150 km` (próxima revisão em `30.000 km`),
> **Quando** o odômetro for atualizado no sistema,
> **Então** a Torre de Controle deve sinalizar o ativo com badge amarelo de "Atenção: Revisão em 1.850 km",
> **E** permitir que eu solicite o agendamento prévio com a oficina autorizada Arval diretamente pelo painel.

> **Cenário 2: Bloqueio por excesso de quilometragem tolerada (+1.000 km)**
> **Dado** que um utilitário atingiu `31.050 km` sem ter realizado a revisão de 30.000 km (tolerância contratual de 1.000 km esgotada),
> **Quando** qualquer usuário tentar alocar este carro para uma nova rota,
> **Então** o sistema deve bloquear a operação e transicionar a máquina de estados para `MANUTENÇÃO`, impedindo que o ativo rode em risco de perda definitiva de garantia.

---

### US04 — Resiliência Operacional Offline-First no PWA Móvel

* **Como** Técnico de Operações em Campo / Condutor (Perfil Operacional),
* **Quero** preencher o checklist de vistoria e registrar avarias mesmo quando estiver em subsolos ou garagens fechadas sem conexão com a internet,
* **Para que** a operação não seja interrompida e os dados não sejam perdidos.

> **Cenário 1: Coleta de vistoria sem sinal de internet**
> **Dado** que meu smartphone está sem cobertura de rede celular (Modo Offline / Sem sinal 4G),
> **Quando** eu concluir a vistoria com as 5 fotos comprimidas e a assinatura digital,
> **Então** o PWA deve persistir todo o laudo no banco local IndexedDB do navegador,
> **E** exibir um aviso visual: "Vistoria gravada localmente. Sincronização pendente",
> **E** assim que o dispositivo recuperar a conexão, o Service Worker deve transmitir automaticamente os dados pendentes para o servidor sem intervenção manual.

---

### US05 — Auditoria de Abastecimento com Validação Anti-Fraude

* **Como** Gestor de Frotas & Compliance (Perfil Estratégico),
* **Quero** que as transações de abastecimento sejam validadas por um motor de regras anti-fraude,
* **Para que** sejam identificadas divergências de tanque, inversão de odômetro e desvios de consumo médio.

> **Cenário 1: Detecção de volume superior à capacidade do tanque**
> **Dado** que o veículo utilitário possui tanque de combustível homologado com capacidade nominal de `50 litros`,
> **Quando** for registrado um abastecimento de `62 litros`,
> **Então** o sistema deve disparar alerta de "Volume Excedente ao Tanque (+12L)",
> **E** colocar a transação em quarentena para justificativa obrigatória antes da conciliação financeira.

---

## 🛠️ 5. Definição da Stack Tecnológica & Justificativa Técnica

A seleção da stack tecnológica do **SGFrotas** baseou-se estritamente nas necessidades do problema real, nas restrições de infraestrutura corporativa e nos princípios de **Computação Avançada** (desempenho, escalabilidade, integridade ACID, resiliência distribuída e eficiência de armazenamento).

| Camada da Solução                     | Tecnologia Selecionada     | Versão Release                 | Justificativa Técnica Fundamentada no Problema                                                                                                                                                                                                                                                                                                |
| --------------------------------------- | -------------------------- | ------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Linguagem Backend**             | **Python**           | **3.12+**                 | Ecossistema maduro para engenharia de dados, tipagem estática moderna, bibliotecas matemáticas nativas e suporte completo a I/O assíncrono com a biblioteca`asyncio`.                                                                                                                                                                     |
| **Framework Web / API**           | **FastAPI**          | **0.141+**                | Construído sobre Starlette e Uvicorn (ASGI), oferece performance assíncrona comparável a Go e Node.js. Utiliza validação tipada estrita via Pydantic v2 (eliminando*type errors* em tempo de execução) e gera documentação interativa OpenAPI/Swagger automaticamente, acelerando o desenvolvimento e testes das 17 bases.          |
| **Camada de Acesso a Dados**      | **SQLAlchemy**       | **2.0+**                  | ORM moderno no padrão Data Mapper com suporte integral a operações assíncronas (`async_session`). Implementa pooler de conexões transacionais robusto, garantindo consistência ACID em operações concorrentes de custódia e frotas.                                                                                                 |
| **Banco de Dados Central**        | **PostgreSQL**       | **18.x (Supabase Cloud)** | Sistema de gerenciamento de banco de dados relacional (SGBD) de classe mundial. Essencial para o projeto devido ao suporte a**índices B-Tree compostos temporais**, integridade referencial com chaves estrangeiras rígidas, triggers transacionais e views analíticas de alta performance, eliminando inconsistências de planilhas. |
| **Plataforma de Nuvem & BaaS**    | **Supabase**         | **Cloud Managed**         | Fornece infraestrutura PostgreSQL gerenciada de alto rendimento com pooling de conexões (Supavisor), alta disponibilidade e autenticação integrada.                                                                                                                                                                                         |
| **Repositório de Mídias**       | **Supabase Storage** | **Object Storage**        | Serviço de armazenamento de objetos em nuvem seguro, com políticas de acesso (RLS) e distribuição global por CDN. Armazena de forma perene e auditável as fotos de vistorias, avarias e cupons fiscais.                                                                                                                                   |
| **Biblioteca de UI**              | **React**            | **19.3+**                 | Padrão corporativo moderno para Single Page Applications (SPA). Possui arquitetura de reconciliação otimizada, Server Actions e hooks que viabilizam dashboards reativos complexos com baixo consumo de memória.                                                                                                                           |
| **Build & Dev Tool**              | **Vite**             | **8.3+**                  | Ferramenta de empacotamento de última geração com inicialização instantânea e compilação otimizada em módulos ES nativos (ESM), garantindo build leve e tempos de carregamento mínimos para o operador de campo.                                                                                                                     |
| **Design System & Estilização** | **Tailwind CSS**     | **v4.3+**                 | Abordagem moderna*CSS-first* que dispensa arquivos de configuração pesados. Gera folhas de estilo utilitárias extremamente compactas, garantindo renderização ultra-rápida e consistência de cores em ambos os modos (Light e Dark).                                                                                                  |
| **Banco de Dados Local (Mobile)** | **IndexedDB**        | **W3C Standard**          | Mecanismo de persistência NoSQL embutido em todos os navegadores modernos. Viabiliza a arquitetura*Offline-First* no PWA, armazenando laudos e fotos em base local enquanto o técnico estiver sem conectividade de rede.                                                                                                                   |
| **Database as Code**              | **Flyway Community** | **10.x+**                 | Ferramenta de migração e versionamento de banco de dados relacional. Assegura que todas as alterações estruturais de DDL/DML (migrações V70 a V77) sejam idempotentes, rastreáveis e reprodutíveis em qualquer ambiente, mantendo o protocolo "Zero Duplicações".                                                                    |

---

## 🏛️ 6. Esboço e Decisão da Arquitetura do Sistema

### 6.1 Análise Comparativa de Paradigmas Arquiteturais

Para definir a arquitetura adequada ao SGFrotas, foram avaliados três paradigmas clássicos da engenharia de software:

```
                                  PARADIGMAS AVALIADOS
                                           │
         ┌─────────────────────────────────┼─────────────────────────────────┐
         ▼                                 ▼                                 ▼
┌──────────────────┐             ┌──────────────────┐             ┌──────────────────┐
│  Monolito Clássico │             │   Microsserviços   │             │ Cliente-Servidor │
│   MVC Acoplado   │             │   Distribuídos   │             │   Desacoplado    │
└────────┬─────────┘             └────────┬─────────┘             └────────┬─────────┘
         │                                 │                                 │
  ❌ Alto acoplamento              ❌ Complexidade excessiva         ✅ Separação clara:
  ❌ Inadequado para PWA           ❌ Latência entre serviços         Torre Web + PWA Mobile
     Offline-First                    para 220 veículos               + API REST FastAPI
  ❌ Payload HTML pesado           ❌ Custo operacional de            + PostgreSQL Central
     para redes 4G fracas             mensageria e orquestração          (Supabase Cloud)
```

1. **Monolito Clássico MVC Acoplado (ex: Django/Rails gerando HTML no servidor):**
   * *Inviabilidade:* Apresenta forte acoplamento entre lógica de apresentação e dados. Impede o funcionamento adequado do **PWA Offline-First**, pois exige que o servidor processe e devolva páginas HTML a cada interação, inviabilizando vistorias em áreas sem rede celular e aumentando drasticamente o consumo de banda de internet dos smartphones dos técnicos.
2. **Microsserviços Distribuídos (ex: Serviços separados de Custódia, Multas, Veículos e Combustível com gRPC/Kafka):**
   * *Inviabilidade:* Representa complexidade operacional injustificada (*over-engineering*) para a volumetria atual do negócio (220 veículos e 350 técnicos). Introduz latência de rede entre serviços, consistência eventual indesejada para fluxos que exigem conformidade ACID imediata (como a trava de posse de veículos) e alto custo financeiro e de manutenção de infraestrutura.
3. **Arquitetura Selecionada: Cliente-Servidor Desacoplado Moderno (Modern Decoupled Client-Server / SPA & PWA + RESTful API Backend + Cloud Database as a Service):**
   * *Justificativa:* É a solução que melhor equilibra desacoplamento, robustez e simplicidade.
     * **Na Apresentação:** Os frontends são especializados — a **Torre de Controle (SPA Desktop)** focada em governança e a **Interface do Condutor (PWA Mobile)** focada em agilidade e resiliência offline com IndexedDB.
     * **No Backend:** Uma **API REST stateless em FastAPI** centraliza todas as regras de negócio, motor anti-NIC, validações anti-fraude e geração de relatórios.
     * **Nos Dados:** O **PostgreSQL 18 centralizado no Supabase** atua como a única fonte de verdade corporativa, garantindo consistência transacional estrita (ACID), integridade referencial e alta performance por meio de índices temporais B-Tree compostos.

---

### 6.2 Diagrama Geral de Arquitetura do Sistema

O diagrama a seguir descreve a topologia completa do SGFrotas, contemplando as camadas de apresentação, transporte/segurança, aplicação, persistência e integrações externas:

```mermaid
graph TB
    subgraph CAMADA_APRESENTACAO["📱 CAMADA DE APRESENTAÇÃO (CLIENTES DESACOPLADOS)"]
        subgraph DESKTOP_GESTORES["🖥️ Torre de Controle do Gestor"]
            UI_DESK["React 19.3 SPA Desktop<br/>• Dashboard Executivo<br/>• Máquina de Estados Finita<br/>• Central de Multas Anti-NIC<br/>• Alertas de Revisão (10k km)<br/>• Importador CSV Arval/ValeCard"]
        end

        subgraph MOBILE_CONDUTORES["📲 Portal do Condutor / Técnico"]
            UI_MOB["React 19.3 PWA Mobile (Vite 8)<br/>• Cautela Ativa do Veículo<br/>• Vistoria Guiada Lataria 360°<br/>• Câmera com Compressão WebP<br/>• Assinatura Digital Touch<br/>• Abastecimento & Sinistros"]
            LOCAL_CACHE[("💾 IndexedDB (W3C)<br/>Fila Offline-First")]
            SW["⚙️ Service Worker<br/>Auto-Sync em Background"]
            UI_MOB <--> LOCAL_CACHE
            LOCAL_CACHE <--> SW
        end
    end

    subgraph REDE_SEGURANCA["🔒 CAMADA DE TRANSPORTE, SEGURANÇA & GATEWAY"]
        HTTPS["Protocolo Seguro HTTPS / TLS 1.3"]
        CORS["Middleware CORS & Rate Limiting"]
        AUTH_JWT["Autenticação de Sessão & RBAC (Role-Based Access)"]
        HTTPS --> CORS --> AUTH_JWT
    end

    UI_DESK -->|Requisições REST / JSON| HTTPS
    SW -->|Sincronização REST / JSON| HTTPS
    UI_MOB -->|Upload Direto de Mídias WebP| SUPA_STORAGE

    subgraph BACKEND_SERVICOS["⚙️ CAMADA DE SERVIÇOS & NEGÓCIO (BACKEND FASTAPI)"]
        API_ROUTER["FastAPI REST Router (Python 3.12 / ASGI Uvicorn)"]
      
        subgraph MOTORES_COMPUTACAO["🧠 Motores de Regra & Computação Avançada"]
            ENG_NIC["⚡ Motor Anti-NIC:<br/>Algoritmo Temporal em O(log n)"]
            ENG_FRAUDE["🛡️ Motor Anti-Fraude:<br/>Auditoria Heurística de Combustível"]
            ENG_ALERTAS["⏰ Motor de Alertas:<br/>Controle de Odômetro (Ciclos 10k km)"]
            ENG_MAQUINA["🔄 Máquina de Estados:<br/>Governança de Transições da Frota"]
        end

        subgraph VALIDACAO_ORM["📐 Validação & Acesso a Dados"]
            PYDANTIC["Validação Tipada Pydantic v2"]
            ORM["SQLAlchemy 2.0+ (Mapeamento Objeto-Relacional Assíncrono)"]
        end

        AUTH_JWT --> API_ROUTER
        API_ROUTER --> PYDANTIC
        PYDANTIC --> MOTORES_COMPUTACAO
        MOTORES_COMPUTACAO --> ORM
    end

    subgraph PERSISTENCIA_DADOS["🗄️ CAMADA DE PERSISTÊNCIA CENTRAL (SUPABASE CLOUD)"]
        POOLER["Supabase Connection Pooler (Porta 5432 / 6543)"]
      
        subgraph POSTGRES_DB["🐘 PostgreSQL 18 Relacional Central (ACID)"]
            TB_VEICULOS[("tb_frota_veiculos<br/>(222 utilitários)")]
            TB_CUSTODIAS[("tb_frota_custodias<br/>(Histórico imutável de posse)")]
            TB_MULTAS[("tb_frota_multas<br/>(Autuações & Prazos)")]
            TB_MANUTENCAO[("tb_frota_manutencoes<br/>(Revisões de 10k km)")]
            TB_TECNICOS[("tb_tecnico<br/>(350 condutores / 17 BOPs)")]
          
            IDX_TREE["⚡ Índice B-Tree Composto Temporal:<br/>(veiculo_id, data_retirada, data_devolucao)"]
            TB_CUSTODIAS --- IDX_TREE
          
            VIEWS_SQL["📊 Views Analíticas Materializadas:<br/>• vw_frota_painel_geral<br/>• vw_frota_alertas_manutencao<br/>• vw_frota_multas_pendentes_indicacao"]
        end

        ORM --> POOLER
        POOLER --> POSTGRES_DB
    end

    subgraph ARMAZENAMENTO_MIDIAS["☁️ REPOSITÓRIO DE OBJETOS EM NUVEM"]
        SUPA_STORAGE[("🪣 Supabase Storage (Object Storage)<br/>• Fotos WebP Comprimidas (<200KB)<br/>• Comprovantes de Abastecimento<br/>• Boletins de Ocorrência")]
    end

    subgraph INTEGRACOES_EXTERNAS["🌐 ECOSSISTEMA & INTEGRAÇÕES EXTERNAS"]
        VALECARD["⛽ Webservice REST ValeCard<br/>(Transações de Combustível)"]
        ARVAL["🏢 Locadora Arval<br/>(Leasing & Oficinas)"]
        DETRAN["🏛️ DETRAN / Órgãos Autuadores<br/>(Formulário Oficial de Indicação)"]
      
        API_ROUTER <--> VALECARD
        API_ROUTER <--> ARVAL
        ENG_NIC -->|Geração de Formulário PDF| DETRAN
    end
```

---

### 6.3 Detalhamento dos Componentes Arquiteturais

1. **Interface de Apresentação (Camada Superior):**
   * **Torre de Controle (Desktop):** Desenvolvida em React 19 com Tailwind CSS v4, orientada a operadores de desktop para análise e governança. Não mantém dados sensíveis em cache local persistente; cada consulta reflete o estado mais recente do banco de dados central via API REST.
   * **Portal do Condutor (Mobile PWA):** Focado em ergonomia tátil e agilidade. Incorpora Service Workers para controle de ciclo de vida e a biblioteca IndexedDB como repositório transitório offline. O técnico conclui a vistoria independentemente do status da rede celular. Ao restabelecer conectividade, o módulo de background sincroniza o lote de laudos e fotos comprimidas com a nuvem.
2. **Camada de Backend & Regras de Negócio (FastAPI):**
   * Responsável por isolar toda a inteligência do sistema. Atua como intermediário seguro entre os clientes e o PostgreSQL.
   * Executa a máquina de estados da frota, garantindo que nenhum veículo mude de estado sem o cumprimento das pré-condições estabelecidas (ex.: veículo em manutenção só volta a `DISPONÍVEL` com laudo de liberação de oficina).
   * Implementa o motor heurístico anti-fraude para conciliação de faturas da ValeCard e cálculo estatístico de consumo médio ($Km/L$).
3. **Camada de Persistência Relacional (PostgreSQL 18 no Supabase):**
   * Guarda o repositório mestre de todos os 220 utilitários, 350 técnicos e termos de responsabilidade.
   * Contém o **Índice B-Tree Composto Temporal** na tabela `tb_frota_custodias`, garantindo que a resolução da cláusula temporal de multas opere com complexidade de tempo logarítmica:

   $$
   \mathcal{O}(\log n)
   $$

   Essa característica computacional garante que, mesmo com dezenas de milhares de registros de custódia acumulados ao longo dos anos, a consulta temporal execute em dezenas de milissegundos.
4. **Camada de Storage de Evidências (Supabase Storage):**
   * Repositório central de arquivos com distribuição perene. Armazena as imagens comprimidas no formato WebP (<200KB) geradas pelos celulares dos técnicos, permitindo auditoria visual em litígios de devolução de veículos junto à locadora Arval.
5. **Database as Code & Governança (Flyway Community):**
   * Garante que toda alteração de schema DDL ou carga de sementes DML seja executada através de migrações SQL versionadas (V70 a V77), auditáveis no repositório de código e sem risco de divergência entre ambientes.

---

### 6.4 Diagrama de Sequência: Resolução Automática de Multa NIC ($O(\log n)$)

Para ilustrar a interação dinâmica entre os componentes na resolução do problema de multas NIC, o fluxo operacional é sintetizado abaixo:

```mermaid
sequenceDiagram
    autonumber
    actor G as Gestor de Frota (Torre de Controle)
    participant F as Frontend React (Desktop)
    participant B as Backend FastAPI (Python)
    participant DB as PostgreSQL 18 (Supabase Cloud)
    participant DTR as DETRAN / Órgão Fiscalizador

    G->>F: Lança Notificação de Multa (Placa, Data/Hora da Infração, AIT)
    F->>B: POST /api/v1/multas (JSON payload)
    Note over B: Validação do Schema com Pydantic v2
    B->>DB: Query Temporal com Índice B-Tree Composto<br/>SELECT * FROM tb_frota_custodias WHERE veiculo_id = :id<br/>AND data_retirada <= :data_infracao<br/>AND (:data_infracao <= data_devolucao OR data_devolucao IS NULL)
    Note over DB: Varredura de Índice O(log n)<br/>Tempo de resposta < 50ms
    DB-->>B: Retorna registro de custódia unívoco (Técnico Responsável)
    B->>DB: INSERT INTO tb_frota_multas (status: 'CONDUTOR_IDENTIFICADO')
    B-->>F: Retorna dados do técnico + URL de geração do Formulário Legal
    F-->>G: Exibe na tela: Condutor Identificado com Sucesso
    G->>F: Clica em "Gerar Formulário de Indicação DETRAN"
    F->>B: GET /api/v1/multas/{id}/formulario-pdf
    B-->>F: PDF preenchido pronto para assinatura e protocolo
    F-->>G: Download do PDF concluído
    G->>DTR: Protocolo tempestivo antes do vencimento legal (Risco NIC Zerado)
```

---

## 🏁 7. Conclusão & Próximos Passos (Transição para Tarefa 3)

O presente relatório técnico cumpre integralmente os requisitos da **Tarefa 2**:

* Transpôs os gargalos operacionais reais identificados na Tarefa 1 em especificações de engenharia de software completas.
* Identificou e formalizou os 3 perfis de usuários arquetípicos (Gestão Central de Frotas & Compliance, Técnico de Operações em Campo / Condutor e Liderança Operacional de Base Regional), modelados a partir de padrões comportamentais, papéis organizacionais e restrições de contexto abstratas.
* Elicitou e formalizou 10 Requisitos Funcionais (RF01 a RF10) e 8 Requisitos Não Funcionais (RNF01 a RNF08), complementados por Histórias de Usuário no padrão BDD/Gherkin.
* Estabeleceu e justificou tecnicamente a stack tecnológica homologada baseada em **Python 3.12 / FastAPI**, **PostgreSQL 18 no Supabase**, **React 19 / Vite / Tailwind CSS** e **PWA Offline-First com IndexedDB**.
* Modelou e ilustrou a **Arquitetura Cliente-Servidor Desacoplada**, explicitando o fluxo de dados e os conceitos avançados de computação aplicados (índices temporais B-Tree em $O(\log n)$ e compressão algorítmica WebP no cliente).

Com a conclusão e entrega desta etapa, o projeto encontra-se tecnicamente apto para avançar para a **Tarefa 3: Prototipagem e Desenvolvimento da Solução**, com o início da integração full-stack entre as telas da Torre de Controle, o PWA móvel e a API FastAPI conectada à base central de dados do Supabase.

---

**Alunos:**  
- **Marcio da Silva Eduardo** | Matrícula: `2017101545`  
- **Antônio Costa Gomes da Silva** | Matrícula: `2024201078`  

*SM262208 - 134498 - Projeto de Extensão de Computação Avançada (2026.2)*  
*Projeto: SGFrotas — Sistema Integrado de Gestão de Frotas & Veículos Alugados*
