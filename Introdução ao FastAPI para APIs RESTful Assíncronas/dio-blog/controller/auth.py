from fastapi import APIRouter

from schemas.auth import LoginIn
from security import sign_jwt_token
from views.auth import LoginOut

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/login", response_model=LoginOut)
async def login(login_data: LoginIn):
    return sign_jwt_token(user_id=login_data.user_id)
