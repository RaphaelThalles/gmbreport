"""
Módulo principal para interação com a API do Google Business Profile.
"""

import requests
from datetime import datetime, timedelta
from google_auth import GoogleAuth

class GMBApi:
    def __init__(self):
        self.auth = GoogleAuth()
        self.service = None
        
    def initialize(self):
        """
        Inicializa a conexão com a API.
        """
        self.service = self.auth.get_service()
        return self.service is not None
    
    def get_accounts(self):
        """
        Obtém todas as contas disponíveis.
        """
        return self.auth.list_accounts()
    
    def get_locations(self, account_name):
        """
        Obtém todos os locais de uma conta.
        """
        return self.auth.list_locations(account_name)
    
    def get_location_info(self, location_name):
        """
        Obtém informações detalhadas de um local.
        """
        return self.auth.get_location_details(location_name)
    
    def get_reviews(self, location_name):
        """
        Obtém todas as avaliações de um local.
        
        Args:
            location_name (str): Nome do local
        
        Returns:
            list: Lista de avaliações
        """
        if not self.service:
            return []
        
        try:
            reviews = self.service.accounts().locations().reviews().list(
                parent=location_name
            ).execute()
            return reviews.get('reviews', [])
        except Exception as e:
            print(f"Erro ao obter avaliações: {e}")
            return []
    
    def get_posts(self, location_name):
        """
        Obtém todas as postagens de um local.
        
        Args:
            location_name (str): Nome do local
        
        Returns:
            list: Lista de postagens
        """
        if not self.service:
            return []
        
        try:
            posts = self.service.accounts().locations().localPosts().list(
                parent=location_name
            ).execute()
            return posts.get('localPosts', [])
        except Exception as e:
            print(f"Erro ao obter postagens: {e}")
            return []
    
    def get_performance_metrics(self, location_name, days=30):
        """
        Obtém métricas de desempenho de um local usando a Performance API.
        
        Args:
            location_name (str): Nome do local
            days (int): Número de dias para buscar métricas (padrão: 30)
        
        Returns:
            dict: Métricas de desempenho
        """
        # Nota: Esta é uma implementação simulada da Performance API
        # A API real requer endpoints específicos que podem não estar disponíveis na v4
        
        # Simulação de dados de performance para demonstração
        end_date = datetime.now()
        start_date = end_date - timedelta(days=days)
        
        # Em uma implementação real, você faria uma chamada para:
        # locations.fetchMultiDailyMetricsTimeSeries
        
        simulated_metrics = {
            'location_name': location_name,
            'date_range': {
                'start_date': start_date.strftime('%Y-%m-%d'),
                'end_date': end_date.strftime('%Y-%m-%d')
            },
            'metrics': {
                'QUERIES_DIRECT': self._generate_sample_data(days),
                'QUERIES_INDIRECT': self._generate_sample_data(days),
                'VIEWS_MAPS': self._generate_sample_data(days),
                'VIEWS_SEARCH': self._generate_sample_data(days),
                'ACTIONS_WEBSITE': self._generate_sample_data(days),
                'ACTIONS_PHONE': self._generate_sample_data(days),
                'ACTIONS_DRIVING_DIRECTIONS': self._generate_sample_data(days)
            }
        }
        
        return simulated_metrics
    
    def _generate_sample_data(self, days):
        """
        Gera dados de amostra para demonstração.
        """
        import random
        data = []
        base_date = datetime.now() - timedelta(days=days)
        
        for i in range(days):
            date = base_date + timedelta(days=i)
            value = random.randint(10, 100)
            data.append({
                'date': date.strftime('%Y-%m-%d'),
                'value': value
            })
        
        return data

