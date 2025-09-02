"""
Módulo de Análise de Postagens e Mídia.
Analisa a frequência e qualidade do conteúdo postado no Google Business Profile.
"""

from datetime import datetime, timedelta
from collections import Counter

class PostsAnalyzer:
    def __init__(self):
        self.post_types = {
            'STANDARD': 'Postagem padrão',
            'EVENT': 'Evento',
            'OFFER': 'Oferta/Promoção',
            'PRODUCT': 'Produto'
        }
    
    def analyze_posts(self, posts_data):
        """
        Analisa as postagens do perfil.
        
        Args:
            posts_data (list): Lista de postagens obtidas da API
        
        Returns:
            dict: Relatório completo de postagens
        """
        if not posts_data:
            return self._empty_posts_report()
        
        posts_report = {
            'summary': self._calculate_summary_stats(posts_data),
            'content_analysis': self._analyze_content(posts_data),
            'frequency_analysis': self._analyze_frequency(posts_data),
            'engagement_analysis': self._analyze_engagement(posts_data),
            'recommendations': []
        }
        
        # Gera recomendações baseadas na análise
        posts_report['recommendations'] = self._generate_recommendations(posts_report)
        
        return posts_report
    
    def _calculate_summary_stats(self, posts):
        """
        Calcula estatísticas resumidas das postagens.
        """
        total_posts = len(posts)
        
        # Contagem por tipo de postagem
        post_types = [post.get('topicType', 'STANDARD') for post in posts]
        type_distribution = Counter(post_types)
        
        # Postagens com mídia
        posts_with_media = sum(1 for post in posts if post.get('media', []))
        media_percentage = (posts_with_media / total_posts) * 100 if total_posts > 0 else 0
        
        # Postagens com call-to-action
        posts_with_cta = sum(1 for post in posts if post.get('callToAction'))
        cta_percentage = (posts_with_cta / total_posts) * 100 if total_posts > 0 else 0
        
        return {
            'total_posts': total_posts,
            'type_distribution': dict(type_distribution),
            'posts_with_media': posts_with_media,
            'media_percentage': round(media_percentage, 2),
            'posts_with_cta': posts_with_cta,
            'cta_percentage': round(cta_percentage, 2)
        }
    
    def _analyze_content(self, posts):
        """
        Analisa o conteúdo das postagens.
        """
        content_analysis = {
            'average_text_length': 0,
            'common_keywords': {},
            'media_types': {},
            'cta_types': {}
        }
        
        # Análise de texto
        text_lengths = []
        all_text = []
        
        for post in posts:
            summary = post.get('summary', '')
            text_lengths.append(len(summary))
            all_text.append(summary.lower())
        
        if text_lengths:
            content_analysis['average_text_length'] = round(sum(text_lengths) / len(text_lengths), 2)
        
        # Extração de palavras-chave
        if all_text:
            content_analysis['common_keywords'] = self._extract_keywords(' '.join(all_text))
        
        # Análise de mídia
        media_types = []
        for post in posts:
            media_list = post.get('media', [])
            for media in media_list:
                media_type = media.get('mediaFormat', 'UNKNOWN')
                media_types.append(media_type)
        
        content_analysis['media_types'] = dict(Counter(media_types))
        
        # Análise de call-to-action
        cta_types = []
        for post in posts:
            cta = post.get('callToAction', {})
            if cta:
                cta_type = cta.get('actionType', 'UNKNOWN')
                cta_types.append(cta_type)
        
        content_analysis['cta_types'] = dict(Counter(cta_types))
        
        return content_analysis
    
    def _analyze_frequency(self, posts):
        """
        Analisa a frequência de postagens ao longo do tempo.
        """
        # Agrupa postagens por mês
        monthly_posts = {}
        
        for post in posts:
            # Simula data de criação (em implementação real, usar createTime da API)
            create_time = post.get('createTime', datetime.now().isoformat())
            
            try:
                if isinstance(create_time, str):
                    date = datetime.fromisoformat(create_time.replace('Z', '+00:00'))
                else:
                    date = datetime.now()
                
                month_key = date.strftime('%Y-%m')
                
                if month_key not in monthly_posts:
                    monthly_posts[month_key] = 0
                
                monthly_posts[month_key] += 1
                
            except (ValueError, TypeError):
                continue
        
        # Calcula estatísticas de frequência
        if monthly_posts:
            monthly_counts = list(monthly_posts.values())
            average_monthly = sum(monthly_counts) / len(monthly_counts)
            
            # Identifica meses mais ativos
            most_active_month = max(monthly_posts, key=monthly_posts.get)
            
            frequency_analysis = {
                'monthly_distribution': monthly_posts,
                'average_monthly_posts': round(average_monthly, 2),
                'most_active_month': most_active_month,
                'posts_in_most_active_month': monthly_posts[most_active_month]
            }
        else:
            frequency_analysis = {
                'monthly_distribution': {},
                'average_monthly_posts': 0,
                'most_active_month': None,
                'posts_in_most_active_month': 0
            }
        
        return frequency_analysis
    
    def _analyze_engagement(self, posts):
        """
        Analisa o engajamento das postagens (se disponível).
        """
        # Nota: A API pode não fornecer métricas de engajamento diretamente
        # Esta é uma estrutura para quando esses dados estiverem disponíveis
        
        engagement_data = {
            'total_views': 0,
            'total_clicks': 0,
            'average_engagement_rate': 0,
            'top_performing_posts': []
        }
        
        # Em uma implementação real, você analisaria:
        # - Visualizações das postagens
        # - Cliques em call-to-action
        # - Interações (se disponível)
        
        return engagement_data
    
    def _extract_keywords(self, text):
        """
        Extrai palavras-chave mais frequentes do texto.
        """
        import re
        
        # Remove pontuação e divide em palavras
        words = re.findall(r'\b\w+\b', text.lower())
        
        # Filtra palavras muito curtas e stop words
        stop_words = {'de', 'da', 'do', 'para', 'com', 'uma', 'que', 'não', 'mais', 'muito', 'bem', 'foi', 'tem', 'são', 'sua', 'seu'}
        filtered_words = [word for word in words if len(word) > 3 and word not in stop_words]
        
        # Conta frequência
        word_freq = Counter(filtered_words)
        
        return dict(word_freq.most_common(10))
    
    def _generate_recommendations(self, posts_report):
        """
        Gera recomendações baseadas na análise de postagens.
        """
        recommendations = []
        
        summary = posts_report['summary']
        frequency = posts_report['frequency_analysis']
        content = posts_report['content_analysis']
        
        # Recomendações baseadas na quantidade de postagens
        if summary['total_posts'] < 10:
            recommendations.append("Aumente a frequência de postagens para manter o perfil ativo")
        
        # Recomendações baseadas na frequência
        if frequency['average_monthly_posts'] < 2:
            recommendations.append("Poste pelo menos 2-3 vezes por mês para manter engajamento")
        
        # Recomendações baseadas em mídia
        if summary['media_percentage'] < 50:
            recommendations.append("Adicione mais imagens e vídeos às suas postagens")
        
        # Recomendações baseadas em call-to-action
        if summary['cta_percentage'] < 30:
            recommendations.append("Use mais call-to-actions para incentivar ações dos clientes")
        
        # Recomendações baseadas no comprimento do texto
        if content['average_text_length'] < 50:
            recommendations.append("Escreva descrições mais detalhadas nas postagens")
        elif content['average_text_length'] > 200:
            recommendations.append("Considere textos mais concisos para melhor engajamento")
        
        # Recomendações baseadas na variedade de tipos
        type_count = len(summary['type_distribution'])
        if type_count < 2:
            recommendations.append("Varie os tipos de postagens (eventos, ofertas, produtos)")
        
        return recommendations
    
    def _empty_posts_report(self):
        """
        Retorna um relatório vazio quando não há postagens.
        """
        return {
            'summary': {
                'total_posts': 0,
                'type_distribution': {},
                'posts_with_media': 0,
                'media_percentage': 0,
                'posts_with_cta': 0,
                'cta_percentage': 0
            },
            'content_analysis': {
                'average_text_length': 0,
                'common_keywords': {},
                'media_types': {},
                'cta_types': {}
            },
            'frequency_analysis': {
                'monthly_distribution': {},
                'average_monthly_posts': 0,
                'most_active_month': None,
                'posts_in_most_active_month': 0
            },
            'engagement_analysis': {
                'total_views': 0,
                'total_clicks': 0,
                'average_engagement_rate': 0,
                'top_performing_posts': []
            },
            'recommendations': [
                'Comece a criar postagens regulares para manter seu perfil ativo',
                'Use imagens de alta qualidade em suas postagens',
                'Inclua call-to-actions para incentivar ações dos clientes'
            ]
        }

