from dotenv import load_dotenv
import os

# carrega variáveis do .env
load_dotenv()
print("🔍 ENV TEST:", os.getenv("ADMIN_EMAIL"), os.getenv("ADMIN_PASSWORD_HASH") is not None)

class Settings:
    ADMIN_EMAIL = os.getenv("ADMIN_EMAIL")
    ADMIN_PASSWORD_HASH = os.getenv("ADMIN_PASSWORD_HASH")
    JWT_SECRET = os.getenv("JWT_SECRET", "secret")

settings = Settings()
