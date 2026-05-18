"""Script inicial para registrar arquivos no catálogo do OQ+Cai."""

from pathlib import Path


def main() -> None:
    base = Path(__file__).resolve().parents[1]
    print(f"Projeto OQ+Cai localizado em: {base}")
    print("Próximo passo: implementar registro de provas em data/catalog/.")


if __name__ == "__main__":
    main()
