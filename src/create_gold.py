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

resumo["populacao_10+"] = (
    resumo["Total"] - resumo["0 a 9 anos"]
)

resumo["participacao_populacao_regional"] = (
    (resumo["Total"] / resumo["Total"].sum()) * 100
)

os.makedirs("data/gold", exist_ok=True)

print("\nValidação dos percentuais:")

print(
    (resumo["percentual_0_a_9"] > 0).all()
    and
    (resumo["percentual_0_a_9"] < 100).all()
)


def classificar(percentual):
    if percentual > 14:
        return "Alta"
    elif percentual >= 13:
        return "Média"
    else:
        return "Baixa"


resumo["classificacao"] = resumo["percentual_0_a_9"].apply(classificar)

print(resumo.to_string())
print("\nGold criada com sucesso!")

gold = resumo[[
    "Total",
    "0 a 9 anos",
    "percentual_0_a_9",
    "populacao_10+",
    "participacao_populacao_regional",
    "classificacao"
]]

gold = gold.rename(columns={
    "Total": "populacao_total",
    "0 a 9 anos": "populacao_0_a_9",
    "percentual_0_a_9": "percentual_0_a_9",
    "populacao_10+": "populacao_10_mais",
    "participacao_populacao_regional": "participacao_populacao_regional"
})


gold.to_csv(
    "data/gold/indicadores_municipais.csv",
    mode="w",
    encoding="utf-8-sig"
)

print("\nGold criada com sucesso!")

print(
    resumo["participacao_populacao_regional"].sum()
)

print(
    resumo.loc["Itapevi (SP)", "percentual_0_a_9"] - resumo.loc["Osasco (SP)", "percentual_0_a_9"]
)

print(
    resumo["percentual_0_a_9"].max() - resumo["percentual_0_a_9"].min()
)

diferenca = (
    resumo["percentual_0_a_9"].max()
    - resumo["percentual_0_a_9"].min()
)

municipio_maior = resumo["percentual_0_a_9"].idxmax()
municipio_menor = resumo["percentual_0_a_9"].idxmin()

print(f"Município com maior proporção de crianças: {municipio_maior}")
print(f"Município com menor proporção de crianças: {municipio_menor}")
print(f"Diferença entre eles: {diferenca:.2f} pontos percentuais")
print(gold.columns)