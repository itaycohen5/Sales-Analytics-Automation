
import pandas as pd

df = pd.read_csv('../data/sales_data.csv')

df = df.dropna()
df['amount'] = df['amount'].astype(float)

df.to_csv('../output/clean_sales_data.csv', index=False)

print("Data cleaned successfully.")
