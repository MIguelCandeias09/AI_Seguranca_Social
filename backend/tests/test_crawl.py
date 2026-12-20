from pathlib import Path
from typing import Any

import httpx
import psycopg
import pytest
from psycopg.rows import TupleRow

from app.ingestion import cliente_http
from app.ingestion.catalogo import URL_CATALOGO
from app.ingestion.cliente_http import ClienteEducado
from app.ingestion.crawl import recolher
from app.ingestion.storage import LocalPdfStore

Conn = psycopg.Connection[TupleRow]
FIXTURES = Path(__file__).parent / "fixtures"
FICHEIROS = "https://www.seg-social.pt/storage1/files/"


class Site:
    """Simula o seg-social.pt: robots.txt, API do catálogo e PDFs. Conta os pedidos."""

    def __init__(self, itens: list[dict[str, Any]], pdfs: dict[str, bytes]) -> None:
        self.itens = itens
        self.pdfs = pdfs
        self.pedidos: list[str] = []

    def responder(self, pedido: httpx.Request) -> httpx.Response:
        url = str(pedido.url)
        self.pedidos.append(url)
        if pedido.url.path == "/robots.txt":
            return httpx.Response(200, text="User-Agent: *\nDisallow:\n")
        if url == URL_CATALOGO:
            return httpx.Response(200, json={"totalCount": len(self.itens), "items": self.itens})
        return httpx.Response(200, content=self.pdfs[url])

    def pedidos_de_pdf(self) -> list[str]:
        return [u for u in self.pedidos if u.startswith(FICHEIROS)]


def item(fonte_id: str, nome: str, ficheiro: str) -> dict[str, Any]:
    url = FICHEIROS + ficheiro
    return {"id": fonte_id, "name": nome, "document": {"filename": ficheiro, "url": url}}


@pytest.fixture(autouse=True)
def sem_esperas(monkeypatch: pytest.MonkeyPatch) -> None:
    class Relogio:
        @staticmethod
        def monotonic() -> float:
            return 0.0

        @staticmethod
        def sleep(_: float) -> None: ...

    monkeypatch.setattr(cliente_http, "time", Relogio)


@pytest.fixture
def site() -> Site:
    itens = [
        item("id-7013", "Guia Prático Complemento por Dependência", "7013-a.pdf"),
        item("id-faq", "Perguntas Frequentes - Trabalhadores Independentes", "faq-a.pdf"),
        item("id-7013-en", "Guia Prático Complemento por Dependência EN", "7013-EN-a.pdf"),
    ]
    pdfs = {
        FICHEIROS + "7013-a.pdf": (FIXTURES / "7013.pdf").read_bytes(),
        FICHEIROS + "faq-a.pdf": (FIXTURES / "faq-trabalhadores-independentes.pdf").read_bytes(),
    }
    return Site(itens, pdfs)


def correr(site: Site, conn: Conn, raiz: Path, limit: int | None = None) -> dict[str, int]:
    with ClienteEducado(httpx.MockTransport(site.responder)) as cliente:
        return dict(recolher(cliente, conn, LocalPdfStore(raiz), limit))


def test_primeira_recolha_grava_guias_e_pdfs(site: Site, conn: Conn, tmp_path: Path) -> None:
    assert correr(site, conn, tmp_path) == {"novo": 2}
    assert conn.execute("select fonte_id, codigo, tipo from guides order by id").fetchall() == [
        ("id-7013", "7013", "guia"),
        ("id-faq", None, "faq"),
    ]
    for (key,) in conn.execute("select storage_key from guide_versions").fetchall():
        assert (tmp_path / key).is_file()
    assert len(site.pedidos_de_pdf()) == 2  # a tradução nunca é descarregada


def test_segunda_recolha_nao_descarrega_nada(site: Site, conn: Conn, tmp_path: Path) -> None:
    correr(site, conn, tmp_path)
    site.pedidos.clear()
    site.itens[0]["name"] = "Guia Prático Complemento por Dependência (novo título)"

    assert correr(site, conn, tmp_path) == {"igual": 2}
    assert site.pedidos_de_pdf() == []
    assert conn.execute("select count(*) from guide_versions").fetchone() == (2,)
    titulo = conn.execute("select titulo from guides where fonte_id = 'id-7013'").fetchone()
    assert titulo == ("Guia Prático Complemento por Dependência (novo título)",)


def test_pdf_novo_cria_versao_nova(site: Site, conn: Conn, tmp_path: Path) -> None:
    correr(site, conn, tmp_path)
    novo = FICHEIROS + "7013-b.pdf"
    site.itens[0]["document"]["url"] = novo
    site.pdfs[novo] = (FIXTURES / "N35J.pdf").read_bytes()  # outro conteúdo, outro hash

    assert correr(site, conn, tmp_path) == {"versao_nova": 1, "igual": 1}
    em_vigor = conn.execute(
        "select v.url from guide_versions v join guides g on g.id = v.guide_id"
        " where g.fonte_id = 'id-7013' and v.valid_to is null"
    ).fetchall()
    assert em_vigor == [(novo,)]


def test_um_guia_que_falha_nao_para_os_outros(site: Site, conn: Conn, tmp_path: Path) -> None:
    site.pdfs[FICHEIROS + "7013-a.pdf"] = b"<html>erro</html>"
    assert correr(site, conn, tmp_path) == {"falhado": 1, "novo": 1}
    assert conn.execute("select fonte_id from guides").fetchall() == [("id-faq",)]


def test_limit(site: Site, conn: Conn, tmp_path: Path) -> None:
    assert correr(site, conn, tmp_path, limit=1) == {"novo": 1}
