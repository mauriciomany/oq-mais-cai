"""Cria a estrutura local de dados do projeto OQ+Cai.

As pastas criadas por este script são usadas localmente para armazenar PDFs,
arquivos intermediários e resultados processados.

Uso:
    python scripts/criar_estrutura_dados_locais.py
"""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

PASTAS = [
    "data/raw/enem",
    "data/raw/ufrgs",
    "data/interim/enem",
    "data/interim/ufrgs",
    "data/processed/enem",
    "data/processed/ufrgs",
    "outputs/rankings",
    "outputs/dashboards",
]


def main() -> int:
    for pasta in PASTAS:
        caminho = ROOT / pasta
        caminho.mkdir(parents=True, exist_ok=True)
        print(f"OK: {caminho}")

    print("Estrutura local de dados criada/verificada com sucesso.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
