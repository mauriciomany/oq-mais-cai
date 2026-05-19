param(
    [Parameter(Mandatory = $true)]
    [string]$Catalogo,

    [switch]$Sobrescrever,

    [switch]$IgnorarErroCertificado
)

$ErrorActionPreference = "Stop"

function Get-Sha256 {
    param([string]$Caminho)
    return (Get-FileHash -Path $Caminho -Algorithm SHA256).Hash.ToLower()
}

function Ensure-Columns {
    param(
        [array]$Rows,
        [string[]]$Columns
    )

    foreach ($row in $Rows) {
        foreach ($column in $Columns) {
            if (-not ($row.PSObject.Properties.Name -contains $column)) {
                $row | Add-Member -MemberType NoteProperty -Name $column -Value ""
            }
        }
    }

    return $Rows
}

function ConvertTo-AbsolutePath {
    param([string]$PathValue)

    if ([System.IO.Path]::IsPathRooted($PathValue)) {
        return $PathValue
    }

    return (Join-Path (Get-Location) $PathValue)
}

function Invoke-Download {
    param(
        [string]$Url,
        [string]$Destino
    )

    $destinoDir = Split-Path -Parent $Destino
    if (!(Test-Path $destinoDir)) {
        New-Item -ItemType Directory -Force -Path $destinoDir | Out-Null
    }

    # Codifica espaços e caracteres especiais sem mexer em URLs já válidas.
    $uri = [System.Uri]::new($Url)

    Invoke-WebRequest `
        -Uri $uri.AbsoluteUri `
        -OutFile $Destino `
        -UseBasicParsing `
        -Headers @{ "User-Agent" = "OQ+Cai/0.1" }
}

if (!(Test-Path $Catalogo)) {
    Write-Error "Catálogo não encontrado: $Catalogo"
    exit 1
}

if ($IgnorarErroCertificado) {
    Write-Host "AVISO: validação SSL desabilitada para esta sessão do PowerShell."
    if ($PSVersionTable.PSVersion.Major -ge 7) {
        # No PowerShell 7+, usaremos -SkipCertificateCheck quando disponível.
        $script:UsarSkipCertificateCheck = $true
    } else {
        # Windows PowerShell 5.1: fallback global na sessão atual.
        [System.Net.ServicePointManager]::ServerCertificateValidationCallback = { $true }
        $script:UsarSkipCertificateCheck = $false
    }
} else {
    $script:UsarSkipCertificateCheck = $false
}

$linhas = Import-Csv -Path $Catalogo
$linhas = Ensure-Columns -Rows $linhas -Columns @("status", "tamanho_bytes", "sha256", "observacao")

$total = 0
$baixados = 0
$existentes = 0
$erros = 0

foreach ($linha in $linhas) {
    $total++

    $url = ($linha.url_origem | ForEach-Object { "$_".Trim() })
    $destinoRelativo = ($linha.arquivo_destino | ForEach-Object { "$_".Trim() })

    if ([string]::IsNullOrWhiteSpace($url)) {
        Write-Host "IGNORADO sem URL: $destinoRelativo"
        if ([string]::IsNullOrWhiteSpace($linha.status)) {
            $linha.status = "pendente"
        }
        continue
    }

    if ([string]::IsNullOrWhiteSpace($destinoRelativo)) {
        Write-Host "ERRO sem destino: $url"
        $linha.status = "erro"
        $linha.observacao = "$($linha.observacao) | arquivo_destino vazio"
        $erros++
        continue
    }

    $destino = ConvertTo-AbsolutePath -PathValue $destinoRelativo

    try {
        if ((Test-Path $destino) -and (-not $Sobrescrever)) {
            Write-Host "JÁ EXISTE: $destinoRelativo"
            $existentes++
        } else {
            Write-Host "Baixando: $url"

            $destinoDir = Split-Path -Parent $destino
            if (!(Test-Path $destinoDir)) {
                New-Item -ItemType Directory -Force -Path $destinoDir | Out-Null
            }

            if ($IgnorarErroCertificado -and $PSVersionTable.PSVersion.Major -ge 7) {
                Invoke-WebRequest `
                    -Uri ([System.Uri]::new($url).AbsoluteUri) `
                    -OutFile $destino `
                    -UseBasicParsing `
                    -SkipCertificateCheck `
                    -Headers @{ "User-Agent" = "OQ+Cai/0.1" }
            } else {
                Invoke-WebRequest `
                    -Uri ([System.Uri]::new($url).AbsoluteUri) `
                    -OutFile $destino `
                    -UseBasicParsing `
                    -Headers @{ "User-Agent" = "OQ+Cai/0.1" }
            }

            Write-Host "OK: $destinoRelativo"
            $baixados++
        }

        $arquivo = Get-Item $destino
        $linha.status = "baixado"
        $linha.tamanho_bytes = "$($arquivo.Length)"
        $linha.sha256 = Get-Sha256 -Caminho $destino

        if ($IgnorarErroCertificado -and ($linha.observacao -notlike "*fallback SSL*")) {
            $linha.observacao = "$($linha.observacao) | baixado com fallback SSL via PowerShell"
        }
    }
    catch {
        Write-Host "ERRO: $url -> $($_.Exception.Message)"
        $linha.status = "erro"
        $linha.observacao = "$($linha.observacao) | erro download PowerShell: $($_.Exception.Message)"
        $erros++
    }
}

$linhas | Export-Csv -Path $Catalogo -NoTypeInformation -Encoding UTF8

Write-Host ""
Write-Host "Total: $total"
Write-Host "Baixados agora: $baixados"
Write-Host "Já existentes: $existentes"
Write-Host "Erros: $erros"
Write-Host "Catálogo atualizado: $Catalogo"
