from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "IRAF AI TRADER"
    environment: str = "development"
    database_url: str = "sqlite:///./iraf_trader.db"
    max_position_units: float = 1.0
    max_daily_loss_usd: float = 10.0

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
