import os
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine
from urllib.parse import quote_plus
from pathlib import Path
caminho = Path(__file__).resolve().parent / "dados.env"
print("Existe?", caminho.exists())
print("Tamanho:", caminho.stat().st_size)
print("Primeiros bytes:", caminho.read_bytes()[:20])

load_dotenv(caminho)

user = os.getenv("DB_USER")
senha = quote_plus(os.getenv("DB_PASSWORD"))
host = os.getenv("DB_HOST")
porta = os.getenv("DB_PORT")
banco = os.getenv("DB_NAME")

engine = create_engine(
    f"mysql+pymysql://{user}:{senha}@{host}:{porta}/{banco}?charset=utf8mb4"
)

df = pd.read_csv("data/gold/indicadores_municipais.csv") 

df.to_sql(
    "indicadores_municipais",
    con=engine,
    if_exists="replace",   # "append" para adicionar linhas sem apagar a tabela
    index=False,
    chunksize=1000,
)
print(f"{len(df)} linhas carregadas.")