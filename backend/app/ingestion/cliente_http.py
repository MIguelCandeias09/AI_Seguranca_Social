"""Cliente HTTP educado: respeita o robots.txt, faz no máximo 1 pedido/s e identifica-se."""

import time
from types import TracebackType
from urllib.parse import urlsplit
from urllib.robotparser import RobotFileParser

import httpx

USER_AGENT = "AI-Seguranca-Social/0.1 (+https://github.com/MIguelCandeias09/AI_Seguranca_Social)"
INTERVALO = 1.0  # segundos entre pedidos
MAX_PDF = 50 * 1024 * 1024  # limite do bucket no Storage


class ClienteEducado:
    def __init__(self, transport: httpx.BaseTransport | None = None) -> None:
        # Sem seguir redirecionamentos: um 3xx nunca nos leva para fora do site validado.
        self._http = httpx.Client(
            headers={"User-Agent": USER_AGENT}, timeout=30, transport=transport
        )
        self._robots: dict[str, RobotFileParser] = {}
        self._ultimo = float("-inf")

    def __enter__(self) -> "ClienteEducado":
        return self

    def __exit__(
        self, tipo: type[BaseException] | None, erro: BaseException | None, tb: TracebackType | None
    ) -> None:
        self._http.close()

    def get(self, url: str) -> httpx.Response:
        if not self._robots_de(url).can_fetch(USER_AGENT, url):
            raise PermissionError(f"o robots.txt não permite {url}")
        resposta = self._pedido(url)
        resposta.raise_for_status()  # também falha em 3xx
        return resposta

    def pdf(self, url: str) -> bytes:
        # shortcut: lê a resposta toda antes de ver o tamanho; o maior guia tem 4 MB.
        # Passar a stream se aparecerem ficheiros muito maiores.
        dados = self.get(url).content
        if not dados.startswith(b"%PDF-"):
            raise ValueError(f"não é um PDF: {url}")
        if len(dados) > MAX_PDF:
            raise ValueError(f"PDF com {len(dados)} bytes, acima do limite de {MAX_PDF}: {url}")
        return dados

    def _robots_de(self, url: str) -> RobotFileParser:
        partes = urlsplit(url)
        site = f"{partes.scheme}://{partes.netloc}"
        if site not in self._robots:
            resposta = self._pedido(site + "/robots.txt")
            robots = RobotFileParser()
            if resposta.status_code == 404:
                robots.parse([])  # sem robots.txt, tudo é permitido
            else:
                resposta.raise_for_status()
                robots.parse(resposta.text.splitlines())
            self._robots[site] = robots
        return self._robots[site]

    def _pedido(self, url: str) -> httpx.Response:
        espera = self._ultimo + INTERVALO - time.monotonic()
        if espera > 0:
            time.sleep(espera)
        try:
            return self._http.get(url)
        finally:
            self._ultimo = time.monotonic()  # conta a partir do fim, mesmo se o pedido falhar
