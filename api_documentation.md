
# Documentação da API do Google Business Profile para GMB Report

## 1. Google Business Profile API (Gerenciamento de Locais)

### Autenticação:
- OAuth 2.0 para aplicativos web ou desktop.
- Escopos necessários: `https://www.googleapis.com/auth/business.manage`

### Endpoints e Métodos Relevantes:

#### a) Listar Contas:
- **Endpoint:** `accounts.list`
- **Descrição:** Retorna uma lista de contas do Google Business Profile às quais o usuário tem acesso.
- **Uso:** Essencial para o usuário selecionar a conta que deseja gerenciar.

#### b) Listar Locais (Perfis de Negócio):
- **Endpoint:** `accounts.locations.list`
- **Descrição:** Retorna uma lista de locais (perfis de negócio) associados a uma conta específica.
- **Uso:** Permite ao usuário selecionar o perfil de negócio para análise.

#### c) Obter Detalhes do Local:
- **Endpoint:** `accounts.locations.get`
- **Descrição:** Retorna informações detalhadas sobre um local específico, incluindo nome, endereço, telefone, website, horário de funcionamento, categorias, atributos, etc.
- **Uso:** Base para a funcionalidade de "Análise de Saúde do Perfil" (verificação de completude dos dados).

#### d) Listar Avaliações:
- **Endpoint:** `accounts.locations.reviews.list`
- **Descrição:** Retorna uma lista de avaliações para um local específico.
- **Uso:** Fundamental para a "Análise de Reputação" (nota média, contagem de avaliações, análise de sentimento).

#### e) Listar Postagens:
- **Endpoint:** `accounts.locations.localPosts.list`
- **Descrição:** Retorna uma lista de postagens criadas para um local específico.
- **Uso:** Para a "Análise de Postagens e Mídia" (frequência e tipo de postagens).

## 2. Google Business Profile Performance API (Métricas de Desempenho)

### Autenticação:
- Utiliza a mesma autenticação OAuth 2.0 da API principal.
- Escopos necessários: `https://www.googleapis.com/auth/business.manage`

### Endpoints e Métodos Relevantes:

#### a) Obter Métricas Diárias (Time Series):
- **Endpoint:** `locations.fetchMultiDailyMetricsTimeSeries`
- **Descrição:** Retorna uma série temporal de métricas de desempenho diárias para um ou mais locais.
- **Parâmetros Chave:**
    - `dailyMetrics`: Lista de métricas a serem solicitadas (ex: `QUERIES_DIRECT`, `QUERIES_INDIRECT`, `VIEWS_MAPS`, `VIEWS_SEARCH`, `ACTIONS_WEBSITE`, `ACTIONS_PHONE`, `ACTIONS_DRIVING_DIRECTIONS`).
    - `timeRange`: Período para o qual as métricas são solicitadas.
- **Uso:** Essencial para o "Monitoramento de Desempenho" (visualizações, cliques, chamadas, rotas) e para a criação de gráficos de tendência.

