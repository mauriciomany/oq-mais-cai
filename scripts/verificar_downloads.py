"""Verifica arquivos baixados a partir de um catálogo CSV.

Uso:
    python scripts/verificar_downloads.py --catalogo data/catalog/downloads_enem.csv
"""

from __future__ import annotations

import argparse
import csv
import hashlib
from pathlib import Path


def calcular_sha256(caminho: Path) -> str:
    sha = hashlib.sha256()
    with caminho.open("rb") as arquivo:
        for bloco in iter(lambda: arquivo.read(1024 * 1024), b""):
            sha.update(bloco)
    return sha.hexdigest()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--catalogo", required=True, help="Caminho do CSV de catálogo.")
    args = parser.parse_args()

    caminho_catalogo = Path(args.catalogo)

    with caminho_catalogo.open("r", newline="", encoding="utf-8") as arquivo:
        reader = csv.DictReader(arquivo)
        linhas = list(reader)
        campos = list(reader.fieldnames or [])

    for campo in ["status", "tamanho_bytes", "sha256"]:
        if campo not in campos:
            campos.append(campo)

    total = 0
    existentes = 0
    ausentes = 0

    for linha in linhas:
        total += 1
        destino = Path((linha.get("arquivo_destino") or "").strip())

        if destino.exists():
            existentes += 1
            linha["status"] = "verificado"
            linha["tamanho_bytes"] = str(destino.stat().st_size)
            linha["sha256"] = calcular_sha256(destino)
            print(f"OK: {destino}")
        else:
            ausentes += 1
            if linha.get("status") not in ["pendente", "ignorado"]:
                linha["status"] = "erro"
            print(f"AUSENTE: {destino}")

    with caminho_catalogo.open("w", newline="", encoding="utf-8") as arquivo:
        writer = csv.DictWriter(arquivo, fieldnames=campos)
        writer.writeheader()
        writer.writerows(linhas)

    print("")
    print(f"Total: {total}")
    print(f"Existentes: {existentes}")
    print(f"Ausentes: {ausentes}")
    print(f"Catálogo atualizado: {caminho_catalogo}")


if __name__ == "__main__":
    main()
