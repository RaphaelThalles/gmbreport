"""
GMB Report - Aplicação Principal
Ferramenta gratuita para análise de perfis do Google Business Profile
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import sys
import os

# Adiciona o diretório src ao path para importar os módulos
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from gmb_api import GMBApi
from profile_health_analyzer import ProfileHealthAnalyzer
from reputation_analyzer import ReputationAnalyzer
from performance_analyzer import PerformanceAnalyzer
from posts_analyzer import PostsAnalyzer
from competitor_analyzer import CompetitorAnalyzer
from pdf_generator import PDFReportGenerator

# Configuração da página
st.set_page_config(
    page_title="GMB Report",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS customizado
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
    }
    .success-metric {
        border-left-color: #28a745;
    }
    .warning-metric {
        border-left-color: #ffc107;
    }
    .danger-metric {
        border-left-color: #dc3545;
    }
    .sidebar-logo {
        text-align: center;
        font-size: 2rem;
        font-weight: bold;
        color: #1f77b4;
        margin-bottom: 2rem;
    }
</style>
""", unsafe_allow_html=True)

def initialize_session_state():
    """Inicializa o estado da sessão."""
    if 'gmb_api' not in st.session_state:
        st.session_state.gmb_api = GMBApi()
    if 'authenticated' not in st.session_state:
        st.session_state.authenticated = False
    if 'selected_location' not in st.session_state:
        st.session_state.selected_location = None
    if 'analysis_data' not in st.session_state:
        st.session_state.analysis_data = {}

def sidebar_navigation():
    """Cria a navegação lateral."""
    st.sidebar.markdown('<div class="sidebar-logo">📊 GMB Report</div>', unsafe_allow_html=True)
    
    st.sidebar.markdown("### Navegação")
    
    pages = {
        "🏠 Início": "home",
        "🔐 Autenticação": "auth",
        "📊 Dashboard": "dashboard",
        "🏥 Saúde do Perfil": "health",
        "⭐ Reputação": "reputation",
        "📈 Desempenho": "performance",
        "📝 Postagens": "posts",
        "🏆 Competitividade": "competitive",
        "📄 Relatório PDF": "report"
    }
    
    selected_page = st.sidebar.selectbox("Selecione uma página:", list(pages.keys()))
    
    return pages[selected_page]

def home_page():
    """Página inicial."""
    st.markdown('<h1 class="main-header">GMB Report</h1>', unsafe_allow_html=True)
    
    st.markdown("""
    ## Bem-vindo ao GMB Report! 🎉
    
    Uma ferramenta **gratuita** e **completa** para análise de perfis do Google Business Profile.
    
    ### 🚀 Funcionalidades Principais:
    
    - **📊 Análise de Saúde do Perfil**: Verifica a completude e otimização das informações
    - **⭐ Análise de Reputação**: Analisa avaliações, sentimentos e padrões
    - **📈 Monitoramento de Desempenho**: Acompanha métricas de visualizações e ações
    - **📝 Análise de Postagens**: Avalia frequência e qualidade do conteúdo
    - **🏆 Análise Competitiva**: Compara seu desempenho com benchmarks do setor
    - **📄 Relatórios em PDF**: Gera relatórios personalizados para download
    
    ### 🔧 Como Usar:
    
    1. **Autentique-se** com sua conta do Google
    2. **Selecione** o perfil de negócio que deseja analisar
    3. **Explore** os diferentes módulos de análise
    4. **Gere** relatórios detalhados em PDF
    
    ### 💡 Por que GMB Report?
    
    - ✅ **100% Gratuito** - Sem taxas ou assinaturas
    - ✅ **Código Aberto** - Transparente e personalizável
    - ✅ **Análise Completa** - Todas as métricas importantes
    - ✅ **Fácil de Usar** - Interface intuitiva e amigável
    
    ---
    
    **Pronto para começar?** Vá para a página de **Autenticação** para conectar sua conta do Google!
    """)

