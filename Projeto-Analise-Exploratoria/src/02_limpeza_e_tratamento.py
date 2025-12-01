import pandas as pd
from utils import load_olist_data, merge_base

orders, items, prods = load_olist_data()
df = merge_base(orders, items, prods)

# 1 - Remover duplicatas
df = df.drop_duplicates()

# 2 - Tratamento de valores ausentes
df["product_category_name"].fillna("categoria_desconhecida", inplace=True)

# Datas → converter
date_cols = [
    "order_purchase_timestamp", 
    "order_approved_at", 
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

for col in date_cols:
    df[col] = pd.to_datetime(df[col], errors="coerce")

# 3 - Criar coluna atraso (entrega real > estimada)
df["atraso_entrega"] = (
    df["order_delivered_customer_date"] > df["order_estimated_delivery_date"]
)

# 4 - Criar coluna tempo_real_entrega
df["tempo_real_entrega"] = (
    df["order_delivered_customer_date"] - df["order_purchase_timestamp"]
).dt.days

# Remover entregas negativas
df = df[df["tempo_real_entrega"] >= 0]

# 5 - Outliers em preço/frete (Z-score)
from scipy import stats

for col in ["price", "freight_value"]:
    z = stats.zscore(df[col])
    df = df[(abs(z) < 3)]

df.to_csv("output/dataset_limpo.csv", index=False)
print("Dataset limpo salvo em output/dataset_limpo.csv")
