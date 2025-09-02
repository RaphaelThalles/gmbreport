"""
Módulo de autenticação OAuth 2.0 para a API do Google Business Profile.
"""

import os
import pickle
from google.auth.transport.requests import Request
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

# Configurações de autenticação
SCOPES = ['https://www.googleapis.com/auth/business.manage']
CLIENT_SECRET_FILE = 'client_secret.json'
TOKEN_FILE = 'token.pickle'

class GoogleAuth:
    def __init__(self):
        self.creds = None
        self.service = None
        
    def authenticate(self):
        """
        Realiza a autenticação OAuth 2.0 com o Google.
        Retorna True se a autenticação for bem-sucedida, False caso contrário.
        """
        # Verifica se já existe um token salvo
        if os.path.exists(TOKEN_FILE):
            with open(TOKEN_FILE, 'rb') as token:
                self.creds = pickle.load(token)
        
        # Se não há credenciais válidas disponíveis, permite ao usuário fazer login
        if not self.creds or not self.creds.valid:
            if self.creds and self.creds.expired and self.creds.refresh_token:
                self.creds.refresh(Request())
            else:
                if not os.path.exists(CLIENT_SECRET_FILE):
                    print(f"Erro: Arquivo {CLIENT_SECRET_FILE} não encontrado.")
                    print("Por favor, baixe o arquivo de credenciais do Google Cloud Console.")
                    return False
                
                flow = InstalledAppFlow.from_client_secrets_file(
                    CLIENT_SECRET_FILE, SCOPES)
                self.creds = flow.run_local_server(port=0)
            
            # Salva as credenciais para a próxima execução
            with open(TOKEN_FILE, 'wb') as token:
                pickle.dump(self.creds, token)
        
        # Constrói o serviço da API
        self.service = build('mybusiness', 'v4', credentials=self.creds)
        return True
    
    def get_service(self):
        """
        Retorna o objeto de serviço da API do Google Business Profile.
        """
        if not self.service:
            if not self.authenticate():
                return None
        return self.service
    
    def list_accounts(self):
        """
        Lista todas as contas do Google Business Profile disponíveis.
        """
        if not self.service:
            if not self.authenticate():
                return []
        
        try:
            accounts = self.service.accounts().list().execute()
            return accounts.get('accounts', [])
        except Exception as e:
            print(f"Erro ao listar contas: {e}")
            return []
    
    def list_locations(self, account_name):
        """
        Lista todos os locais (perfis de negócio) de uma conta específica.
        
        Args:
            account_name (str): Nome da conta (ex: 'accounts/123456789')
        
        Returns:
            list: Lista de locais
        """
        if not self.service:
            if not self.authenticate():
                return []
        
        try:
            locations = self.service.accounts().locations().list(
                parent=account_name
            ).execute()
            return locations.get('locations', [])
        except Exception as e:
            print(f"Erro ao listar locais: {e}")
            return []
    
    def get_location_details(self, location_name):
        """
        Obtém detalhes completos de um local específico.
        
        Args:
            location_name (str): Nome do local (ex: 'accounts/123/locations/456')
        
        Returns:
            dict: Detalhes do local
        """
        if not self.service:
            if not self.authenticate():
                return {}
        
        try:
            location = self.service.accounts().locations().get(
                name=location_name
            ).execute()
            return location
        except Exception as e:
            print(f"Erro ao obter detalhes do local: {e}")
            return {}

