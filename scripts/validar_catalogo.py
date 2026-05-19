"""Validação estrutural dos catálogos de fontes do projeto OQ+Cai.

Uso:
    python scripts/validar_catalogo.py
"""

from __future__ import annotations

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG_DIR = ROOT / "data" / "catalog"

STATUS_VALIDOS = {
    "a_baixar",
    "baixado",
    "a_verificar",
    "processado",
    "revisado",
    "erro",
}

COLUNAS_OBRIGATORIAS = {
    "id_fonte",
    "instituicao",
    "processo_seletivo",
    "ano",
    "tipo_arquivo",
    "arquivo_local",
    "url_pagina_fonte",
    "status",
}

ARQUIVOS_CATALOGO = [
    CATALOG_DIR / "enem_provas.csv",
    CATALOG_DIR / "ufrgs_provas.csv",
]


def validar_csv(caminho: Path) -> list[str]:
    erros: list[str] = []

    if not caminho.exists():
        return [f"Arquivo não encontrado: {caminho}"]

    with caminho.open("r", encoding="utf-8-sig", newline="") as arquivo:
        leitor = csv.DictReader(arquivo)
        colunas = set(leitor.fieldnames or [])
        faltantes = COLUNAS_OBRIGATORIAS - colunas

        if faltantes:
            erros.append(f"{caminho.name}: colunas obrigatórias ausentes: {sorted(faltantes)}")
            return erros

        ids: set[str] = set()

        for numero_linha, linha in enumerate(leitor, start=2):
            id_fonte = (linha.get("id_fonte") or "").strip()
            instituicao = (linha.get("instituicao") or "").strip()
            ano = (linha.get("ano") or "").strip()
            tipo_arquivo = (linha.get("tipo_arquivo") or "").strip()
            arquivo_local = (linha.get("arquivo_local") or "").strip()
            status = (linha.get("status") or "").strip()

            if not id_fonte:
                erros.append(f"{caminho.name}:{numero_linha}: id_fonte vazio")
            elif id_fonte in ids:
                erros.append(f"{caminho.name}:{numero_linha}: id_fonte duplicado: {id_fonte}")
            else:
                ids.add(id_fonte)

            if not instituicao:
                erros.append(f"{caminho.name}:{numero_linha}: instituicao vazia")

            if not ano.isdigit():
                erros.append(f"{caminho.name}:{numero_linha}: ano inválido: {ano}")

            if not tipo_arquivo:
                erros.append(f"{caminho.name}:{numero_linha}: tipo_arquivo vazio")

            if not arquivo_local:
                erros.append(f"{caminho.name}:{numero_linha}: arquivo_local vazio")

            if status not in STATUS_VALIDOS:
                erros.append(
                    f"{caminho.name}:{numero_linha}: status inválido: {status}. "
                    f"Use um destes: {sorted(STATUS_VALIDOS)}"
                )

    return erros


def main() -> int:
    todos_erros: list[str] = []

    for caminho in ARQUIVOS_CATALOGO:
        todos_erros.extend(validar_csv(caminho))

    if todos_erros:
        print("Erros encontrados nos catálogos:")
        for erro in todos_erros:
            print(f"- {erro}")
        return 1

    print("Catálogos validados com sucesso.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
