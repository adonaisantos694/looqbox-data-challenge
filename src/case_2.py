import os
import matplotlib.pyplot as plt
import pandas as pd

from database import run_query


query_store = """
SELECT
    STORE_CODE,
    STORE_NAME,
    START_DATE,
    END_DATE,
    BUSINESS_NAME,
    BUSINESS_CODE
FROM data_store_cad
"""

query_sales = """
SELECT
    STORE_CODE,
    DATE,
    SALES_VALUE,
    SALES_QTY
FROM data_store_sales
WHERE DATE BETWEEN '2019-01-01' AND '2019-12-31'
"""


store_df = run_query(query_store)
sales_df = run_query(query_sales)

# Mantive o filtro em Python porque o desafio
# pede para utilizar as queries originais sem alteração.
sales_df['DATE'] = pd.to_datetime(sales_df['DATE'])

filtered_sales = sales_df[
    (sales_df['DATE'] >= '2019-10-01') &
    (sales_df['DATE'] <= '2019-12-31')
]

# Realizei o merge utilizando STORE_CODE
# porque ele representa a chave comum entre as tabelas.
final_df = filtered_sales.merge(
    store_df,
    on='STORE_CODE',
    how='left'
)

business_sales = (
    final_df.groupby('BUSINESS_NAME')['SALES_VALUE']
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(10, 6))

business_sales.plot(kind='bar')

plt.title('Total Sales by Business Area - Q4 2019')
plt.xlabel('Business Area')
plt.ylabel('Sales Value')

plt.tight_layout()

# Garante que a pasta existe antes de salvar
os.makedirs("outputs", exist_ok=True)

# Salva o gráfico no lugar correto
plt.savefig("outputs/business_sales_q4.png")

plt.show()
