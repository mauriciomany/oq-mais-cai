from pathlib import Path


def test_estrutura_basica_existe():
    root = Path(__file__).resolve().parents[1]
    assert (root / "README.md").exists()
    assert (root / "docs").exists()
    assert (root / "data" / "catalog").exists()
    assert (root / "src" / "oq_mais_cai").exists()
