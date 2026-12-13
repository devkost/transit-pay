from datetime import UTC, datetime
from typing import Annotated

import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models.users import User
from app.schemas.users import AccessToken

SECRET_KEY = "7c500b776c1ddae831d515caf18644c454c027f63010005ac556ed00ff495eba"
ALGORITHM = "HS256"

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/token")


class UserService:
    @staticmethod
    def create_access_token(data: AccessToken):  # type: ignore
        encode = {"sub": data.username, "id": data.user_id}

        if data.expires_delta:
            expire = datetime.now(UTC) + data.expires_delta
            encode.update({"exp": expire})

        return jwt.encode(encode, SECRET_KEY, algorithm=ALGORITHM)

    @staticmethod
    async def get_current_user(
        token: Annotated[str, Depends(oauth2_scheme)],
        session: Annotated[AsyncSession, Depends(get_db)],
    ) -> User:
        credentials_exception = HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Не удалось проверить токен",
            headers={"WWW-Authenticate": "Bearer"},
        )
        try:
            payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
            user_id = payload.get("id")
        except jwt.InvalidTokenError:
            raise credentials_exception

        if user_id is None:
            raise credentials_exception

        user = await session.get(User, user_id)
        if user is None:
            raise credentials_exception
        return user
