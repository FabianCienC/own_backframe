from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    PROJECT_NAME: str = "backend-template"
    SECRET_KEY: str = "CHANGE_ME_TO_A_SECURE_RANDOM_VALUE"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 1
    DATABASE_URL: str = "sqlite:///./app.db"
    COOKIE_NAME: str = "access_token"
    COOKIE_SECURE: bool = False # set True in production with HTTPS
    COOKIE_SAMESITE: str = "lax"


    class Config:
        env_file = ".env"


settings = Settings()