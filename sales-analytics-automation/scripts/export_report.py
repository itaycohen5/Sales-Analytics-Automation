
import pandas as pd

df = pd.read_csv('../output/clean_sales_data.csv')

summary = df.groupby('product')['amount'].sum().reset_index()

summary.to_csv('../output/sales_summary.csv', index=False)

print("Summary exported.")
