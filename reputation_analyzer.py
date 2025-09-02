"""
Módulo de Análise de Reputação.
Analisa avaliações, sentimentos e identifica padrões nas avaliações do Google Business Profile.
"""

import re
from datetime import datetime, timedelta
from collections import Counter

class ReputationAnalyzer:
    def __init__(self):
        self.positive_keywords = [
            'excelente', 'ótimo', 'maravilhoso', 'perfeito', 'incrível',
            'recomendo', 'adorei', 'fantástico', 'excepcional', 'top',
            'bom', 'boa', 'gostei', 'satisfeito', 'qualidade', 'rápido'
        ]
        
        self.negative_keywords = [
            'péssimo', 'horrível', 'terrível', 'ruim', 'decepcionante',
            'não recomendo', 'odiei', 'lixo', 'demora', 'demorado',
            'caro', 'problema', 'erro', 'falha', 'insatisfeito'
        ]
    
    def analyze_reputation(self, reviews_data):
        """
        Analisa a reputação geral baseada nas avaliações.
        
        Args:
            reviews_data (list): Lista de avaliações obtidas da API
        
        Returns:
            dict: Relatório completo de reputação
        """
        if not reviews_data:
            return self._empty_reputation_report()
        
        reputation_report = {
            'summary': self._calculate_summary_stats(reviews_data),
            'sentiment_analysis': self._analyze_sentiment(reviews_data),
            'trends': self._analyze_trends(reviews_data),
            'keywords': self._extract_keywords(reviews_data),
            'response_rate': self._calculate_response_rate(reviews_data),
            'recommendations': []
        }
        
        # Gera recomendações baseadas na análise
        reputation_report['recommendations'] = self._generate_recommendations(reputation_report)
        
        return reputation_report
    
    def _calculate_summary_stats(self, reviews):
        """
        Calcula estatísticas resumidas das avaliações.
        """
        if not reviews:
            return {}
        
        ratings = [review.get('starRating', 0) for review in reviews]
        total_reviews = len(reviews)
        
        # Distribuição por estrelas
        rating_distribution = Counter(ratings)
        
        # Estatísticas básicas
        average_rating = sum(ratings) / len(ratings) if ratings else 0
        
        return {
            'total_reviews': total_reviews,
            'average_rating': round(average_rating, 2),
            'rating_distribution': dict(rating_distribution),
            'five_star_percentage': (rating_distribution.get(5, 0) / total_reviews) * 100,
            'four_plus_percentage': ((rating_distribution.get(4, 0) + rating_distribution.get(5, 0)) / total_reviews) * 100
        }
    
    def _analyze_sentiment(self, reviews):
        """
        Analisa o sentimento das avaliações baseado em palavras-chave.
        """
        sentiments = {'positive': 0, 'negative': 0, 'neutral': 0}
        detailed_analysis = []
        
        for review in reviews:
            comment = review.get('comment', '').lower()
            rating = review.get('starRating', 0)
            
            # Análise baseada em rating
            if rating >= 4:
                base_sentiment = 'positive'
            elif rating <= 2:
                base_sentiment = 'negative'
            else:
                base_sentiment = 'neutral'
            
            # Análise baseada em palavras-chave
            positive_count = sum(1 for keyword in self.positive_keywords if keyword in comment)
            negative_count = sum(1 for keyword in self.negative_keywords if keyword in comment)
            
            # Determina sentimento final
            if positive_count > negative_count:
                final_sentiment = 'positive'
            elif negative_count > positive_count:
                final_sentiment = 'negative'
            else:
                final_sentiment = base_sentiment
            
            sentiments[final_sentiment] += 1
            
            detailed_analysis.append({
                'review_id': review.get('reviewId', ''),
                'sentiment': final_sentiment,
                'rating': rating,
                'positive_keywords_found': positive_count,
                'negative_keywords_found': negative_count
            })
        
        total = len(reviews)
        sentiment_percentages = {
            sentiment: (count / total) * 100 if total > 0 else 0
            for sentiment, count in sentiments.items()
        }
        
        return {
            'sentiment_counts': sentiments,
            'sentiment_percentages': sentiment_percentages,
            'detailed_analysis': detailed_analysis
        }
    
    def _analyze_trends(self, reviews):
        """
        Analisa tendências temporais nas avaliações.
        """
        if not reviews:
            return {}
        
        # Agrupa avaliações por mês
        monthly_data = {}
        
        for review in reviews:
            # Simula data de criação (em implementação real, usar createTime da API)
            create_time = review.get('createTime', datetime.now().isoformat())
            
            try:
                # Parse da data (formato pode variar)
                if isinstance(create_time, str):
                    date = datetime.fromisoformat(create_time.replace('Z', '+00:00'))
                else:
                    date = datetime.now()
                
                month_key = date.strftime('%Y-%m')
                
                if month_key not in monthly_data:
                    monthly_data[month_key] = {
                        'count': 0,
                        'total_rating': 0,
                        'ratings': []
                    }
                
                monthly_data[month_key]['count'] += 1
                monthly_data[month_key]['total_rating'] += review.get('starRating', 0)
                monthly_data[month_key]['ratings'].append(review.get('starRating', 0))
                
            except (ValueError, TypeError):
                # Se não conseguir fazer parse da data, ignora
                continue
        
        # Calcula médias mensais
        trends = {}
        for month, data in monthly_data.items():
            trends[month] = {
                'review_count': data['count'],
                'average_rating': data['total_rating'] / data['count'] if data['count'] > 0 else 0
            }
        
        return trends
    
    def _extract_keywords(self, reviews):
        """
        Extrai palavras-chave mais frequentes dos comentários.
        """
        all_words = []
        
        for review in reviews:
            comment = review.get('comment', '').lower()
            # Remove pontuação e divide em palavras
            words = re.findall(r'\b\w+\b', comment)
            # Filtra palavras muito curtas
            words = [word for word in words if len(word) > 3]
            all_words.extend(words)
        
        # Conta frequência das palavras
        word_freq = Counter(all_words)
        
        # Remove palavras muito comuns (stop words básicas)
        stop_words = {'para', 'com', 'uma', 'que', 'não', 'mais', 'muito', 'bem', 'foi', 'tem'}
        filtered_freq = {word: count for word, count in word_freq.items() if word not in stop_words}
        
        return dict(Counter(filtered_freq).most_common(20))
    
    def _calculate_response_rate(self, reviews):
        """
        Calcula a taxa de resposta do proprietário às avaliações.
        """
        total_reviews = len(reviews)
        reviews_with_response = sum(1 for review in reviews if review.get('reviewReply'))
        
        response_rate = (reviews_with_response / total_reviews) * 100 if total_reviews > 0 else 0
        
        return {
            'total_reviews': total_reviews,
            'reviews_with_response': reviews_with_response,
            'response_rate_percentage': round(response_rate, 2)
        }
    
    def _generate_recommendations(self, reputation_report):
        """
        Gera recomendações baseadas na análise de reputação.
        """
        recommendations = []
        
        summary = reputation_report['summary']
        sentiment = reputation_report['sentiment_analysis']
        response_rate = reputation_report['response_rate']
        
        # Recomendações baseadas na nota média
        if summary.get('average_rating', 0) < 4.0:
            recommendations.append("Foque em melhorar a qualidade do atendimento para aumentar a nota média")
        
        # Recomendações baseadas no sentimento
        if sentiment['sentiment_percentages'].get('negative', 0) > 20:
            recommendations.append("Identifique e resolva os problemas mencionados nas avaliações negativas")
        
        # Recomendações baseadas na taxa de resposta
        if response_rate['response_rate_percentage'] < 50:
            recommendations.append("Responda mais frequentemente às avaliações para mostrar engajamento")
        
        # Recomendações baseadas no volume de avaliações
        if summary.get('total_reviews', 0) < 20:
            recommendations.append("Incentive mais clientes a deixarem avaliações")
        
        return recommendations
    
    def _empty_reputation_report(self):
        """
        Retorna um relatório vazio quando não há avaliações.
        """
        return {
            'summary': {
                'total_reviews': 0,
                'average_rating': 0,
                'rating_distribution': {},
                'five_star_percentage': 0,
                'four_plus_percentage': 0
            },
            'sentiment_analysis': {
                'sentiment_counts': {'positive': 0, 'negative': 0, 'neutral': 0},
                'sentiment_percentages': {'positive': 0, 'negative': 0, 'neutral': 0}
            },
            'trends': {},
            'keywords': {},
            'response_rate': {
                'total_reviews': 0,
                'reviews_with_response': 0,
                'response_rate_percentage': 0
            },
            'recommendations': ['Incentive clientes a deixarem avaliações para começar a construir sua reputação online']
        }

