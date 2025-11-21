from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.schemas.user import UserCreate
from app.models.user import User
from app.utils.hashing import hash_password, verify_password
from app.core.security import create_access_token

router = APIRouter(prefix="/auth", tags=["Autenticação"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/registro")
def registrar_usuario(data: UserCreate, db: Session = Depends(get_db)):
    usuario_existente = db.query(User).filter(User.email == data.email).first()

    if usuario_existente:
        raise HTTPException(status_code=400, detail="Email já cadastrado")

    novo = User(
        nome=data.nome,
        email=data.email,
        telefone=data.telefone,
        senha_hash=hash_password(data.senha),
        is_admin=False
    )

    db.add(novo)
    db.commit()
    db.refresh(novo)

    return {"msg": "Usuário registrado com sucesso"}

@router.post("/login")
def login(email: str, senha: str, db: Session = Depends(get_db)):

    usuario = db.query(User).filter(User.email == email).first()

    if not usuario or not verify_password(senha, usuario.senha_hash):
        raise HTTPException(status_code=401, detail="Credenciais inválidas")

    token = create_access_token({"sub": usuario.email, "id": usuario.id, "admin": usuario.is_admin})

    return {"access_token": token, "token_type": "bearer"}
