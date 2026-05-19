# Procedimento de Download — UFRGS

## Fonte oficial

O download deve usar a página da COPERSE/UFRGS, na área de Provas de Processos Seletivos.

## Procedimento

1. Acessar a página da COPERSE.
2. Entrar em `Baixar Provas`.
3. Selecionar `Vestibular`.
4. Escolher o ano desejado.
5. Baixar cadernos, gabaritos e arquivos complementares.
6. Salvar os arquivos em `data/raw/ufrgs/`.
7. Registrar ou atualizar os metadados em `data/catalog/downloads_ufrgs.csv`.

## Padrão de armazenamento local

```text
data/raw/ufrgs/{ano}/{nome_do_arquivo_original_ou_padronizado}.pdf
```

Exemplo:

```text
data/raw/ufrgs/2025/ufrgs_2025_dia_1_prova.pdf
data/raw/ufrgs/2025/ufrgs_2025_dia_1_gabarito.pdf
```

## Critérios para o MVP

No MVP, priorizar:

- cadernos oficiais do Concurso Vestibular;
- gabaritos;
- documentos com redação;
- anos de 2020 a 2026, conforme disponibilidade.

## Observação sobre a UFRGS

A organização dos arquivos da UFRGS pode variar entre anos. Por isso, a classificação no catálogo deve ser mais descritiva e aceitar observações.
