import pytest
from psycopg_pool import PoolTimeout
from pydantic import SecretStr, ValidationError

from app.config import Settings, get_settings
from app.db import create_pool


def test_select_1() -> None:
    try:
        settings = get_settings()
    except ValidationError:
        pytest.skip("sem DATABASE_URL: corre `supabase start` e cria backend/.env.local")
    with create_pool(settings) as pool, pool.connection() as conn:
        assert conn.execute("select 1").fetchone() == (1,)


def test_base_de_dados_inacessivel_falha_depressa() -> None:
    # Porta 1: nada escuta lá, a ligação é recusada.
    settings = Settings(database_url=SecretStr("postgresql://x:y@127.0.0.1:1/z"))
    with pytest.raises(PoolTimeout):
        create_pool(settings, timeout=1)
