# src/api_client.py
import requests
from typing import List, Dict, Optional
from .config import COINCAP_API_KEY

API_BASE_URL = "https://rest.coincap.io/v3"

def get_assets(limit: int = 50) -> Optional[List[Dict]]:
    """
    Busca uma lista de ativos (criptomoedas) da API CoinCap v3 usando autenticação.
    """
    if not COINCAP_API_KEY:
        print("Erro: A chave da API (COINCAP_API_KEY) não foi encontrada no arquivo .env")
        return None

    try:
        endpoint = "assets"
        url = f"{API_BASE_URL}/{endpoint}"
        
        params = {'limit': limit}
        
        headers = {
            'Authorization': f'Bearer {COINCAP_API_KEY}'
        }

        response = requests.get(url, headers=headers, params=params, timeout=10)
        
        response.raise_for_status()

        data = response.json()
        return data.get('data', [])

    except requests.exceptions.HTTPError as http_err:
        if http_err.response.status_code in [401, 403]:
            print(f"Erro de autenticação ({http_err.response.status_code}). Verifique se sua COINCAP_API_KEY está correta.")
        else:
            print(f"Erro HTTP ao conectar com a API CoinCap: {http_err}")
        return None
    except requests.exceptions.RequestException as e:
        print(f"Erro de conexão com a API CoinCap: {e}")
        return None