def auth_page():
    """Página de autenticação."""
    st.header("🔐 Autenticação Google")
    
    if not st.session_state.authenticated:
        st.info("""
        Para usar o GMB Report, você precisa autenticar-se com sua conta do Google que tem acesso ao Google Business Profile.
        
        **Requisitos:**
        1. Conta do Google com acesso ao Google Business Profile
        2. Arquivo `client_secret.json` configurado (veja instruções abaixo)
        """)
        
        with st.expander("📋 Como configurar as credenciais do Google"):
            st.markdown("""
            ### Passos para configurar:
            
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
            
            ### Escopos necessários:
            - `https://www.googleapis.com/auth/business.manage`
            """)
        
        if st.button("🚀 Iniciar Autenticação", type="primary"):
            with st.spinner("Conectando com a API do Google..."):
                try:
                    if st.session_state.gmb_api.initialize():
                        st.session_state.authenticated = True
                        st.success("✅ Autenticação realizada com sucesso!")
                        st.rerun()
                    else:
                        st.error("❌ Falha na autenticação. Verifique se o arquivo client_secret.json está configurado corretamente.")
                except Exception as e:
                    st.error(f"❌ Erro durante a autenticação: {str(e)}")
    else:
        st.success("✅ Você está autenticado!")
        
        # Seleção de conta e local
        st.subheader("📍 Selecionar Perfil de Negócio")
        
        with st.spinner("Carregando contas..."):
            accounts = st.session_state.gmb_api.get_accounts()
        
        if accounts:
            account_options = {f"{acc.get('accountName', 'Conta sem nome')} ({acc.get('name', '')})": acc.get('name', '') for acc in accounts}
            selected_account_display = st.selectbox("Selecione uma conta:", list(account_options.keys()))
            selected_account = account_options[selected_account_display]
            
            if selected_account:
                with st.spinner("Carregando locais..."):
                    locations = st.session_state.gmb_api.get_locations(selected_account)
                
                if locations:
                    location_options = {f"{loc.get('title', 'Local sem nome')} - {loc.get('storefrontAddress', {}).get('locality', '')}": loc.get('name', '') for loc in locations}
                    selected_location_display = st.selectbox("Selecione um local:", list(location_options.keys()))
                    selected_location = location_options[selected_location_display]
                    
                    if selected_location != st.session_state.selected_location:
                        st.session_state.selected_location = selected_location
                        st.session_state.analysis_data = {}  # Reset analysis data
                    
                    if st.button("📊 Analisar Este Perfil", type="primary"):
                        st.success(f"✅ Perfil selecionado: {selected_location_display}")
                        st.info("Agora você pode navegar para as outras páginas para ver as análises!")
                else:
                    st.warning("Nenhum local encontrado nesta conta.")
        else:
            st.warning("Nenhuma conta encontrada. Verifique se você tem acesso ao Google Business Profile.")

def load_analysis_data():
    """Carrega os dados de análise para o local selecionado."""
    if not st.session_state.selected_location or st.session_state.analysis_data:
        return st.session_state.analysis_data
    
    with st.spinner("Carregando dados de análise..."):
        location_name = st.session_state.selected_location
        
        # Carrega dados básicos do local
        location_info = st.session_state.gmb_api.get_location_info(location_name)
        
        # Carrega avaliações
        reviews = st.session_state.gmb_api.get_reviews(location_name)
        
        # Carrega postagens
        posts = st.session_state.gmb_api.get_posts(location_name)
        
        # Carrega métricas de performance
        performance_data = st.session_state.gmb_api.get_performance_metrics(location_name)
        
        # Executa análises
        health_analyzer = ProfileHealthAnalyzer()
        reputation_analyzer = ReputationAnalyzer()
        performance_analyzer = PerformanceAnalyzer()
        posts_analyzer = PostsAnalyzer()
        competitor_analyzer = CompetitorAnalyzer()
        
        analysis_data = {
            'location_info': location_info,
            'profile_health': health_analyzer.analyze_profile_health(location_info),
            'reputation': reputation_analyzer.analyze_reputation(reviews),
            'performance': performance_analyzer.analyze_performance(performance_data),
            'posts': posts_analyzer.analyze_posts(posts),
        }
        
        # Análise competitiva (usa dados consolidados)
        analysis_data['competitive'] = competitor_analyzer.analyze_competitive_position(analysis_data)
        
        st.session_state.analysis_data = analysis_data
        
    return analysis_data

