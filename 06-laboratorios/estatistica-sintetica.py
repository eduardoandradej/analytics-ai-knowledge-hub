"""Exemplo didático, dados fictícios; não representa ocorrências reais."""
from statistics import mean, median, stdev
series = [12, 15, 11, 17, 14, 16, 13]
print('Média:', mean(series))
print('Mediana:', median(series))
print('Desvio-padrão amostral:', round(stdev(series), 2))
# Exercício: altere um valor e compare a sensibilidade das medidas.
