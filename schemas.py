from pydantic import BaseModel, Field
from datetime import datetime

class UserCreate(BaseModel):
    username: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str

class TransacaoRequest(BaseModel):
    valor: float = Field(..., gt=0, description="O valor da transação deve ser maior que zero")

class TransacaoResponse(BaseModel):
    id: int
    tipo: str
    valor: float
    data_hora: datetime

    class Config:
        from_attributes = True