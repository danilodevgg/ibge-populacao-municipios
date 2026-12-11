import json
import os
import pandas as pd

with open(
    "data/bronze/populacao_censo_2022.json",
    "r",
    encoding="utf-8"
) as arquivo:
    dados = json.load(arquivo)

dados = dados[1:]

df = pd.json_normalize(dados)

df = df[["D1N", "D6N", "V"]]

df = df.rename(columns={
    "D1N": "municipio",
    "D6N": "faixa_etaria",
    "V": "populacao"
})

df["municipio"] = df["municipio"].str.strip()
df["faixa_etaria"] = df["faixa_etaria"].str.strip()

df["populacao"] = pd.to_numeric(
    df["populacao"],
    errors="coerce"
)

print("Valores ausentes:")
print(df.isnull().sum())

print("\nDuplicatas:")
print(df.duplicated(
    subset=["municipio", "faixa_etaria"]
).sum())

resumo = df.pivot(
    index="municipio",
    columns="faixa_etaria",
    values="populacao"
)

resumo["0 a 9 anos"] = (
    resumo["0 a 4 anos"] + resumo["5 a 9 anos"]
)

resumo["validacao"] = (
    resumo["0 a 9 anos"] <= resumo["Total"]
)

print("\nValidação populacional:")
print(resumo.to_string())

print(
    "\nTodos os municípios passaram?",
    resumo["validacao"].all()
)

os.makedirs("data/silver", exist_ok=True)

df.to_csv(
    "data/silver/populacao_tratada.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nTransformação concluída!")
print(df.to_string(index=False))


