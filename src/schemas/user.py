from pydantic import BaseModel, EmailStr, Field, SecretStr, ConfigDict
from pydantic_extra_types.phone_numbers import PhoneNumber

class PhoneNumberE164(PhoneNumber):
    phone_format = 'E164'

class UserRegisterRequest(BaseModel):
    email: EmailStr
    name: str = Field(min_length=2, max_length=50)
    surname: str = Field(min_length=2, max_length=50)

    phone: str = PhoneNumberE164
    telegram_id: str = Field(min_length=4, max_length=16)

    password: SecretStr = Field(min_length=8, max_length=128)


class UserRegisterResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    email: EmailStr
    name: str
    surname: str
    is_approved: bool
