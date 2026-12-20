from dataclasses import replace
from datetime import date

import psycopg
import pytest
from psycopg.rows import TupleRow

from app.ingestion.ficha import Ficha
from app.ingestion.versoes import PdfRecolhido, atualizar_titulo, registar, url_em_vigor

Conn = psycopg.Connection[TupleRow]
SHA_A = "a" * 64
SHA_B = "b" * 64


BASE = PdfRecolhido(
    fonte_id="id-7013",
    titulo="Complemento por Dependência",
    tipo="guia",
    url="https://x/1.pdf",
    sha256=SHA_A,
    storage_key="guias/id-7013/a.pdf",
    ficha=Ficha("7013", "4.45", date(2026, 5, 21)),
)


def pdf(sha: str = SHA_A, url: str = BASE.url, **kw: object) -> PdfRecolhido:
    return replace(BASE, sha256=sha, url=url, **kw)


def versoes(conn: Conn) -> list[tuple[str, str, bool]]:
    rows = conn.execute(
        "select sha256, url, valid_to is null from guide_versions order by id"
    ).fetchall()
    return [(r[0], r[1], r[2]) for r in rows]


def test_primeira_recolha_cria_guia_e_versao_em_vigor(conn: Conn) -> None:
    assert registar(conn, pdf()) == "novo"
    assert conn.execute("select fonte_id, codigo, tipo from guides").fetchall() == [
        ("id-7013", "7013", "guia")
    ]
    assert versoes(conn) == [(SHA_A, "https://x/1.pdf", True)]
    assert url_em_vigor(conn, "id-7013") == "https://x/1.pdf"
    assert url_em_vigor(conn, "outro") is None


def test_mesmo_pdf_com_url_novo_so_atualiza_o_url(conn: Conn) -> None:
    registar(conn, pdf())
    assert registar(conn, pdf(url="https://x/2.pdf")) == "mesmo_pdf"
    assert versoes(conn) == [(SHA_A, "https://x/2.pdf", True)]


def test_hash_novo_fecha_a_anterior_e_abre_outra(conn: Conn) -> None:
    registar(conn, pdf())
    assert registar(conn, pdf(SHA_B, "https://x/2.pdf")) == "versao_nova"
    assert versoes(conn) == [(SHA_A, "https://x/1.pdf", False), (SHA_B, "https://x/2.pdf", True)]
    # A anterior fecha no mesmo instante em que a nova abre: sem buracos no histórico.
    fecho, abertura = conn.execute(
        "select min(valid_to), max(valid_from) from guide_versions"
    ).fetchone() or (None, None)
    assert fecho == abertura


def test_codigo_nulo_nao_apaga_o_existente(conn: Conn) -> None:
    registar(conn, pdf())
    registar(conn, pdf(SHA_B, ficha=Ficha()))
    assert conn.execute("select codigo from guides").fetchone() == ("7013",)


def test_titulo_atualizado_sem_versao_nova(conn: Conn) -> None:
    registar(conn, pdf())
    atualizar_titulo(conn, "id-7013", "Título novo")
    assert conn.execute("select titulo from guides").fetchone() == ("Título novo",)
    assert len(versoes(conn)) == 1


def test_duas_versoes_em_vigor_sao_recusadas(conn: Conn) -> None:
    registar(conn, pdf())
    with pytest.raises(psycopg.errors.UniqueViolation):
        conn.execute(
            "insert into guide_versions (guide_id, sha256, url, storage_key)"
            " select id, %s, 'u', 'k' from guides",
            (SHA_B,),
        )


def test_mesmo_codigo_noutro_guia_falha(conn: Conn) -> None:
    registar(conn, pdf())
    with pytest.raises(psycopg.errors.UniqueViolation):
        registar(conn, pdf(fonte_id="outro-id"))
