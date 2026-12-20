"""Guias e versões na base de dados: a versão em vigor e o registo de um PDF recolhido."""

from dataclasses import dataclass
from typing import Literal

from psycopg import Connection
from psycopg.rows import TupleRow

from app.ingestion.ficha import Ficha

Resultado = Literal["novo", "mesmo_pdf", "versao_nova"]


@dataclass(frozen=True)
class PdfRecolhido:
    fonte_id: str
    titulo: str
    tipo: Literal["guia", "faq"]
    url: str
    sha256: str
    storage_key: str
    ficha: Ficha


def url_em_vigor(conn: Connection[TupleRow], fonte_id: str) -> str | None:
    row = conn.execute(
        """
        select v.url from guides g
        join guide_versions v on v.guide_id = g.id and v.valid_to is null
        where g.fonte_id = %s
        """,
        (fonte_id,),
    ).fetchone()
    return row[0] if row else None


def atualizar_titulo(conn: Connection[TupleRow], fonte_id: str, titulo: str) -> None:
    conn.execute(
        "update guides set titulo = %s where fonte_id = %s and titulo <> %s",
        (titulo, fonte_id, titulo),
    )


def registar(conn: Connection[TupleRow], pdf: PdfRecolhido) -> Resultado:
    """Grava o PDF como versão em vigor do guia, numa só transação."""
    f = pdf.ficha
    with conn.transaction():
        row = conn.execute(
            """
            insert into guides (fonte_id, codigo, titulo, tipo) values (%s, %s, %s, %s)
            on conflict (fonte_id) do update set
              codigo = coalesce(excluded.codigo, guides.codigo),  -- um nulo nunca apaga um código
              titulo = excluded.titulo,
              tipo = excluded.tipo
            returning id
            """,
            (pdf.fonte_id, f.codigo, pdf.titulo, pdf.tipo),
        ).fetchone()
        assert row is not None  # insert ... returning devolve sempre uma linha
        guide_id = row[0]
        # for update: duas recolhas em paralelo não abrem duas versões do mesmo guia.
        atual = conn.execute(
            "select id, sha256 from guide_versions"
            " where guide_id = %s and valid_to is null for update",
            (guide_id,),
        ).fetchone()
        if atual and atual[1] == pdf.sha256:
            conn.execute("update guide_versions set url = %s where id = %s", (pdf.url, atual[0]))
            return "mesmo_pdf"
        if atual:
            conn.execute("update guide_versions set valid_to = now() where id = %s", (atual[0],))
        conn.execute(
            """
            insert into guide_versions (guide_id, versao, publicado_em, sha256, url, storage_key)
            values (%s, %s, %s, %s, %s, %s)
            """,
            (guide_id, f.versao, f.publicado_em, pdf.sha256, pdf.url, pdf.storage_key),
        )
        return "versao_nova" if atual else "novo"
