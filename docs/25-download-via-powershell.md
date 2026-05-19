# Download via PowerShell

## Motivo

O download via Python pode falhar no Windows com erro de certificado:

```text
CERTIFICATE_VERIFY_FAILED
unable to get local issuer certificate
```

Isso ocorre porque o Python pode usar uma cadeia de certificados diferente da usada pelo Windows/navegador.

## Solução adotada

Foi criado o script:

```text
scripts/baixar_provas_catalogo.ps1
```

Ele lê o catálogo CSV, baixa os arquivos para os caminhos definidos em `arquivo_destino`, calcula SHA-256 e atualiza:

- `status`;
- `tamanho_bytes`;
- `sha256`;
- `observacao`.

## Uso

```powershell
.\scripts\baixar_provas_catalogo.ps1 -Catalogo data/catalog/downloads_enem_mvp.csv
```

Com fallback SSL:

```powershell
.\scripts\baixar_provas_catalogo.ps1 -Catalogo data/catalog/downloads_enem_mvp.csv -IgnorarErroCertificado
```

## Observação

O fallback sem validação SSL é aceitável apenas para baixar arquivos públicos oficiais em ambiente local de desenvolvimento.
