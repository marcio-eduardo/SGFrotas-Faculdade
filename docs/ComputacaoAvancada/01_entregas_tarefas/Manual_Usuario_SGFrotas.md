# 📘 Manual do Usuário — SGFrotas (VeloceTech)

> **Disciplina:** SM262208 - 134498 - Projeto de Extensão de Computação Avançada  
> **Projeto:** SGFrotas — Sistema Integrado de Gestão de Frotas e Operações de Campo  
> **Alunos:** Marcio da Silva Eduardo (`2017101545`) • Antônio Costa Gomes da Silva (`2024201078`)  
> **Acesso em Produção Local:** `http://localhost:8082`

---

## 1. Visão Geral e Perfis de Acesso (RBAC)

O **SGFrotas** centraliza a gestão de veículos corporativos alugados, transferência de custódia entre técnicos de campo, revisões preventivas de 10.000 km, prevenção de multas **NIC** (Art. 257 do CTB) e auditoria de abastecimento, conectado em tempo real ao banco **Supabase PostgreSQL**.

### Credenciais Sintéticas de Demonstração (Base `tb_usuarios` no Supabase)

| Perfil | Papel no Sistema | E-mail / Matrícula | Senha Padrão | Visão Inicial |
| :--- | :--- | :--- | :--- | :--- |
| **Supervisor de Frota** | `GESTOR_SUPERVISOR` | `supervisor.frota@velocetech.com.br` / `VLC-44105` | `veloce@2026` | Dashboard Executivo (Torre de Controle) |
| **Técnico de Campo** | `TECNICO_OPERACIONAL` | `rafael.costa@velocetech.com.br` / `VLC-10492` | `veloce@2026` | Portal do Condutor (`Meu Veículo`) |
| **TI - Administrador** | `TI_ADMIN` | `ti.admin@velocetech.com.br` / `VLC-90812` | `veloce@2026` | Torre de Controle + **Painel TI** |

---

## 2. Como Acessar o Sistema (Login e Segurança)

1. Abra `http://localhost:8082` no navegador.
2. Digite seu **E-mail Corporativo ou Matrícula** e sua **Senha** (ou clique em um dos botões de acesso rápido via Supabase na parte inferior do cartão de login).
3. **Timeout de Segurança:** Por conformidade OWASP, sessões ociosas expiram automaticamente após **15 minutos** de inatividade.
4. **Se aparecer banner vermelho "Banco PostgreSQL (Supabase) indisponível":** significa que o banco configurado no `.env` está pausado ou inacessível — nenhum dado falso/mock é exibido em tela.

---

## 3. Fluxos para Gestores e Supervisores (`GESTOR_SUPERVISOR` e `TI_ADMIN`)

### 3.1 Dashboard Executivo
- **Mapa Regional (`BOP-01` a `BOP-17`):** Distribuição da frota por macrorregião e unidades operacionais; clique em uma região ou no detalhamento para filtrar veículos por base.
- **Indicador de Revisões Preventivas (10.000 km):** Percentual de conformidade, veículos próximos da revisão e revisões vencidas.
- **Consumo de Combustível:** Distribuição por tipo de combustível (Gasolina/Etanol/Diesel), eficiência média (`Km/L`) e detalhamento de transações.
- **KPIs Operacionais e Rankings:** Total de veículos ativos, em custódia, no pátio, em oficina/sinistrados e ranking de quilometragem acumulada.

### 3.2 Gestão de Frotas (`Status`, `Prazos`, `Manutenção`)
- **Status / Controle de Veículos:** Filtre por placa, modelo, condutor ou estado operacional (`EM_USO`, `DISPONIVEL`, `MANUTENCAO`, `SINISTRADO`). Clique em qualquer veículo para abrir a ficha técnica completa.
- **Prazos:** Acompanhamento de vigência de contratos de locação.
- **Manutenção:** Alertas preventivos calculados pela view `vw_frota_alertas_manutencao` com quilometragem restante para o ciclo de 10.000 km.

### 3.3 Combustível & Auditoria Anti-Fraude (`Combustível`)
- Consulte transações de abastecimento gravadas em `tb_valecard_transacoes`, cartões da frota (`tb_valecard_cartoes`), faturamentos e estornos.
- **Fila de Alertas Anti-Fraude:** Analise ocorrências sinalizadas automaticamente (ex.: `TANQUE_EXCEDENTE` acima da capacidade nominal do veículo ou `DESVIO_EFICIENCIA`) e registre resolução (`JUSTIFICADO`, `CONFIRMADO_FRAUDE` ou `ARQUIVADO`) com justificativa obrigatória.
- **Bloqueio Preventivo na Bomba:** Permite bloquear/desbloquear abastecimento de veículos em manutenção ou sinistro.

### 3.4 Central de Multas & Prevenção Anti-NIC (`Multas`)
1. Acesse **Multas** no menu lateral para visualizar todas as autuações pendentes de indicação de condutor (`tb_frota_multas`), ordenadas pelo prazo fatal (`data_limite_indicacao`).
2. Use os filtros por gravidade (`GRAVISSIMA`, `GRAVE`, `MEDIA`, `LEVE`) ou busca por placa/AIT.
3. No cruzamento temporal (`GET /api/v1/multas/identificar-condutor`), o sistema verifica qual técnico detinha a custódia do veículo na data e hora exatas da infração — ou atribui ao pátio da base se o veículo estava disponível.

---

## 4. Portal do Técnico de Campo (`TECNICO_OPERACIONAL`)

1. Ao autenticar como técnico (`rafael.costa@velocetech.com.br` / `VLC-10492`), o menu exibe a visão operacional simplificada:
   - **Meu Veículo:** Consulta da viatura cautelada e situação de conformidade.
   - **Checklist 360°:** Fluxo de vistoria na transferência de custódia.
   - **Sinistros:** Registro de ocorrências operacionais.
   - **Combustível:** Consulta vinculada ao módulo de abastecimento.

---

## 5. Painel de Manutenção & Infraestrutura (`TI_ADMIN`)

1. Acesse **Configurações → Painel TI**.
2. Confira em tempo real os 4 cartões de diagnóstico:
   - **API REST FastAPI** (`GET /health`)
   - **Supabase PostgreSQL** (`SELECT 1 OK` + host ativo)
   - **ValeCard KissAPI REST** (status de token configurado)
   - **Autenticação RBAC** (`tb_usuarios`)
3. Utilize o botão **Reverificar Conexão** para testar a saúde do banco ou dispare ingestões manuais para o Supabase e acompanhe o **Registro de Operações desta Sessão**.
