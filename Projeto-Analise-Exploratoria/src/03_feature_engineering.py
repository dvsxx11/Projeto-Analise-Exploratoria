import pandas as pd

df = pd.read_csv("output/dataset_limpo.csv")

# 1 — Tamanho do produto (largura × altura × comprimento)
df["volume_produto"] = (
    df["product_length_cm"] *
    df["product_height_cm"] *
    df["product_width_cm"]
)

# 2 — Preço por cm³
df["preco_por_volume"] = df["price"] / (df["volume_produto"] + 1)

# 3 — Tempo até postagem (aprovação → entrega ao transportador)
df["tempo_processamento"] = (
    pd.to_datetime(df["order_delivered_carrier_date"]) -
    pd.to_datetime(df["order_approved_at"])
).dt.days

# 4 — Índice Frete/Preço (frete caro)
df["ratio_frete_preco"] = df["freight_value"] / df["price"]

df.to_csv("output/dataset_limpo.csv", index=False)
print("Novos atributos adicionados!")
