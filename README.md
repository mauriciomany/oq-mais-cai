# OQ+Cai

O **OQ+Cai** é uma base de conhecimento e análise de recorrência de conteúdos em provas do ENEM e vestibulares.

O objetivo do projeto é transformar provas anteriores em inteligência de estudo, identificando os conteúdos mais cobrados por disciplina, prova, instituição e tema de redação.

## Objetivo

Ajudar estudantes a priorizar melhor seus estudos com base em dados históricos de provas anteriores, sem limitar o campo de estudo e sem prometer previsão exata da prova.

## Fases do projeto

### Fase 1 — Base de Conhecimento

Construção da base estruturada com:

- provas;
- questões;
- gabaritos;
- disciplinas;
- temas;
- subtemas;
- classificação das questões;
- temas de redação;
- rankings de recorrência.

### Fase 2 — Interface para o Aluno

Criação de uma interface para consulta da base, permitindo que o aluno visualize:

- o que mais cai no ENEM;
- o que mais cai nos vestibulares;
- temas por disciplina;
- comparação entre provas;
- temas de redação;
- prioridades de estudo.

## Escopo inicial do MVP

- ENEM;
- Vestibular UFRGS;
- Biologia como primeira disciplina piloto;
- Redação como eixo separado;
- rankings simples de recorrência.

## Estrutura do projeto

```text
docs/            Documentação do projeto
data/catalog/    Catálogo dos arquivos usados
data/samples/    Exemplos pequenos de dados
data/raw/        Arquivos originais baixados localmente
data/interim/    Dados intermediários gerados localmente
data/processed/  Dados finais gerados localmente
scripts/         Scripts executáveis
src/             Código-fonte Python
sql/             Scripts de banco de dados
prompts/         Prompts para classificação assistida por IA
outputs/         Saídas geradas localmente
tests/           Testes automatizados
```

## Observação sobre arquivos grandes

Os PDFs das provas serão processados localmente e não serão versionados inicialmente no GitHub.

A pasta `data/raw/` será usada apenas localmente.
