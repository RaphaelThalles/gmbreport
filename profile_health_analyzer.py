"""
Módulo de Análise de Saúde do Perfil.
Avalia a completude e otimização das informações do perfil no Google Business Profile.
"""

class ProfileHealthAnalyzer:
    def __init__(self):
        self.required_fields = {
            'basic_info': [
                'locationName', 'primaryPhone', 'websiteUrl', 
                'primaryCategory', 'address'
            ],
            'business_hours': ['regularHours'],
            'attributes': ['attributes'],
            'photos': ['photos'],
            'description': ['profile', 'description']
        }
        
        self.scoring_weights = {
            'basic_info': 40,
            'business_hours': 20,
            'attributes': 15,
            'photos': 15,
            'description': 10
        }
    
    def analyze_profile_health(self, location_data):
        """
        Analisa a saúde geral do perfil baseado na completude dos dados.
        
        Args:
            location_data (dict): Dados do local obtidos da API
        
        Returns:
            dict: Relatório de saúde do perfil
        """
        health_report = {
            'overall_score': 0,
            'category_scores': {},
            'missing_fields': {},
            'recommendations': [],
            'strengths': []
        }
        
        total_score = 0
        
        for category, fields in self.required_fields.items():
            category_score, missing, recommendations = self._analyze_category(
                location_data, category, fields
            )
            
            health_report['category_scores'][category] = category_score
            health_report['missing_fields'][category] = missing
            
            # Adiciona recomendações específicas
            health_report['recommendations'].extend(recommendations)
            
            # Calcula pontuação ponderada
            weighted_score = (category_score / 100) * self.scoring_weights[category]
            total_score += weighted_score
        
        health_report['overall_score'] = round(total_score, 1)
        
        # Adiciona pontos fortes
        health_report['strengths'] = self._identify_strengths(location_data)
        
        return health_report
    
    def _analyze_category(self, location_data, category, fields):
        """
        Analisa uma categoria específica de campos.
        """
        total_fields = len(fields)
        completed_fields = 0
        missing_fields = []
        recommendations = []
        
        for field in fields:
            if self._field_exists_and_complete(location_data, field):
                completed_fields += 1
            else:
                missing_fields.append(field)
                recommendations.append(self._get_field_recommendation(field))
        
        score = (completed_fields / total_fields) * 100
        return score, missing_fields, recommendations
    
    def _field_exists_and_complete(self, data, field_path):
        """
        Verifica se um campo existe e está completo nos dados.
        """
        # Navega através de campos aninhados (ex: 'profile.description')
        current_data = data
        field_parts = field_path.split('.')
        
        try:
            for part in field_parts:
                if isinstance(current_data, dict) and part in current_data:
                    current_data = current_data[part]
                else:
                    return False
            
            # Verifica se o valor não está vazio
            if isinstance(current_data, str):
                return len(current_data.strip()) > 0
            elif isinstance(current_data, list):
                return len(current_data) > 0
            elif isinstance(current_data, dict):
                return len(current_data) > 0
            else:
                return current_data is not None
                
        except (KeyError, TypeError):
            return False
    
    def _get_field_recommendation(self, field):
        """
        Retorna recomendações específicas para campos ausentes.
        """
        recommendations_map = {
            'locationName': 'Adicione um nome claro e descritivo para seu negócio',
            'primaryPhone': 'Inclua um número de telefone principal para contato',
            'websiteUrl': 'Adicione o URL do seu site oficial',
            'primaryCategory': 'Selecione a categoria principal que melhor descreve seu negócio',
            'address': 'Complete o endereço completo do seu estabelecimento',
            'regularHours': 'Configure o horário de funcionamento regular',
            'attributes': 'Adicione atributos relevantes (ex: aceita cartão, Wi-Fi gratuito)',
            'photos': 'Adicione fotos de alta qualidade do seu negócio',
            'profile.description': 'Escreva uma descrição atrativa do seu negócio'
        }
        
        return recommendations_map.get(field, f'Complete o campo: {field}')
    
    def _identify_strengths(self, location_data):
        """
        Identifica pontos fortes do perfil.
        """
        strengths = []
        
        # Verifica fotos
        if self._field_exists_and_complete(location_data, 'photos'):
            photos = location_data.get('photos', [])
            if len(photos) >= 10:
                strengths.append('Excelente galeria de fotos (10+ imagens)')
            elif len(photos) >= 5:
                strengths.append('Boa quantidade de fotos')
        
        # Verifica descrição
        if self._field_exists_and_complete(location_data, 'profile.description'):
            description = location_data.get('profile', {}).get('description', '')
            if len(description) > 200:
                strengths.append('Descrição detalhada e informativa')
        
        # Verifica atributos
        if self._field_exists_and_complete(location_data, 'attributes'):
            attributes = location_data.get('attributes', [])
            if len(attributes) >= 5:
                strengths.append('Muitos atributos configurados')
        
        # Verifica horário de funcionamento
        if self._field_exists_and_complete(location_data, 'regularHours'):
            strengths.append('Horário de funcionamento configurado')
        
        return strengths
    
    def get_health_summary(self, health_report):
        """
        Gera um resumo textual da saúde do perfil.
        """
        score = health_report['overall_score']
        
        if score >= 90:
            status = "Excelente"
            message = "Seu perfil está muito bem otimizado!"
        elif score >= 75:
            status = "Bom"
            message = "Seu perfil está bem configurado, mas há espaço para melhorias."
        elif score >= 50:
            status = "Regular"
            message = "Seu perfil precisa de algumas melhorias importantes."
        else:
            status = "Precisa de Atenção"
            message = "Seu perfil precisa de melhorias significativas."
        
        return {
            'status': status,
            'message': message,
            'score': score
        }

