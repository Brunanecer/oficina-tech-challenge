FROM python:3.13-slim
WORKDIR /app

# Copia tudo
COPY . .

# Instala dependências (usa requirements.txt se existir;
# se não existir, instala a lista mínima direto)
RUN pip install --no-cache-dir -r requirements.txt || \
    pip install --no-cache-dir fastapi "uvicorn[standard]" sqlalchemy psycopg2-binary alembic "python-jose[cryptography]" "passlib[bcrypt]" pydantic python-dotenv python-multipart

EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host","0.0.0.0","--port","8000"]
