# src/database.py
from sqlalchemy import create_engine, Column, Integer, String, Float, BigInteger, ForeignKey
from sqlalchemy.orm import sessionmaker, relationship
from sqlalchemy.ext.declarative import declarative_base

from .config import DATABASE_URL


engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

class Criptomoeda(Base):
    __tablename__ = "criptomoedas"

    id = Column(String, primary_key=True, index=True)
    rank = Column(Integer)
    symbol = Column(String, unique=True, index=True)
    name = Column(String)
    supply = Column(Float(asdecimal=True))

    metricas = relationship("MetricaHistorica", back_populates="cripto")

class MetricaHistorica(Base):
    __tablename__ = "metricas_historicas"

    id = Column(Integer, primary_key=True, autoincrement=True)
    cripto_id = Column(String, ForeignKey("criptomoedas.id"))
    timestamp = Column(BigInteger)
    price_usd = Column(Float(asdecimal=True))
    market_cap_usd = Column(Float(asdecimal=True))
    volume_usd_24hr = Column(Float(asdecimal=True))

    cripto = relationship("Criptomoeda", back_populates="metricas")


def criar_banco_e_tabelas():
    """
    Cria o banco de dados e todas as tabelas definidas que herdam de Base.
    """
    Base.metadata.create_all(bind=engine)