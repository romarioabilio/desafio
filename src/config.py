# src/config.py
import os
from dotenv import load_dotenv


load_dotenv()

# URL do banco de dados a partir das variáveis de ambiente
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./default_crypto.db")

# Chave da API CoinCap
COINCAP_API_KEY = os.getenv("COINCAP_API_KEY")