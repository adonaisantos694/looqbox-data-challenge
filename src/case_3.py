import os

import matplotlib.pyplot as plt
import pandas as pd

from database import create_connection


def run_query(query: str) -> pd.DataFrame:
    # Função simples para executar queries no banco
    # Mantém o código reutilizável sem complicação desnecessária
    connection = create_connection()

    df = pd.read_sql(query, connection)

    connection.close()

    return df


# ⚠️ IMPORTANTE:
# O nome da coluna de nota pode variar no banco (rating, avg_vote, imdb_score etc.)
# Ajuste aqui se necessário após rodar DESCRIBE IMDB_movies

query = """
SELECT
    genre,
    rating
FROM IMDB_movies
"""

movies_df = run_query(query)

# Removo dados nulos para evitar distorção na média dos gêneros
movies_df = movies_df.dropna(subset=["genre", "rating"])

# Alguns filmes possuem múltiplos gêneros separados por vírgula
# Para simplificar a análise, considerei apenas o primeiro gênero
movies_df["main_genre"] = (
    movies_df["genre"]
    .str.split(",")
    .str[0]
    .str.strip()
)

# Agrupo por gênero principal e calculo a média das avaliações
# Isso permite identificar quais gêneros têm melhor desempenho médio
genre_ratings = (
    movies_df
    .groupby("main_genre")["rating"]
    .mean()
    .sort_values(ascending=False)
    .head(10)
)

# Garante que a pasta de saída existe
os.makedirs("outputs", exist_ok=True)

plt.figure(figsize=(12, 6))

# Visualização em barras facilita comparação direta entre gêneros
genre_ratings.plot(kind="bar")

plt.title("Top 10 Genres by Average IMDB Rating")
plt.xlabel("Genre")
plt.ylabel("Average Rating")

plt.tight_layout()

# Salva gráfico para entrega do desafio
plt.savefig("outputs/imdb_genre_ratings.png")

plt.show()
