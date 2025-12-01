import pandas as pd
from utils import load_olist_data, merge_base

orders, items, prods = load_olist_data()

print("\n--- VISÃO GERAL ---\n")
print("Orders:", orders.shape)
print("Items:", items.shape)
print("Products:", prods.shape)

df = merge_base(orders, items, prods)

print("\nDF Final:", df.shape)
print(df.head())
print(df.info())
