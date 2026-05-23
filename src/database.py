import os

import pandas as pd
import pymysql
from dotenv import load_dotenv


load_dotenv()


def create_connection() -> pymysql.connections.Connection:
    connection = pymysql.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME"),
        port=int(os.getenv("DB_PORT"))
    )

    return connection


def run_query(query: str) -> pd.DataFrame:
    connection = create_connection()

    # Escolhi utilizar Pandas porque o volume
    # de dados do desafio é relativamente pequeno
    # e facilita a manipulação tabular.
    df = pd.read_sql(query, connection)

    connection.close()

    return df
