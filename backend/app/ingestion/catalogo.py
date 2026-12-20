"""Catálogo dos guias práticos: validação da resposta da API, filtro das traduções e tipo."""

import re
from typing import Literal

from pydantic import BaseModel, Field, field_validator

SITE = "https://www.seg-social.pt/"
URL_CATALOGO = SITE + "ptss/rest/public/pssd/practical-guide?skip=0&take=250"

# Cada upload acrescenta ao nome do ficheiro um sufixo aleatório de 22 caracteres.
_SUFIXO = re.compile(r"-[A-Za-z0-9_-]{22}\.pdf$")
_LINGUA_TITULO = re.compile(r"\s(EN|FR|ES)$")
# (?<![A-Z]): "PessoaSingularEN" é tradução, uma palavra em maiúsculas acabada em "ES" não.
_LINGUA_FICHEIRO = re.compile(r"(?<![A-Z])(EN|FR|ES)$")


class Documento(BaseModel):
    filename: str
    url: str

    @field_validator("url")
    @classmethod
    def _so_do_site(cls, url: str) -> str:
        # Fronteira de confiança: a API nunca nos manda descarregar de outro sítio.
        if not url.startswith(SITE):
            raise ValueError(f"url fora de {SITE}: {url}")
        return url


class Item(BaseModel):
    # Vai para a chave do Storage: sem "/" nem "..", nunca sai de guias/<id>/.
    id: str = Field(pattern=r"^[A-Za-z0-9_-]+$")
    name: str
    document: Documento

    @field_validator("name")
    @classmethod
    def _espacos(cls, name: str) -> str:
        return " ".join(name.split())  # há títulos com espaços a mais no início e no meio


class _Resposta(BaseModel):
    total_count: int = Field(alias="totalCount")
    items: list[Item]


def ler_catalogo(dados: bytes) -> list[Item]:
    """Valida a resposta da API e devolve só os guias em português, pela ordem da API."""
    resposta = _Resposta.model_validate_json(dados)
    if resposta.total_count > len(resposta.items):
        raise ValueError(
            f"o catálogo tem {resposta.total_count} itens e só vieram {len(resposta.items)}:"
            " aumentar o take em URL_CATALOGO"
        )
    return [item for item in resposta.items if not e_traducao(item)]


def e_traducao(item: Item) -> bool:
    nome = _SUFIXO.sub("", item.document.filename)
    return bool(_LINGUA_TITULO.search(item.name) or _LINGUA_FICHEIRO.search(nome))


def tipo(item: Item) -> Literal["guia", "faq"]:
    return "faq" if "perguntas frequentes" in item.name.lower() else "guia"
