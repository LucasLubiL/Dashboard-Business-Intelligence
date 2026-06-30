# Coletor de Clima em Docker → CSV → Power BI

Coleta a previsão do tempo de **Patrocínio-MG** pela API gratuita [Open-Meteo](https://open-meteo.com/) (sem chave de API), trata os dados e gera um **CSV**. A coleta roda **isolada dentro de um container Docker**, e o CSV é salvo no host por um **volume compartilhado** para ser usado no **Power BI**.

> Trabalho de **Laboratório de Redes** — IFTM Campus Patrocínio (ADS).

## Os 4 arquivos do projeto

| Arquivo              | Pra que serve                                            |
|----------------------|----------------------------------------------------------|
| `coletor.py`         | Busca os dados na API, trata e escreve o `clima.csv`     |
| `Dockerfile`         | Receita pra construir a imagem personalizada             |
| `docker-compose.yml` | Sobe o container e liga a pasta `dados/` ao host (volume)|
| `README.md`          | Este arquivo, com as instruções                          |

## Como rodar

Pré-requisito: [Docker](https://docs.docker.com/get-docker/) instalado.

Na pasta do projeto, um comando só:

```bash
docker compose up --build
```

O Docker constrói a imagem, roda o `coletor.py` dentro do container e, graças ao volume, o arquivo aparece sozinho em **`dados/clima.csv`** na sua máquina.

Conferir:

```bash
cat dados/clima.csv
```

Rodar de novo (atualizar os dados): `docker compose up`

## O CSV gerado

Previsão hora a hora dos próximos 7 dias, com as colunas:
`data_hora`, `data`, `hora`, `cidade`, `temperatura_c`, `umidade_pct`, `precipitacao_mm`, `vento_kmh`.

## Power BI

1. **Power BI Desktop** → **Obter dados** → **Texto/CSV** → escolha `dados/clima.csv`.
2. Monte o dashboard com os 3 itens obrigatórios:
   - **Cartão:** temperatura média (`temperatura_c`)
   - **Gráfico de linhas:** `temperatura_c` por `data_hora`
   - **Tabela:** todas as colunas
3. Pra atualizar: rode o container de novo e clique em **Atualizar** no Power BI.

## Trocar a cidade

Edite as variáveis no `docker-compose.yml` (ex.: Uberlândia → `LATITUDE=-18.9186`, `LONGITUDE=-48.2772`). Não precisa mexer no código.

---

**Autor:** Lucas Amaral — [lucasamaral.dev](https://lucasamaral.dev)
Dados: Open-Meteo (licença CC BY 4.0).
