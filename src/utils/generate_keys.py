from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa

from src.core.config import JwtConfig

CERTS_DIR = JwtConfig.PRIVATE_KEY_PATH.parent

def generate_keys() -> None:
    CERTS_DIR.mkdir(parents=True, exist_ok=True)

    if JwtConfig.PUBLIC_KEY_PATH.exists() or JwtConfig.PRIVATE_KEY_PATH.exists():
        raise FileExistsError('Ключи уже существуют')

    private_key = rsa.generate_private_key(
        public_exponent=65537,
        key_size=2048,
    )

    public_key = private_key.public_key()

    private_pem = private_key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.NoEncryption(),
    )

    public_pem = public_key.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo,
    )

    with JwtConfig.PRIVATE_KEY_PATH.open('xb') as file:
        file.write(private_pem)

    with JwtConfig.PUBLIC_KEY_PATH.open('xb') as file:
        file.write(public_pem)

    print('Ключи сгенерированы')


if __name__ == '__main__':
    generate_keys()