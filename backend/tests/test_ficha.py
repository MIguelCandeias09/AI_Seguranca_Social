from datetime import date
from pathlib import Path

import pytest

from app.ingestion.ficha import Ficha, ficha_do_texto, ler_ficha

FIXTURES = Path(__file__).parent / "fixtures"


@pytest.mark.parametrize(
    ("ficheiro", "esperado"),
    [
        ("7013.pdf", Ficha("7013", "4.45", date(2026, 5, 21))),
        ("N35J.pdf", Ficha("N35J", "4.12", date(2018, 3, 2))),
        ("faq-trabalhadores-independentes.pdf", Ficha(None, "09", date(2026, 1, 14))),
    ],
)
def test_guias_reais(ficheiro: str, esperado: Ficha) -> None:
    assert ler_ficha((FIXTURES / ficheiro).read_bytes()) == esperado


def ficha(titulo: str, data: str = "21 de maio de 2026") -> str:
    return f"FICHA TÉCNICA\nTÍTULO\nGuia Prático – X\n{titulo}\nDATA DE PUBLICAÇÃO\n{data}\n"


@pytest.mark.parametrize(
    ("titulo", "codigo", "versao"),
    [
        ("(v1.2)", None, "1.2"),  # IPSS: só versão
        ("(N40-B – V4.1)", "N40-B", "4.1"),  # código com hífen interno
        ("(3012A — v1.2)", "3012A", "1.2"),
        ("(4006 – v4.42.1)", "4006", "4.42.1"),
        ("(n35j - v4.12)", "N35J", "4.12"),  # código sempre em maiúsculas
        ("(7013 – v 4,45)", "7013", "4.45"),
        # Variantes encontradas na recolha completa de 2026-12-20:
        ("(2039 – v3. 07)", "2039", "3.07"),
        ("(N48 – v1 05)", "N48", "1.05"),
        ("(1010 – v.1.18)", "1010", "1.18"),
        ("(7021 – V.2)", "7021", "2"),
        ("(3015 – v-1.34)", "3015", "1.34"),
        ("(2004 V4.16)", "2004", "4.16"),
        ("(N 39 - v4.27)", "N39", "4.27"),
        ("(35 A – V4.07)", "35A", "4.07"),
        ("(N65 D – V1.03)", "N65D", "1.03"),
        ("(7017-A – v1.1)", "7017-A", "1.1"),
        ("(v.1.2)", None, "1.2"),
        ("(N08 – v.40)", "N08", "40"),  # erro do PDF (v4.40 no ficheiro): fica o que está escrito
        ("(3014 – v1.25 v1.26)", None, None),  # duas versões: ambíguo, não se escolhe
    ],
)
def test_variantes_de_codigo_e_versao(titulo: str, codigo: str | None, versao: str | None) -> None:
    f = ficha_do_texto(ficha(titulo))
    assert (f.codigo, f.versao) == (codigo, versao)


@pytest.mark.parametrize(
    ("data", "esperada"),
    [
        ("03 de junho de 2026", date(2026, 6, 3)),
        ("2 de Março de 2018", date(2018, 3, 2)),
        ("03/06/2026", date(2026, 6, 3)),
        ("29 outubro de 2025", date(2025, 10, 29)),  # guia 2047
        ("junho de 2026", None),  # sem dia: não se inventa
        ("31 de fevereiro de 2026", None),
        ("21 de mayo de 2026", None),
    ],
)
def test_datas(data: str, esperada: date | None) -> None:
    assert ficha_do_texto(ficha("(7013 – v4.45)", data)).publicado_em == esperada


def test_data_sem_de() -> None:
    texto = "FICHA TÉCNICA\n(7001 – v4.78)\nDATA PUBLICAÇÃO\n21 de maio de 2026\n"
    assert ficha_do_texto(texto).publicado_em == date(2026, 5, 21)


def test_sem_ficha_tecnica_fica_vazia() -> None:
    assert ficha_do_texto("Requerimento de Subsídio Parental\nv 2\n") == Ficha()


def test_pdf_ilegivel_da_ficha_vazia_sem_rebentar() -> None:
    assert ler_ficha(b"%PDF-1.7 isto nao e um pdf") == Ficha()
    assert ler_ficha(b"<html>erro</html>") == Ficha()
