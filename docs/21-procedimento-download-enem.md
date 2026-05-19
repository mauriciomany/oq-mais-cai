# Procedimento de Download — ENEM

## Fonte oficial

O download deve usar a página oficial de provas e gabaritos do ENEM mantida pelo Inep.

## Procedimento

1. Acessar a página oficial de provas e gabaritos do ENEM.
2. Identificar os anos do escopo inicial.
3. Baixar os cadernos e gabaritos.
4. Salvar os arquivos em `data/raw/enem/`.
5. Registrar ou atualizar os metadados em `data/catalog/downloads_enem.csv`.

## Padrão de armazenamento local

```text
data/raw/enem/{ano}/{nome_do_arquivo_original_ou_padronizado}.pdf
```

Exemplo:

```text
data/raw/enem/2024/enem_2024_dia_1_caderno_azul.pdf
data/raw/enem/2024/enem_2024_dia_1_gabarito_azul.pdf
```

## Critérios para o MVP

No MVP, priorizar:

- prova regular;
- caderno azul;
- provas objetivas;
- gabaritos;
- redação, quando estiver no caderno do dia 1.

## Observação sobre cadernos

O ENEM possui diferentes cores de caderno. Para o MVP, um único caderno por dia é suficiente para classificar conteúdos, desde que o gabarito correspondente seja associado corretamente.

Posteriormente, a base pode ser enriquecida com os demais cadernos, se necessário.
