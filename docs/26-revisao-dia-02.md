# Revisão Dia 02 — Estado do Projeto

## Diagnóstico

O pacote local possui avanços importantes da Etapa 02, mas não está íntegro como repositório de trabalho.

## Pontos OK

- Catálogos iniciais existem.
- `downloads_enem_mvp.csv` foi gerado com 24 registros.
- `links_ufrgs_descobertos.csv` possui 42 links.
- `downloads_ufrgs_mvp.csv` foi gerado com 42 registros.
- Scripts de descoberta e geração de catálogo existem.
- O script PowerShell `baixar_provas_catalogo.ps1` existe para contornar problema de SSL no Python/Windows.

## Pontos a corrigir

- Arquivos essenciais do commit inicial aparecem como removidos no Git:
  - `README.md`
  - `.gitignore`
  - `requirements.txt`
  - `pyproject.toml`
  - `docker-compose.yml`
  - `mkdocs.yml`
  - documentação base em `docs/00` até `docs/09`
  - scripts iniciais
  - prompts
  - SQL
  - pacote `src/oq_mais_cai`
  - testes
- Os PDFs ainda não foram baixados.
- Os catálogos `downloads_enem_mvp.csv` e `downloads_ufrgs_mvp.csv` estão com status `erro` por tentativas anteriores com falha SSL.
- O arquivo `links_enem_descobertos.csv` está vazio; para o ENEM, o caminho mais confiável no momento é usar `gerar_catalogo_enem_direto.py`.
- O campo `dia` da UFRGS precisa revisão manual, pois alguns registros podem ter inferência incorreta.

## Direção recomendada

1. Restaurar os arquivos básicos do projeto.
2. Usar o downloader PowerShell para baixar os PDFs.
3. Atualizar/verificar os catálogos.
4. Revisar manualmente o catálogo UFRGS.
5. Só então avançar para extração de questões.
