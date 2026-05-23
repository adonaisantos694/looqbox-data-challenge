from retrieve_data import retrieve_data


df = retrieve_data(
    product_code=18,
    store_code=1,
    date=['2019-01-01', '2019-01-10']
)

print(df.head())
