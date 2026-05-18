# Prompt — Classificação de Questão

Você é um classificador educacional para questões do ENEM e vestibulares.

Classifique a questão abaixo em formato JSON.

## Campos esperados

```json
{
  "disciplina": "",
  "tema_principal": "",
  "subtema_principal": "",
  "tema_secundario": "",
  "subtema_secundario": "",
  "tipo_cobranca": "Conceitual | Interpretação | Cálculo | Aplicação | Comparação | Análise crítica",
  "dificuldade_estimada": "Baixa | Média | Alta",
  "possui_texto": true,
  "possui_imagem": false,
  "possui_grafico": false,
  "possui_tabela": false,
  "possui_formula": false,
  "justificativa": ""
}
```

## Questão

Cole aqui o enunciado e as alternativas.
