"""Gera diretamente o catálogo de download do ENEM para o MVP.

Este script não depende de scraping da página do gov.br.
Ele usa o padrão oficial de URLs do Inep para provas e gabaritos:

    https://download.inep.gov.br/enem/provas_e_gabaritos/{ANO}_PV_impresso_D1_CD1.pdf
    https://download.inep.gov.br/enem/provas_e_gabaritos/{ANO}_GB_impresso_D1_CD1.pdf

Escopo:
    - anos 2020 a 2025;
    - prova impressa regular;
    - caderno 1 / azul;
    - dia 1 e dia 2;
    - prova e gabarito.

Saída:
    data/catalog/downloads_enem_mvp.csv
"""

from __future__ import annotations

import csv
from pathlib import Path

ANOS = [2025, 2024, 2023, 2022, 2021, 2020]
DIAS = ["D1", "D2"]
TIPOS = [
    ("PV", "prova"),
    ("GB", "gabarito"),
]
BASE_URL = "https://download.inep.gov.br/enem/provas_e_gabaritos"
SAIDA = Path("data/catalog/downloads_enem_mvp.csv")


def dia_normalizado(dia: str) -> str:
    return "dia_1" if dia == "D1" else "dia_2"


def main() -> None:
    SAIDA.parent.mkdir(parents=True, exist_ok=True)

    linhas = []

    for ano in ANOS:
        for dia in DIAS:
            for sigla, tipo in TIPOS:
                nome = f"{ano}_{sigla}_impresso_{dia}_CD1.pdf"
                url = f"{BASE_URL}/{nome}"
                destino = f"data/raw/enem/{ano}/{tipo}_{dia_normalizado(dia)}_azul_{nome}"

                linhas.append(
                    {
                        "instituicao": "ENEM",
                        "processo_seletivo": "ENEM",
                        "ano": str(ano),
                        "tipo_arquivo": tipo,
                        "dia": dia_normalizado(dia),
                        "caderno": "azul",
                        "idioma": "portugues",
                        "url_origem": url,
                        "arquivo_destino": destino,
                        "status": "pendente",
                        "tamanho_bytes": "",
                        "sha256": "",
                        "observacao": "Gerado por padrão direto oficial do Inep para o MVP",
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

    with SAIDA.open("w", newline="", encoding="utf-8") as arquivo:
        writer = csv.DictWriter(arquivo, fieldnames=campos)
        writer.writeheader()
        writer.writerows(linhas)

    print(f"Registros gerados: {len(linhas)}")
    print(f"Arquivo gerado: {SAIDA}")


if __name__ == "__main__":
    main()
