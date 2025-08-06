# src/processor.py
from sqlalchemy.orm import Session
from . import database as db
from typing import List, Dict

def process_and_store_assets(session: Session, assets_data: List[Dict]):
    """
    Processa os dados da API e os armazena no banco de dados.
    - Atualiza criptomoedas existentes ou cria novas.
    - Insere um novo registro de métrica para cada criptomoeda.

    Args:
        session (Session): A sessão do SQLAlchemy para interagir com o BD.
        assets_data (List[Dict]): A lista de dados de ativos da API.
    """
    if not assets_data:
        print("Nenhum dado de ativo para processar.")
        return

    # Obtém o timestamp da coleta a partir do primeiro item (geralmente é o mesmo para o batch)
    # A API fornece em milissegundos, então dividimos por 1000.
    collection_timestamp = int(assets_data[0].get('timestamp', 0)) // 1000

    for asset_data in assets_data:
        try:
            # Tenta encontrar a criptomoeda no banco pelo seu ID
            cripto = session.query(db.Criptomoeda).filter(db.Criptomoeda.id == asset_data['id']).first()

            if cripto:
                # Se existe, atualiza os dados que podem mudar
                cripto.rank = int(asset_data['rank'])
                cripto.supply = float(asset_data['supply'])
            else:
                # Se não existe, cria um novo objeto Criptomoeda
                cripto = db.Criptomoeda(
                    id=asset_data['id'],
                    rank=int(asset_data['rank']),
                    symbol=asset_data['symbol'],
                    name=asset_data['name'],
                    supply=float(asset_data['supply'])
                )
                session.add(cripto) # Adiciona à sessão para ser inserido

            # Cria um novo registro de métrica histórica para este ativo
            nova_metrica = db.MetricaHistorica(
                cripto_id=asset_data['id'],
                timestamp=collection_timestamp,
                price_usd=float(asset_data['priceUsd']),
                market_cap_usd=float(asset_data['marketCapUsd']),
                volume_usd_24hr=float(asset_data['volumeUsd24Hr'])
            )
            session.add(nova_metrica)

        except (KeyError, TypeError, ValueError) as e:
            print(f"Erro ao processar o ativo {asset_data.get('id', 'desconhecido')}: {e}")
            continue # Pula para o próximo ativo em caso de erro

    try:
        session.commit() # Comita todas as mudanças de uma vez no final
        print(f"{len(assets_data)} ativos processados e salvos com sucesso.")
    except Exception as e:
        print(f"Erro ao comitar a sessão no banco de dados: {e}")
        session.rollback() # Desfaz as mudanças em caso de erro no commit