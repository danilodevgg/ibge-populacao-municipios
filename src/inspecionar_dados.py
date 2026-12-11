import json
import pandas as pd

with open(
    "data/bronze/populacao_censo_2022.json",
    "r",
    encoding="utf-8"
) as arquivos:
    dados = json.load(arquivos)

dados = dados[1:]

df = pd.json_normalize(dados)

tabela = df[["D1N", "D6N", "V"]]

print(tabela.to_string(index=False))

print("\nTodos os registros:")
print(df[["D1N", "D6N", "V"]].to_string(index=False))

print("\nValores únicos de idade:")
print(df["D6N"].unique())

print("\nValores únicos de município:")
print(df["D1N"].unique())