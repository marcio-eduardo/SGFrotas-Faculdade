# 🎓 Proposta de Projeto de Extensão — Computação Avançada (2026.2)
**Versão 2.0 (Revisada conforme diretrizes operacionais do Layout02)**

> **Disciplina:** SM262208 - 134498 - Projeto de Extensão de Computação Avançada (`2026.2`)  
> **Projeto:** SGFrotas — Sistema Integrado de Gestão de Frotas & Veículos Alugados  
> **Formato de Entrega:** Proposta Técnica de Extensão Curricular  
> **Parceiro Fictício:** *VeloceTech Serviços Técnicos & Conectividade S.A.* (Empresa Privada de Telecom & Serviços de Campo)  
> **Alunos:**  
> - **Marcio da Silva Eduardo** | Matrícula: `2017101545`  
> - **Antônio Costa Gomes da Silva** | Matrícula: `2024201078`  

---

## 📑 1. Identificação do Parceiro e do Contexto

### 1.1. Perfil da Empresa Parceira
* **Razão Social / Nome Fantasia:** VeloceTech Serviços Técnicos & Conectividade S.A.
* **Segmento de Atuação:** Empresa privada de engenharia de campo (*Field Service*), suporte técnico e manutenção de infraestrutura de telecomunicações e conectividade corporativa.
* **Abrangência Geográfica:** Atuação em escala nacional estruturada operacionalmente em **17 Bases Operacionais Regionais (BOPs)** instaladas em polos estratégicos do território brasileiro.

### 1.2. Contexto Operacional da Frota de Veículos Alugados
A VeloceTech opera com um modelo de **veículos corporativos alugados** sob contratos de longo prazo com locadoras multinacionais (modelo de *leasing operacional*, ex.: Arval). A frota soma mais de **220 veículos leves utilitários** alocados para atender a rotina diária de aproximadamente **350 técnicos de suporte em campo**. 

Por se tratar de ativos locados, a companhia precisa responder rigorosamente a obrigações contratuais com a locadora, tais como:
1. Devolução do veículo em perfeito estado de conservação, sob pena de cobrança abusiva de avarias e funilaria ao término do contrato;
2. Cumprimento inflexível das revisões periódicas preventivas a cada 10.000 km em oficinas credenciadas para manutenção da garantia de fábrica;
3. Gestão e conciliação ágil de abastecimentos e autuações de trânsito recebidas pelos órgãos fiscalizadores.

---

## ⚠️ 2. Descrição do Problema

### 2.1. O Gargalo Operacional: Centralização e Gestão de Veículos Alugados
Historicamente, a gestão da frota locada da VeloceTech operava de forma fragmentada, com dados dispersos em planilhas manuais, relatórios mensais estáticos de faturamento da locadora e extratos bancários de cartões de abastecimento. A ausência de um repositório corporativo centralizado gerou três gargalos críticos:

1. **Passivo Financeiro Crítico de Multas NIC (Não Indicação do Condutor - Art. 257 do CTB):**  
   Ao receber uma Notificação de Autuação de Trânsito em um veículo alugado (em nome da Pessoa Jurídica), a empresa tem prazo legal improrrogável estabelecido pelo DETRAN/PRF para indicar formalmente quem era o motorista infrator. Pela lentidão na busca em planilhas dispersas, o prazo expirava com frequência, gerando a **Multa por Não Indicação do Condutor (NIC)**, cujo valor é duplicado a cada infração reincidente. Isso acarreta um prejuízo financeiro anual significativo para a empresa e atritos com a locadora.

2. **Falta de Governança na Transferência de Custódia de Veículos:**  
   Os veículos alugados circulam entre diferentes técnicos ao longo dos meses (férias, trocas de rota ou remanejamentos entre bases). A troca de condutores ocorria sem um termo digital padronizado e sem um registro fotográfico auditável de entrega/devolução. Quando um automóvel retornava com riscos na lataria, vidros trincados ou pneus danificados, tornava-se impossível determinar juridicamente quem causou o dano, forçando a empresa a arcar com indenizações perante a locadora.

3. **Perda de Prazos de Revisão Preventiva (Ciclos de 10.000 km) e Bloqueio Operacional:**  
   As locadoras exigem que a revisão preventiva do veículo seja realizada rigorosamente a cada 10.000 km (com tolerância máxima de 1.000 km). Sem um monitoramento contínuo do odômetro consolidado, diversos veículos ultrapassavam o limite de quilometragem, resultando na perda da garantia mecânica e custos não previstos de manutenção corretiva.

4. **Inconsistências em Abastecimentos de Combustível:**  
   Lançamentos de abastecimentos manuais sem conciliação algorítmica com a capacidade volumétrica real do tanque e sem validação da progressão monótona do odômetro permitiam desvios e erros de lançamento.

### 2.2. Públicos Diretamente Impactados
* **Gestão de Frotas & Controladoria:** Falta de visibilidade unificada da máquina de estados dos veículos locados (`DISPONÍVEL`, `EM_USO`, `MANUTENÇÃO`, `SINISTRADO`), sobrecarga com indicação de multas e cálculo de despesas.
* **Técnicos de Campo (Condutores):** Risco de pontuação indevida na CNH por multas de terceiros e necessidade de um canal direto e transparente para assumir ou transferir a responsabilidade de um veículo.
* **Supervisores das 17 Bases:** Dificuldade em saber quais veículos estão aptos a rodar e quais devem ser encaminhados imediatamente para oficina.

