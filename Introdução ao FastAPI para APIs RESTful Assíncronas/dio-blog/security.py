from datetime import datetime
from typing_extensions import Annotated
from uuid import uuid4
import jwt
import time
from fastapi import HTTPException, status, Depends, Request
from fastapi.security import HTTPBearer
from pydantic import BaseModel

SECRET = "MySecret"
ALGORITHM = "HS256"

class AccessToken(BaseModel):
    iss: str
    sub: str
    aud: str
    exp: float
    iat: float
    nbf: float
    jti: str

class JWTToken(BaseModel):
    access_token: str

def sign_jwt_token(user_id: int) -> JWTToken:
    now = time.time()
    payload = {
        "iss": "curso_fastapi.com.br",
        "sub": str(user_id),
        "aud": "curso_fastapi",
        "exp": now + (60*30),  # 30 minutos
        "iat": now,
        "nbf": now,
        "jti": uuid4().hex
    }
    token = jwt.encode(payload, SECRET, algorithm=ALGORITHM)
    return {"access_token": token}

async def decode_jwt(token: str) -> AccessToken | None:
    try:
        decode_token = jwt.decode(token, SECRET,audience="curso_fastapi", algorithms=[ALGORITHM])
        _token = JWTToken.model_validate({"access_token": decode_token})
        return _token if _token.access_token.exp >= time.time() else None
    except Exception:
        return None

class JWTBearer(HTTPBearer):
    def __init__(self, auto_error: bool = True):
        super(JWTBearer, self).__init__(auto_error=auto_error)
    async def __call__(self, request: Request)->JWTToken:
        authorization: str = request.headers.get("Authorization", "")
        scheme, _, param = authorization.partition(" ")
        credentials = param
        if credentials:
            if not scheme == "Bearer":
                raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid authentication scheme.")

            payload = await decode_jwt(credentials)
            if not payload:
                raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token or expired token.")
            return payload
        else:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid authorization code.")

async def get_current_user(token: str = Depends(JWTBearer())) -> AccessToken:
    # print(token)
    return {"user_id": token.access_token.sub}

def login_required(current_user: Annotated[dict[str,int], Depends(get_current_user)]):
    if not current_user:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Access denied")
    return current_user

