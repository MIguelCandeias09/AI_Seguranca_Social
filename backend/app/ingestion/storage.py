"""Onde ficam os PDFs originais. A chave começa pelo bucket: guias/<fonte_id>/<sha256>.pdf."""

from pathlib import Path
from typing import Protocol

import httpx


class PdfStore(Protocol):
    def put(self, key: str, data: bytes) -> None: ...


class LocalPdfStore:
    def __init__(self, raiz: Path) -> None:
        self.raiz = raiz

    def put(self, key: str, data: bytes) -> None:
        destino = self.raiz / key
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_bytes(data)


class SupabasePdfStore:
    """Supabase Storage pela API REST (D-008)."""

    def __init__(self, url: str, chave: str, transport: httpx.BaseTransport | None = None) -> None:
        self._http = httpx.Client(
            base_url=url.rstrip("/") + "/storage/v1/object/",
            headers={"apikey": chave, "Authorization": f"Bearer {chave}"},
            timeout=60,
            transport=transport,
        )

    def put(self, key: str, data: bytes) -> None:
        # x-upsert: a chave tem o hash, por isso reescrever é escrever o mesmo conteúdo.
        resposta = self._http.post(
            key, content=data, headers={"Content-Type": "application/pdf", "x-upsert": "true"}
        )
        if resposta.is_error:
            raise RuntimeError(f"upload de {key} falhou: {resposta.status_code} {resposta.text}")

    def close(self) -> None:
        self._http.close()
