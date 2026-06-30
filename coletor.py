"""
Coletor de dados climaticos - API Open-Meteo.
Faz a requisicao, trata os dados e exporta para CSV.
Roda dentro de um container Docker.
"""

import csv
import os
import sys

import requests

# Configuracao (vem do docker-compose; defaults = Patrocinio/MG)
LATITUDE = os.getenv("LATITUDE", "-18.9441")
LONGITUDE = os.getenv("LONGITUDE", "-46.9925")
CIDADE = os.getenv("CIDADE", "Patrocinio-MG")
DIAS = os.getenv("FORECAST_DAYS", "7")

# /dados e o ponto de montagem do volume compartilhado com o host
ARQUIVO_CSV = "/dados/clima.csv"
URL = "https://api.open-meteo.com/v1/forecast"


def main():
    params = {
        "latitude": LATITUDE,
        "longitude": LONGITUDE,
        "hourly": "temperature_2m,relative_humidity_2m,precipitation,wind_speed_10m",
        "timezone": "America/Sao_Paulo",
        "forecast_days": DIAS,
    }

    try:
        print(f"[INFO] Consultando Open-Meteo para {CIDADE}...")
        resposta = requests.get(URL, params=params, timeout=30)
        resposta.raise_for_status()
        h = resposta.json()["hourly"]
    except Exception as erro:
        print(f"[ERRO] Falha ao consultar a API: {erro}", file=sys.stderr)
        sys.exit(1)

    # Transforma os arrays paralelos do JSON em linhas (uma por hora)
    os.makedirs("/dados", exist_ok=True)
    with open(ARQUIVO_CSV, "w", newline="", encoding="utf-8") as f:
        escritor = csv.writer(f)
        escritor.writerow([
            "data_hora", "data", "hora", "cidade",
            "temperatura_c", "umidade_pct", "precipitacao_mm", "vento_kmh",
        ])
        for i in range(len(h["time"])):
            data, hora = h["time"][i].split("T")
            escritor.writerow([
                h["time"][i].replace("T", " "), data, hora, CIDADE,
                h["temperature_2m"][i], h["relative_humidity_2m"][i],
                h["precipitation"][i], h["wind_speed_10m"][i],
            ])

    print(f"[OK] {len(h['time'])} registros gravados em {ARQUIVO_CSV}")


if __name__ == "__main__":
    main()
