# routers/users.py
from fastapi import APIRouter, Request, Depends, HTTPException
from sqlalchemy.orm import Session
from dependencies import get_db_connection
from core.limiter import limiter
from schemas.users import UserAddRequest, UserDelRequest
from security.auth import hash_password, get_current_user, user_allowed
from security.permissions import require_roles
from models import User

router = APIRouter()

@router.post("/users/create")
@limiter.limit("10/minute")
async def add_user(
    request: Request,
    body: UserAddRequest,
    db: Session = Depends(get_db_connection),
    current_user: User = Depends(require_roles([1]))
):

    # Comprobar si el usuario ya existe
    existing_user = db.query(User).filter(User.email == body.email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="El usuario ya existe")

    hashed_password = hash_password(body.password)

    new_user = User(
        name=body.name,
        email=body.email,
        password=hashed_password,
        role_id=body.role_id
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {"detail": "Usuario creado correctamente", "user_id": new_user.id}


@router.delete("/users/delete")
@limiter.limit("10/minute")
async def del_user(
    request: Request,
    body: UserDelRequest,
    db: Session = Depends(get_db_connection),
    current_user: User = Depends(require_roles([1]))
):

    user = db.query(User).filter(User.email == body.email).first()
    if not user:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")

    db.delete(user)
    db.commit()

    return {"detail": "Usuario eliminado correctamente"}
