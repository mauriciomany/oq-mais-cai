"""Descobre links de provas e gabaritos nas páginas oficiais do ENEM.

Atenção:
    Se este script encontrar 0 links por mudança no portal gov.br,
    use `python scripts/gerar_catalogo_enem_direto.py`.

Saída:
    data/catalog/links_enem_descobertos.csv
"""

from __future__ import annotations

import csv
import re
from dataclasses import dataclass
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin
from urllib.request import Request, urlopen

URL_ENEM = "https://www.gov.br/inep/pt-br/areas-de-atuacao/avaliacao-e-exames-educacionais/enem/provas-e-gabaritos"
ANOS_MVP = [2025, 2024, 2023, 2022, 2021, 2020]
SAIDA = Path("data/catalog/links_enem_descobertos.csv")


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
    with urlopen(req, timeout=90) as resp:
        return resp.read().decode("utf-8", errors="replace")


def parse_links(url: str) -> list[Link]:
    parser = LinkParser()
    parser.feed(baixar_html(url))
    return [Link(urljoin(url, l.href), l.texto, l.contexto) for l in parser.links]


def inferir_tipo(texto: str, url: str) -> str:
    combinado = f"{texto} {url}".lower()
    if "gabarito" in combinado or "_gb_" in combinado or "/gb_" in combinado:
        return "gabarito"
    return "prova"


def inferir_dia(texto: str, url: str) -> str:
    combinado = f"{texto} {url}".lower()
    if re.search(r"d1|dia[_\s-]*1|1º dia|1o dia", combinado):
        return "dia_1"
    if re.search(r"d2|dia[_\s-]*2|2º dia|2o dia", combinado):
        return "dia_2"
    return ""


def inferir_caderno(texto: str, url: str) -> str:
    combinado = f"{texto} {url}".lower()
    if "azul" in combinado or "cd1" in combinado or "cd7" in combinado:
        return "azul"
    if "amarelo" in combinado or "cd2" in combinado or "cd5" in combinado:
        return "amarelo"
    if "branco" in combinado or "cd3" in combinado:
        return "branco"
    if "verde" in combinado or "cd4" in combinado or "cd8" in combinado:
        return "verde"
    if "cinza" in combinado or "cd6" in combinado:
        return "cinza"
    return ""


def aplicacao_regular(texto: str, contexto: str, url: str) -> str:
    combinado = f"{texto} {contexto} {url}".lower()
    termos_excluir = ["reaplicação", "reaplicacao", "ppl", "libras", "braile", "ledor", "ampliada", "superampliada"]
    return "nao" if any(t in combinado for t in termos_excluir) else "sim"


def main() -> None:
    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    linhas: list[dict[str, str]] = []

    for ano in ANOS_MVP:
        pagina = f"{URL_ENEM}/{ano}"
        print(f"Lendo ENEM {ano}: {pagina}")
        try:
            links = parse_links(pagina)
        except Exception as exc:
            linhas.append({
                "instituicao": "ENEM", "ano": str(ano), "pagina_origem": pagina,
                "texto_link": f"ERRO AO ACESSAR PÁGINA: {exc}", "url_origem": "",
                "tipo_sugerido": "", "dia": "", "caderno": "",
                "aplicacao_regular": "", "status_revisao": "erro"
            })
            continue

        for link in links:
            combinado = f"{link.href} {link.texto} {link.contexto}".lower()
            if not any(ext in combinado for ext in [".pdf", ".zip"]):
                continue

            linhas.append({
                "instituicao": "ENEM",
                "ano": str(ano),
                "pagina_origem": pagina,
                "texto_link": link.texto,
                "url_origem": link.href,
                "tipo_sugerido": inferir_tipo(link.texto, link.href),
                "dia": inferir_dia(f"{link.texto} {link.contexto}", link.href),
                "caderno": inferir_caderno(f"{link.texto} {link.contexto}", link.href),
                "aplicacao_regular": aplicacao_regular(link.texto, link.contexto, link.href),
                "status_revisao": "pendente",
            })

    campos = ["instituicao", "ano", "pagina_origem", "texto_link", "url_origem", "tipo_sugerido", "dia", "caderno", "aplicacao_regular", "status_revisao"]
    with SAIDA.open("w", newline="", encoding="utf-8") as arq:
        writer = csv.DictWriter(arq, fieldnames=campos)
        writer.writeheader()
        writer.writerows(linhas)

    print(f"Links encontrados: {len(linhas)}")
    print(f"Arquivo gerado: {SAIDA}")

    if len(linhas) == 0:
        print("")
        print("AVISO: nenhum link encontrado por scraping.")
        print("Use: python scripts/gerar_catalogo_enem_direto.py")


if __name__ == "__main__":
    main()
