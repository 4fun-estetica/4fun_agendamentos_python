from pydantic import BaseModel

class UserBase(BaseModel):
    nome: str
    email: str
    telefone: str | None = None

class UserCreate(UserBase):
    senha: str

class UserResponse(UserBase):
    id: int
    is_admin: bool

    class Config:
        orm_mode = True
