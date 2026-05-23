# Looqbox Data Challenge — Python + SQL + Pandas

## 1. Visão Geral

Este projeto foi desenvolvido como parte do desafio técnico da Looqbox.

O objetivo é realizar consultas, análises e visualizações a partir de um banco de dados MySQL contendo informações de vendas, produtos, lojas e dados do IMDB.

A solução integra Python e SQL para extração e análise de dados, utilizando Pandas para manipulação e Matplotlib para visualização.

---

## 2. Tecnologias Utilizadas

- Python
- MySQL
- Pandas
- Matplotlib
- python-dotenv
- mysql-connector-python

---

## 3. Estrutura do Projeto

```text
Looqbox/
│
├── outputs/                # Gráficos gerados
│
├── src/
│   ├── database.py
│   ├── retrieve_data.py
│   ├── main.py
│   ├── case_2.py
│   └── case_3.py
│
├── challenge_queries.sql
├── requirements.txt
└── README.md

4. Como Executar o Projeto
4.1 Instalar dependências
pip install -r requirements.txt
4.2 Configurar variáveis de ambiente

Criar um arquivo .env na raiz do projeto:

DB_HOST=35.199.115.174
DB_USER=looqbox-challenge
DB_PASSWORD=looq-challenge
DB_NAME=looqbox_challenge
DB_PORT=3306
4.3 Executar os casos
Case 1 — Consulta dinâmica
python src/main.py
Case 2 — Análise de vendas por área de negócio
python src/case_2.py

Saída:

outputs/business_sales_q4.png
Case 3 — Análise de gêneros IMDB
python src/case_3.py

Saída:

outputs/imdb_genre_ratings.png
5. Descrição das Soluções
Case 1 — Consulta dinâmica

Foi criada uma função de consulta parametrizada permitindo filtrar dados por produto, loja e intervalo de datas.

A ideia foi facilitar reutilização da lógica de consulta sem necessidade de reescrever queries SQL.

Case 2 — Análise de vendas

Foram utilizadas queries SQL fornecidas no desafio sem modificações.

A filtragem temporal foi aplicada em Python para respeitar a regra de manter as queries originais.

Os dados foram agregados por área de negócio para análise comparativa do período.

Case 3 — Análise de gêneros IMDB

Foi realizada uma análise exploratória da base IMDB_movies com foco em identificar os gêneros com maior média de avaliação.

Para simplificar a análise:

registros nulos foram removidos
apenas o primeiro gênero foi considerado em casos de múltiplos gêneros

O resultado foi visualizado em gráfico de barras com os 10 gêneros principais.

6. Decisões Técnicas

Algumas decisões foram tomadas para manter a solução simples e direta:

uso de Pandas para análise em memória
centralização da conexão com banco de dados
priorização de clareza em vez de abstrações complexas
separação do código por responsabilidade
7. Uso de IA

Ferramentas de IA foram utilizadas de forma pontual para:

revisão de sintaxe
sugestões de organização de código
apoio na estruturação deste README

As decisões de lógica, SQL e tratamento de dados foram feitas manualmente durante o desenvolvimento.

8. Considerações Finais

O projeto demonstra integração entre SQL e Python para análise de dados de forma simples e funcional.

A estrutura foi pensada para facilitar leitura, execução e manutenção, mantendo o foco no objetivo do desafio.

9. Observação Final

O projeto foi desenvolvido em um curto período de tempo, com foco em atender os requisitos propostos de forma objetiva e funcional.