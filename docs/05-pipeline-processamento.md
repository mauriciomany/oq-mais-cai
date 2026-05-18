# Pipeline de Processamento

## Objetivo

Descrever o fluxo de processamento local das provas.

## Etapas

1. Baixar provas e gabaritos;
2. Registrar arquivos no catálogo;
3. Extrair texto e metadados dos PDFs;
4. Separar questões;
5. Separar alternativas;
6. Associar gabaritos;
7. Classificar questões por disciplina, tema e subtema;
8. Revisar classificações;
9. Gerar rankings;
10. Alimentar dashboards e interface de consulta.

## Fluxo geral

```text
PDF da prova
↓
Catálogo de arquivos
↓
Extração de texto
↓
Separação das questões
↓
Associação com gabarito
↓
Classificação assistida por IA
↓
Revisão humana
↓
Base validada
↓
Rankings e consultas
```

## Regra de qualidade

A classificação automática não deve ser considerada definitiva.

No MVP, a classificação será preliminar até passar por revisão humana.