def dashboard_page():
    """Dashboard principal com visão geral."""
    st.header("📊 Dashboard Geral")
    
    if not st.session_state.authenticated:
        st.warning("⚠️ Você precisa se autenticar primeiro!")
        return
    
    if not st.session_state.selected_location:
        st.warning("⚠️ Selecione um perfil de negócio na página de Autenticação!")
        return
    
    data = load_analysis_data()
    
    if not data:
        st.error("❌ Não foi possível carregar os dados de análise.")
        return
    
    # Métricas principais
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        health_score = data['profile_health']['overall_score']
        st.metric(
            label="🏥 Saúde do Perfil",
            value=f"{health_score}%",
            delta=f"{health_score - 75}%" if health_score >= 75 else f"{health_score - 75}%"
        )
    
    with col2:
        avg_rating = data['reputation']['summary']['average_rating']
        st.metric(
            label="⭐ Nota Média",
            value=f"{avg_rating:.1f}/5.0",
            delta=f"{avg_rating - 4.0:.1f}" if avg_rating >= 4.0 else f"{avg_rating - 4.0:.1f}"
        )
    
    with col3:
        total_reviews = data['reputation']['summary']['total_reviews']
        st.metric(
            label="📝 Total de Avaliações",
            value=total_reviews,
            delta=f"{total_reviews - 25}" if total_reviews >= 25 else f"{total_reviews - 25}"
        )
    
    with col4:
        ranking_score = data['competitive']['ranking_score']['overall_score']
        st.metric(
            label="🏆 Score Competitivo",
            value=f"{ranking_score:.1f}%",
            delta=f"{ranking_score - 70:.1f}%" if ranking_score >= 70 else f"{ranking_score - 70:.1f}%"
        )
    
    # Gráficos principais
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📊 Distribuição de Avaliações")
        rating_dist = data['reputation']['summary']['rating_distribution']
        if rating_dist:
            df_ratings = pd.DataFrame(list(rating_dist.items()), columns=['Estrelas', 'Quantidade'])
            fig = px.bar(df_ratings, x='Estrelas', y='Quantidade', 
                        title="Distribuição por Estrelas",
                        color='Quantidade',
                        color_continuous_scale='viridis')
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("Nenhuma avaliação encontrada.")
    
    with col2:
        st.subheader("📈 Métricas de Performance")
        performance_summary = data['performance']['summary']
        if performance_summary:
            metrics_data = []
            for metric, values in performance_summary.items():
                metrics_data.append({
                    'Métrica': values['description'],
                    'Total': values['total']
                })
            
            if metrics_data:
                df_metrics = pd.DataFrame(metrics_data)
                fig = px.bar(df_metrics, x='Métrica', y='Total',
                           title="Métricas de Performance (30 dias)",
                           color='Total',
                           color_continuous_scale='blues')
                fig.update_xaxis(tickangle=45)
                st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("Dados de performance não disponíveis.")
    
    # Resumo de recomendações
    st.subheader("💡 Principais Recomendações")
    
    all_recommendations = []
    all_recommendations.extend(data['profile_health'].get('recommendations', []))
    all_recommendations.extend(data['reputation'].get('recommendations', []))
    all_recommendations.extend(data['performance'].get('recommendations', []))
    all_recommendations.extend(data['competitive'].get('recommendations', []))
    
    # Remove duplicatas e pega as 5 principais
    unique_recommendations = list(dict.fromkeys(all_recommendations))[:5]
    
    for i, rec in enumerate(unique_recommendations, 1):
        st.write(f"{i}. {rec}")

