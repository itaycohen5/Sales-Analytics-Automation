
import pandas as pd

df = pd.read_csv('../output/clean_sales_data.csv')

total_revenue = df['amount'].sum()
average_order = df['amount'].mean()
top_product = df.groupby('product')['amount'].sum().idxmax()

print(f"Total Revenue: {total_revenue}")
print(f"Average Order Value: {average_order}")
print(f"Top Product: {top_product}")
