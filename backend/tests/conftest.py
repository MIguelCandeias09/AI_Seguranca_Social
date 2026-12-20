from collections.abc import Iterator
from pathlib import Path

import psycopg
import pytest
from psycopg.rows import TupleRow
from pydantic import ValidationError

from app.config import get_settings

MIGRACAO = next((Path(__file__).parents[2] / "supabase" / "migrations").glob("*_guias.sql"))


@pytest.fixture
def conn() -> Iterator[psycopg.Connection[TupleRow]]:
    """Ligação com as tabelas da spec 002 num esquema temporário; tudo é desfeito no fim."""
    try:
        url = get_settings().database_url.get_secret_value()
    except ValidationError:
        pytest.skip("sem DATABASE_URL: corre `supabase start` e cria backend/.env.local")
    with psycopg.connect(url) as conn:
        # Esquema próprio: não toca nas tabelas reais (em local já existem) e funciona no CI,
        # onde as migrações não são aplicadas.
        conn.execute("create schema teste_002")
        conn.execute("set local search_path to teste_002")
        conn.execute(MIGRACAO.read_text(encoding="utf-8").encode())
        yield conn
        conn.rollback()
