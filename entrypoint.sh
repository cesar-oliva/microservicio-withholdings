#!/bin/sh

echo "📦 Aplicando migraciones..."
python manage.py migrate

echo "📚 Cargando diccionario..."
python manage.py load_dictionary

echo "🚀 Iniciando servidor..."
exec "$@"
