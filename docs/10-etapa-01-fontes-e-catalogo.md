# Etapa 01 — Fontes de Dados e Catálogo de Provas

## Objetivo

Organizar as fontes oficiais das provas que serão usadas no MVP do **OQ+Cai** e criar o controle inicial dos arquivos baixados localmente.

Esta etapa não tem como objetivo classificar questões ainda. O objetivo é garantir que cada prova, gabarito e tema de redação tenha origem identificada, caminho local padronizado e status de processamento.

## Escopo desta etapa

### ENEM

- Provas oficiais do ENEM publicadas pelo Inep.
- Gabaritos oficiais.
- Aplicação regular.
- Primeiro recorte operacional: caderno azul, quando disponível.
- Anos iniciais do MVP: 2020 a 2025.

### UFRGS

- Provas do Vestibular UFRGS publicadas pela COPERSE.
- Gabaritos, quando disponíveis.
- Cadernos por dia de prova.
- Anos iniciais do MVP: 2020, 2022, 2023, 2024, 2025 e 2026, com verificação manual de disponibilidade.

> Observação: a ausência de determinado ano no catálogo não deve ser interpretada como erro. Alguns processos seletivos podem ter sido afetados por mudanças de calendário ou estrutura. A confirmação deve ser feita na fonte oficial antes de baixar e processar.

## Fontes oficiais

### ENEM

Fonte principal:

```text
https://www.gov.br/inep/pt-br/areas-de-atuacao/avaliacao-e-exames-educacionais/enem/provas-e-gabaritos
```

A página do Inep reúne provas e gabaritos de edições anteriores do ENEM.

### UFRGS

Fonte principal:

```text
https://www.ufrgs.br/coperse/
```

A página da COPERSE reúne informações dos processos seletivos e links para provas de vestibulares anteriores.

## Critério para baixar arquivos

Baixar somente arquivos necessários para o MVP:

1. ENEM — aplicação regular.
2. ENEM — preferencialmente caderno azul.
3. ENEM — prova e gabarito.
4. UFRGS — caderno de prova por dia.
5. UFRGS — gabaritos oficiais.
6. UFRGS — proposta/tema de redação, quando estiver dentro do caderno da prova.

## Convenção de diretórios locais

Os PDFs devem ficar apenas localmente, dentro de `data/raw/`.

Exemplo:

```text
data/raw/enem/2024/enem_2024_regular_dia1_azul_prova.pdf
data/raw/enem/2024/enem_2024_regular_dia1_azul_gabarito.pdf
data/raw/ufrgs/2024/ufrgs_2024_dia1_prova.pdf
data/raw/ufrgs/2024/ufrgs_2024_gabarito.pdf
```

Esses arquivos não devem ser versionados no GitHub.

## Catálogos desta etapa

Os arquivos de controle ficam em:

```text
data/catalog/enem_provas.csv
data/catalog/ufrgs_provas.csv
```

Esses CSVs devem ser versionados no GitHub, pois registram o inventário dos arquivos utilizados.

## Status dos arquivos

Usar os seguintes status:

| Status | Significado |
|---|---|
| `a_baixar` | Arquivo ainda não foi baixado |
| `baixado` | Arquivo foi baixado localmente |
| `a_verificar` | Fonte precisa ser confirmada manualmente |
| `processado` | Arquivo já passou por extração inicial |
| `revisado` | Extração/classificação foi revisada |
| `erro` | Houve erro no download ou processamento |

## Critérios de aceite

Esta etapa estará concluída quando:

- os catálogos de ENEM e UFRGS existirem;
- as fontes oficiais estiverem documentadas;
- os arquivos locais tiverem padrão de nome definido;
- o script de validação do catálogo executar sem erro estrutural;
- o projeto souber diferenciar arquivo baixado, pendente, processado e revisado.
