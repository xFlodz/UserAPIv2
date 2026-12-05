import secrets
from pwdlib import PasswordHash

password_hasher = PasswordHash.recommended()

SALT_LENGTH = 16


def hash_password(password: str) -> tuple[str, str]:
    salt = secrets.token_bytes(SALT_LENGTH)
    password_hash = password_hasher.hash(password, salt=salt)

    return password_hash, salt.hex()

def verify_password(password: str, password_hash: str, password_salt: str) -> bool:
    salt = bytes.fromhex(password_salt)

    calculated_hash = password_hasher.hash(password, salt=salt)

    return secrets.compare_digest(calculated_hash, password_hash)