from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    PORT: int = 3001
    NODE_ENV: str = "development"
    DATABASE_URL: str
    CLOUDINARY_CLOUD_NAME: str
    CLOUDINARY_API_KEY: str
    CLOUDINARY_API_SECRET: str
    JWT_SECRET: str
    JWT_EXPIRES_IN: str

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
