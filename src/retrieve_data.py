from typing import Optional

import pandas as pd

from database import create_connection


def retrieve_data(
    product_code: Optional[int] = None,
    store_code: Optional[int] = None,
    date: Optional[list[str]] = None
) -> pd.DataFrame:
    connection = create_connection()

    query = """
        SELECT *
        FROM data_product_sales
        WHERE 1=1
    """

    params = []

    # Optei por construir os filtros dinamicamente
    # para permitir reutilização da função por outros times.
    if product_code is not None:
        query += " AND PRODUCT_CODE = %s"
        params.append(product_code)

    if store_code is not None:
        query += " AND STORE_CODE = %s"
        params.append(store_code)

    # O desafio solicita um intervalo de datas no formato:
    # ['2019-01-01', '2019-01-31']
    if date is not None:
        query += " AND DATE BETWEEN %s AND %s"
        params.extend([date[0], date[1]])

    df = pd.read_sql(
        sql=query,
        con=connection,
        params=params
    )

    connection.close()

    return df
