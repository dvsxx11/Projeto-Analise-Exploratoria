import pandas as pd
import numpy as np

def load_olist_data():
    orders = pd.read_csv("data/olist_orders_dataset.csv")
    items = pd.read_csv("data/olist_order_items_dataset.csv")
    prods = pd.read_csv("data/olist_products_dataset.csv")
    return orders, items, prods
def merge_base(orders, items, prods):
    df = items.merge(orders, on="order_id", how = "left") \
              . merge(prods, on="product_id", how = "left")
    return df