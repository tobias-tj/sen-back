# Usar imagen ligera de Python
FROM python:3.10-slim

# Establecer directorio de trabajo
WORKDIR /app

# Copiar archivo de dependencias
COPY requirements.txt /app/

# Instalar dependencias
RUN pip install --no-cache-dir -r requirements.txt

# Copiar el resto del proyecto
COPY . /app/

# Migraciones
RUN python manage.py migrate

# Recoger archivos estáticos
RUN python manage.py collectstatic --noinput

# Exponer el puerto
EXPOSE 8019

# Ejecutar Gunicorn
CMD ["gunicorn", "sen_back.wsgi:application", "--bind", "0.0.0.0:8019", "--workers", "3"]
