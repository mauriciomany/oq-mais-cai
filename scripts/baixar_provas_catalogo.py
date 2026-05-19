"""Baixa arquivos listados em um catálogo CSV.

Uso:
    python scripts/baixar_provas_catalogo.py --catalogo data/catalog/downloads_enem_mvp.csv
    python scripts/baixar_provas_catalogo.py --catalogo data/catalog/downloads_ufrgs_mvp.csv

Correções:
    - fallback controlado para erro SSL em ambiente local;
    - codificação de URLs com caracteres especiais;
    - atualização de status, tamanho e SHA-256 no catálogo.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import ssl
from pathlib import Path
from urllib.parse import quote, urlsplit, urlunsplit
from urllib.request import Request, urlopen


def normalizar_url(url: str) -> str:
    partes = urlsplit(url.strip())
    caminho = quote(partes.path, safe="/%")
    query = quote(partes.query, safe="=&?/:+%,")
    return urlunsplit((partes.scheme, partes.netloc, caminho, query, partes.fragment))


def calcular_sha256(caminho: Path) -> str:
    sha = hashlib.sha256()
    with caminho.open("rb") as arquivo:
        for bloco in iter(lambda: arquivo.read(1024 * 1024), b""):
            sha.update(bloco)
    return sha.hexdigest()


def baixar_bytes(url: str, ignorar_ssl: bool = False) -> bytes:
    request = Request(
        normalizar_url(url),
        headers={
            "User-Agent": "OQ+Cai/0.1",
            "Accept": "application/pdf,application/zip,application/octet-stream,*/*",
        },
    )
    if ignorar_ssl:
        contexto = ssl._create_unverified_context()
        with urlopen(request, timeout=180, context=contexto) as response:
            return response.read()

    with urlopen(request, timeout=180) as response:
        return response.read()


def baixar_arquivo(url: str, destino: Path, permitir_fallback_ssl: bool) -> str:
    destino.parent.mkdir(parents=True, exist_ok=True)

    try:
        destino.write_bytes(baixar_bytes(url, ignorar_ssl=False))
        return "download com validação SSL"
    except Exception as exc:
        msg = str(exc)
        erro_ssl = (
            "CERTIFICATE_VERIFY_FAILED" in msg
            or "certificate verify failed" in msg
            or "SSL" in msg
        )

        if not (erro_ssl and permitir_fallback_ssl):
            raise

        print(f"AVISO SSL: {msg}")
        print("Tentando novamente sem validação SSL para arquivo público...")
        destino.write_bytes(baixar_bytes(url, ignorar_ssl=True))
        return "download com fallback SSL"


def ler_catalogo(caminho: Path) -> tuple[list[str], list[dict[str, str]]]:
    if not caminho.exists():
        raise FileNotFoundError(f"Catálogo não encontrado: {caminho}")

    with caminho.open("r", newline="", encoding="utf-8") as arquivo:
        reader = csv.DictReader(arquivo)
        linhas = list(reader)
        campos = list(reader.fieldnames or [])

    for campo in ["status", "tamanho_bytes", "sha256", "observacao"]:
        if campo not in campos:
            campos.append(campo)

    return campos, linhas


def salvar_catalogo(caminho: Path, campos: list[str], linhas: list[dict[str, str]]) -> None:
    with caminho.open("w", newline="", encoding="utf-8") as arquivo:
        writer = csv.DictWriter(arquivo, fieldnames=campos)
        writer.writeheader()
        writer.writerows(linhas)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--catalogo", required=True, help="Caminho do CSV de catálogo.")
    parser.add_argument("--sobrescrever", action="store_true", help="Baixa novamente arquivos já existentes.")
    parser.add_argument(
        "--permitir-fallback-ssl",
        action="store_true",
        help="Permite fallback sem validação SSL para arquivos públicos oficiais, em ambiente local.",
    )
    args = parser.parse_args()

    caminho_catalogo = Path(args.catalogo)
    campos, linhas = ler_catalogo(caminho_catalogo)

    total = baixados = existentes = erros = 0

    for linha in linhas:
        total += 1
        url = (linha.get("url_origem") or "").strip()
        destino_txt = (linha.get("arquivo_destino") or "").strip()

        if not url:
            linha["status"] = linha.get("status") or "pendente"
            print(f"IGNORADO sem URL: {destino_txt}")
            continue

        if not destino_txt:
            linha["status"] = "erro"
            linha["observacao"] = (linha.get("observacao") or "") + " | arquivo_destino vazio"
            print(f"ERRO sem destino: {url}")
            erros += 1
            continue

        destino = Path(destino_txt)

        try:
            if destino.exists() and not args.sobrescrever:
                existentes += 1
                print(f"JÁ EXISTE: {destino}")
            else:
                print(f"Baixando: {url}")
                mensagem = baixar_arquivo(url, destino, args.permitir_fallback_ssl)
                baixados += 1
                print(f"OK: {destino} ({mensagem})")
                if "fallback SSL" in mensagem:
                    linha["observacao"] = (linha.get("observacao") or "") + " | baixado com fallback SSL"

            linha["status"] = "baixado"
            linha["tamanho_bytes"] = str(destino.stat().st_size)
            linha["sha256"] = calcular_sha256(destino)

        except Exception as exc:
            erros += 1
            linha["status"] = "erro"
            linha["observacao"] = (linha.get("observacao") or "") + f" | erro download: {exc}"
            print(f"ERRO: {url} -> {exc}")

    salvar_catalogo(caminho_catalogo, campos, linhas)

    print("")
    print(f"Total: {total}")
    print(f"Baixados agora: {baixados}")
    print(f"Já existentes: {existentes}")
    print(f"Erros: {erros}")
    print(f"Catálogo atualizado: {caminho_catalogo}")


if __name__ == "__main__":
    main()
