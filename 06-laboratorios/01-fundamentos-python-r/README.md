# Laboratório 01: Fundamentos em Python e R

[🏠 Início](../../README.md) · [🧭 Comece aqui](../../00-start-here/README.md)

[Laboratórios](../README.md) · [Disciplina 01](../../01-analise-de-dados/01-programacao-python-r/README.md)

| Item | Detalhe |
|---|---|
| Disciplina | 01. Programação (Python e R) |
| Nível | Iniciante |
| Tempo estimado | 1h30 |
| Ambiente | CPU, sem internet, sem pacotes externos |
| Dependências | Python ≥ 3.11 (só biblioteca padrão) · R ≥ 4.3 (só R base) |
| Dados | `dados/serie_sintetica.csv`, **sintéticos**, gerados por `gerar_dados.py` (semente 2026) |
| Licença dos dados | Gerados neste repositório; não representam ocorrências, lugares ou pessoas reais |

## Objetivo

Implementar a mesma análise nas duas linguagens e confirmar que os resultados coincidem. O foco está nos fundamentos: funções, laços, dicionários e listas em Python; vetorização e `tapply` em R; tratamento de valores ausentes; e testes.

## Teoria em 5 minutos

- **Taxa por 100 mil habitantes** = ocorrências ÷ população × 100 000. Permite comparar regiões de tamanhos diferentes.
- **Variação percentual** = (atual − anterior) ÷ anterior × 100. Não é definida quando o valor anterior é zero.
- **Valores ausentes** não são zero. Em Python usamos `None` e em R `NA`, e cada função decide explicitamente como tratá-los.
- Comparar anos pela **média mensal** evita que um mês ausente pareça uma queda.

## Passo a passo

```bash
cd 06-laboratorios/01-fundamentos-python-r
python gerar_dados.py      # (re)gera o CSV sintético; o arquivo já está versionado
python analise.py          # resumo em Python
Rscript analise.R          # mesmo resumo em R
```

Resultado esperado (idêntico nas duas linguagens):

```text
regiao,meses,ausentes,taxa_media,taxa_dp,variacao_anual_pct
Regiao A,24,1,7.35,1.45,-6.79
Regiao B,24,0,11.56,2.62,-15.08
Regiao C,24,0,8.34,1.69,-13.81
```

Os testes automatizados (`python -m unittest discover -s tests`, na raiz) conferem as funções e, se o `Rscript` estiver instalado, a igualdade entre as saídas Python e R.

## Métricas e verificação

- As duas saídas devem ser **idênticas**, linha a linha.
- `ausentes` deve ser 1 na Região A, porque há um valor removido de propósito.

## Limitações

- Os dados são sintéticos, com sazonalidade e tendência artificiais. Nenhuma conclusão sobre o mundo real pode ser tirada daqui.
- Taxas de áreas pequenas são instáveis. Na prática, considere intervalos de confiança ou suavização.
- O desvio-padrão usado é o amostral (n − 1), tanto em `statistics.stdev` quanto em `sd`.

## Exercícios

1. Reescreva `resumo_por_regiao` usando **pandas** (`groupby`/`agg`) e o `analise.R` usando **dplyr** (`group_by`/`summarise`). Os números devem continuar iguais.
2. Use `media_movel` (já testada em Python) e implemente a equivalente em R. Plote a série original e a suavizada (Matplotlib e ggplot2).
3. Altere a semente em `gerar_dados.py`. Quais métricas mudam mais? Por quê?
4. Escreva um teste para `variacao_percentual` com valor anterior zero, nas duas linguagens.

## Referências

- CS50P (r001) e CS50R (r002) para os fundamentos.
- R for Data Science 2e (r034/r103), capítulos de transformação de dados.
- Python for Data Analysis 3E (r035), capítulos de pandas.
