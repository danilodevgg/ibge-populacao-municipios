# ==========================================
# 1. IMPORTAÇÕES E LEITURA DOS DADOS
# ==========================================

import pandas as pd
import os

# Leitura dos dados tratados na camada Silver.
df = pd.read_csv("data/silver/populacao_tratada.csv")

# Reorganiza os dados para que cada faixa etária
# seja representada por uma coluna, mantendo os municípios como índice.
resumo = df.pivot(
    index="municipio",
    columns="faixa_etaria",
    values="populacao"
)
# ==========================================
# 2. TRANSFORMAÇÃO E CRIAÇÃO DOS INDICADORES
# ==========================================
# Soma as faixas de 0 a 4 e de 5 a 9 anos,
# obtendo a população total de crianças de 0 a 9 anos.
resumo["0 a 9 anos"] = (
    resumo["0 a 4 anos"] + resumo["5 a 9 anos"]
)

# Calcula a participação da população de 0 a 9 anos
# em relação à população total de cada município.
resumo["percentual_0_a_9"] = (
    resumo["0 a 9 anos"] / resumo["Total"] * 100
)

# Calcula a participação de cada faixa etária
# em relação à população total do município.
resumo["percentual_5_a_9"] = (
    resumo["5 a 9 anos"] / resumo["Total"] * 100
)

resumo["percentual_0_a_4"] = (
    resumo["0 a 4 anos"] / resumo["Total"] * 100
)

# Calcula a composição da população infantil,
# considerando apenas o total de crianças de 0 a 9 anos.
resumo["proporcao_0_a_4"] = (
    resumo["0 a 4 anos"] / resumo["0 a 9 anos"] * 100
)

resumo["proporcao_5_a_9"] = (
    resumo["5 a 9 anos"] / resumo["0 a 9 anos"] * 100
)

# Mede a diferença absoluta entre as proporções das duas faixas.
resumo["diferença_proporcional"] = abs(
    resumo["proporcao_5_a_9"] - resumo["proporcao_0_a_4"]
)

# Calcula a população com 10 anos ou mais
# subtraindo a população infantil da população total.
resumo["populacao_10+"] = (
    resumo["Total"] - resumo["0 a 9 anos"]
)

# Calcula a participação de cada município
# na população total da região analisada.
resumo["participacao_populacao_regional"] = (
    resumo["Total"] / resumo["Total"].sum() * 100
)


print("\nValidação dos percentuais:")

print(
    (resumo["percentual_0_a_9"] > 0).all()
    and
    (resumo["percentual_0_a_9"] < 100).all()
)
# ==========================================
# 3. CLASSIFICAÇÃO DOS MUNICÍPIOS
# ==========================================
print("\nQuantidade de municípios por classificação:")

# Classifica os municípios de acordo com o percentual
# de crianças de 0 a 9 anos na população total.
# bins define os limites dos intervalos e labels
# define a classificação atribuída a cada intervalo.
resumo["classificacao_cut"] = pd.cut(
    resumo["percentual_0_a_9"],
    bins=[0, 12, 13, 14, 100],
    labels=["Muito baixa", "Baixa", "Média", "Alta"]
)
#Faz o print para fazer a demonstração
print(
    resumo[["percentual_0_a_9", "classificacao_cut"]]
)
# ==========================================
# 4. EXPORTAÇÃO DA CAMADA GOLD
# ==========================================
#Cria a pasta gold
os.makedirs("data/gold", exist_ok=True)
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
    "diferença_proporcional": "diferenca_proporcional"
})

# Exporta os indicadores calculados para a camada Gold,
# sobrescrevendo o arquivo anterior caso ele exista.
gold.to_csv(
    "data/gold/indicadores_municipais.csv",
    mode="w",
    encoding="utf-8-sig"
)
# ==========================================
# 5. ANÁLISES E VALIDAÇÕES
# ==========================================
#Para validar se funcionou, ele apenas ira rodar se não houver erro de sintaxe nos codigos anteriores, isso não necessariamente significa que estão corretos
print("\nGold criada com sucesso!")
#tem que dar 100%, é uma validação que soma a participação de todas as cidades, no DF


#5.1 Qualidade dos dados
#Valores nulos e duplicatas.
def validar_dados(gold):
    print("Existe algum valor nulo?:")
    print(gold.isnull().sum())
    print("Existe alguma duplicata?:")
    print(gold.duplicated().sum())
validar_dados(gold)

#5.2 Integridade dos dados
#Conferência de regras e consistência dos indicadores.
def integridade(gold):
    print("A soma de toda participação populacional regional, dá 100?")
    print(
    round(gold["participacao_populacao_regional"].sum(), 2) == 100
    )
    print("A população total é sempre maior que a de 0 a 9?")
    print(
    (gold["populacao_0_a_9"] < gold["populacao_total"]).all()
    )

    print("A população total é menor que 0?")
    print((gold["populacao_total"] <= 0).sum())
    print("A população de 0 a 9 é maior que o total?")
    print(
    (gold["populacao_0_a_9"] > gold["populacao_total"]).sum()
    )
    print("A população de 0 a 9 + a de idades superiores é igual a população total das cidades?")
    print(
    (
        gold["populacao_0_a_9"] + gold["populacao_10_mais"]
        == gold["populacao_total"]
    ).all()
    )

    print("Todos os municipios somados dão 100% de participação")
    print(
    gold["participacao_populacao_regional"].sum()
    )
integridade(gold)
#5.3 Inspeção e análise exploratória
#Estrutura das colunas, primeiro registros e indicadores.
#Calcula a diferença percentual entre a maior e a menor
def inspecao_analise(gold):
    diferenca = (
    gold["percentual_0_a_9"].max()
    - gold["percentual_0_a_9"].min()
    )

    municipio_maior = gold["percentual_0_a_9"].idxmax()
    municipio_menor = gold["percentual_0_a_9"].idxmin()
    # Exibe informações e executa verificações de qualidade
    # para conferir a consistência dos dados da camada Gold

    print(f"Município com maior proporção de crianças: {municipio_maior}")
    print(f"Município com menor proporção de crianças: {municipio_menor}")
    print(f"Diferença entre eles: {diferenca:.2f} pontos percentuais")

    print("\nColunas da Gold")
    print(gold.columns.tolist())

    print("\nPrimeiras linhas:")
    print(gold.head())

    print("\nColunas da Gold")
    print(
    (gold["proporcao_0_a_4"] +
     gold["proporcao_5_a_9"]).round(2)
    )
inspecao_analise(gold)

#5.4 Testes
#Realização de alguns testes de codigo.

def max_municipio(gold):
    max_municipio = (
        gold["percentual_0_a_9"].idxmax()
    )
    return max_municipio

def min_percentual(gold):
    min_percentual = (
        gold["percentual_0_a_9"].min()
    )
    return min_percentual


def min_municipio(gold):
    return (
        gold["percentual_0_a_9"].idxmin()
    )

def max_percentual(gold):
    return (
        gold["percentual_0_a_9"].max()
    )
def resumo(gold):
        return {
             "maior_percentual": max_percentual(gold),
             "maior_municipio": max_municipio(gold),
             "menor_percentual": min_percentual(gold),
             "menor_municipio": min_municipio(gold)
        }
       
resultado = resumo(gold)

print(resultado["maior_municipio"])
print(resultado["menor_percentual"])


