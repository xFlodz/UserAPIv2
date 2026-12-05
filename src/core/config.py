import os
import logging
from enum import IntEnum

from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parents[2]

load_dotenv()

class Config:
    LOGGING_LEVEL = logging.INFO
    LOGGING_FILE = BASE_DIR / 'logs' / 'app.log'

class BaseRoles(IntEnum):
    AUTHORIZED = 0
    MODERATOR = 1
    ADMIN = 2

class DatabaseVariables:
    USER = os.getenv('USER')
    PASSWORD = os.getenv('PASSWORD')
    HOST = os.getenv('HOST')
    PORT = os.getenv('PORT')
    DATABASE = os.getenv('DATABASE')

    @classmethod
    def database_url(cls):
        return f'postgresql+asyncpg://{cls.USER}:{cls.PASSWORD}@{cls.HOST}:{cls.PORT}/{cls.DATABASE}'

class JwtConfig:
    PRIVATE_KEY_PATH = BASE_DIR / 'certs' / 'private.pem'
    PUBLIC_KEY_PATH = BASE_DIR / 'certs' / 'public.pem'

    ALGO = 'RS256'

    ACCESS_TOKEN_EXPIRE_MINUTES = 30
    REFRESH_TOKEN_EXPIRE_DAYS = 30


