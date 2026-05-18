# Modelo de Dados

## Objetivo

Definir a estrutura inicial do banco de dados do OQ+Cai.

## Entidades principais

- instituição;
- processo seletivo;
- prova;
- questão;
- alternativa;
- gabarito;
- área de conhecimento;
- disciplina;
- tema;
- subtema;
- classificação da questão;
- tema de redação;
- eixo de redação;
- fonte de arquivo.

## Tabelas iniciais

### `instituicao`

Armazena instituições e organizadores de prova.

Exemplos:

- ENEM/Inep;
- UFRGS.

### `processo_seletivo`

Representa o processo associado à prova.

Exemplos:

- ENEM Regular;
- Vestibular UFRGS.

### `prova`

Representa uma prova específica de um processo seletivo.

Exemplos:

- ENEM 2024 Dia 1 Caderno Azul;
- UFRGS Vestibular 2025.

### `questao`

Armazena enunciado, número, gabarito e metadados da questão.

### `alternativa`

Armazena alternativas de múltipla escolha.

### `tema`

Armazena os temas da taxonomia.

### `subtema`

Armazena subtemas vinculados a um tema.

### `questao_classificacao`

Relaciona uma questão com tema, subtema, tipo de cobrança, dificuldade e peso.

Essa tabela permite que uma mesma questão tenha mais de uma classificação.

### `redacao_tema`

Armazena os temas oficiais de redação e sua classificação por eixo temático.

## Observação

O modelo inicial poderá ser ajustado conforme os primeiros lotes de provas forem processados.
