# imagen base oficial de python (Docker Hub), que ya trae Python instalado
# pilar tenía: FROM python:3.12-bookworm

FROM python:3.12-slim

# Enlaza la imagen con su repositorio de GitHub
LABEL org.opencontainers.image.source=https://github.com/STRAST-UPM/tfg-metadatos-back

# Carpeta de trabajo dentro del contenedor
WORKDIR /app

# Instala las dependencias
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copia el código (el de Pilar + api.py)
COPY code/ .

# Arranca la API en el puerto 8000
EXPOSE 8000
CMD ["uvicorn", "api:app", "--host", "0.0.0.0", "--port", "8000"]
