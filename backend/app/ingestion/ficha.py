"""Código, versão e data de publicação lidos da ficha técnica de um guia (pág. 2 do PDF).

O que não estiver na ficha fica nulo: nunca se inventa (ex.: só mês e ano dá data nula).
"""

import io
import logging
import re
import unicodedata
from dataclasses import dataclass
from datetime import date

from pypdf import PdfReader

log = logging.getLogger(__name__)


@dataclass(frozen=True)
class Ficha:
    codigo: str | None = None
    versao: str | None = None  # texto: "4.2" e "4.20" são versões diferentes
    publicado_em: date | None = None


_TRACOS = str.maketrans(dict.fromkeys("\u2010\u2011\u2012\u2013\u2014\u2212", "-"))
_FICHA = re.compile(r"FICHA\s+T[ÉE]CNICA", re.IGNORECASE)
# Variantes reais: "v4.45", "V4.12", "v.1.18", "v-1.34", "v 09", "v3. 07", "v1 05".
_VERSAO = r"v[.-]?\s*(?P<versao>\d+(?:\s*[.,]\s*\d+|\s+\d+)*)"
# "(7013 - v4.45)", "(N40-B - V4.1)", "(N 39 - v4.27)", "(2004 V4.16)" ou só "(v1.2)".
_CODIGO_VERSAO = re.compile(
    r"\(\s*(?:(?P<codigo>[A-Z]{0,2}\s?\d{1,4}(?:\s?-?\s?[A-Z])?)\s*-?\s*)?" + _VERSAO + r"\s*\)",
    re.IGNORECASE,
)
# Sem parênteses, a versão fica no fim da linha do título: "... Independentes v 09".
_VERSAO_FIM_LINHA = re.compile(r"\b" + _VERSAO + r"\s*$", re.IGNORECASE | re.MULTILINE)
_DATA = re.compile(
    r"DATA\s+(?:DE\s+)?PUBLICA\S*\s+(?:"
    r"(?P<dia>\d{1,2})\s+(?:de\s+)?(?P<mes>[a-zç]+)\s+de\s+(?P<ano>\d{4})"
    r"|(?P<dia_n>\d{1,2})[/.-](?P<mes_n>\d{1,2})[/.-](?P<ano_n>\d{4}))",
    re.IGNORECASE,
)
_MESES = "janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro"
_MES = {nome: i for i, nome in enumerate(_MESES.split(), start=1)}


def ler_ficha(pdf: bytes) -> Ficha:
    """Lê a ficha das páginas 1 a 3; um PDF ilegível (cifrado, estragado) dá uma ficha vazia."""
    try:
        paginas = PdfReader(io.BytesIO(pdf)).pages[:3]
        texto = "\n".join(p.extract_text() or "" for p in paginas)
    except Exception as erro:  # ficheiro de fora: qualquer falha do pypdf não pode parar a recolha
        log.warning("PDF ilegível para a ficha técnica: %s: %s", type(erro).__name__, erro)
        return Ficha()
    return ficha_do_texto(texto)


def ficha_do_texto(texto: str) -> Ficha:
    texto = unicodedata.normalize("NFKC", texto).translate(_TRACOS)
    inicio = _FICHA.search(texto)
    ficha = texto[inicio.start() :] if inicio else texto

    codigo = versao = None
    if m := _CODIGO_VERSAO.search(ficha):
        codigo, versao = m["codigo"], m["versao"]
    elif inicio and (m := _VERSAO_FIM_LINHA.search(ficha)):
        versao = m["versao"]
    return Ficha(
        codigo=re.sub(r"\s", "", codigo).upper() if codigo else None,
        versao=re.sub(r"\s*[.,]\s*|\s+", ".", versao) if versao else None,
        publicado_em=_data(ficha),
    )


def _data(texto: str) -> date | None:
    m = _DATA.search(texto)
    if not m:
        return None
    try:
        if m["dia"]:
            mes = _MES.get(m["mes"].lower())
            return date(int(m["ano"]), mes, int(m["dia"])) if mes else None
        return date(int(m["ano_n"]), int(m["mes_n"]), int(m["dia_n"]))
    except ValueError:  # ex.: 31 de fevereiro
        return None
