from pydantic import BaseModel, EmailStr, SecretStr, Field


class UserLoginRequest(BaseModel):
    email: EmailStr
    password: SecretStr = Field(min_length=8, max_length=128)

class TokensResponse(BaseModel):
    access_token: str
    refresh_token: str

class AccessTokenRequest(BaseModel):
    access_token: str

class RefreshTokenRequest(BaseModel):
    refresh_token: SecretStr

class AccessTokenResponse(BaseModel):
    access_token: str