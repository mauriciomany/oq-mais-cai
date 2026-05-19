"""Gera catálogo de downloads do MVP a partir dos links descobertos.

Uso:
    python scripts/gerar_downloads_mvp.py --origem data/catalog/links_enem_descobertos.csv --saida data/catalog/downloads_enem_mvp.csv --instituicao ENEM
    python scripts/gerar_downloads_mvp.py --origem data/catalog/links_ufrgs_descobertos.csv --saida data/catalog/downloads_ufrgs_mvp.csv --instituicao UFRGS
"""

from __future__ import annotations

import argparse
import csv
import re
from pathlib import Path
from urllib.parse import urlparse


def slugify(texto: str) -> str:
    texto = (texto or "").lower()
    troca = {
        "á": "a", "à": "a", "â": "a", "ã": "a",
        "é": "e", "ê": "e",
        "í": "i",
        "ó": "o", "ô": "o", "õ": "o",
        "ú": "u",
        "ç": "c",
    }
    for origem, destino in troca.items():
        texto = texto.replace(origem, destino)
    texto = re.sub(r"[^a-z0-9]+", "_", texto)
    texto = re.sub(r"_+", "_", texto).strip("_")
    return texto or "arquivo"


def nome_arquivo_por_url(url: str) -> str:
    nome = Path(urlparse(url or "").path).name
    return nome or "arquivo.pdf"


def destino_enem(linha: dict[str, str]) -> str:
    ano = linha.get("ano") or "sem_ano"
    tipo = linha.get("tipo_sugerido") or "arquivo"
    dia = linha.get("dia") or "dia_nao_identificado"
    caderno = linha.get("caderno") or "caderno_nao_identificado"
    nome_original = nome_arquivo_por_url(linha.get("url_origem", ""))
    return f"data/raw/enem/{ano}/{tipo}_{dia}_{caderno}_{nome_original}"


def destino_ufrgs(linha: dict[str, str]) -> str:
    ano = linha.get("ano") or "sem_ano"
    tipo = linha.get("tipo_sugerido") or "arquivo"
    dia = linha.get("dia") or "dia_nao_identificado"
    texto = slugify(linha.get("texto_link") or nome_arquivo_por_url(linha.get("url_origem", "")))
    nome_original = nome_arquivo_por_url(linha.get("url_origem", ""))
    return f"data/raw/ufrgs/{ano}/{tipo}_{dia}_{texto}_{nome_original}"


def manter_enem(linha: dict[str, str]) -> bool:
    if not (linha.get("url_origem") or "").strip():
        return False
    if linha.get("status_revisao") == "erro":
        return False
    if linha.get("tipo_sugerido") not in {"prova", "gabarito", "arquivo"}:
        return False

    aplicacao = linha.get("aplicacao_regular", "")
    if aplicacao and aplicacao != "sim":
        return False

    caderno = linha.get("caderno", "")
    dia = linha.get("dia", "")

    if caderno == "azul" and dia in {"dia_1", "dia_2"}:
        return True

    if not caderno or not dia:
        return True

    return False


def manter_ufrgs(linha: dict[str, str]) -> bool:
    if not (linha.get("url_origem") or "").strip():
        return False
    if linha.get("status_revisao") == "erro":
        return False
    return linha.get("tipo_sugerido") in {"prova", "gabarito", "redacao", "arquivo", ""}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--origem", required=True)
    parser.add_argument("--saida", required=True)
    parser.add_argument("--instituicao", required=True, choices=["ENEM", "UFRGS"])
    args = parser.parse_args()

    origem = Path(args.origem)
    saida = Path(args.saida)
    saida.parent.mkdir(parents=True, exist_ok=True)

    if not origem.exists():
        raise FileNotFoundError(f"Arquivo de origem não encontrado: {origem}")

    with origem.open("r", newline="", encoding="utf-8") as arquivo:
        reader = csv.DictReader(arquivo)
        linhas_origem = list(reader)

    linhas_saida: list[dict[str, str]] = []

    for linha in linhas_origem:
        if args.instituicao == "ENEM":
            if not manter_enem(linha):
                continue
            arquivo_destino = destino_enem(linha)
            processo = "ENEM"
            caderno = linha.get("caderno", "")
        else:
            if not manter_ufrgs(linha):
                continue
            arquivo_destino = destino_ufrgs(linha)
            processo = "Vestibular"
            caderno = linha.get("caderno", "")

        linhas_saida.append(
            {
                "instituicao": args.instituicao,
                "processo_seletivo": processo,
                "ano": linha.get("ano", ""),
                "tipo_arquivo": linha.get("tipo_sugerido", "") or "arquivo",
                "dia": linha.get("dia", ""),
                "caderno": caderno,
                "idioma": "portugues",
                "url_origem": linha.get("url_origem", ""),
                "arquivo_destino": arquivo_destino,
                "status": "pendente",
                "tamanho_bytes": "",
                "sha256": "",
                "observacao": f"Gerado automaticamente a partir de {origem}",
            }
        )

    campos = [
        "instituicao",
        "processo_seletivo",
        "ano",
        "tipo_arquivo",
        "dia",
        "caderno",
        "idioma",
        "url_origem",
        "arquivo_destino",
        "status",
        "tamanho_bytes",
        "sha256",
        "observacao",
    ]

    with saida.open("w", newline="", encoding="utf-8") as arquivo:
        writer = csv.DictWriter(arquivo, fieldnames=campos)
        writer.writeheader()
        writer.writerows(linhas_saida)

    print(f"Registros gerados: {len(linhas_saida)}")
    print(f"Arquivo gerado: {saida}")


if __name__ == "__main__":
    main()
