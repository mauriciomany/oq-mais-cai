# Dados do Projeto

Esta pasta organiza os dados usados pelo OQ+Cai.

## Estrutura

```text
catalog/    Catálogo dos arquivos baixados e processados
samples/    Exemplos pequenos de dados versionáveis
raw/        PDFs e arquivos originais usados apenas localmente
interim/    Dados intermediários usados apenas localmente
processed/  Dados finais gerados localmente
```

## Regra de versionamento

As pastas `raw/`, `interim/` e `processed/` não devem ser versionadas com arquivos grandes.

Apenas arquivos `.gitkeep` serão mantidos nessas pastas para preservar a estrutura.
