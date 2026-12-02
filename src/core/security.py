import secrets
from pwdlib import PasswordHash
from pydantic import SecretStr

password_hasher = PasswordHash.recommended()

SALT_LENGTH = 16


def hash_password(password: str) -> tuple[str, str]:
    salt = secrets.token_bytes(SALT_LENGTH)
    password_hash = password_hasher.hash(password, salt=salt)

    return password_hash, salt.hex()