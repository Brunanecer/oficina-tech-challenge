from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from .jwt import create_access_token, verify_token
from passlib.context import CryptContext
import os

# configuração básica
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

# credenciais do .env
ADMIN_EMAIL = os.getenv("ADMIN_EMAIL", "admin@oficina")
ADMIN_PASSWORD_HASH = os.getenv("ADMIN_PASSWORD_HASH", "$2b$12$coloque_uma_hash_bcrypt_aqui")

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)

def authenticate_admin(username: str, password: str):
    """Valida o admin fixo"""
    if username == ADMIN_EMAIL and verify_password(password, ADMIN_PASSWORD_HASH):
        return {"sub": username}
    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Credenciais inválidas",
        headers={"WWW-Authenticate": "Bearer"},
    )

def get_current_user(token: str = Depends(oauth2_scheme)):
    """Verifica se o token é válido antes de acessar rotas protegidas"""
    payload = verify_token(token)
    if not payload:
        raise HTTPException(status_code=401, detail="Token inválido ou expirado")
    return payload
