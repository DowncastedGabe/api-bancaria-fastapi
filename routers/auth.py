from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from datetime import datetime, timedelta
from jose import jwt

from database import get_db
from models import Conta
from schemas import UserCreate, Token
from security import pwd_context, SECRET_KEY, ALGORITHM, ACCESS_TOKEN_EXPIRE_MINUTES

router = APIRouter(prefix="/auth", tags=["Autenticação"])

@router.post("/registrar", status_code=status.HTTP_201_CREATED)
async def criar_conta(user: UserCreate, db: AsyncSession = Depends(get_db)):
    stmt = select(Conta).where(Conta.username == user.username)
    result = await db.execute(stmt)
    if result.scalar_one_or_none():
        raise HTTPException(status_code=400, detail="Usuário já registrado")
    
    hashed_pw = pwd_context.hash(user.password)
    nova_conta = Conta(username=user.username, hashed_password=hashed_pw)
    db.add(nova_conta)
    await db.commit()
    return {"message": "Conta criada com sucesso"}

@router.post("/token", response_model=Token)
async def login_for_access_token(form_data: OAuth2PasswordRequestForm = Depends(), db: AsyncSession = Depends(get_db)):
    stmt = select(Conta).where(Conta.username == form_data.username)
    result = await db.execute(stmt)
    conta = result.scalar_one_or_none()
    
    if not conta or not pwd_context.verify(form_data.password, conta.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Usuário ou senha incorretos",
            headers={"WWW-Authenticate": "Bearer"},
        )
        
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    expire = datetime.utcnow() + access_token_expires
    to_encode = {"sub": conta.username, "exp": expire}
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    
    return {"access_token": encoded_jwt, "token_type": "bearer"}