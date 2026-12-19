# 1️⃣ Base image
FROM python:3.11-slim

# 2️⃣ Variables de entorno para Python
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# 3️⃣ Dependencias del sistema necesarias para compilar paquetes C
RUN apt-get update && apt-get install -y \
    build-essential \
    python3-dev \
    default-libmysqlclient-dev \
    libssl-dev \
    pkg-config \
    libxml2-dev \
    libxslt1-dev \
    zlib1g-dev \
    && rm -rf /var/lib/apt/lists/*

# 4️⃣ Directorio de trabajo
WORKDIR /app

# 5️⃣ Copiar requirements
COPY requirements.txt .

# 6️⃣ Actualizar pip, setuptools y wheel
RUN pip install --upgrade pip setuptools wheel

# 7️⃣ Instalar primero numpy
RUN pip install numpy==1.26.4

RUN pip install --no-cache-dir django-redis

# 8️⃣ Instalar dependencias del proyecto
RUN pip install --no-cache-dir -r requirements.txt

# 9️⃣ Copiar el resto del proyecto
COPY . .

# 🔟 👉 COPIAR ENTRYPOINT (AQUÍ)
COPY entrypoint.sh /entrypoint.sh

# 🔟 👉 DAR PERMISOS
RUN chmod +x /entrypoint.sh

# 1️⃣1️⃣ Exponer puerto
EXPOSE 8000

# 1️⃣2️⃣ 👉 USAR ENTRYPOINT
ENTRYPOINT ["/entrypoint.sh"]

# 1️⃣3️⃣ Comando final (se ejecuta desde entrypoint)
CMD ["gunicorn", "config.wsgi:application", "--bind", "0.0.0.0:8000"]