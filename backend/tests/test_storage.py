from pathlib import Path

import httpx
import pytest

from app.ingestion.storage import LocalPdfStore, SupabasePdfStore

KEY = "guias/id-7013/" + "a" * 64 + ".pdf"


def test_local_escreve_na_chave(tmp_path: Path) -> None:
    LocalPdfStore(tmp_path).put(KEY, b"%PDF-1")
    assert (tmp_path / KEY).read_bytes() == b"%PDF-1"


def test_supabase_faz_o_post_certo() -> None:
    pedidos: list[httpx.Request] = []

    def responder(pedido: httpx.Request) -> httpx.Response:
        pedidos.append(pedido)
        return httpx.Response(200, json={"Key": KEY})

    store = SupabasePdfStore("http://sb.local/", "chave", httpx.MockTransport(responder))
    store.put(KEY, b"%PDF-1")
    store.close()

    (p,) = pedidos
    assert (p.method, str(p.url)) == ("POST", f"http://sb.local/storage/v1/object/{KEY}")
    assert p.headers["apikey"] == "chave"
    assert p.headers["Authorization"] == "Bearer chave"
    assert p.headers["Content-Type"] == "application/pdf"
    assert p.headers["x-upsert"] == "true"
    assert p.content == b"%PDF-1"


def test_supabase_erro_lanca_com_a_mensagem_do_servidor() -> None:
    transport = httpx.MockTransport(lambda _: httpx.Response(400, text="Bucket not found"))
    store = SupabasePdfStore("http://sb.local", "chave", transport)
    with pytest.raises(RuntimeError, match="400 Bucket not found"):
        store.put(KEY, b"%PDF-1")
