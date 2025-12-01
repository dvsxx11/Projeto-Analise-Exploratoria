import pandas as pd
from sklearn.preprocessing import MinMaxScaler, StandardScaler
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

df = pd.read_csv("output/dataset_limpo.csv")

# Selecionar colunas úteis
num_cols = ["price", "freight_value", "volume_produto",
            "preco_por_volume", "tempo_processamento", 
            "ratio_frete_preco", "tempo_real_entrega"]

cat_cols = ["product_category_name"]

# Definir transformações
numerical_transformer = Pipeline(steps=[
    ("scaler", StandardScaler())
])

categorical_transformer = Pipeline(steps=[
    ("onehot", OneHotEncoder(handle_unknown="ignore"))
])

preprocess_pipeline = ColumnTransformer(
    transformers=[
        ("num", numerical_transformer, num_cols),
        ("cat", categorical_transformer, cat_cols)
    ]
)

# Aplicar pipeline
final_data = preprocess_pipeline.fit_transform(df)

print("Pipeline aplicado com sucesso!")
