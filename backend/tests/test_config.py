from pathlib import Path

import pytest
from pydantic import ValidationError

from app.config import get_settings

ENV_VARS = ["APP_ENV", "DATABASE_URL", "SUPABASE_SERVICE_KEY"]


@pytest.fixture(autouse=True)
def clean_env(monkeypatch: pytest.MonkeyPatch) -> None:
    for var in ENV_VARS:
        monkeypatch.delenv(var, raising=False)


@pytest.fixture
def env_file(tmp_path: Path) -> Path:
    path = tmp_path / ".env.local"
    path.write_text(
        "DATABASE_URL=postgresql://ficheiro\nSUPABASE_SERVICE_KEY=segredo\n", encoding="utf-8"
    )
    return path


def test_local_le_env_local(env_file: Path) -> None:
    settings = get_settings(env_file)
    assert settings.app_env == "local"
    assert settings.database_url.get_secret_value() == "postgresql://ficheiro"


def test_variavel_de_ambiente_ganha_ao_ficheiro(
    env_file: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("DATABASE_URL", "postgresql://ambiente")
    assert get_settings(env_file).database_url.get_secret_value() == "postgresql://ambiente"


def test_fora_de_local_ignora_env_local(env_file: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("APP_ENV", "prod")
    with pytest.raises(ValidationError, match="database_url"):
        get_settings(env_file)


def test_env_local_nao_muda_app_env(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    path = tmp_path / ".env.local"
    path.write_text("APP_ENV=prod\nDATABASE_URL=postgresql://x\n", encoding="utf-8")
    assert get_settings(path).app_env == "local"


def test_app_env_invalido_falha(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("APP_ENV", "producao")
    monkeypatch.setenv("DATABASE_URL", "postgresql://x")
    with pytest.raises(ValidationError, match="app_env"):
        get_settings()


def test_valor_vazio_conta_como_nao_definido(tmp_path: Path) -> None:
    path = tmp_path / ".env.local"
    path.write_text("DATABASE_URL=postgresql://x\nSUPABASE_SERVICE_KEY=\n", encoding="utf-8")
    assert get_settings(path).supabase_service_key is None


def test_env_local_com_bom(tmp_path: Path) -> None:
    # O PowerShell 5.1 grava UTF-8 com BOM; o python-dotenv descarta-o, e assim tem de continuar.
    path = tmp_path / ".env.local"
    path.write_text("DATABASE_URL=postgresql://bom\n", encoding="utf-8-sig")
    assert get_settings(path).database_url.get_secret_value() == "postgresql://bom"


def test_segredos_nao_aparecem_impressos(env_file: Path) -> None:
    dumped = str(get_settings(env_file).model_dump())
    assert "segredo" not in dumped
    assert "postgresql://ficheiro" not in dumped
