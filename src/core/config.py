import os
import logging
from enum import IntEnum

from pathlib import Path
from dotenv import load_dotenv

load_dotenv()


class Config:
    LOGGING_LEVEL = logging.INFO
    LOGGING_FILE = Path('logs/app.log')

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
