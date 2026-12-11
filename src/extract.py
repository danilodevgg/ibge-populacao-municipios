import requests
import json
import os

municipios_desejados = [
    "Cotia",
    "Itapevi",
    "Jandira",
    "Barueri",
    "Osasco"
]

url = "https://servicodados.ibge.gov.br/api/v1/localidades/estados/35/municipios"

resposta = requests.get(url, timeout=30)
resposta.raise_for_status()

todos_municipios = resposta.json()

dados_brutos = []

for municipio in todos_municipios:
    if municipio["nome"] in municipios_desejados:
        dados_brutos.append(municipio)

os.makedirs("data/bronze",exist_ok=True)

with open("data/bronze/municipios.json", "w", encoding="utf-8") as arquivo:
    json.dump(dados_brutos, arquivo, ensure_ascii=False, indent=4)

print("Extração concluída!")
print("Municípios encontrados:", len(dados_brutos))