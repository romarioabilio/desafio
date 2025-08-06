# src/main.py
from . import api_client, processor, database

def run_pipeline():
    """
    Executa o pipeline completo:
    1. Cria o banco de dados e tabelas (se não existirem).
    2. Busca os dados da API.
    3. Processa e armazena os dados no banco de dados.
    """
    print("Iniciando pipeline de coleta de dados de criptomoedas...")

    # 1. Garantir que o BD e as tabelas existam
    print("Verificando e criando banco de dados e tabelas se necessário...")
    database.criar_banco_e_tabelas()
    print("Banco de dados pronto.")

    # 2. Coletar dados da API
    print("Buscando dados da API CoinCap para as 50 principais criptos...")
    assets = api_client.get_assets(limit=50) # Coletando o Top 50

    if not assets:
        print("Falha ao obter dados da API. Encerrando o pipeline.")
        return

    print(f"Sucesso! {len(assets)} ativos foram recebidos da API.")

    # 3. Processar e armazenar os dados
    print("Iniciando processamento e armazenamento dos dados...")
    session = database.SessionLocal()
    try:
        processor.process_and_store_assets(session, assets)
    finally:
        session.close() # Garante que a sessão seja fechada
        print("Processamento finalizado.")

    print("Pipeline executado com sucesso!")


if __name__ == "__main__":
    run_pipeline()