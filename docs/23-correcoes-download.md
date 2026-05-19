# Correções da Etapa 02 — Download das Provas

## Problemas corrigidos

### 1. Arquivo ausente

O arquivo `scripts/gerar_downloads_mvp.py` estava ausente no projeto local, impedindo a geração dos catálogos:

- `data/catalog/downloads_enem_mvp.csv`
- `data/catalog/downloads_ufrgs_mvp.csv`

### 2. Descoberta do ENEM

A página principal do Inep funciona como índice. Como a estrutura do portal pode mudar, foi incluído também o script `gerar_catalogo_enem_direto.py`, que gera diretamente o catálogo do MVP com os padrões oficiais de URL do Inep.

### 3. SSL da UFRGS

O site da COPERSE pode gerar erro de certificado em alguns ambientes Python/Windows. O script `descobrir_links_ufrgs.py` agora tenta acesso normal e, caso ocorra erro SSL, faz uma segunda tentativa controlada para leitura pública.

## Scripts principais

- `gerar_catalogo_enem_direto.py`: gera catálogo de download do ENEM sem depender de scraping.
- `descobrir_links_ufrgs.py`: descobre links da COPERSE/UFRGS.
- `gerar_downloads_mvp.py`: transforma links descobertos em catálogo de download.
- `baixar_provas_catalogo.py`: baixa os arquivos listados no catálogo.
- `verificar_downloads.py`: verifica arquivos locais e calcula SHA-256.
