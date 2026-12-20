import httpx
import pytest

from app.ingestion import cliente_http
from app.ingestion.cliente_http import USER_AGENT, ClienteEducado

ROBOTS = "User-Agent: *\nDisallow: /privado/\n"


class Relogio:
    """Substitui o módulo time: o sleep avança o relógio em vez de esperar."""

    def __init__(self) -> None:
        self.agora = 100.0
        self.esperas: list[float] = []

    def monotonic(self) -> float:
        return self.agora

    def sleep(self, segundos: float) -> None:
        self.esperas.append(segundos)
        self.agora += segundos


@pytest.fixture(autouse=True)
def relogio(monkeypatch: pytest.MonkeyPatch) -> Relogio:
    r = Relogio()
    monkeypatch.setattr(cliente_http, "time", r)
    return r


def cliente(
    pedidos: list[httpx.Request], respostas: dict[str, httpx.Response] | None = None
) -> ClienteEducado:
    def responder(pedido: httpx.Request) -> httpx.Response:
        pedidos.append(pedido)
        if pedido.url.path == "/robots.txt":
            return httpx.Response(200, text=ROBOTS)
        return (respostas or {}).get(pedido.url.path, httpx.Response(200, content=b"%PDF-1.7 x"))

    return ClienteEducado(httpx.MockTransport(responder))


def test_user_agent_em_todos_os_pedidos_e_robots_lido_uma_vez() -> None:
    pedidos: list[httpx.Request] = []
    with cliente(pedidos) as c:
        c.get("https://site.pt/a")
        c.get("https://site.pt/b")
    assert [p.url.path for p in pedidos] == ["/robots.txt", "/a", "/b"]
    assert all(p.headers["User-Agent"] == USER_AGENT for p in pedidos)


def test_url_proibido_no_robots_nao_e_pedido() -> None:
    pedidos: list[httpx.Request] = []
    with cliente(pedidos) as c, pytest.raises(PermissionError):
        c.get("https://site.pt/privado/x.pdf")
    assert [p.url.path for p in pedidos] == ["/robots.txt"]


def test_um_pedido_por_segundo(relogio: Relogio) -> None:
    with cliente([]) as c:
        c.get("https://site.pt/a")  # robots.txt + /a: o 2.º espera 1 s
        relogio.agora += 0.3  # trabalho entre pedidos conta para o intervalo
        c.get("https://site.pt/b")
    assert relogio.esperas == pytest.approx([1.0, 0.7])


def test_sem_robots_txt_tudo_e_permitido() -> None:
    def responder(pedido: httpx.Request) -> httpx.Response:
        return httpx.Response(404 if pedido.url.path == "/robots.txt" else 200)

    with ClienteEducado(httpx.MockTransport(responder)) as c:
        assert c.get("https://site.pt/a").status_code == 200


@pytest.mark.parametrize(
    ("resposta", "erro"),
    [
        (httpx.Response(200, text="<html>erro</html>"), ValueError),
        (httpx.Response(404), httpx.HTTPStatusError),
        (
            httpx.Response(302, headers={"Location": "https://outro.pt/a.pdf"}),
            httpx.HTTPStatusError,
        ),
    ],
)
def test_pdf_invalido_falha(resposta: httpx.Response, erro: type[Exception]) -> None:
    with cliente([], {"/a.pdf": resposta}) as c, pytest.raises(erro):
        c.pdf("https://site.pt/a.pdf")


def test_pdf_valido() -> None:
    with cliente([]) as c:
        assert c.pdf("https://site.pt/a.pdf") == b"%PDF-1.7 x"
