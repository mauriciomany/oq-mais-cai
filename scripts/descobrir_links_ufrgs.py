"""Descobre links de provas e gabaritos nas páginas da COPERSE/UFRGS.

Saída:
    data/catalog/links_ufrgs_descobertos.csv
"""

from __future__ import annotations

import csv
import re
import ssl
from dataclasses import dataclass
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin
from urllib.request import Request, urlopen

ANOS_MVP = [2026, 2025, 2024, 2023, 2022, 2020]
SAIDA = Path("data/catalog/links_ufrgs_descobertos.csv")


@dataclass
class Link:
    href: str
    texto: str
    contexto: str


class LinkParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.links: list[Link] = []
        self._href: str | None = None
        self._text_parts: list[str] = []
        self._contexto_atual: str = ""

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag.lower() == "a":
            self._href = dict(attrs).get("href")
            self._text_parts = []

    def handle_data(self, data: str) -> None:
        texto = " ".join(data.split())
        if not texto:
            return
        if self._href:
            self._text_parts.append(texto)
        else:
            self._contexto_atual = f"{self._contexto_atual} {texto}".strip()[-300:]

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() == "a" and self._href:
            self.links.append(Link(self._href, " ".join(self._text_parts).strip(), self._contexto_atual))
            self._href = None
            self._text_parts = []


def baixar_html(url: str) -> str:
    req = Request(url, headers={"User-Agent": "OQ+Cai/0.1"})
    try:
        with urlopen(req, timeout=90) as resp:
            return resp.read().decode("utf-8", errors="replace")
    except Exception as exc:
        msg = str(exc)
        if "CERTIFICATE_VERIFY_FAILED" not in msg and "SSL" not in msg:
            raise
        print(f"AVISO: falha SSL em {url}. Tentando leitura pública sem validação.")
        ctx = ssl._create_unverified_context()
        with urlopen(req, timeout=90, context=ctx) as resp:
            return resp.read().decode("utf-8", errors="replace")


def parse_links(url: str) -> list[Link]:
    parser = LinkParser()
    parser.feed(baixar_html(url))
    return [Link(urljoin(url, l.href), l.texto, l.contexto) for l in parser.links]


def inferir_tipo(texto: str, url: str) -> str:
    combinado = f"{texto} {url}".lower()
    if "gabarito" in combinado:
        return "gabarito"
    if "redação" in combinado or "redacao" in combinado:
        return "redacao"
    if "prova" in combinado or "caderno" in combinado:
        return "prova"
    return "arquivo"


def inferir_dia(texto: str, url: str) -> str:
    combinado = f"{texto} {url}".lower()
    if re.search(r"1[ºo]?\s*dia|dia[_\s-]*1", combinado):
        return "dia_1"
    if re.search(r"2[ºo]?\s*dia|dia[_\s-]*2", combinado):
        return "dia_2"
    return ""


def paginas_por_ano() -> list[tuple[int, str]]:
    paginas = []
    for ano in ANOS_MVP:
        if ano == 2026:
            paginas.append((ano, f"https://www.ufrgs.br/coperse/aquisicao-de-provas/cv-{ano}/"))
        else:
            paginas.append((ano, f"https://www.ufrgs.br/coperse/cv-{ano}/"))
    return paginas


def main() -> None:
    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    linhas: list[dict[str, str]] = []

    for ano, pagina in paginas_por_ano():
        print(f"Lendo UFRGS {ano}: {pagina}")
        try:
            links = parse_links(pagina)
        except Exception as exc:
            linhas.append({
                "instituicao": "UFRGS", "ano": str(ano), "pagina_origem": pagina,
                "texto_link": f"ERRO AO ACESSAR PÁGINA: {exc}", "url_origem": "",
                "tipo_sugerido": "", "dia": "", "status_revisao": "erro"
            })
            continue

        for link in links:
            combinado = f"{link.href} {link.texto} {link.contexto}".lower()
            if not any(ext in combinado for ext in [".pdf", ".zip"]):
                continue

            linhas.append({
                "instituicao": "UFRGS",
                "ano": str(ano),
                "pagina_origem": pagina,
                "texto_link": link.texto,
                "url_origem": link.href,
                "tipo_sugerido": inferir_tipo(link.texto, link.href),
                "dia": inferir_dia(f"{link.texto} {link.contexto}", link.href),
                "status_revisao": "pendente",
            })

    campos = ["instituicao", "ano", "pagina_origem", "texto_link", "url_origem", "tipo_sugerido", "dia", "status_revisao"]
    with SAIDA.open("w", newline="", encoding="utf-8") as arq:
        writer = csv.DictWriter(arq, fieldnames=campos)
        writer.writeheader()
        writer.writerows(linhas)

    print(f"Links encontrados: {len(linhas)}")
    print(f"Arquivo gerado: {SAIDA}")


if __name__ == "__main__":
    main()
