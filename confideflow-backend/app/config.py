from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    moonshot_api_key: str
    moonshot_base_url: str = "https://api.moonshot.ai/v1"
    moonshot_model: str = "kimi-k3"

settings = Settings()