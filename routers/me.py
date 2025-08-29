from fastapi import APIRouter, Depends
from security.auth import get_current_user
from models import User

router = APIRouter()

@router.get("/me")
def get_my_profile(current_user: User = Depends(get_current_user)):
    return {
        "id": current_user.id,
        "name": current_user.name,
        "email": current_user.email
    }
