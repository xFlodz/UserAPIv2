from pydantic import BaseModel, EmailStr, Field, SecretStr, ConfigDict
from pydantic_extra_types.phone_numbers import PhoneNumber

from src.core.config import BaseRoles


class PhoneNumberE164(PhoneNumber):
    phone_format = 'E164'

class UserBase(BaseModel):
    email: EmailStr
    name: str = Field(min_length=2, max_length=50)
    surname: str = Field(min_length=2, max_length=50)

    phone: PhoneNumberE164
    telegram_id: str = Field(min_length=4, max_length=16)

class UserRegisterRequest(UserBase):
    password: SecretStr = Field(min_length=8, max_length=128)

class UserCreate(UserBase):
    password_hash: str = Field(repr=False)
    password_salt: str = Field(repr=False)

    image_path: str = Field(default='src/core/files/default.jpg')
    role: BaseRoles = Field(default=BaseRoles.AUTHORIZED)

    is_approved: bool = False

class UserRegisterResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    email: EmailStr





