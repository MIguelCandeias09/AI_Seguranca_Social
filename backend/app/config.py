"""Configuração da aplicação, lida de variáveis de ambiente (e de `.env.local` em local)."""

import os
from pathlib import Path
from typing import Literal

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

AppEnv = Literal["local", "dev", "prod"]

ENV_FILE = Path(__file__).resolve().parents[1] / ".env.local"


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file_encoding="utf-8",
        extra="ignore",
        env_ignore_empty=True,
    )

    app_env: AppEnv = "local"
    database_url: SecretStr
    supabase_url: str | None = None
    supabase_service_key: SecretStr | None = None
    # Definidos pelas specs que os usam (004, 006, 007).
    llm_provider: str | None = None
    embeddings_model: str | None = None
    reranker_model: str | None = None
    lexical_backend: str | None = None


def get_settings(env_file: Path = ENV_FILE) -> Settings:
    # APP_ENV vem sempre do ambiente: um .env.local nunca pode fazer-se passar por prod.
    app_env = os.environ.get("APP_ENV", "local")
    # O pyright não conhece os argumentos que o pydantic-settings preenche do ambiente.
    return Settings(  # pyright: ignore[reportCallIssue]
        app_env=app_env,  # validado pelo pydantic: "producao" falha aqui
        _env_file=env_file if app_env == "local" else None,  # pyright: ignore[reportCallIssue]
    )


if __name__ == "__main__":
    for name, value in get_settings().model_dump().items():
        print(f"{name.upper()}={value}")
