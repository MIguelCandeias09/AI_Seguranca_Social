"""Recolha dos guias práticos (spec 002): `uv run python -m app.ingestion.crawl [--limit N]`."""

import argparse
import hashlib
import logging
import sys
from collections import Counter
from contextlib import closing

import psycopg
from psycopg.rows import TupleRow

from app.config import get_settings
from app.ingestion.catalogo import URL_CATALOGO, ler_catalogo, tipo
from app.ingestion.cliente_http import ClienteEducado
from app.ingestion.ficha import ler_ficha
from app.ingestion.storage import PdfStore, SupabasePdfStore
from app.ingestion.versoes import PdfRecolhido, atualizar_titulo, registar, url_em_vigor

log = logging.getLogger(__name__)

RESUMO = ["novo", "versao_nova", "mesmo_pdf", "igual", "sem_versao", "falhado"]


def recolher(
    cliente: ClienteEducado,
    conn: psycopg.Connection[TupleRow],
    store: PdfStore,
    limit: int | None = None,
) -> Counter[str]:
    """Recolhe os guias do catálogo; uma falha num guia não para os outros."""
    contagem: Counter[str] = Counter()
    # Sem catálogo não há nada a fazer: aqui uma falha para tudo.
    for item in ler_catalogo(cliente.get(URL_CATALOGO).content)[:limit]:
        try:
            url = item.document.url
            if url_em_vigor(conn, item.id) == url:  # D-007: url igual, PDF igual
                atualizar_titulo(conn, item.id, item.name)
                contagem["igual"] += 1
                continue
            dados = cliente.pdf(url)
            sha = hashlib.sha256(dados).hexdigest()
            ficha = ler_ficha(dados)
            key = f"guias/{item.id}/{sha}.pdf"
            # Primeiro o Storage: nenhuma linha da base de dados aponta para um PDF em falta.
            store.put(key, dados)
            pdf = PdfRecolhido(item.id, item.name, tipo(item), url, sha, key, ficha)
            resultado = registar(conn, pdf)
            log.info("%s: %s (%s %s)", resultado, item.name, ficha.codigo, ficha.versao)
            contagem[resultado] += 1
            if ficha.versao is None:  # depois do registar: só conta o que ficou gravado
                log.warning("sem versão na ficha técnica: %s (%s)", item.name, item.id)
                contagem["sem_versao"] += 1
        except Exception:
            log.exception("falhou: %s (%s)", item.name, item.id)
            contagem["falhado"] += 1
    return contagem


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Recolhe os guias práticos do seg-social.pt.")
    parser.add_argument("--limit", type=int, help="só os N primeiros guias do catálogo")
    args = parser.parse_args(argv)
    if args.limit is not None and args.limit < 1:
        parser.error("--limit tem de ser 1 ou mais")
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s")

    settings = get_settings()
    if not (settings.supabase_url and settings.supabase_service_key):
        parser.error("faltam SUPABASE_URL e SUPABASE_SERVICE_KEY (ver backend/.env.example)")
    store = SupabasePdfStore(
        settings.supabase_url, settings.supabase_service_key.get_secret_value()
    )
    # autocommit: cada guia é gravado na sua transação, sem esperar pelo fim da recolha.
    with (
        ClienteEducado() as cliente,
        closing(store),
        psycopg.connect(
            settings.database_url.get_secret_value(), autocommit=True, connect_timeout=10
        ) as conn,
    ):
        contagem = recolher(cliente, conn, store, args.limit)

    print(" ".join(f"{nome}={contagem[nome]}" for nome in RESUMO))
    return 1 if contagem["falhado"] else 0


if __name__ == "__main__":
    sys.exit(main())
