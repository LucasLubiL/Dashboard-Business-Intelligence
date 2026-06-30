# Imagem base enxuta com Python
FROM python:3.12-slim

WORKDIR /app

# Instala a unica dependencia direto aqui (dispensa o requirements.txt)
RUN pip install --no-cache-dir requests==2.32.3

# Copia o script de coleta
COPY coletor.py .

# Comando executado quando o container sobe
CMD ["python", "coletor.py"]