### 2.3. Por que Soluções Anteriores Não Resolveram o Problema?
Sistemas de mercado focam excessivamente em rastreamento invasivo por GPS em tempo real (telemetria contínua por satélite), o que gera custos proibitivos de hardware/chips, problemas de privacidade de dados do colaborador e **não resolvem** o cerne da operação: a centralização contratual dos ativos alugados, os termos imutáveis de transferência de custódia e a automação do fluxo de indicação de multas de trânsito.

---

## 💡 3. Proposta de Solução Computacional (Computação Avançada Aplicada)

A solução proposta é o **SGFrotas**, uma plataforma corporativa em nuvem que unifica e automatiza a gestão de ciclo de vida dos veículos alugados, integrando a **Torre de Controle Web (Desktop)** dos gestores e o **Portal Ágil do Condutor (Mobile Web)** para os técnicos em campo.

### 3.1. Matriz Arquitetural Integrada (Camadas, Componentes e Protocolos)

| Camada da Solução | Módulo / Componente | Tecnologias Homologadas (Versão Release) | Responsabilidades Operacionais & Funcionalidades | Protocolo de Comunicação & Dados |
|---|---|---|---|---|
| **Apresentação (Web Desktop)** | **Torre de Controle do Gestor** | React 19.3+ / Vite 8.3+ / Tailwind CSS v4.3+ | Governança de contratos de leasing, central de multas NIC, agendamento de revisões (10k km) e máquina de estados da frota. | Requisições REST Assíncronas (Axios / JSON) |
| **Apresentação (Mobile Web)** | **Portal do Condutor / Técnico** | React 19.3+ / Vite 8.3+ / Tailwind CSS v4.3+ | Interface touch responsiva para transferência de custódia, conferência de odômetro, vistoria 360° e assinatura digital. | Requisições REST Assíncronas (Axios / JSON) |
| **Backend & Serviços** | **API REST Assíncrona** | Python 3.12+ / FastAPI 0.141+ / Pydantic v2 | Validação tipada estrita, motor heurístico anti-fraude em combustível, emissão de alertas e Swagger/OpenAPI nativo. | HTTP / JSON via Uvicorn ASGI |
| **Acesso a Dados** | **Camada de Mapeamento ORM** | SQLAlchemy 2.0+ | Mapeamento objeto-relacional com pooler de alta concorrência e sessão transacional ACID. | Driver nativo Psycopg / Conexão Transacional |
| **Banco de Dados Central** | **Repositório Relacional** | PostgreSQL 18.x (Supabase Cloud Managed) | Base ACID unificada (`tb_frota_veiculos`, `tb_frota_custodias`, `tb_frota_multas`), integridade referencial e views analíticas. | Pooler Gerenciado Supabase (Porta 5432 / 6543) |
| **Indexação Avançada** | **Motor Anti-NIC Temporal** | Índice B-Tree Composto em PostgreSQL 18 | Algoritmo de cruzamento temporal de custódia em tempo logarítmico $O(\log n)$: `(veiculo_id, data_retirada, data_devolucao)`. | Otimizador de Queries PostgreSQL |
| **Armazenamento de Mídias** | **Repositório de Evidências** | Supabase Storage (Object Storage em Nuvem) | Armazenamento seguro e perene das 5 fotos obrigatórias de cada vistoria em formato WebP comprimido (<200KB). | API REST Supabase Storage / Upload Autenticado |
| **Controle de Versão de Dados** | **Database as Code** | Flyway Community 10.x+ | Migrações idempotentes versionadas (V70 a V77), rastreabilidade DDL/DML e governança sem duplicações. | Conexão JDBC / Pipeline Automatizado |

### 3.2. Diretrizes Técnicas e Conceitos de Computação Avançada

1. **Centralização em Banco Relacional de Alta Performance (PostgreSQL 18 no Supabase):**  
   Rejeitando soluções frágeis baseadas em armazenamento local de navegador, o SGFrotas adota o **PostgreSQL 18** gerenciado na nuvem pelo **Supabase**. Isso assegura persistência transacional ACID estrita, integridade referencial entre condutores e contratos de locação, além de serviços nativos de *Object Storage* para o armazenamento seguro e perene das evidências fotográficas.

2. **Checklists Estratégicos em Períodos Específicos (Sem GPS Invasivo):**  
   O sistema **não realiza acompanhamento por GPS**, respeitando a privacidade dos colaboradores e eliminando infraestrutura desnecessária. O fluxo de vistorias ocorre exclusivamente em **momentos específicos e obrigatórios de governança**:
   * **Transferência de Custódia (Troca de Condutor):** Vistoria digital com silhueta 360° da lataria, conferência de odômetro, nível de combustível, fotos das 4 perspectivas e assinatura digital de responsabilidade;
   * **Entrada e Saída de Manutenção:** Registro do estado do automóvel antes de ingressar na oficina e na devolução pela locadora/prestador;
   * **Desmobilização de Frota:** Relatório final de conformidade para entrega à locadora no término do contrato de locação.

