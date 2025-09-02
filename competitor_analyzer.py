"""
Módulo de Análise de Concorrentes e Ranking.
Versão simplificada que fornece insights sobre posicionamento competitivo.
"""

class CompetitorAnalyzer:
    def __init__(self):
        self.ranking_factors = [
            'completeness_score',
            'review_count',
            'average_rating',
            'response_rate',
            'post_frequency'
        ]
    
    def analyze_competitive_position(self, business_data, industry_benchmarks=None):
        """
        Analisa a posição competitiva do negócio.
        
        Args:
            business_data (dict): Dados consolidados do negócio
            industry_benchmarks (dict): Benchmarks da indústria (opcional)
        
        Returns:
            dict: Relatório de análise competitiva
        """
        if not industry_benchmarks:
            industry_benchmarks = self._get_default_benchmarks()
        
        competitive_report = {
            'ranking_score': self._calculate_ranking_score(business_data),
            'benchmark_comparison': self._compare_with_benchmarks(business_data, industry_benchmarks),
            'competitive_strengths': self._identify_strengths(business_data, industry_benchmarks),
            'improvement_opportunities': self._identify_opportunities(business_data, industry_benchmarks),
            'recommendations': []
        }
        
        # Gera recomendações baseadas na análise
        competitive_report['recommendations'] = self._generate_recommendations(competitive_report)
        
        return competitive_report
    
    def _calculate_ranking_score(self, business_data):
        """
        Calcula uma pontuação geral de ranking baseada em fatores-chave.
        """
        scores = {}
        
        # Pontuação de completude do perfil
        health_score = business_data.get('profile_health', {}).get('overall_score', 0)
        scores['completeness'] = health_score
        
        # Pontuação de reputação
        reputation = business_data.get('reputation', {})
        avg_rating = reputation.get('summary', {}).get('average_rating', 0)
        review_count = reputation.get('summary', {}).get('total_reviews', 0)
        
        # Normaliza a pontuação de avaliações (0-100)
        rating_score = (avg_rating / 5) * 100 if avg_rating > 0 else 0
        review_score = min(review_count * 2, 100)  # Máximo 50 avaliações = 100 pontos
        
        scores['reputation'] = (rating_score + review_score) / 2
        
        # Pontuação de atividade (postagens)
        posts = business_data.get('posts', {})
        post_count = posts.get('summary', {}).get('total_posts', 0)
        post_score = min(post_count * 5, 100)  # Máximo 20 posts = 100 pontos
        
        scores['activity'] = post_score
        
        # Pontuação de engajamento (baseada em taxa de resposta)
        response_rate = reputation.get('response_rate', {}).get('response_rate_percentage', 0)
        scores['engagement'] = response_rate
        
        # Calcula pontuação geral ponderada
        weights = {
            'completeness': 0.3,
            'reputation': 0.4,
            'activity': 0.2,
            'engagement': 0.1
        }
        
        overall_score = sum(scores[factor] * weights[factor] for factor in scores)
        
        return {
            'overall_score': round(overall_score, 2),
            'factor_scores': scores,
            'ranking_tier': self._get_ranking_tier(overall_score)
        }
    
    def _compare_with_benchmarks(self, business_data, benchmarks):
        """
        Compara métricas do negócio com benchmarks da indústria.
        """
        comparison = {}
        
        # Compara nota média
        business_rating = business_data.get('reputation', {}).get('summary', {}).get('average_rating', 0)
        benchmark_rating = benchmarks.get('average_rating', 4.0)
        
        comparison['rating'] = {
            'business_value': business_rating,
            'benchmark_value': benchmark_rating,
            'performance': 'above' if business_rating > benchmark_rating else 'below' if business_rating < benchmark_rating else 'equal'
        }
        
        # Compara número de avaliações
        business_reviews = business_data.get('reputation', {}).get('summary', {}).get('total_reviews', 0)
        benchmark_reviews = benchmarks.get('review_count', 25)
        
        comparison['review_count'] = {
            'business_value': business_reviews,
            'benchmark_value': benchmark_reviews,
            'performance': 'above' if business_reviews > benchmark_reviews else 'below' if business_reviews < benchmark_reviews else 'equal'
        }
        
        # Compara completude do perfil
        business_completeness = business_data.get('profile_health', {}).get('overall_score', 0)
        benchmark_completeness = benchmarks.get('profile_completeness', 75)
        
        comparison['profile_completeness'] = {
            'business_value': business_completeness,
            'benchmark_value': benchmark_completeness,
            'performance': 'above' if business_completeness > benchmark_completeness else 'below' if business_completeness < benchmark_completeness else 'equal'
        }
        
        # Compara atividade de postagens
        business_posts = business_data.get('posts', {}).get('summary', {}).get('total_posts', 0)
        benchmark_posts = benchmarks.get('monthly_posts', 4) * 3  # Assume 3 meses de dados
        
        comparison['posting_activity'] = {
            'business_value': business_posts,
            'benchmark_value': benchmark_posts,
            'performance': 'above' if business_posts > benchmark_posts else 'below' if business_posts < benchmark_posts else 'equal'
        }
        
        return comparison
    
    def _identify_strengths(self, business_data, benchmarks):
        """
        Identifica pontos fortes competitivos.
        """
        strengths = []
        comparison = self._compare_with_benchmarks(business_data, benchmarks)
        
        for metric, data in comparison.items():
            if data['performance'] == 'above':
                metric_names = {
                    'rating': 'Nota média das avaliações',
                    'review_count': 'Número de avaliações',
                    'profile_completeness': 'Completude do perfil',
                    'posting_activity': 'Atividade de postagens'
                }
                strengths.append(f"{metric_names.get(metric, metric)} acima da média do setor")
        
        return strengths
    
    def _identify_opportunities(self, business_data, benchmarks):
        """
        Identifica oportunidades de melhoria.
        """
        opportunities = []
        comparison = self._compare_with_benchmarks(business_data, benchmarks)
        
        for metric, data in comparison.items():
            if data['performance'] == 'below':
                metric_names = {
                    'rating': 'Melhorar a qualidade do atendimento para aumentar a nota média',
                    'review_count': 'Incentivar mais clientes a deixarem avaliações',
                    'profile_completeness': 'Completar informações faltantes no perfil',
                    'posting_activity': 'Aumentar a frequência de postagens'
                }
                opportunities.append(metric_names.get(metric, f"Melhorar {metric}"))
        
        return opportunities
    
    def _get_ranking_tier(self, score):
        """
        Determina o tier de ranking baseado na pontuação.
        """
        if score >= 90:
            return 'Elite'
        elif score >= 75:
            return 'Forte'
        elif score >= 60:
            return 'Competitivo'
        elif score >= 40:
            return 'Em Desenvolvimento'
        else:
            return 'Precisa de Atenção'
    
    def _get_default_benchmarks(self):
        """
        Retorna benchmarks padrão da indústria.
        """
        return {
            'average_rating': 4.2,
            'review_count': 25,
            'profile_completeness': 75,
            'monthly_posts': 4,
            'response_rate': 60
        }
    
    def _generate_recommendations(self, competitive_report):
        """
        Gera recomendações baseadas na análise competitiva.
        """
        recommendations = []
        
        ranking_score = competitive_report['ranking_score']['overall_score']
        opportunities = competitive_report['improvement_opportunities']
        
        # Recomendações baseadas no tier de ranking
        if ranking_score < 60:
            recommendations.append("Foque primeiro em completar as informações básicas do perfil")
            recommendations.append("Implemente uma estratégia para obter mais avaliações")
        elif ranking_score < 75:
            recommendations.append("Aumente a frequência de postagens para manter engajamento")
            recommendations.append("Responda mais ativamente às avaliações dos clientes")
        else:
            recommendations.append("Mantenha a consistência na qualidade do atendimento")
            recommendations.append("Explore estratégias avançadas de marketing local")
        
        # Adiciona oportunidades específicas
        recommendations.extend(opportunities[:3])  # Limita a 3 oportunidades principais
        
        return recommendations

