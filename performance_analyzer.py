"""
Módulo de Análise de Desempenho.
Analisa métricas de desempenho do Google Business Profile usando a Performance API.
"""

import pandas as pd
from datetime import datetime, timedelta

class PerformanceAnalyzer:
    def __init__(self):
        self.metric_descriptions = {
            'QUERIES_DIRECT': 'Buscas diretas pelo nome da empresa',
            'QUERIES_INDIRECT': 'Buscas por categoria (ex: "restaurante perto de mim")',
            'VIEWS_MAPS': 'Visualizações no Google Maps',
            'VIEWS_SEARCH': 'Visualizações na Pesquisa Google',
            'ACTIONS_WEBSITE': 'Cliques para o site',
            'ACTIONS_PHONE': 'Cliques para ligar',
            'ACTIONS_DRIVING_DIRECTIONS': 'Solicitações de rota'
        }
    
    def analyze_performance(self, performance_data):
        """
        Analisa as métricas de desempenho do perfil.
        
        Args:
            performance_data (dict): Dados de performance obtidos da API
        
        Returns:
            dict: Relatório completo de desempenho
        """
        if not performance_data or 'metrics' not in performance_data:
            return self._empty_performance_report()
        
        metrics = performance_data['metrics']
        
        performance_report = {
            'summary': self._calculate_summary_metrics(metrics),
            'trends': self._analyze_trends(metrics),
            'conversion_rates': self._calculate_conversion_rates(metrics),
            'insights': self._generate_insights(metrics),
            'recommendations': []
        }
        
        # Gera recomendações baseadas na análise
        performance_report['recommendations'] = self._generate_recommendations(performance_report)
        
        return performance_report
    
    def _calculate_summary_metrics(self, metrics):
        """
        Calcula métricas resumidas para o período analisado.
        """
        summary = {}
        
        for metric_name, metric_data in metrics.items():
            if not metric_data:
                continue
            
            # Calcula totais e médias
            values = [day['value'] for day in metric_data]
            total = sum(values)
            average = total / len(values) if values else 0
            
            # Calcula crescimento (comparando primeira e última semana)
            growth = self._calculate_growth(values)
            
            summary[metric_name] = {
                'total': total,
                'average_daily': round(average, 2),
                'growth_percentage': growth,
                'description': self.metric_descriptions.get(metric_name, metric_name)
            }
        
        return summary
    
    def _analyze_trends(self, metrics):
        """
        Analisa tendências temporais nas métricas.
        """
        trends = {}
        
        for metric_name, metric_data in metrics.items():
            if not metric_data:
                continue
            
            # Converte para DataFrame para análise mais fácil
            df = pd.DataFrame(metric_data)
            df['date'] = pd.to_datetime(df['date'])
            df = df.sort_values('date')
            
            # Calcula média móvel de 7 dias
            df['moving_average'] = df['value'].rolling(window=7, min_periods=1).mean()
            
            # Identifica tendência geral
            trend_direction = self._identify_trend_direction(df['value'].tolist())
            
            trends[metric_name] = {
                'trend_direction': trend_direction,
                'daily_data': df[['date', 'value', 'moving_average']].to_dict('records'),
                'peak_day': df.loc[df['value'].idxmax()]['date'].strftime('%Y-%m-%d') if not df.empty else None,
                'peak_value': int(df['value'].max()) if not df.empty else 0
            }
        
        return trends
    
    def _calculate_conversion_rates(self, metrics):
        """
        Calcula taxas de conversão entre diferentes métricas.
        """
        conversions = {}
        
        # Total de visualizações (Maps + Search)
        total_views = 0
        if 'VIEWS_MAPS' in metrics and 'VIEWS_SEARCH' in metrics:
            views_maps = sum(day['value'] for day in metrics['VIEWS_MAPS'])
            views_search = sum(day['value'] for day in metrics['VIEWS_SEARCH'])
            total_views = views_maps + views_search
        
        # Total de ações (Website + Phone + Directions)
        total_actions = 0
        action_metrics = ['ACTIONS_WEBSITE', 'ACTIONS_PHONE', 'ACTIONS_DRIVING_DIRECTIONS']
        for metric in action_metrics:
            if metric in metrics:
                total_actions += sum(day['value'] for day in metrics[metric])
        
        # Taxa de conversão geral (ações / visualizações)
        if total_views > 0:
            conversions['views_to_actions'] = {
                'rate': round((total_actions / total_views) * 100, 2),
                'total_views': total_views,
                'total_actions': total_actions
            }
        
        # Taxa de conversão para website
        if 'ACTIONS_WEBSITE' in metrics and total_views > 0:
            website_clicks = sum(day['value'] for day in metrics['ACTIONS_WEBSITE'])
            conversions['views_to_website'] = {
                'rate': round((website_clicks / total_views) * 100, 2),
                'clicks': website_clicks
            }
        
        # Taxa de conversão para telefone
        if 'ACTIONS_PHONE' in metrics and total_views > 0:
            phone_clicks = sum(day['value'] for day in metrics['ACTIONS_PHONE'])
            conversions['views_to_phone'] = {
                'rate': round((phone_clicks / total_views) * 100, 2),
                'clicks': phone_clicks
            }
        
        return conversions
    
    def _generate_insights(self, metrics):
        """
        Gera insights baseados nos padrões identificados.
        """
        insights = []
        
        # Análise de buscas diretas vs indiretas
        if 'QUERIES_DIRECT' in metrics and 'QUERIES_INDIRECT' in metrics:
            direct = sum(day['value'] for day in metrics['QUERIES_DIRECT'])
            indirect = sum(day['value'] for day in metrics['QUERIES_INDIRECT'])
            
            if direct > indirect:
                insights.append("Seu negócio tem forte reconhecimento de marca (mais buscas diretas)")
            else:
                insights.append("Há oportunidade de melhorar o reconhecimento da marca")
        
        # Análise de visualizações Maps vs Search
        if 'VIEWS_MAPS' in metrics and 'VIEWS_SEARCH' in metrics:
            maps_views = sum(day['value'] for day in metrics['VIEWS_MAPS'])
            search_views = sum(day['value'] for day in metrics['VIEWS_SEARCH'])
            
            if maps_views > search_views:
                insights.append("Seu negócio é mais descoberto através do Maps")
            else:
                insights.append("Seu negócio é mais descoberto através da Pesquisa Google")
        
        # Análise de ações mais populares
        action_totals = {}
        for action in ['ACTIONS_WEBSITE', 'ACTIONS_PHONE', 'ACTIONS_DRIVING_DIRECTIONS']:
            if action in metrics:
                action_totals[action] = sum(day['value'] for day in metrics[action])
        
        if action_totals:
            most_popular_action = max(action_totals, key=action_totals.get)
            action_names = {
                'ACTIONS_WEBSITE': 'visitas ao site',
                'ACTIONS_PHONE': 'ligações',
                'ACTIONS_DRIVING_DIRECTIONS': 'solicitações de rota'
            }
            insights.append(f"A ação mais popular dos clientes é: {action_names.get(most_popular_action, most_popular_action)}")
        
        return insights
    
    def _calculate_growth(self, values):
        """
        Calcula o crescimento percentual comparando primeira e última semana.
        """
        if len(values) < 14:  # Precisa de pelo menos 2 semanas
            return 0
        
        first_week = sum(values[:7])
        last_week = sum(values[-7:])
        
        if first_week == 0:
            return 100 if last_week > 0 else 0
        
        growth = ((last_week - first_week) / first_week) * 100
        return round(growth, 2)
    
    def _identify_trend_direction(self, values):
        """
        Identifica a direção geral da tendência.
        """
        if len(values) < 2:
            return 'stable'
        
        # Compara primeira e segunda metade dos dados
        mid_point = len(values) // 2
        first_half_avg = sum(values[:mid_point]) / mid_point
        second_half_avg = sum(values[mid_point:]) / (len(values) - mid_point)
        
        if second_half_avg > first_half_avg * 1.1:
            return 'increasing'
        elif second_half_avg < first_half_avg * 0.9:
            return 'decreasing'
        else:
            return 'stable'
    
    def _generate_recommendations(self, performance_report):
        """
        Gera recomendações baseadas na análise de desempenho.
        """
        recommendations = []
        
        summary = performance_report['summary']
        conversions = performance_report['conversion_rates']
        
        # Recomendações baseadas em conversões
        if 'views_to_actions' in conversions:
            conversion_rate = conversions['views_to_actions']['rate']
            if conversion_rate < 10:
                recommendations.append("Taxa de conversão baixa - otimize as informações do perfil para incentivar mais ações")
        
        # Recomendações baseadas em buscas
        if 'QUERIES_DIRECT' in summary and 'QUERIES_INDIRECT' in summary:
            direct_total = summary['QUERIES_DIRECT']['total']
            indirect_total = summary['QUERIES_INDIRECT']['total']
            
            if indirect_total > direct_total * 2:
                recommendations.append("Invista em marketing para aumentar o reconhecimento da marca")
        
        # Recomendações baseadas em ações
        if 'ACTIONS_WEBSITE' in summary:
            website_total = summary['ACTIONS_WEBSITE']['total']
            if website_total < 50:  # Threshold arbitrário
                recommendations.append("Promova mais o seu website nas informações do perfil")
        
        return recommendations
    
    def _empty_performance_report(self):
        """
        Retorna um relatório vazio quando não há dados de performance.
        """
        return {
            'summary': {},
            'trends': {},
            'conversion_rates': {},
            'insights': ['Dados de performance não disponíveis'],
            'recommendations': ['Configure o acesso à Performance API para obter métricas detalhadas']
        }

