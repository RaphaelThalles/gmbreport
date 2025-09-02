# GMB Report

Uma ferramenta **gratuita** e **completa** para análise de perfis do Google Business Profile, criada como alternativa ao GBP Check.

## 🚀 Funcionalidades

- **📊 Análise de Saúde do Perfil**: Verifica a completude e otimização das informações
- **⭐ Análise de Reputação**: Analisa avaliações, sentimentos e padrões
- **📈 Monitoramento de Desempenho**: Acompanha métricas de visualizações e ações
- **📝 Análise de Postagens**: Avalia frequência e qualidade do conteúdo
- **🏆 Análise Competitiva**: Compara seu desempenho com benchmarks do setor
- **📄 Relatórios em PDF**: Gera relatórios personalizados para download

## 💡 Por que GMB Report?

- ✅ **100% Gratuito** - Sem taxas ou assinaturas
- ✅ **Código Aberto** - Transparente e personalizável
- ✅ **Análise Completa** - Todas as métricas importantes
- ✅ **Fácil de Usar** - Interface intuitiva e amigável

## 🛠️ Instalação

### Pré-requisitos

- Python 3.11+
- Conta do Google com acesso ao Google Business Profile
- Credenciais da API do Google (veja configuração abaixo)

### Passos de Instalação

1. **Clone o repositório:**
```bash
git clone https://github.com/seu-usuario/gmb-report.git
cd gmb-report
```

2. **Instale as dependências:**
```bash
pip install -r requirements.txt
```

3. **Configure as credenciais do Google:**
   - Acesse o [Google Cloud Console](https://console.cloud.google.com/)
   - Crie um novo projeto ou selecione um existente
   - Ative a API do Google Business Profile
   - Crie credenciais OAuth 2.0 para aplicação desktop
   - Baixe o arquivo JSON e renomeie para `client_secret.json`
   - Coloque o arquivo na pasta raiz do projeto

4. **Execute a aplicação:**
```bash
streamlit run app.py
```

## 🔧 Configuração da API do Google

### Passos Detalhados:

1. **Acesse o Google Cloud Console**: https://console.cloud.google.com/
2. **Crie um novo projeto** ou selecione um existente
3. **Ative a API do Google Business Profile**:
   - Vá para "APIs & Services" > "Library"
   - Procure por "Google Business Profile API"
   - Clique em "Enable"
4. **Crie credenciais OAuth 2.0**:
   - Vá para "APIs & Services" > "Credentials"
   - Clique em "Create Credentials" > "OAuth 2.0 Client IDs"
   - Selecione "Desktop Application"
   - Baixe o arquivo JSON
5. **Renomeie o arquivo** para `client_secret.json`
6. **Coloque o arquivo** na pasta raiz do projeto GMB Report

### Escopos Necessários:
- `https://www.googleapis.com/auth/business.manage`

## 📖 Como Usar

1. **Autentique-se** com sua conta do Google
2. **Selecione** o perfil de negócio que deseja analisar
3. **Explore** os diferentes módulos de análise:
   - 🏥 Saúde do Perfil
   - ⭐ Reputação
   - 📈 Desempenho
   - 📝 Postagens
   - 🏆 Competitividade
4. **Gere** relatórios detalhados em PDF

## 📁 Estrutura do Projeto

```
gmb_report/
├── app.py                      # Aplicação principal Streamlit
├── requirements.txt            # Dependências Python
├── client_secret.json         # Credenciais Google (você deve criar)
├── src/
│   ├── google_auth.py         # Módulo de autenticação
│   ├── gmb_api.py            # Interface com API do Google
│   ├── profile_health_analyzer.py  # Análise de saúde
│   ├── reputation_analyzer.py      # Análise de reputação
│   ├── performance_analyzer.py     # Análise de desempenho
│   ├── posts_analyzer.py          # Análise de postagens
│   ├── competitor_analyzer.py     # Análise competitiva
│   └── pdf_generator.py          # Geração de relatórios PDF
├── data/                      # Dados temporários
└── reports/                   # Relatórios gerados
```

## 🔍 Módulos de Análise

### 🏥 Análise de Saúde do Perfil
- Verifica completude das informações básicas
- Avalia horário de funcionamento
- Analisa atributos configurados
- Verifica presença de fotos e descrição
- Gera pontuação geral de saúde (0-100%)

### ⭐ Análise de Reputação
- Calcula nota média e distribuição de avaliações
- Análise de sentimento dos comentários
- Taxa de resposta às avaliações
- Palavras-chave mais frequentes
- Tendências temporais

### 📈 Análise de Desempenho
- Métricas de visualizações (Maps e Search)
- Buscas diretas vs indiretas
- Ações dos clientes (site, telefone, rotas)
- Taxas de conversão
- Tendências e insights

### 📝 Análise de Postagens
- Frequência de postagens
- Tipos de conteúdo
- Uso de mídia e call-to-actions
- Palavras-chave mais usadas
- Recomendações de melhoria

### 🏆 Análise Competitiva
- Score competitivo geral
- Comparação com benchmarks do setor
- Pontos fortes e oportunidades
- Ranking por fatores-chave

## 📄 Relatórios em PDF

O GMB Report gera relatórios completos em PDF incluindo:

- Capa personalizada com nome do negócio
- Sumário executivo
- Análises detalhadas de todos os módulos
- Gráficos e visualizações
- Recomendações prioritárias
- Conclusões e próximos passos

## 🤝 Contribuindo

Contribuições são bem-vindas! Para contribuir:

1. Faça um fork do projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

## 📝 Licença

Este projeto está licenciado sob a Licença MIT - veja o arquivo [LICENSE](LICENSE) para detalhes.

## ⚠️ Limitações

- Requer credenciais válidas da API do Google
- Algumas métricas podem não estar disponíveis para perfis muito novos
- A Performance API pode ter limitações de dados dependendo da conta
- Dados simulados são usados quando APIs reais não estão disponíveis

## 🆘 Suporte

Se você encontrar problemas ou tiver dúvidas:

1. Verifique se as credenciais estão configuradas corretamente
2. Confirme que a API do Google Business Profile está ativada
3. Consulte a documentação da API do Google
4. Abra uma issue no GitHub com detalhes do problema

## 🔄 Atualizações Futuras

- [ ] Integração com mais APIs de dados
- [ ] Análise de concorrentes real
- [ ] Personalização de relatórios com logos
- [ ] Histórico temporal de métricas
- [ ] Alertas automáticos
- [ ] API própria para integração

---

**GMB Report** - Ferramenta gratuita para análise de Google Business Profile
Desenvolvido como alternativa open-source ao GBP Check

