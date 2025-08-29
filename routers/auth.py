from fastapi import APIRouter, Depends, HTTPException, Request, status
from sqlalchemy.orm import Session
from schemas.auth import LoginSchema, TokenSchema
from models import User
from dependencies import get_db_connection
from security.auth import verify_password, create_access_token
from slowapi import Limiter
from slowapi.util import get_remote_address

router = APIRouter()
limiter = Limiter(key_func=get_remote_address)

@router.post("/login", response_model=TokenSchema)
@limiter.limit("5/minute")
def login(request: Request, credentials: LoginSchema, db: Session = Depends(get_db_connection)):
    user = db.query(User).filter(User.email == credentials.email).first()
    if not user or not verify_password(credentials.password, user.password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Credenciales inválidas")

    # 1 hora de duración
    access_token = create_access_token(data={"sub": str(user.id)}, expires_minutes=60)

    return {"access_token": access_token, "token_type": "bearer"}
