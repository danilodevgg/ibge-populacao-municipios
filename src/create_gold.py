import pandas as pd
import os

#fazendo a leitura e transformação para DataFrame
df = pd.read_csv("data/silver/populacao_tratada.csv")

#Ele vai pivotar, para que as colunas fiquem corretas, para a faixa_etaria ficar como coluna e facilitar a criação de indices 
resumo = df.pivot(
    index="municipio",
    columns="faixa_etaria",
    values="populacao"
)
#Enriquecendo o df para ampliar a possibilidade de analise, ele soma os valores com os periodos de idade
resumo["0 a 9 anos"] = (
    resumo["0 a 4 anos"] + resumo["5 a 9 anos"]
)
#Quer saber quantos % de pessoas com aquela idade na população total respectiva
resumo["percentual_0_a_9"] = (
    resumo["0 a 9 anos"] / resumo["Total"] * 100
)
resumo["percentual_5_a_9"]=(
    (resumo["5 a 9 anos"] / resumo["Total"]) *100
)
resumo["percentual_0_a_4"]=(
    (resumo["0 a 4 anos"] / resumo["Total"]) *100
)
resumo["proporcao_0_a_4"] = (
    (resumo["0 a 4 anos"] / resumo["0 a 9 anos"]) *100
)
resumo["proporcao_5_a_9"] = (
    (resumo["5 a 9 anos"] / resumo["0 a 9 anos"]) *100
)
resumo["diferença_proporcional"] = abs(
    resumo["proporcao_5_a_9"] - resumo["proporcao_0_a_4"]
)

#A populaçao total da cidade menos a população do periodo
resumo["populacao_10+"] = (
    resumo["Total"] - resumo["0 a 9 anos"]
)
#A participação de cada cidade no total
resumo["participacao_populacao_regional"] = (
    (resumo["Total"] / resumo["Total"].sum()) * 100
)
#Cria a pasta gold
os.makedirs("data/gold", exist_ok=True)

print("\nValidação dos percentuais:")

print(
    (resumo["percentual_0_a_9"] > 0).all()
    and
    (resumo["percentual_0_a_9"] < 100).all()
)

#Uma função que eu estava testando mas não estou usando mais, eu substitui pelo pd.cut, servia basicamente para validar se os dados batiam, pra saber se era baixo médio ou alta
#def classificar(percentual):
#    if percentual > 14:
#        return "Alta"
#    elif percentual >= 13:
#        return "Média"
#    else:
#        return "Baixa"

#Ele fazia a função acima rodar
#resumo["classificacao"] = resumo["percentual_0_a_9"].apply(classificar)

print("\nQuantidade de municípios por classificação:")

#print(
#    resumo["classificacao"].value_counts()
#)

#aqui faz o mesmo q o comentario de cima, mas eu acho q de uma forma mais bonita, ele pega o percentual e faz a comparação no bins e labels, por exemplo se for 14.5 ele vai ficar no Alta pois está entre o 14 e o 100
resumo["classificacao_cut"] = pd.cut(
    resumo["percentual_0_a_9"],
    bins=[0, 12, 13, 14, 100],
    labels=["Muito baixa", "Baixa", "Média", "Alta"]
)
#Faz o print para fazer a demonstração
print(
    resumo[["percentual_0_a_9", "classificacao_cut"]]
)

#recebe os dados do resumo como era chamado na etapa silver para entrar no gold 
gold = resumo[[
    "Total",
    "0 a 4 anos",
    "5 a 9 anos",
    "0 a 9 anos",
    "percentual_0_a_9",
    "populacao_10+",
    "participacao_populacao_regional",
    "classificacao_cut",
    "percentual_5_a_9",
    "percentual_0_a_4",
    "proporcao_0_a_4",
    "proporcao_5_a_9",
    "diferença_proporcional"
]]
#Renomeia as colunas, as da esquerda eram antes e os da direita é a renomeação
gold = gold.rename(columns={
    "Total": "populacao_total",
    "0 a 9 anos": "populacao_0_a_9",
    "percentual_0_a_9": "percentual_0_a_9",
    "populacao_10+": "populacao_10_mais",
    "participacao_populacao_regional": "participacao_populacao_regional",
    "classificacao_cut": "classificacao",
    "0 a 4 anos": "populacao_0_a_4",
    "5 a 9 anos": "populacao_5_a_9",
    "percentual_5_a_9": "percentual_5_a_9",
    "percentual_0_a_4": "percentual_0_a_4",
    "proporcao_0_a_4": "proporcao_0_a_4",
    "proporcao_5_a_9": "proporcao_5_a_9",
    "diferença_proporcional": "diferença_proporcional"
})

#Salva os dados no arquivo criado gold, o mode serve para explicitar que será "w" no que significa que ele salvara ou substituira
gold.to_csv(
    "data/gold/indicadores_municipais.csv",
    mode="w",
    encoding="utf-8-sig"
)
#Para validar se funcionou, ele apenas ira rodar se não houver erro de sintaxe nos codigos anteriores, isso não necessariamente significa que estão corretos
print("\nGold criada com sucesso!")
#tem que dar 100%, é uma validação que soma a participação de todas as cidades, no DF
print(
    resumo["participacao_populacao_regional"].sum()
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

print(gold.isnull().sum())

print(gold.duplicated().sum())

print((gold["populacao_total"] <= 0).sum())

print(
    (gold["populacao_0_a_9"] > gold["populacao_total"]).sum()
)

print(
    (
        gold["populacao_0_a_9"] + gold["populacao_10_mais"]
        == gold["populacao_total"]
    ).all()
)

print("\nColunas da Gold")
print(gold.columns.tolist())

print("\nPrimeiras linhas:")
print(gold.head)

print("\nColunas da Gold")
print(
    (gold["proporcao_0_a_4"] +
     gold["proporcao_5_a_9"]).round(2)
)

print("\nValidação da diferença proporcional:")
print(
    (gold["diferença_proporcional"] >= 0).all()
)

print(
    (
    (    gold["populacao_0_a_9"] +
        gold["populacao_10_mais"]
        ) == gold["populacao_total"]).all()
)
print("A soma de toda participação populacional regional, dá 100?")
print(
    (gold["participacao_populacao_regional"].sum())
    == 100
)
print("A população total é sempre maior que a de 0 a 9?")
print(
    (gold["populacao_0_a_9"] < gold["populacao_total"]).all()
)