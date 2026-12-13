from datetime import timedelta

from pydantic import BaseModel


class CreateUserRequest(BaseModel):
    username: str
    password: str


class UserResponse(BaseModel):
    id: int
    username: str


class Token(BaseModel):
    access_token: str
    token_type: str


class AccessToken(BaseModel):
    user_id: int
    username: str
    expires_delta: timedelta | None = None
