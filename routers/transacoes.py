from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import List

from database import get_db
from models import Conta, Transacao
from schemas import TransacaoRequest, TransacaoResponse
from security import get_usuario_atual

router = APIRouter(prefix="/transacoes", tags=["Transações"])

@router.post("/deposito")
async def realizar_deposito(req: TransacaoRequest, conta: Conta = Depends(get_usuario_atual), db: AsyncSession = Depends(get_db)):
    nova_transacao = Transacao(conta_id=conta.id, tipo="DEPOSITO", valor=req.valor)
    conta.saldo += req.valor
    
    db.add(nova_transacao)
    db.add(conta)
    await db.commit()
    return {"message": "Depósito realizado com sucesso", "saldo_atual": conta.saldo}

@router.post("/saque")
async def realizar_saque(req: TransacaoRequest, conta: Conta = Depends(get_usuario_atual), db: AsyncSession = Depends(get_db)):
    if conta.saldo < req.valor:
        raise HTTPException(status_code=400, detail="Saldo insuficiente para realizar o saque.")
        
    nova_transacao = Transacao(conta_id=conta.id, tipo="SAQUE", valor=req.valor)
    conta.saldo -= req.valor
    
    db.add(nova_transacao)
    db.add(conta)
    await db.commit()
    return {"message": "Saque realizado com sucesso", "saldo_atual": conta.saldo}

@router.get("/extrato", response_model=List[TransacaoResponse])
async def obter_extrato(conta: Conta = Depends(get_usuario_atual), db: AsyncSession = Depends(get_db)):
    stmt = select(Transacao).where(Transacao.conta_id == conta.id).order_by(Transacao.data_hora.desc())
    result = await db.execute(stmt)
    transacoes = result.scalars().all()
    
    return transacoes