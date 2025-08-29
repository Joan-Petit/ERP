# security/permissions.py
from fastapi import Depends, HTTPException, status
from typing import List
from models import User
from security.auth import get_current_user

def require_roles(allowed_roles: List[int]):
    def role_checker(user: User = Depends(get_current_user)):
        if user.role_id not in allowed_roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="No tienes permisos para acceder a este recurso"
            )
        return user  # devuelve el usuario si es válido
    return role_checker
