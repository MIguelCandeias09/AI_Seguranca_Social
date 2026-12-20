import json
from pathlib import Path
from typing import Any

import pytest
from pydantic import ValidationError

from app.ingestion.catalogo import ler_catalogo, tipo

CATALOGO = (Path(__file__).parent / "fixtures" / "catalogo.json").read_bytes()


def resposta(items: list[dict[str, Any]], total: int | None = None) -> bytes:
    total = len(items) if total is None else total
    return json.dumps({"totalCount": total, "items": items}).encode()


def item(**kw: Any) -> dict[str, Any]:
    doc = {
        "filename": "7013-X-v4-45-e9RkOkoAImI69bzsgZIwcQ.pdf",
        "url": "https://www.seg-social.pt/a.pdf",
    }
    return {"id": "id1", "name": "Guia Prático X", "document": doc, **kw}


def test_catalogo_gravado_da_142_guias_em_portugues() -> None:
    guias = ler_catalogo(CATALOGO)
    assert len(json.loads(CATALOGO)["items"]) == 202
    assert len(guias) == 142


def test_traducoes_sem_lingua_no_titulo_tambem_saem() -> None:
    ficheiros = {g.document.filename for g in ler_catalogo(CATALOGO)}
    assert not any(f.startswith("6004-PrestacoesDesempregoMontanteUnico-EN") for f in ficheiros)
    assert not any(
        f.startswith("2004--DeclaracaoSituacaoContributivaPessoaColetivaPessoaSingularEN")
        for f in ficheiros
    )
    # As versões em português desses dois continuam.
    assert any(f.startswith("6004-PrestacoesDesempregoMontanteUnico-") for f in ficheiros)
    assert any(
        f.startswith("2004--DeclaracaoSituacaoContributivaPessoaColetivaPessoaSingular-")
        for f in ficheiros
    )


def test_faq_tem_tipo_proprio() -> None:
    faq = [g.name for g in ler_catalogo(CATALOGO) if tipo(g) == "faq"]
    assert len(faq) == 2
    assert all("Perguntas Frequentes" in nome for nome in faq)


def test_titulo_sem_espacos_a_mais() -> None:
    (guia,) = ler_catalogo(resposta([item(name="  Guia  Prático   X ")]))
    assert guia.name == "Guia Prático X"


def test_catalogo_incompleto_aborta() -> None:
    with pytest.raises(ValueError, match="aumentar o take"):
        ler_catalogo(resposta([item()], total=300))


def test_item_sem_documento_falha() -> None:
    with pytest.raises(ValidationError):
        ler_catalogo(resposta([item(document=None)]))


@pytest.mark.parametrize("fonte_id", ["x/../../outro-bucket/y", "..", "a/b", ""])
def test_id_que_sairia_da_pasta_do_guia_falha(fonte_id: str) -> None:
    with pytest.raises(ValidationError):
        ler_catalogo(resposta([item(id=fonte_id)]))


def test_url_fora_do_site_falha() -> None:
    doc = {"filename": "a.pdf", "url": "https://outro.site/a.pdf"}
    with pytest.raises(ValidationError, match="url fora"):
        ler_catalogo(resposta([item(document=doc)]))
