# src/export_to_csv.py
import sqlite3
import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, 'crypto_data.db')
CSV_PATH = os.path.join(BASE_DIR, 'crypto_export.csv')

def export_data_to_csv():
    """
    Conecta ao banco de dados SQLite, une as tabelas e exporta para um arquivo CSV.
    """
    print(f"Conectando ao banco de dados em: {DB_PATH}")

    try:
        # Conecta ao banco de dados SQLite
        conn = sqlite3.connect(DB_PATH)

        query = """
        SELECT 
            c.id,
            c.rank,
            c.symbol,
            c.name,
            c.supply,
            m.price_usd,
            m.market_cap_usd,
            m.volume_usd_24hr,
            datetime(m.timestamp, 'unixepoch') as last_updated_utc
        FROM 
            criptomoedas c
        JOIN 
            (SELECT cripto_id, MAX(timestamp) as max_timestamp 
             FROM metricas_historicas 
             GROUP BY cripto_id) as latest_m
        ON 
            c.id = latest_m.cripto_id
        JOIN
            metricas_historicas m
        ON
            m.cripto_id = latest_m.cripto_id AND m.timestamp = latest_m.max_timestamp;
        """

        print("Executando query para extrair e unir os dados...")
        # Usa o Pandas para ler o resultado da query diretamente em um DataFrame
        df = pd.read_sql_query(query, conn)

        # Fecha a conexão com o banco
        conn.close()

        # Salva o DataFrame em um arquivo CSV
        df.to_csv(CSV_PATH, index=False, encoding='utf-8')

        print("-" * 50)
        print(f"SUCESSO! {len(df)} registros exportados para o arquivo:")
        print(CSV_PATH)
        print("-" * 50)

    except Exception as e:
        print(f"Ocorreu um erro: {e}")

if __name__ == '__main__':
    export_data_to_csv()