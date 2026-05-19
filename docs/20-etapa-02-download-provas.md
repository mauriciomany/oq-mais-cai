# Etapa 02 — Download das Provas

## Objetivo

Organizar o download local das provas e gabaritos que serão usados na construção da base de conhecimento do OQ+Cai.

Esta etapa não classifica questões ainda. O objetivo é apenas criar uma coleção local confiável de arquivos-fonte.

## Fontes iniciais

### ENEM

Fonte oficial:

- Portal do Inep: Provas e Gabaritos do ENEM

### UFRGS

Fonte oficial:

- COPERSE/UFRGS: Provas de Processos Seletivos / Baixar Provas / Vestibular

## Decisão do projeto

Os arquivos PDF serão mantidos localmente nas pastas:

```text
data/raw/enem/
data/raw/ufrgs/
```

Essas pastas não serão versionadas no GitHub.

O GitHub deve armazenar:

- scripts de download;
- documentação;
- catálogos;
- metadados;
- exemplos pequenos.

## Padrão de controle

Cada arquivo baixado deve ter registro no catálogo com:

- instituição;
- processo seletivo;
- ano;
- tipo de arquivo;
- dia;
- caderno;
- idioma, quando aplicável;
- URL de origem;
- caminho local;
- status;
- tamanho;
- hash SHA-256.

## Status possíveis

| Status | Significado |
|---|---|
| `pendente` | Link identificado, mas arquivo ainda não baixado |
| `baixado` | Arquivo baixado localmente |
| `verificado` | Arquivo existe e teve hash calculado |
| `erro` | Houve falha no download ou verificação |
| `ignorado` | Link não será usado no MVP |

## Escopo inicial

### ENEM

Prioridade inicial:

- 2020 a 2025;
- prova regular;
- caderno azul, quando aplicável;
- dia 1 e dia 2;
- gabaritos correspondentes.

### UFRGS

Prioridade inicial:

- 2020 a 2026;
- cadernos de prova do vestibular;
- gabaritos;
- arquivos oficiais disponibilizados pela COPERSE.

## Observação

A descoberta automática de links pode precisar de revisão manual, porque os portais oficiais podem mudar a estrutura das páginas ou dos nomes dos arquivos.