3. **Índice B-Tree Composto Temporal para Resolução Instantânea de Multas ($O(\log n)$):**  
   Para anular o risco de multas NIC, a tabela de custódias do PostgreSQL 18 conta com um **índice composto temporal** que permite ao backend localizar com precisão milimétrica quem detinha a posse do veículo no instante exato da autuação:
   $$\text{Condutor Responsável} = \{ t \in \text{Técnicos} \mid \text{data\_retirada} \le \text{data\_infracao} \le \text{coalesce}(\text{data\_devolucao}, \infty) \}$$
   A query é resolvida em milissegundos, gerando automaticamente a notificação de indicação do condutor e o formulário legal do DETRAN para protocolo antes da expiração do prazo.

4. **Processamento e Otimização de Mídias em WebP no Cliente:**  
   As 5 fotos obrigatórias de cada vistoria são compactadas via pipeline algorítmico no navegador utilizando Canvas API para o padrão **WebP** (<200KB por imagem), enviando payloads leves diretamente para os buckets do Supabase Storage.

5. **Motor Heurístico de Auditoria de Combustível e Manutenção Preventiva:**  
   O FastAPI calcula em tempo real o odômetro e dispara alertas automáticos de revisão preventiva a cada 10.000 km (com marcadores em 2.000 km e 500 km restantes). No módulo de combustível, regras barram transações onde o volume abastecido excede a capacidade do tanque ou onde há inversão no odômetro registrado na bomba.

### 3.3. Stack Tecnológica Homologada (Versões Atuais "Release")

| Camada | Tecnologia Homologada | Versão Estável (Release) | Justificativa Técnica |
|---|---|---|---|
| **Banco de Dados** | **PostgreSQL** | **18.x** | Mais recente versão estável GA; melhorias em otimização de queries, I/O assíncrono e indexação temporal. |
| **Plataforma de Dados** | **Supabase** | **Cloud Managed** | Hospedagem em nuvem gerenciada, pooling de conexões transacionais e Object Storage integrado. |
| **Backend & API** | **FastAPI (Python)** | **0.141+ (Python 3.12+)** | Framework assíncrono de alto rendimento, tipagem estrita com Pydantic v2 e Swagger OpenAPI nativo. |
| **Frontend Web** | **React** | **19.3+** | Nova arquitetura de renderização, suporte a ViewTransitions e estabilidade para interfaces de dashboards. |
| **Build & Dev Tool** | **Vite** | **8.3+** | Motor de empacotamento de última geração com arquitetura Rolldown e carregamento ultra-rápido de módulos. |
| **Estilização** | **Tailwind CSS** | **4.3+** | Abordagem moderna *CSS-first* sem necessidade de configs pesadas, com micro-tokens corporativos nativos. |
| **Database as Code** | **Flyway** | **10.x+** | Versionamento e idempotência de scripts DDL/DML garantindo reprodutibilidade em qualquer ambiente. |

---

## 🎯 4. Impacto da Extensão

### 4.1. Benefícios Práticos e Mensuráveis para a Empresa Parceira
* **Centralização Definitiva da Gestão de Veículos Alugados:** Painel único consolidando a situação cadastral, financeira e mecânica de todos os 220 automóveis alugados das 17 bases.
* **Eliminação Total de Multas NIC:** Cruzamento instantâneo entre infração e custódia, assegurando que 100% das autuações sejam protocoladas tempestivamente com indicação formal do condutor.
* **Garantia de Manutenções Periódicas (Economia Financeira e Vida Útil):** Acompanhamento rigoroso dos ciclos de 10.000 km, assegurando a cobertura de garantia contratual da locadora e prevenindo quebras mecânicas graves.
* **Auditoria Clara na Transferência de Custódia:** Eliminação de disputas sobre avarias pré-existentes através do laudo digital com fotos WebP imutáveis arquivadas no Supabase.

### 4.2. Integração Universidade $\leftrightarrow$ Sociedade & Mercado
* **Resolução de Problema Corporativo Real:** Transfere a pesquisa aplicada em modelagem relacional avançada, otimização de mídia e APIs assíncronas para resolver gargalos práticos do setor privado de serviços técnicos.
* **Governança de Dados e Responsabilidade Social:** Promove a cultura de direção defensiva e responsabilidade individual no trânsito, ao mesmo tempo em que preserva a privacidade do trabalhador sem vigilância contínua por GPS.
* **Eficiência e Sustentabilidade:** Redução de consumo de combustível e emissão de poluentes mediante cumprimento rigoroso de revisões automotivas e descarte definitivo de processos baseados em papel.

---

**Alunos:**  
- **Marcio da Silva Eduardo** | Matrícula: `2017101545`  
- **Antônio Costa Gomes da Silva** | Matrícula: `2024201078`  

*SM262208 - 134498 - Projeto de Extensão de Computação Avançada*  
*Projeto: SGFrotas — Sistema Integrado de Gestão de Frotas & Veículos Alugados*
