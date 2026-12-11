import json
import os
from typing import List
from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy.engine import URL
from dotenv import load_dotenv

# Carrega .env da raiz do projeto (nunca versionado no Git)
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
load_dotenv(os.path.join(BASE_DIR, ".env"))


class Settings(BaseSettings):
    model_config = SettingsConfigDict(case_sensitive=True, extra="ignore")

    PROJECT_NAME: str = "SGFrotas API"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"

    # Configurações do Banco de Dados PostgreSQL (definidas via .env)
    POSTGRES_HOST: str = os.getenv("POSTGRES_HOST", "localhost")
    POSTGRES_PORT: int = int(os.getenv("POSTGRES_PORT", "5432"))
    POSTGRES_DB: str = os.getenv("POSTGRES_DB", "sgfrotas")
    POSTGRES_USER: str = os.getenv("POSTGRES_USER", "postgres")
    POSTGRES_PASSWORD: str = os.getenv("POSTGRES_PASSWORD", "")
    POSTGRES_SCHEMA: str = os.getenv("POSTGRES_SCHEMA", "public")

    @property
    def DATABASE_URL(self) -> URL:
        return URL.create(
            drivername="postgresql+psycopg2",
            username=self.POSTGRES_USER,
            password=self.POSTGRES_PASSWORD,
            host=self.POSTGRES_HOST,
            port=self.POSTGRES_PORT,
            database=self.POSTGRES_DB,
            query={"sslmode": os.getenv("POSTGRES_SSLMODE", "prefer")},
        )

    @property
    def CORS_ORIGINS(self) -> List[str]:
        origins = [
            "http://localhost:5173",
            "http://localhost:5174",
            "http://localhost:5175",
            "http://localhost:8082",
            "http://127.0.0.1:5173",
            "http://127.0.0.1:5174",
            "http://127.0.0.1:5175",
            "http://127.0.0.1:8082",
        ]
        raw_extra = os.getenv("CORS_ORIGINS", "").strip()
        if raw_extra:
            extras: List[str] = []
            if raw_extra.startswith("["):
                try:
                    parsed = json.loads(raw_extra)
                    if isinstance(parsed, list):
                        extras = [str(item).strip() for item in parsed if str(item).strip()]
                except ValueError:
                    extras = []
            else:
                extras = [item.strip() for item in raw_extra.split(",") if item.strip()]
            for item in extras:
                if item not in origins:
                    origins.append(item)
        return origins

    # --- Configurações da API ValeCard (Integração REST via .env) ---
    VALECARD_BASE_URL: str = os.getenv("VALECARD_BASE_URL", "https://kissapi.valecard.com.br/core/services/frotaCliente")
    VALECARD_API_TOKEN: str = os.getenv("VALECARD_API_TOKEN", "")
    VALECARD_CONTRATO_CLIENTE: str = os.getenv("VALECARD_CONTRATO_CLIENTE", "")
    VALECARD_TIMEOUT_SECONDS: int = int(os.getenv("VALECARD_TIMEOUT_SECONDS", "30"))

    # --- Configurações IoT & Mensageria MQTT ---
    MQTT_ENABLED: bool = os.getenv("MQTT_ENABLED", "true").lower() in ("1", "true", "yes")
    MQTT_BROKER_HOST: str = os.getenv("MQTT_BROKER_HOST", "broker.hivemq.com")
    MQTT_BROKER_PORT: int = int(os.getenv("MQTT_BROKER_PORT", "1883"))
    MQTT_TOPIC_PREFIX: str = os.getenv("MQTT_TOPIC_PREFIX", "sgfrotas/iot/velocetech")
    MQTT_CLIENT_ID: str = os.getenv("MQTT_CLIENT_ID", "sgfrotas-backend-listener")


settings = Settings()
