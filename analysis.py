import pandas as pd

df = pd.read_csv("food_orders.csv")

print("\nFirst 5 rows:")
print(df.head())

print("\nDataset Info:")
print(df.info())

print("\nAverage Price:")
print(df["Price"].mean())

print("\nMost Ordered Food:")
print(df["Food"].value_counts().head(1))

print("\nAverage Rating per Food:")
print(df.groupby("Food")["Rating"].mean())