def health_page():
    """Página de análise de saúde do perfil."""
    st.header("🏥 Análise de Saúde do Perfil")
    
    if not st.session_state.authenticated or not st.session_state.selected_location:
        st.warning("⚠️ Autentique-se e selecione um perfil primeiro!")
        return
    
    data = load_analysis_data()
    health_data = data['profile_health']
    
    # Score geral
    col1, col2, col3 = st.columns([2, 1, 1])
    
    with col1:
        score = health_data['overall_score']
        st.metric("🎯 Pontuação Geral de Saúde", f"{score}%")
        
        # Barra de progresso visual
        progress_color = "green" if score >= 80 else "orange" if score >= 60 else "red"
        st.markdown(f"""
        <div style="background-color: #f0f0f0; border-radius: 10px; padding: 3px;">
            <div style="background-color: {progress_color}; width: {score}%; height: 20px; border-radius: 7px;"></div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        summary = ProfileHealthAnalyzer().get_health_summary(health_data)
        st.metric("📊 Status", summary['status'])
    
    with col3:
        st.metric("🎯 Meta", "90%+")
    
    # Pontuações por categoria
    st.subheader("📋 Pontuações por Categoria")
    
    categories = health_data['category_scores']
    col1, col2 = st.columns(2)
    
    with col1:
        for i, (category, score) in enumerate(list(categories.items())[:3]):
            category_names = {
                'basic_info': 'Informações Básicas',
                'business_hours': 'Horário de Funcionamento',
                'attributes': 'Atributos',
                'photos': 'Fotos',
                'description': 'Descrição'
            }
            
            st.metric(
                category_names.get(category, category),
                f"{score:.1f}%"
            )
    
    with col2:
        for i, (category, score) in enumerate(list(categories.items())[3:]):
            category_names = {
                'basic_info': 'Informações Básicas',
                'business_hours': 'Horário de Funcionamento',
                'attributes': 'Atributos',
                'photos': 'Fotos',
                'description': 'Descrição'
            }
            
            st.metric(
                category_names.get(category, category),
                f"{score:.1f}%"
            )
    
    # Gráfico de radar
    st.subheader("🎯 Visão Geral das Categorias")
    
    category_names = {
        'basic_info': 'Informações Básicas',
        'business_hours': 'Horário de Funcionamento',
        'attributes': 'Atributos',
        'photos': 'Fotos',
        'description': 'Descrição'
    }
    
    categories_list = [category_names.get(cat, cat) for cat in categories.keys()]
    scores_list = list(categories.values())
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatterpolar(
        r=scores_list,
        theta=categories_list,
        fill='toself',
        name='Pontuação Atual'
    ))
    
    fig.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 100]
            )),
        showlegend=True,
        title="Radar de Saúde do Perfil"
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Campos faltantes e recomendações
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("❌ Campos Faltantes")
        missing_fields = health_data['missing_fields']
        
        for category, fields in missing_fields.items():
            if fields:
                st.write(f"**{category_names.get(category, category)}:**")
                for field in fields:
                    st.write(f"  • {field}")
    
    with col2:
        st.subheader("💡 Recomendações")
        recommendations = health_data['recommendations']
        
        for i, rec in enumerate(recommendations, 1):
            st.write(f"{i}. {rec}")
    
    # Pontos fortes
    if health_data['strengths']:
        st.subheader("✅ Pontos Fortes")
        for strength in health_data['strengths']:
            st.success(f"✓ {strength}")

def reputation_page():
    """Página de análise de reputação."""
    st.header("⭐ Análise de Reputação")
    
    if not st.session_state.authenticated or not st.session_state.selected_location:
        st.warning("⚠️ Autentique-se e selecione um perfil primeiro!")
        return
    
    data = load_analysis_data()
    reputation_data = data['reputation']
    
    # Métricas principais
    summary = reputation_data['summary']
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("⭐ Nota Média", f"{summary['average_rating']:.2f}/5.0")
    
    with col2:
        st.metric("📝 Total de Avaliações", summary['total_reviews'])
    
    with col3:
        st.metric("🌟 Avaliações 5 Estrelas", f"{summary['five_star_percentage']:.1f}%")
    
    with col4:
        response_rate = reputation_data['response_rate']['response_rate_percentage']
        st.metric("💬 Taxa de Resposta", f"{response_rate:.1f}%")
    
    # Gráficos
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📊 Distribuição de Avaliações")
        rating_dist = summary['rating_distribution']
        
        if rating_dist:
            labels = [f"{stars} estrela{'s' if stars != 1 else ''}" for stars in rating_dist.keys()]
            values = list(rating_dist.values())
            
            fig = px.pie(values=values, names=labels, title="Distribuição por Estrelas")
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("Nenhuma avaliação encontrada.")
    
    with col2:
        st.subheader("😊 Análise de Sentimento")
        sentiment = reputation_data['sentiment_analysis']['sentiment_percentages']
        
        if any(sentiment.values()):
            sentiment_labels = ['Positivo', 'Neutro', 'Negativo']
            sentiment_values = [sentiment['positive'], sentiment['neutral'], sentiment['negative']]
            sentiment_colors = ['#28a745', '#ffc107', '#dc3545']
            
            fig = px.bar(
                x=sentiment_labels, 
                y=sentiment_values,
                title="Distribuição de Sentimentos",
                color=sentiment_labels,
                color_discrete_sequence=sentiment_colors
            )
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("Análise de sentimento não disponível.")
    
    # Tendências temporais
    if reputation_data['trends']:
        st.subheader("📈 Tendências Temporais")
        
        trends = reputation_data['trends']
        months = list(trends.keys())
        review_counts = [trends[month]['review_count'] for month in months]
        avg_ratings = [trends[month]['average_rating'] for month in months]
        
        fig = go.Figure()
        
        fig.add_trace(go.Scatter(
            x=months,
            y=review_counts,
            mode='lines+markers',
            name='Número de Avaliações',
            yaxis='y'
        ))
        
        fig.add_trace(go.Scatter(
            x=months,
            y=avg_ratings,
            mode='lines+markers',
            name='Nota Média',
            yaxis='y2'
        ))
        
        fig.update_layout(
            title='Tendências de Avaliações ao Longo do Tempo',
            xaxis_title='Mês',
            yaxis=dict(title='Número de Avaliações', side='left'),
            yaxis2=dict(title='Nota Média', side='right', overlaying='y'),
            legend=dict(x=0, y=1)
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    # Palavras-chave mais frequentes
    if reputation_data['keywords']:
        st.subheader("🔤 Palavras-chave Mais Frequentes")
        
        keywords = reputation_data['keywords']
        words = list(keywords.keys())[:10]  # Top 10
        frequencies = [keywords[word] for word in words]
        
        fig = px.bar(
            x=frequencies,
            y=words,
            orientation='h',
            title="Top 10 Palavras-chave nos Comentários"
        )
        fig.update_layout(yaxis={'categoryorder': 'total ascending'})
        st.plotly_chart(fig, use_container_width=True)
    
    # Recomendações
    st.subheader("💡 Recomendações para Melhorar a Reputação")
    
    recommendations = reputation_data['recommendations']
    for i, rec in enumerate(recommendations, 1):
        st.write(f"{i}. {rec}")

def performance_page():
    """Página de análise de desempenho."""
    st.header("📈 Análise de Desempenho")
    
    if not st.session_state.authenticated or not st.session_state.selected_location:
        st.warning("⚠️ Autentique-se e selecione um perfil primeiro!")
        return
    
    data = load_analysis_data()
    performance_data = data['performance']
    
    # Métricas resumidas
    summary = performance_data['summary']
    
    if summary:
        st.subheader("📊 Resumo de Métricas (Últimos 30 dias)")
        
        # Organiza métricas em colunas
        metrics_list = list(summary.items())
        cols = st.columns(min(len(metrics_list), 4))
        
        for i, (metric, values) in enumerate(metrics_list):
            with cols[i % 4]:
                st.metric(
                    label=values['description'],
                    value=values['total'],
                    delta=f"{values['growth_percentage']:.1f}%"
                )
        
        # Gráfico de barras das métricas
        st.subheader("📊 Comparação de Métricas")
        
        metric_names = [values['description'] for values in summary.values()]
        metric_totals = [values['total'] for values in summary.values()]
        
        fig = px.bar(
            x=metric_names,
            y=metric_totals,
            title="Total de Interações por Métrica",
            color=metric_totals,
            color_continuous_scale='viridis'
        )
        fig.update_xaxis(tickangle=45)
        st.plotly_chart(fig, use_container_width=True)
        
        # Tendências temporais
        trends = performance_data['trends']
        if trends:
            st.subheader("📈 Tendências Temporais")
            
            # Seletor de métrica
            metric_options = list(trends.keys())
            selected_metric = st.selectbox("Selecione uma métrica:", metric_options)
            
            if selected_metric in trends:
                trend_data = trends[selected_metric]['daily_data']
                
                if trend_data:
                    df_trend = pd.DataFrame(trend_data)
                    df_trend['date'] = pd.to_datetime(df_trend['date'])
                    
                    fig = go.Figure()
                    
                    fig.add_trace(go.Scatter(
                        x=df_trend['date'],
                        y=df_trend['value'],
                        mode='lines+markers',
                        name='Valor Diário',
                        line=dict(color='blue')
                    ))
                    
                    fig.add_trace(go.Scatter(
                        x=df_trend['date'],
                        y=df_trend['moving_average'],
                        mode='lines',
                        name='Média Móvel (7 dias)',
                        line=dict(color='red', dash='dash')
                    ))
                    
                    fig.update_layout(
                        title=f'Tendência: {summary[selected_metric]["description"]}',
                        xaxis_title='Data',
                        yaxis_title='Valor',
                        hovermode='x unified'
                    )
                    
                    st.plotly_chart(fig, use_container_width=True)
                    
                    # Informações da tendência
                    trend_direction = trends[selected_metric]['trend_direction']
                    peak_day = trends[selected_metric]['peak_day']
                    peak_value = trends[selected_metric]['peak_value']
                    
                    col1, col2, col3 = st.columns(3)
                    
                    with col1:
                        direction_emoji = "📈" if trend_direction == "increasing" else "📉" if trend_direction == "decreasing" else "➡️"
                        st.metric("Tendência", f"{direction_emoji} {trend_direction.title()}")
                    
                    with col2:
                        st.metric("Pico", peak_value)
                    
                    with col3:
                        st.metric("Data do Pico", peak_day)
        
        # Taxas de conversão
        conversions = performance_data['conversion_rates']
        if conversions:
            st.subheader("🎯 Taxas de Conversão")
            
            conversion_metrics = []
            for conv_type, conv_data in conversions.items():
                conversion_names = {
                    'views_to_actions': 'Visualizações → Ações',
                    'views_to_website': 'Visualizações → Site',
                    'views_to_phone': 'Visualizações → Telefone'
                }
                
                conversion_metrics.append({
                    'Tipo': conversion_names.get(conv_type, conv_type),
                    'Taxa': conv_data['rate']
                })
            
            if conversion_metrics:
                df_conversions = pd.DataFrame(conversion_metrics)
                
                fig = px.bar(
                    df_conversions,
                    x='Tipo',
                    y='Taxa',
                    title="Taxas de Conversão (%)",
                    color='Taxa',
                    color_continuous_scale='greens'
                )
                st.plotly_chart(fig, use_container_width=True)
    
    else:
        st.info("📊 Dados de performance não disponíveis. Isso pode acontecer se:")
        st.write("• O perfil é muito novo")
        st.write("• Não há dados suficientes no período")
        st.write("• A Performance API não está configurada")
    
    # Insights
    insights = performance_data['insights']
    if insights:
        st.subheader("💡 Insights")
        for insight in insights:
            st.info(f"💡 {insight}")
    
    # Recomendações
    recommendations = performance_data['recommendations']
    if recommendations:
        st.subheader("🎯 Recomendações")
        for i, rec in enumerate(recommendations, 1):
            st.write(f"{i}. {rec}")

def posts_page():
    """Página de análise de postagens."""
    st.header("📝 Análise de Postagens e Mídia")
    
    if not st.session_state.authenticated or not st.session_state.selected_location:
        st.warning("⚠️ Autentique-se e selecione um perfil primeiro!")
        return
    
    data = load_analysis_data()
    posts_data = data['posts']
    
    # Resumo geral
    summary = posts_data['summary']
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("📝 Total de Postagens", summary['total_posts'])
    
    with col2:
        st.metric("🖼️ Postagens com Mídia", f"{summary['media_percentage']:.1f}%")
    
    with col3:
        st.metric("🎯 Postagens com CTA", f"{summary['cta_percentage']:.1f}%")
    
    with col4:
        content = posts_data['content_analysis']
        st.metric("📏 Tamanho Médio do Texto", f"{content['average_text_length']:.0f} chars")
    
    if summary['total_posts'] > 0:
        # Distribuição por tipo de postagem
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("📊 Tipos de Postagens")
            type_dist = summary['type_distribution']
            
            if type_dist:
                type_names = {
                    'STANDARD': 'Padrão',
                    'EVENT': 'Evento',
                    'OFFER': 'Oferta',
                    'PRODUCT': 'Produto'
                }
                
                labels = [type_names.get(t, t) for t in type_dist.keys()]
                values = list(type_dist.values())
                
                fig = px.pie(values=values, names=labels, title="Distribuição por Tipo")
                st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            st.subheader("🖼️ Tipos de Mídia")
            media_types = content['media_types']
            
            if media_types:
                fig = px.bar(
                    x=list(media_types.keys()),
                    y=list(media_types.values()),
                    title="Distribuição de Tipos de Mídia"
                )
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.info("Nenhuma mídia encontrada nas postagens.")
        
        # Frequência de postagens
        frequency = posts_data['frequency_analysis']
        if frequency['monthly_distribution']:
            st.subheader("📅 Frequência de Postagens")
            
            months = list(frequency['monthly_distribution'].keys())
            counts = list(frequency['monthly_distribution'].values())
            
            fig = px.line(
                x=months,
                y=counts,
                title="Postagens por Mês",
                markers=True
            )
            fig.update_xaxis(title="Mês")
            fig.update_yaxis(title="Número de Postagens")
            st.plotly_chart(fig, use_container_width=True)
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.metric("📊 Média Mensal", f"{frequency['average_monthly_posts']:.1f} postagens")
            
            with col2:
                if frequency['most_active_month']:
                    st.metric("🏆 Mês Mais Ativo", frequency['most_active_month'])
        
        # Palavras-chave mais frequentes
        keywords = content['common_keywords']
        if keywords:
            st.subheader("🔤 Palavras-chave Mais Usadas")
            
            words = list(keywords.keys())[:10]
            frequencies = [keywords[word] for word in words]
            
            fig = px.bar(
                x=frequencies,
                y=words,
                orientation='h',
                title="Top 10 Palavras-chave"
            )
            fig.update_layout(yaxis={'categoryorder': 'total ascending'})
            st.plotly_chart(fig, use_container_width=True)
        
        # Call-to-Actions
        cta_types = content['cta_types']
        if cta_types:
            st.subheader("🎯 Tipos de Call-to-Action")
            
            fig = px.bar(
                x=list(cta_types.keys()),
                y=list(cta_types.values()),
                title="Distribuição de CTAs"
            )
            st.plotly_chart(fig, use_container_width=True)
    
    else:
        st.info("📝 Nenhuma postagem encontrada para este perfil.")
        st.write("Isso pode acontecer se:")
        st.write("• O perfil não tem postagens criadas")
        st.write("• As postagens são muito antigas")
        st.write("• Há restrições de acesso às postagens")
    
    # Recomendações
    recommendations = posts_data['recommendations']
    if recommendations:
        st.subheader("💡 Recomendações para Melhorar as Postagens")
        for i, rec in enumerate(recommendations, 1):
            st.write(f"{i}. {rec}")

def competitive_page():
    """Página de análise competitiva."""
    st.header("🏆 Análise Competitiva")
    
    if not st.session_state.authenticated or not st.session_state.selected_location:
        st.warning("⚠️ Autentique-se e selecione um perfil primeiro!")
        return
    
    data = load_analysis_data()
    competitive_data = data['competitive']
    
    # Score de ranking
    ranking = competitive_data['ranking_score']
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("🏆 Score Competitivo", f"{ranking['overall_score']:.1f}%")
    
    with col2:
        st.metric("🎯 Tier de Ranking", ranking['ranking_tier'])
    
    with col3:
        tier_colors = {
            'Elite': '🥇',
            'Forte': '🥈',
            'Competitivo': '🥉',
            'Em Desenvolvimento': '📈',
            'Precisa de Atenção': '⚠️'
        }
        tier_emoji = tier_colors.get(ranking['ranking_tier'], '📊')
        st.metric("📊 Status", f"{tier_emoji} {ranking['ranking_tier']}")
    
    # Pontuações por fator
    st.subheader("📊 Pontuações por Fator de Ranking")
    
    factor_scores = ranking['factor_scores']
    factor_names = {
        'completeness': 'Completude do Perfil',
        'reputation': 'Reputação',
        'activity': 'Atividade',
        'engagement': 'Engajamento'
    }
    
    factors = [factor_names.get(f, f) for f in factor_scores.keys()]
    scores = list(factor_scores.values())
    
    fig = px.bar(
        x=factors,
        y=scores,
        title="Pontuações por Fator de Ranking",
        color=scores,
        color_continuous_scale='viridis'
    )
    fig.update_yaxis(range=[0, 100])
    st.plotly_chart(fig, use_container_width=True)
    
    # Comparação com benchmarks
    st.subheader("📈 Comparação com Benchmarks do Setor")
    
    benchmark_comparison = competitive_data['benchmark_comparison']
    
    comparison_data = []
    for metric, data_point in benchmark_comparison.items():
        metric_names = {
            'rating': 'Nota Média',
            'review_count': 'Número de Avaliações',
            'profile_completeness': 'Completude do Perfil',
            'posting_activity': 'Atividade de Postagens'
        }
        
        comparison_data.append({
            'Métrica': metric_names.get(metric, metric),
            'Seu Negócio': data_point['business_value'],
            'Benchmark do Setor': data_point['benchmark_value'],
            'Performance': data_point['performance']
        })
    
    df_comparison = pd.DataFrame(comparison_data)
    
    # Gráfico de comparação
    fig = go.Figure()
    
    fig.add_trace(go.Bar(
        name='Seu Negócio',
        x=df_comparison['Métrica'],
        y=df_comparison['Seu Negócio'],
        marker_color='lightblue'
    ))
    
    fig.add_trace(go.Bar(
        name='Benchmark do Setor',
        x=df_comparison['Métrica'],
        y=df_comparison['Benchmark do Setor'],
        marker_color='orange'
    ))
    
    fig.update_layout(
        title='Comparação com Benchmarks do Setor',
        xaxis_title='Métricas',
        yaxis_title='Valores',
        barmode='group'
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Tabela de comparação detalhada
    st.subheader("📋 Detalhes da Comparação")
    
    for _, row in df_comparison.iterrows():
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.write(f"**{row['Métrica']}**")
        
        with col2:
            st.write(f"Seu: {row['Seu Negócio']}")
        
        with col3:
            st.write(f"Setor: {row['Benchmark do Setor']}")
        
        with col4:
            performance = row['Performance']
            if performance == 'above':
                st.success("✅ Acima")
            elif performance == 'below':
                st.error("❌ Abaixo")
            else:
                st.info("➖ Igual")
    
    # Pontos fortes e oportunidades
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("✅ Pontos Fortes Competitivos")
        strengths = competitive_data['competitive_strengths']
        
        if strengths:
            for strength in strengths:
                st.success(f"✓ {strength}")
        else:
            st.info("Trabalhe nas recomendações para desenvolver pontos fortes competitivos.")
    
    with col2:
        st.subheader("🎯 Oportunidades de Melhoria")
        opportunities = competitive_data['improvement_opportunities']
        
        if opportunities:
            for opportunity in opportunities:
                st.warning(f"⚠️ {opportunity}")
        else:
            st.success("🎉 Parabéns! Você está performando bem em todas as métricas!")
    
    # Recomendações estratégicas
    st.subheader("🎯 Recomendações Estratégicas")
    
    recommendations = competitive_data['recommendations']
    for i, rec in enumerate(recommendations, 1):
        st.write(f"{i}. {rec}")

def report_page():
    """Página de geração de relatórios em PDF."""
    st.header("📄 Geração de Relatório PDF")
    
    if not st.session_state.authenticated or not st.session_state.selected_location:
        st.warning("⚠️ Autentique-se e selecione um perfil primeiro!")
        return
    
    data = load_analysis_data()
    
    if not data:
        st.error("❌ Não foi possível carregar os dados para gerar o relatório.")
        return
    
    # Informações do relatório
    st.subheader("📋 Configurações do Relatório")
    
    col1, col2 = st.columns(2)
    
    with col1:
        business_name = st.text_input(
            "Nome do Negócio",
            value=data.get('location_info', {}).get('title', 'Meu Negócio'),
            help="Nome que aparecerá na capa do relatório"
        )
    
    with col2:
        report_filename = st.text_input(
            "Nome do Arquivo",
            value=f"relatorio_gmb_{datetime.now().strftime('%Y%m%d')}.pdf",
            help="Nome do arquivo PDF que será gerado"
        )
    
    # Prévia do conteúdo
    st.subheader("📊 Prévia do Conteúdo")
    
    with st.expander("📋 Seções que serão incluídas no relatório"):
        st.write("✅ **Capa** - Título e informações básicas")
        st.write("✅ **Sumário Executivo** - Visão geral dos principais indicadores")
        st.write("✅ **Análise de Saúde do Perfil** - Completude e otimização")
        st.write("✅ **Análise de Reputação** - Avaliações e sentimentos")
        st.write("✅ **Análise de Desempenho** - Métricas de visualizações e ações")
        st.write("✅ **Análise de Postagens** - Frequência e qualidade do conteúdo")
        st.write("✅ **Análise Competitiva** - Posicionamento no mercado")
        st.write("✅ **Recomendações Finais** - Ações prioritárias para melhoria")
    
    # Resumo dos dados
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        health_score = data.get('profile_health', {}).get('overall_score', 0)
        st.metric("🏥 Saúde do Perfil", f"{health_score}%")
    
    with col2:
        avg_rating = data.get('reputation', {}).get('summary', {}).get('average_rating', 0)
        st.metric("⭐ Nota Média", f"{avg_rating:.1f}/5.0")
    
    with col3:
        total_reviews = data.get('reputation', {}).get('summary', {}).get('total_reviews', 0)
        st.metric("📝 Avaliações", total_reviews)
    
    with col4:
        competitive_score = data.get('competitive', {}).get('ranking_score', {}).get('overall_score', 0)
        st.metric("🏆 Score Competitivo", f"{competitive_score:.1f}%")
    
    # Botão de geração
    st.subheader("🚀 Gerar Relatório")
    
    col1, col2 = st.columns([3, 1])
    
    with col1:
        st.info("💡 O relatório será gerado em formato PDF com todas as análises e gráficos. O processo pode levar alguns segundos.")
    
    with col2:
        if st.button("📄 Gerar PDF", type="primary", use_container_width=True):
            try:
                with st.spinner("Gerando relatório PDF..."):
                    # Cria o gerador de PDF
                    pdf_generator = PDFReportGenerator()
                    
                    # Define o caminho do arquivo
                    output_path = os.path.join("/home/ubuntu/gmb_report/reports", report_filename)
                    
                    # Garante que o diretório existe
                    os.makedirs(os.path.dirname(output_path), exist_ok=True)
                    
                    # Gera o relatório
                    generated_file = pdf_generator.generate_report(
                        analysis_data=data,
                        business_name=business_name,
                        output_path=output_path
                    )
                    
                    st.success("✅ Relatório gerado com sucesso!")
                    
                    # Botão de download
                    with open(generated_file, "rb") as pdf_file:
                        pdf_data = pdf_file.read()
                    
                    st.download_button(
                        label="⬇️ Baixar Relatório PDF",
                        data=pdf_data,
                        file_name=report_filename,
                        mime="application/pdf",
                        use_container_width=True
                    )
                    
                    # Informações do arquivo
                    file_size = len(pdf_data) / 1024  # KB
                    st.info(f"📁 Arquivo gerado: {report_filename} ({file_size:.1f} KB)")
                    
            except Exception as e:
                st.error(f"❌ Erro ao gerar o relatório: {str(e)}")
                st.write("Verifique se todos os dados foram carregados corretamente.")
    
    # Dicas para o relatório
    st.subheader("💡 Dicas para Usar o Relatório")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("**📈 Para Agências:**")
        st.write("• Use como relatório mensal para clientes")
        st.write("• Personalize com seu logo (em desenvolvimento)")
        st.write("• Destaque as melhorias alcançadas")
        st.write("• Use as recomendações como plano de ação")
    
    with col2:
        st.write("**🏢 Para Empresas:**")
        st.write("• Monitore o progresso mensalmente")
        st.write("• Compartilhe com a equipe de marketing")
        st.write("• Implemente as recomendações gradualmente")
        st.write("• Compare relatórios ao longo do tempo")
    
    # Histórico de relatórios (futuro)
    st.subheader("📚 Histórico de Relatórios")
    st.info("🚧 Em breve: Histórico de relatórios gerados e comparação temporal de métricas.")

def main():
    """Função principal da aplicação."""
    initialize_session_state()
    
    # Navegação
    current_page = sidebar_navigation()
    
    # Roteamento de páginas
    if current_page == "home":
        home_page()
    elif current_page == "auth":
        auth_page()
    elif current_page == "dashboard":
        dashboard_page()
    elif current_page == "health":
        health_page()
    elif current_page == "reputation":
        reputation_page()
    elif current_page == "performance":
        performance_page()
    elif current_page == "posts":
        posts_page()
    elif current_page == "competitive":
        competitive_page()
    elif current_page == "report":
        report_page()
    
    # Footer
    st.sidebar.markdown("---")
    st.sidebar.markdown("**GMB Report v1.0**")
    st.sidebar.markdown("Ferramenta gratuita para análise de Google Business Profile")

if __name__ == "__main__":
    main()

