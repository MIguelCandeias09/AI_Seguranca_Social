"""Ligação ao Postgres (psycopg 3) com pool de ligações."""

from psycopg_pool import ConnectionPool

from app.config import Settings


def create_pool(settings: Settings, timeout: float = 10.0) -> ConnectionPool:
    # wait=True: falha já no arranque se a base de dados não responder, em vez de no 1.º pedido.
    pool: ConnectionPool = ConnectionPool(settings.database_url.get_secret_value(), open=False)
    try:
        pool.open(wait=True, timeout=timeout)
    except Exception:
        pool.close()  # sem isto, as threads do pool ficam a tentar ligar para sempre
        raise
    return pool
