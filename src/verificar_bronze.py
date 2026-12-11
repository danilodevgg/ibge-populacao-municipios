import json
caminho = "data/bronze/populacao_censo_2022.json"

with open(caminho, "r", encoding="utf-8") as arquivo:
    dados = json.load(arquivo)

print("Tipo de dados :",type(dados))
print("Quantidade de registros:", len(dados))

print("\nPrimeiros registros")
print(dados[:3])
