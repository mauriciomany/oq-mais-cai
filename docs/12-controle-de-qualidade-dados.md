# Controle de Qualidade dos Dados

## Objetivo

Definir controles mínimos para que a base do **OQ+Cai** seja confiável desde o início.

O principal risco do projeto não é técnico. O principal risco é classificar questões com erro, misturar fontes ou gerar ranking baseado em dados incompletos.

## Controles por fonte

Cada prova registrada no catálogo deve ter:

- instituição;
- ano;
- processo seletivo;
- aplicação;
- tipo de arquivo;
- caminho local;
- página fonte;
- status;
- observações.

## Validação mínima do catálogo

O catálogo deve ser validado antes de processar arquivos.

Regras mínimas:

1. `id_fonte` não pode estar vazio.
2. `instituicao` não pode estar vazia.
3. `ano` deve ser numérico.
4. `tipo_arquivo` deve estar preenchido.
5. `arquivo_local` deve estar preenchido.
6. `status` deve estar dentro da lista aceita.
7. Não pode haver `id_fonte` duplicado.

## Controle de extração

Para cada PDF processado, registrar:

- se o texto foi extraído;
- número de páginas;
- quantidade estimada de questões encontradas;
- se houve imagens, tabelas ou gráficos;
- se o arquivo precisou de revisão manual.

## Controle de classificação

A classificação por IA deve ser tratada como preliminar.

Status recomendados:

| Status | Significado |
|---|---|
| `preliminar_ia` | Classificação gerada por IA |
| `revisao_pendente` | Precisa de validação humana |
| `validada` | Classificação revisada e aceita |
| `corrigida` | Classificação ajustada manualmente |
| `rejeitada` | Classificação descartada |

## Regra de confiança

Rankings públicos ou usados para orientar estudo devem considerar preferencialmente classificações com status `validada` ou `corrigida`.

Classificações apenas preliminares podem ser usadas para análise interna, mas devem ser identificadas claramente.

## Critérios para considerar uma questão revisada

Uma questão é considerada revisada quando foram validados:

- disciplina;
- tema principal;
- subtema principal;
- tipo de cobrança;
- gabarito;
- vínculo com a prova de origem.

## Risco de interpretação

O projeto deve evitar mensagens como:

```text
Este tema vai cair.
```

Usar formulações como:

```text
Este tema teve alta recorrência nas provas analisadas.
```

ou:

```text
Este tema aparece com frequência relevante no histórico analisado.
```
