
import requests
import json
import os

# Códigos IBGE dos municípios
codigos = [
    "3513009",  # Cotia
    "3522505",  # Itapevi
    "3525003",  # Jandira
    "3505708",  # Barueri
    "3534401"   # Osasco
]

# Endereço da API SIDRA
url = (
    "https://apisidra.ibge.gov.br/values/"
    "t/9514/"
    "n6/" + ",".join(codigos) +
    "/v/93/p/2022/c2/6794/c286/113635/"
    "c287/100362,93070,93084"
)

# Realizar requisição
resposta = requests.get(url, timeout=60)
resposta.raise_for_status()

# Converter resposta para JSON
dados = resposta.json()

# Criar pasta Bronze
os.makedirs("data/bronze", exist_ok=True)

# Salvar resposta original
with open(
    "data/bronze/populacao_censo_2022.json",
    "w",
    encoding="utf-8"
) as arquivo:
    json.dump(dados, arquivo, ensure_ascii=False, indent=4)

print("Extração populacional concluída!")
print("Registros recebidos:", len(dados) - 1)
