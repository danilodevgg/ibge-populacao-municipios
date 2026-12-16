import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

gold = pd.read_csv("data/gold/indicadores_municipais.csv")

print(gold.head())
# Primeiro gráfico: população total
plt.figure(figsize=(10, 5))

plt.bar(
    gold["municipio"],
    gold["populacao_total"]
)
plt.xlabel("Municípios")
plt.ylabel("Populacação (habitantes)")
plt.title("População total por município")
plt.bar_label(
    plt.gca().containers[0],
    fmt="%.0f"
)

# Segundo gráfico: participação regional
plt.figure(figsize=(8, 8))

plt.pie(
    gold["participacao_populacao_regional"],
    labels=gold["municipio"],
    autopct="%1.1f%%"
)

plt.title("Participação populacional regional")

plt.figure(figsize=(10, 5))

barras = plt.bar(
    gold["municipio"],
    gold["percentual_0_a_9"]
)
plt.title("Percentual de crianças de 0 a 9 anos")
plt.xlabel("Municipios")
plt.ylabel("Percentual (%)")

plt.bar_label(barras, fmt="%.2f%%")

plt.figure(figsize=(10, 6))

plt.bar(
    gold["municipio"],
    gold["populacao_0_a_9"],
    label="0 a 9 anos"
)

plt.bar(
    gold["municipio"],
    gold["populacao_10_mais"],
    bottom=gold["populacao_0_a_9"],
    label="10 a mais"
)
plt.title("Composição populacional por munícipio")
plt.xlabel("Municípios")
plt.ylabel("população (habitantes)")
plt.legend()

x = np.arange(len(gold))
largura = 0.35

plt.figure(figsize=(10, 6))
plt.bar(
    x - largura/2,
    gold["populacao_0_a_4"],
    largura,
    label="0 a 4 anos"
)

plt.bar(
    x + largura/2,
    gold["populacao_5_a_9"],
    largura,
    label="5 a 9 anos"
)
plt.xticks(x, gold["municipio"])
plt.title("População por faixa etária e municipio")
plt.xlabel("Municípios")
plt.ylabel("População (habitantes)")
plt.legend()

plt.figure(figsize=(10, 6))

barras1 = plt.bar(
    x - largura/2,
    gold["proporcao_0_a_4"],
    largura,
    label="Proporção de 0 a 4 anos"
)

barras2 = plt.bar(
    x + largura/2,
    gold["proporcao_5_a_9"],
    largura,
    label="Proporção de 5 a 9 anos"
)

plt.xticks(x, gold["municipio"])
plt.title("Proporção por faixa etária e município")
plt.xlabel("Municípios")
plt.ylabel("Proporção (%)")
plt.bar_label(barras1, fmt="%.2f%%")
plt.bar_label(barras2, fmt="%.2f%%")
plt.legend()
plt.show()

