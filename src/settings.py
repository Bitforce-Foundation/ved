from functools import lru_cache
from typing import List, Literal
from dotenv import load_dotenv, find_dotenv
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


env_file = find_dotenv('.env')
if env_file:
    load_dotenv(env_file)


class Settings(BaseSettings):

    # ===== Database Settings =====
    DATABASE_HOST: str = Field(description='Database host')
    DATABASE_PORT: int = Field(default=5432, ge=1, le=65535, description='Database port')
    DATABASE_NAME: str = Field(description='Database name')
    DATABASE_USER: str = Field(description='Database user')
    DATABASE_PASSWORD: str = Field(description='Database password')

    DATABASE_POOL_SIZE: int = Field(default=10, description='Database pool size')
    DATABASE_MAX_OVERFLOW: int = Field(default=20, description='Database max overflow')
    DATABASE_POOL_TIMEOUT: int = Field(default=30, description='Database pool timeout')
    DATABASE_POOL_RECYCLE: int = Field(default=3600, description='Database pool recycle')
    DATABASE_ECHO: bool = Field(default=False, description='SQLAlchemy echo')
    # ===== Logging =====
    LOG_LEVEL: Literal['DEBUG', 'INFO', 'WARNING', 'ERROR', 'CRITICAL'] = Field(
        default='INFO', description='Logging level'
    )
    LOG_FORMAT: Literal['JSON', 'TEXT'] = Field(default='TEXT', description='Log format')

    # ===== Pydantic Settings Config =====
    model_config = SettingsConfigDict(
        env_file='.env',
        env_file_encoding='utf-8',
        case_sensitive=True,
        use_enum_values=True,
        extra='ignore'
    )

    # ===== Computed Properties =====
    @property
    def DATABASE_URL(self) -> str:
        """Get database URL"""
        return (
            f'postgresql+asyncpg://{self.DATABASE_USER}:{self.DATABASE_PASSWORD}'
            f'@{self.DATABASE_HOST}:{self.DATABASE_PORT}/{self.DATABASE_NAME}'
        )

    @property
    def EXCLUDED_PATHS(self) -> List[str]:
        """Get paths excluded from middleware"""
        return ['/docs', '/redoc', '/openapi.json', '/ping', '/health']



@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Get cached settings instance"""
    return Settings()


settings = get_settings()
