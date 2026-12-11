import pandas as pd
import os

df = pd.read_csv("data/silver/populacao_tratada.csv")

resumo = df.pivot(
    index="municipio",
    columns="faixa_etaria",
    values="populacao"
)

resumo["0 a 9 anos"] = (
    resumo["0 a 4 anos"] + resumo["5 a 9 anos"]
)

resumo["percentual_0_a_9"] = (
    resumo["0 a 9 anos"] / resumo["Total"] * 100
)

os.makedirs("data/gold", exist_ok=True)

resumo.to_csv(
    "data/gold/indicadores_municipais.csv",
    encoding="utf-8-sig"
)
print("\nValidação dos percentuais:")

print(
    (resumo["percentual_0_a_9"] > 0).all()
    and
    (resumo["percentual_0_a_9"] < 100).all()
)

print(resumo.to_string())
print("\nGold criada com sucesso!")

gold = resumo[[
    "Total",
    "0 a 9 anos",
    "percentual_0_a_9"
]]

gold = gold.rename(columns={
    "Total": "populacao_total",
    "0 a 9 anos": "populacao_0_a_9",
    "percentual_0_a_9": "percentual_0_a_9"
})


gold.to_csv(
    "data/gold/indicadores_municipais.csv",
    encoding="utf-8-sig"
)