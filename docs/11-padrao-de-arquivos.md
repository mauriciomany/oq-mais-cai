# Padrão de Arquivos e Identificadores

## Objetivo

Definir um padrão de nomes para arquivos locais, identificadores de prova e identificadores de questão.

A padronização evita ambiguidades durante a extração, classificação e geração de rankings.

## Padrão para arquivos ENEM

Formato:

```text
enem_{ano}_{aplicacao}_{dia}_{caderno}_{tipo}.pdf
```

Exemplos:

```text
enem_2024_regular_dia1_azul_prova.pdf
enem_2024_regular_dia1_azul_gabarito.pdf
enem_2024_regular_dia2_azul_prova.pdf
enem_2024_regular_dia2_azul_gabarito.pdf
```

Campos:

| Campo | Exemplo | Observação |
|---|---|---|
| `ano` | `2024` | Ano da prova |
| `aplicacao` | `regular` | Regular, reaplicacao, PPL etc. |
| `dia` | `dia1` | Dia da aplicação |
| `caderno` | `azul` | Cor do caderno |
| `tipo` | `prova` | Prova ou gabarito |

## Padrão para arquivos UFRGS

Formato:

```text
ufrgs_{ano}_{dia}_{tipo}.pdf
```

Exemplos:

```text
ufrgs_2024_dia1_prova.pdf
ufrgs_2024_dia2_prova.pdf
ufrgs_2024_gabarito.pdf
```

Quando a COPERSE disponibilizar cadernos por área ou por disciplina, o nome pode ser estendido:

```text
ufrgs_2024_dia1_linguagens_humanas_matematica_prova.pdf
```

## Identificador de fonte

Cada linha dos catálogos deve ter um `id_fonte` único.

Exemplos:

```text
ENEM_2024_REGULAR_DIA1_AZUL_PROVA
ENEM_2024_REGULAR_DIA1_AZUL_GABARITO
UFRGS_2024_DIA1_PROVA
UFRGS_2024_GABARITO
```

## Identificador de questão

Formato recomendado:

```text
{instituicao}_{ano}_{prova}_{numero_questao}
```

Exemplos:

```text
ENEM_2024_DIA1_001
ENEM_2024_DIA2_136
UFRGS_2024_DIA1_015
```

## Regra para arquivos grandes

Os PDFs, arquivos intermediários e bases processadas completas devem ficar fora do GitHub no MVP.

Devem ser versionados:

- catálogos CSV;
- exemplos pequenos;
- scripts;
- documentação;
- SQL;
- prompts.

Não devem ser versionados:

- PDFs completos;
- bancos locais;
- exports grandes;
- arquivos temporários;
- resultados gerados automaticamente.
