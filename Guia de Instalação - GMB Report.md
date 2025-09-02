# Guia de Instalação - GMB Report

Este guia fornece instruções passo a passo para instalar e configurar o GMB Report em seu ambiente.

## 📋 Pré-requisitos

Antes de começar, certifique-se de ter:

- **Python 3.11 ou superior** instalado
- **Conta do Google** com acesso ao Google Business Profile
- **Acesso ao Google Cloud Console** para configurar as APIs
- **Conexão com a internet** para instalar dependências

## 🚀 Instalação Rápida

### 1. Download do Projeto

```bash
# Opção 1: Clone via Git (recomendado)
git clone https://github.com/seu-usuario/gmb-report.git
cd gmb-report

# Opção 2: Download direto (se não tiver Git)
# Baixe o arquivo ZIP do projeto e extraia
```

### 2. Instalação das Dependências

```bash
# Instale as dependências Python
pip install -r requirements.txt

# Ou usando pip3 se necessário
pip3 install -r requirements.txt
```

### 3. Configuração das Credenciais Google

Este é o passo mais importante! Siga cuidadosamente:

#### 3.1. Acesse o Google Cloud Console
- Vá para: https://console.cloud.google.com/
- Faça login com sua conta Google

#### 3.2. Crie ou Selecione um Projeto
- Clique em "Select a project" no topo da página
- Clique em "NEW PROJECT" para criar um novo
- Dê um nome ao projeto (ex: "GMB Report")
- Clique em "CREATE"

#### 3.3. Ative a API do Google Business Profile
- No menu lateral, vá para "APIs & Services" > "Library"
- Procure por "Google Business Profile API"
- Clique na API e depois em "ENABLE"

#### 3.4. Crie Credenciais OAuth 2.0
- Vá para "APIs & Services" > "Credentials"
- Clique em "CREATE CREDENTIALS" > "OAuth 2.0 Client IDs"
- Se solicitado, configure a tela de consentimento OAuth:
  - Escolha "External" como tipo de usuário
  - Preencha as informações básicas (nome da aplicação, email)
  - Adicione seu email como usuário de teste
- Selecione "Desktop application" como tipo de aplicação
- Dê um nome (ex: "GMB Report Desktop")
- Clique em "CREATE"

#### 3.5. Baixe o Arquivo de Credenciais
- Após criar, clique no ícone de download
- Salve o arquivo JSON baixado
- **IMPORTANTE**: Renomeie o arquivo para `client_secret.json`
- Coloque o arquivo na pasta raiz do projeto GMB Report

### 4. Execute a Aplicação

```bash
# Na pasta do projeto, execute:
streamlit run app.py

# A aplicação abrirá automaticamente no navegador
# Se não abrir, acesse: http://localhost:8501
```

## 🔧 Configuração Avançada

### Variáveis de Ambiente (Opcional)

Você pode configurar variáveis de ambiente para personalizar a aplicação:

```bash
# Linux/Mac
export GMB_REPORT_PORT=8501
export GMB_REPORT_HOST=0.0.0.0

# Windows
set GMB_REPORT_PORT=8501
set GMB_REPORT_HOST=0.0.0.0
```

### Configuração de Proxy (Se Necessário)

Se você estiver atrás de um proxy corporativo:

```bash
# Configure as variáveis de proxy
export HTTP_PROXY=http://proxy.empresa.com:8080
export HTTPS_PROXY=http://proxy.empresa.com:8080
```

## 🐳 Instalação com Docker (Opcional)

Se preferir usar Docker:

```bash
# Construa a imagem
docker build -t gmb-report .

# Execute o container
docker run -p 8501:8501 -v $(pwd)/client_secret.json:/app/client_secret.json gmb-report
```

## ✅ Verificação da Instalação

### 1. Teste Básico
- Acesse http://localhost:8501
- Você deve ver a página inicial do GMB Report
- Navegue pelas diferentes seções usando o menu lateral

### 2. Teste de Autenticação
- Vá para a página "🔐 Autenticação"
- Clique em "🚀 Iniciar Autenticação"
- Se as credenciais estiverem corretas, uma janela do navegador abrirá
- Faça login com sua conta Google
- Autorize o acesso ao Google Business Profile

### 3. Teste de Funcionalidades
- Após autenticar, selecione um perfil de negócio
- Navegue pelas páginas de análise
- Teste a geração de relatório PDF

## 🚨 Solução de Problemas

### Erro: "ModuleNotFoundError"
```bash
# Reinstale as dependências
pip install --upgrade -r requirements.txt
```

### Erro: "client_secret.json not found"
- Verifique se o arquivo está na pasta raiz do projeto
- Confirme que o nome está correto: `client_secret.json`
- Verifique as permissões do arquivo

### Erro: "API not enabled"
- Volte ao Google Cloud Console
- Confirme que a Google Business Profile API está ativada
- Aguarde alguns minutos para a ativação fazer efeito

### Erro: "Access denied" durante autenticação
- Verifique se sua conta tem acesso ao Google Business Profile
- Confirme que você é proprietário ou gerente do perfil
- Adicione seu email como usuário de teste no OAuth

### Aplicação não abre no navegador
```bash
# Execute manualmente especificando host e porta
streamlit run app.py --server.port 8501 --server.address 0.0.0.0

# Depois acesse: http://localhost:8501
```

### Erro de porta já em uso
```bash
# Encontre o processo usando a porta
lsof -i :8501

# Mate o processo (substitua PID pelo número encontrado)
kill -9 PID

# Ou use uma porta diferente
streamlit run app.py --server.port 8502
```

## 📱 Acesso Remoto

Para acessar a aplicação de outros dispositivos na rede:

```bash
# Execute com host 0.0.0.0
streamlit run app.py --server.address 0.0.0.0

# Acesse via IP da máquina: http://SEU_IP:8501
```

## 🔒 Segurança

### Proteção das Credenciais
- **NUNCA** compartilhe o arquivo `client_secret.json`
- Adicione `client_secret.json` ao `.gitignore`
- Use variáveis de ambiente em produção

### Firewall
- Configure o firewall para permitir acesso à porta 8501
- Em produção, use HTTPS e autenticação adicional

## 📞 Suporte

Se você encontrar problemas durante a instalação:

1. **Verifique os logs**: Execute com `--logger.level debug`
2. **Consulte a documentação**: README.md e documentação da API Google
3. **Issues no GitHub**: Abra uma issue com detalhes do erro
4. **Comunidade**: Participe das discussões no GitHub

## 🔄 Atualizações

Para atualizar o GMB Report:

```bash
# Se instalado via Git
git pull origin main
pip install --upgrade -r requirements.txt

# Se baixado manualmente
# Baixe a nova versão e substitua os arquivos
# Mantenha seu client_secret.json
```

---

**Parabéns!** 🎉 Você instalou com sucesso o GMB Report!

Agora você pode começar a analisar seus perfis do Google Business Profile de forma gratuita e completa.

