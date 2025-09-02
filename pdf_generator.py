"""
Módulo de Geração de Relatórios em PDF.
Gera relatórios completos e personalizados dos dados de análise do Google Business Profile.
"""

from fpdf import FPDF
import matplotlib.pyplot as plt
import pandas as pd
import io
import base64
from datetime import datetime
import os

class PDFReportGenerator:
    def __init__(self):
        self.pdf = None
        self.temp_images = []
        
    def generate_report(self, analysis_data, business_name="Negócio", output_path="report.pdf"):
        """
        Gera um relatório completo em PDF com todos os dados de análise.
        
        Args:
            analysis_data (dict): Dados consolidados de análise
            business_name (str): Nome do negócio
            output_path (str): Caminho para salvar o PDF
        
        Returns:
            str: Caminho do arquivo PDF gerado
        """
        self.pdf = FPDF()
        self.pdf.set_auto_page_break(auto=True, margin=15)
        
        # Página de capa
        self._create_cover_page(business_name)
        
        # Sumário executivo
        self._create_executive_summary(analysis_data)
        
        # Análise de saúde do perfil
        self._create_health_analysis(analysis_data.get('profile_health', {}))
        
        # Análise de reputação
        self._create_reputation_analysis(analysis_data.get('reputation', {}))
        
        # Análise de desempenho
        self._create_performance_analysis(analysis_data.get('performance', {}))
        
        # Análise de postagens
        self._create_posts_analysis(analysis_data.get('posts', {}))
        
        # Análise competitiva
        self._create_competitive_analysis(analysis_data.get('competitive', {}))
        
        # Recomendações finais
        self._create_recommendations(analysis_data)
        
        # Salva o PDF
        self.pdf.output(output_path)
        
        # Limpa imagens temporárias
        self._cleanup_temp_images()
        
        return output_path
    
    def _create_cover_page(self, business_name):
        """Cria a página de capa do relatório."""
        self.pdf.add_page()
        
        # Título principal
        self.pdf.set_font('Arial', 'B', 24)
        self.pdf.cell(0, 30, '', ln=True)  # Espaço no topo
        self.pdf.cell(0, 20, 'GMB REPORT', ln=True, align='C')
        
        # Subtítulo
        self.pdf.set_font('Arial', '', 16)
        self.pdf.cell(0, 15, 'Relatório de Análise do Google Business Profile', ln=True, align='C')
        
        # Nome do negócio
        self.pdf.cell(0, 30, '', ln=True)  # Espaço
        self.pdf.set_font('Arial', 'B', 18)
        self.pdf.cell(0, 15, business_name, ln=True, align='C')
        
        # Data do relatório
        self.pdf.cell(0, 40, '', ln=True)  # Espaço
        self.pdf.set_font('Arial', '', 12)
        current_date = datetime.now().strftime('%d/%m/%Y')
        self.pdf.cell(0, 10, f'Relatório gerado em: {current_date}', ln=True, align='C')
        
        # Rodapé da capa
        self.pdf.cell(0, 60, '', ln=True)  # Espaço
        self.pdf.set_font('Arial', 'I', 10)
        self.pdf.cell(0, 10, 'Gerado por GMB Report - Ferramenta gratuita de análise', ln=True, align='C')
    
    def _create_executive_summary(self, analysis_data):
        """Cria o sumário executivo."""
        self.pdf.add_page()
        
        self.pdf.set_font('Arial', 'B', 16)
        self.pdf.cell(0, 15, 'SUMÁRIO EXECUTIVO', ln=True)
        
        self.pdf.set_font('Arial', '', 11)
        
        # Pontuação geral de saúde
        health_score = analysis_data.get('profile_health', {}).get('overall_score', 0)
        self.pdf.cell(0, 8, f'• Pontuação de Saúde do Perfil: {health_score}%', ln=True)
        
        # Reputação
        reputation = analysis_data.get('reputation', {}).get('summary', {})
        avg_rating = reputation.get('average_rating', 0)
        total_reviews = reputation.get('total_reviews', 0)
        self.pdf.cell(0, 8, f'• Nota Média: {avg_rating:.1f}/5.0 ({total_reviews} avaliações)', ln=True)
        
        # Score competitivo
        competitive_score = analysis_data.get('competitive', {}).get('ranking_score', {}).get('overall_score', 0)
        self.pdf.cell(0, 8, f'• Score Competitivo: {competitive_score:.1f}%', ln=True)
        
        # Postagens
        posts_total = analysis_data.get('posts', {}).get('summary', {}).get('total_posts', 0)
        self.pdf.cell(0, 8, f'• Total de Postagens: {posts_total}', ln=True)
        
        self.pdf.ln(10)
        
        # Status geral
        self.pdf.set_font('Arial', 'B', 12)
        self.pdf.cell(0, 8, 'STATUS GERAL:', ln=True)
        
        self.pdf.set_font('Arial', '', 11)
        if health_score >= 80 and avg_rating >= 4.0:
            status = "Excelente - Seu perfil está muito bem otimizado!"
        elif health_score >= 60 and avg_rating >= 3.5:
            status = "Bom - Há algumas oportunidades de melhoria."
        else:
            status = "Precisa de atenção - Várias melhorias são necessárias."
        
        self.pdf.cell(0, 8, status, ln=True)
    
    def _create_health_analysis(self, health_data):
        """Cria a seção de análise de saúde do perfil."""
        self.pdf.add_page()
        
        self.pdf.set_font('Arial', 'B', 16)
        self.pdf.cell(0, 15, 'ANÁLISE DE SAÚDE DO PERFIL', ln=True)
        
        if not health_data:
            self.pdf.set_font('Arial', '', 11)
            self.pdf.cell(0, 8, 'Dados de saúde do perfil não disponíveis.', ln=True)
            return
        
        # Pontuação geral
        self.pdf.set_font('Arial', 'B', 12)
        score = health_data.get('overall_score', 0)
        self.pdf.cell(0, 10, f'Pontuação Geral: {score}%', ln=True)
        
        # Pontuações por categoria
        self.pdf.set_font('Arial', 'B', 11)
        self.pdf.cell(0, 8, 'Pontuações por Categoria:', ln=True)
        
        self.pdf.set_font('Arial', '', 10)
        categories = health_data.get('category_scores', {})
        category_names = {
            'basic_info': 'Informações Básicas',
            'business_hours': 'Horário de Funcionamento',
            'attributes': 'Atributos',
            'photos': 'Fotos',
            'description': 'Descrição'
        }
        
        for category, score in categories.items():
            name = category_names.get(category, category)
            self.pdf.cell(0, 6, f'  • {name}: {score:.1f}%', ln=True)
        
        # Pontos fortes
        strengths = health_data.get('strengths', [])
        if strengths:
            self.pdf.ln(5)
            self.pdf.set_font('Arial', 'B', 11)
            self.pdf.cell(0, 8, 'Pontos Fortes:', ln=True)
            
            self.pdf.set_font('Arial', '', 10)
            for strength in strengths:
                self.pdf.cell(0, 6, f'  ✓ {strength}', ln=True)
        
        # Recomendações
        recommendations = health_data.get('recommendations', [])
        if recommendations:
            self.pdf.ln(5)
            self.pdf.set_font('Arial', 'B', 11)
            self.pdf.cell(0, 8, 'Recomendações:', ln=True)
            
            self.pdf.set_font('Arial', '', 10)
            for i, rec in enumerate(recommendations[:5], 1):  # Limita a 5 recomendações
                self.pdf.cell(0, 6, f'  {i}. {rec}', ln=True)
    
    def _create_reputation_analysis(self, reputation_data):
        """Cria a seção de análise de reputação."""
        self.pdf.add_page()
        
        self.pdf.set_font('Arial', 'B', 16)
        self.pdf.cell(0, 15, 'ANÁLISE DE REPUTAÇÃO', ln=True)
        
        if not reputation_data or not reputation_data.get('summary'):
            self.pdf.set_font('Arial', '', 11)
            self.pdf.cell(0, 8, 'Dados de reputação não disponíveis.', ln=True)
            return
        
        summary = reputation_data['summary']
        
        # Métricas principais
        self.pdf.set_font('Arial', 'B', 12)
        self.pdf.cell(0, 8, 'Métricas Principais:', ln=True)
        
        self.pdf.set_font('Arial', '', 11)
        self.pdf.cell(0, 6, f'• Nota Média: {summary["average_rating"]:.2f}/5.0', ln=True)
        self.pdf.cell(0, 6, f'• Total de Avaliações: {summary["total_reviews"]}', ln=True)
        self.pdf.cell(0, 6, f'• Avaliações 5 Estrelas: {summary["five_star_percentage"]:.1f}%', ln=True)
        
        # Taxa de resposta
        response_rate = reputation_data.get('response_rate', {}).get('response_rate_percentage', 0)
        self.pdf.cell(0, 6, f'• Taxa de Resposta: {response_rate:.1f}%', ln=True)
        
        # Distribuição de avaliações
        self.pdf.ln(5)
        self.pdf.set_font('Arial', 'B', 11)
        self.pdf.cell(0, 8, 'Distribuição de Avaliações:', ln=True)
        
        rating_dist = summary.get('rating_distribution', {})
        self.pdf.set_font('Arial', '', 10)
        for stars in sorted(rating_dist.keys(), reverse=True):
            count = rating_dist[stars]
            percentage = (count / summary['total_reviews']) * 100 if summary['total_reviews'] > 0 else 0
            self.pdf.cell(0, 6, f'  • {stars} estrela{"s" if stars != 1 else ""}: {count} ({percentage:.1f}%)', ln=True)
        
        # Análise de sentimento
        sentiment = reputation_data.get('sentiment_analysis', {}).get('sentiment_percentages', {})
        if any(sentiment.values()):
            self.pdf.ln(5)
            self.pdf.set_font('Arial', 'B', 11)
            self.pdf.cell(0, 8, 'Análise de Sentimento:', ln=True)
            
            self.pdf.set_font('Arial', '', 10)
            self.pdf.cell(0, 6, f'  • Positivo: {sentiment.get("positive", 0):.1f}%', ln=True)
            self.pdf.cell(0, 6, f'  • Neutro: {sentiment.get("neutral", 0):.1f}%', ln=True)
            self.pdf.cell(0, 6, f'  • Negativo: {sentiment.get("negative", 0):.1f}%', ln=True)
        
        # Palavras-chave
        keywords = reputation_data.get('keywords', {})
        if keywords:
            self.pdf.ln(5)
            self.pdf.set_font('Arial', 'B', 11)
            self.pdf.cell(0, 8, 'Palavras-chave Mais Frequentes:', ln=True)
            
            self.pdf.set_font('Arial', '', 10)
            top_keywords = list(keywords.items())[:5]
            for word, freq in top_keywords:
                self.pdf.cell(0, 6, f'  • {word}: {freq} menções', ln=True)
    
    def _create_performance_analysis(self, performance_data):
        """Cria a seção de análise de desempenho."""
        self.pdf.add_page()
        
        self.pdf.set_font('Arial', 'B', 16)
        self.pdf.cell(0, 15, 'ANÁLISE DE DESEMPENHO', ln=True)
        
        summary = performance_data.get('summary', {})
        
        if not summary:
            self.pdf.set_font('Arial', '', 11)
            self.pdf.cell(0, 8, 'Dados de desempenho não disponíveis.', ln=True)
            self.pdf.cell(0, 8, 'Isso pode acontecer se o perfil é muito novo ou não há dados suficientes.', ln=True)
            return
        
        # Métricas principais
        self.pdf.set_font('Arial', 'B', 12)
        self.pdf.cell(0, 8, 'Métricas dos Últimos 30 Dias:', ln=True)
        
        self.pdf.set_font('Arial', '', 10)
        for metric, values in summary.items():
            description = values['description']
            total = values['total']
            growth = values['growth_percentage']
            
            growth_text = f"({growth:+.1f}%)" if growth != 0 else ""
            self.pdf.cell(0, 6, f'• {description}: {total} {growth_text}', ln=True)
        
        # Taxas de conversão
        conversions = performance_data.get('conversion_rates', {})
        if conversions:
            self.pdf.ln(5)
            self.pdf.set_font('Arial', 'B', 11)
            self.pdf.cell(0, 8, 'Taxas de Conversão:', ln=True)
            
            conversion_names = {
                'views_to_actions': 'Visualizações → Ações',
                'views_to_website': 'Visualizações → Site',
                'views_to_phone': 'Visualizações → Telefone'
            }
            
            self.pdf.set_font('Arial', '', 10)
            for conv_type, conv_data in conversions.items():
                name = conversion_names.get(conv_type, conv_type)
                rate = conv_data['rate']
                self.pdf.cell(0, 6, f'• {name}: {rate}%', ln=True)
        
        # Insights
        insights = performance_data.get('insights', [])
        if insights:
            self.pdf.ln(5)
            self.pdf.set_font('Arial', 'B', 11)
            self.pdf.cell(0, 8, 'Insights:', ln=True)
            
            self.pdf.set_font('Arial', '', 10)
            for insight in insights:
                self.pdf.cell(0, 6, f'• {insight}', ln=True)
    
    def _create_posts_analysis(self, posts_data):
        """Cria a seção de análise de postagens."""
        self.pdf.add_page()
        
        self.pdf.set_font('Arial', 'B', 16)
        self.pdf.cell(0, 15, 'ANÁLISE DE POSTAGENS E MÍDIA', ln=True)
        
        summary = posts_data.get('summary', {})
        
        if summary.get('total_posts', 0) == 0:
            self.pdf.set_font('Arial', '', 11)
            self.pdf.cell(0, 8, 'Nenhuma postagem encontrada para este perfil.', ln=True)
            return
        
        # Resumo geral
        self.pdf.set_font('Arial', 'B', 12)
        self.pdf.cell(0, 8, 'Resumo Geral:', ln=True)
        
        self.pdf.set_font('Arial', '', 11)
        self.pdf.cell(0, 6, f'• Total de Postagens: {summary["total_posts"]}', ln=True)
        self.pdf.cell(0, 6, f'• Postagens com Mídia: {summary["media_percentage"]:.1f}%', ln=True)
        self.pdf.cell(0, 6, f'• Postagens com Call-to-Action: {summary["cta_percentage"]:.1f}%', ln=True)
        
        # Análise de conteúdo
        content = posts_data.get('content_analysis', {})
        avg_length = content.get('average_text_length', 0)
        self.pdf.cell(0, 6, f'• Tamanho Médio do Texto: {avg_length:.0f} caracteres', ln=True)
        
        # Distribuição por tipo
        type_dist = summary.get('type_distribution', {})
        if type_dist:
            self.pdf.ln(5)
            self.pdf.set_font('Arial', 'B', 11)
            self.pdf.cell(0, 8, 'Distribuição por Tipo:', ln=True)
            
            type_names = {
                'STANDARD': 'Padrão',
                'EVENT': 'Evento',
                'OFFER': 'Oferta',
                'PRODUCT': 'Produto'
            }
            
            self.pdf.set_font('Arial', '', 10)
            for post_type, count in type_dist.items():
                name = type_names.get(post_type, post_type)
                percentage = (count / summary['total_posts']) * 100
                self.pdf.cell(0, 6, f'• {name}: {count} ({percentage:.1f}%)', ln=True)
        
        # Frequência
        frequency = posts_data.get('frequency_analysis', {})
        avg_monthly = frequency.get('average_monthly_posts', 0)
        if avg_monthly > 0:
            self.pdf.ln(5)
            self.pdf.set_font('Arial', 'B', 11)
            self.pdf.cell(0, 8, f'Frequência: {avg_monthly:.1f} postagens por mês', ln=True)
        
        # Palavras-chave
        keywords = content.get('common_keywords', {})
        if keywords:
            self.pdf.ln(5)
            self.pdf.set_font('Arial', 'B', 11)
            self.pdf.cell(0, 8, 'Palavras-chave Mais Usadas:', ln=True)
            
            self.pdf.set_font('Arial', '', 10)
            top_keywords = list(keywords.items())[:5]
            for word, freq in top_keywords:
                self.pdf.cell(0, 6, f'• {word}: {freq} vezes', ln=True)
    
    def _create_competitive_analysis(self, competitive_data):
        """Cria a seção de análise competitiva."""
        self.pdf.add_page()
        
        self.pdf.set_font('Arial', 'B', 16)
        self.pdf.cell(0, 15, 'ANÁLISE COMPETITIVA', ln=True)
        
        if not competitive_data:
            self.pdf.set_font('Arial', '', 11)
            self.pdf.cell(0, 8, 'Dados de análise competitiva não disponíveis.', ln=True)
            return
        
        # Score de ranking
        ranking = competitive_data.get('ranking_score', {})
        overall_score = ranking.get('overall_score', 0)
        tier = ranking.get('ranking_tier', 'N/A')
        
        self.pdf.set_font('Arial', 'B', 12)
        self.pdf.cell(0, 8, f'Score Competitivo: {overall_score:.1f}%', ln=True)
        self.pdf.cell(0, 8, f'Tier de Ranking: {tier}', ln=True)
        
        # Pontuações por fator
        factor_scores = ranking.get('factor_scores', {})
        if factor_scores:
            self.pdf.ln(5)
            self.pdf.set_font('Arial', 'B', 11)
            self.pdf.cell(0, 8, 'Pontuações por Fator:', ln=True)
            
            factor_names = {
                'completeness': 'Completude do Perfil',
                'reputation': 'Reputação',
                'activity': 'Atividade',
                'engagement': 'Engajamento'
            }
            
            self.pdf.set_font('Arial', '', 10)
            for factor, score in factor_scores.items():
                name = factor_names.get(factor, factor)
                self.pdf.cell(0, 6, f'• {name}: {score:.1f}%', ln=True)
        
        # Comparação com benchmarks
        benchmark_comparison = competitive_data.get('benchmark_comparison', {})
        if benchmark_comparison:
            self.pdf.ln(5)
            self.pdf.set_font('Arial', 'B', 11)
            self.pdf.cell(0, 8, 'Comparação com Benchmarks do Setor:', ln=True)
            
            metric_names = {
                'rating': 'Nota Média',
                'review_count': 'Número de Avaliações',
                'profile_completeness': 'Completude do Perfil',
                'posting_activity': 'Atividade de Postagens'
            }
            
            self.pdf.set_font('Arial', '', 10)
            for metric, data in benchmark_comparison.items():
                name = metric_names.get(metric, metric)
                business_value = data['business_value']
                benchmark_value = data['benchmark_value']
                performance = data['performance']
                
                status = "✓" if performance == 'above' else "✗" if performance == 'below' else "="
                self.pdf.cell(0, 6, f'{status} {name}: {business_value} (setor: {benchmark_value})', ln=True)
        
        # Pontos fortes
        strengths = competitive_data.get('competitive_strengths', [])
        if strengths:
            self.pdf.ln(5)
            self.pdf.set_font('Arial', 'B', 11)
            self.pdf.cell(0, 8, 'Pontos Fortes Competitivos:', ln=True)
            
            self.pdf.set_font('Arial', '', 10)
            for strength in strengths:
                self.pdf.cell(0, 6, f'✓ {strength}', ln=True)
        
        # Oportunidades
        opportunities = competitive_data.get('improvement_opportunities', [])
        if opportunities:
            self.pdf.ln(5)
            self.pdf.set_font('Arial', 'B', 11)
            self.pdf.cell(0, 8, 'Oportunidades de Melhoria:', ln=True)
            
            self.pdf.set_font('Arial', '', 10)
            for opportunity in opportunities:
                self.pdf.cell(0, 6, f'• {opportunity}', ln=True)
    
    def _create_recommendations(self, analysis_data):
        """Cria a seção de recomendações finais."""
        self.pdf.add_page()
        
        self.pdf.set_font('Arial', 'B', 16)
        self.pdf.cell(0, 15, 'RECOMENDAÇÕES FINAIS', ln=True)
        
        # Coleta todas as recomendações
        all_recommendations = []
        
        # Recomendações de saúde do perfil
        health_recs = analysis_data.get('profile_health', {}).get('recommendations', [])
        all_recommendations.extend([(rec, 'Saúde do Perfil') for rec in health_recs])
        
        # Recomendações de reputação
        reputation_recs = analysis_data.get('reputation', {}).get('recommendations', [])
        all_recommendations.extend([(rec, 'Reputação') for rec in reputation_recs])
        
        # Recomendações de desempenho
        performance_recs = analysis_data.get('performance', {}).get('recommendations', [])
        all_recommendations.extend([(rec, 'Desempenho') for rec in performance_recs])
        
        # Recomendações de postagens
        posts_recs = analysis_data.get('posts', {}).get('recommendations', [])
        all_recommendations.extend([(rec, 'Postagens') for rec in posts_recs])
        
        # Recomendações competitivas
        competitive_recs = analysis_data.get('competitive', {}).get('recommendations', [])
        all_recommendations.extend([(rec, 'Competitividade') for rec in competitive_recs])
        
        # Remove duplicatas mantendo a categoria
        unique_recs = []
        seen_recs = set()
        for rec, category in all_recommendations:
            if rec not in seen_recs:
                unique_recs.append((rec, category))
                seen_recs.add(rec)
        
        # Prioriza as recomendações (máximo 15)
        priority_recs = unique_recs[:15]
        
        if priority_recs:
            self.pdf.set_font('Arial', '', 11)
            self.pdf.cell(0, 8, 'Baseado na análise completa do seu perfil, aqui estão as principais', ln=True)
            self.pdf.cell(0, 8, 'recomendações para melhorar sua presença no Google Business Profile:', ln=True)
            self.pdf.ln(5)
            
            for i, (rec, category) in enumerate(priority_recs, 1):
                self.pdf.set_font('Arial', 'B', 10)
                self.pdf.cell(0, 6, f'{i}. [{category}]', ln=True)
                
                self.pdf.set_font('Arial', '', 10)
                self.pdf.cell(0, 6, f'   {rec}', ln=True)
                self.pdf.ln(2)
        else:
            self.pdf.set_font('Arial', '', 11)
            self.pdf.cell(0, 8, 'Parabéns! Seu perfil está muito bem otimizado.', ln=True)
            self.pdf.cell(0, 8, 'Continue mantendo a qualidade do atendimento e a atividade regular.', ln=True)
        
        # Conclusão
        self.pdf.ln(10)
        self.pdf.set_font('Arial', 'B', 12)
        self.pdf.cell(0, 8, 'CONCLUSÃO', ln=True)
        
        self.pdf.set_font('Arial', '', 11)
        self.pdf.cell(0, 8, 'Este relatório fornece uma visão abrangente do seu perfil no Google Business', ln=True)
        self.pdf.cell(0, 8, 'Profile. Implemente as recomendações gradualmente e monitore os resultados', ln=True)
        self.pdf.cell(0, 8, 'regularmente para obter os melhores resultados.', ln=True)
        
        self.pdf.ln(10)
        self.pdf.set_font('Arial', 'I', 10)
        self.pdf.cell(0, 8, 'Relatório gerado por GMB Report - Ferramenta gratuita de análise', ln=True)
        self.pdf.cell(0, 8, 'Para mais informações, visite: github.com/seu-usuario/gmb-report', ln=True)
    
    def _cleanup_temp_images(self):
        """Remove imagens temporárias criadas durante a geração do relatório."""
        for image_path in self.temp_images:
            try:
                if os.path.exists(image_path):
                    os.remove(image_path)
            except Exception:
                pass  # Ignora erros de limpeza
        
        self.temp_images = []

