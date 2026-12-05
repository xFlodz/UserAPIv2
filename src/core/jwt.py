import jwt
from jwt.exceptions import InvalidTokenError
from datetime import datetime, timedelta, timezone
from uuid import uuid4
from cryptography.hazmat.primitives import serialization

from src.core.config import JwtConfig

private_key = serialization.load_pem_private_key(
    JwtConfig.PRIVATE_KEY_PATH.read_bytes(),
    password=None,
)

public_key = serialization.load_pem_public_key(
    JwtConfig.PUBLIC_KEY_PATH.read_bytes(),
)


def create_access_token(user_id: int) -> str:
    now = datetime.now(timezone.utc)

    payload = {
        'sub': str(user_id),
        'iat': now,
        'exp': now + timedelta(minutes=JwtConfig.ACCESS_TOKEN_EXPIRE_MINUTES),
        'jti': str(uuid4()),
        'type': 'access'
    }

    return jwt.encode(
        payload=payload,
        key=private_key,
        algorithm=JwtConfig.ALGO,
    )

def create_refresh_token(user_id: int) -> str:
    now = datetime.now(timezone.utc)

    payload = {
        'sub': str(user_id),
        'iat': now,
        'exp': now + timedelta(
            days=JwtConfig.REFRESH_TOKEN_EXPIRE_DAYS
        ),
        'jti': str(uuid4()),
        'type': 'refresh',
    }

    return jwt.encode(
        payload=payload,
        key=private_key,
        algorithm=JwtConfig.ALGO,
    )

def decode_token(token: str) -> dict:
    payload = jwt.decode(
        jwt=token,
        key=public_key,
        algorithms=[JwtConfig.ALGO],
        options={
            'require': [
                'sub',
                'iat',
                'exp',
                'jti',
                'type',
            ],
        },
    )

    if payload['type'] not in ('refresh', 'access'):
        raise InvalidTokenError('Неверный тип токена')

    return payload