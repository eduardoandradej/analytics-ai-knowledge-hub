"""Laboratório 01: análise de uma série sintética em Python puro.

Só biblioteca padrão, para focar nos fundamentos (funções, laços, dicionários).
O mesmo raciocínio está em analise.R; os resultados devem coincidir.
Uso: python analise.py
"""
import csv
import statistics
from pathlib import Path

DADOS = Path(__file__).resolve().parent / "dados" / "serie_sintetica.csv"


def taxa_por_100mil(ocorrencias, populacao):
    """Taxa por 100 mil habitantes; None se faltar dado ou a população for zero."""
    if ocorrencias is None or not populacao:
        return None
    return ocorrencias / populacao * 100_000


def variacao_percentual(anterior, atual):
    """Variação percentual entre dois valores; None quando não definida."""
    if anterior in (None, 0) or atual is None:
        return None
    return (atual - anterior) / anterior * 100


def media_movel(valores, janela=3):
    """Média móvel simples; None enquanto a janela não estiver completa
    ou se ela contiver algum valor ausente (não inventamos dados)."""
    saida = []
    for i in range(len(valores)):
        trecho = valores[i - janela + 1: i + 1] if i + 1 >= janela else []
        completo = len(trecho) == janela and all(v is not None for v in trecho)
        saida.append(statistics.mean(trecho) if completo else None)
    return saida


def ler(caminho=DADOS):
    with open(caminho, encoding="utf-8") as f:
        for linha in csv.DictReader(f):
            yield {
                "mes": linha["mes"],
                "regiao": linha["regiao"],
                "populacao": int(linha["populacao"]),
                "ocorrencias": int(linha["ocorrencias"]) if linha["ocorrencias"] else None,
            }


def resumo_por_regiao(linhas):
    """Taxa média mensal, desvio-padrão e variação do 1º para o último ano."""
    grupos = {}
    for l in linhas:
        grupos.setdefault(l["regiao"], []).append(l)
    resumo = {}
    for regiao, itens in sorted(grupos.items()):
        taxas = [taxa_por_100mil(i["ocorrencias"], i["populacao"]) for i in itens]
        validas = [t for t in taxas if t is not None]
        por_ano = {}
        for i in itens:
            if i["ocorrencias"] is not None:
                por_ano.setdefault(i["mes"][:4], []).append(i["ocorrencias"])
        anos = sorted(por_ano)
        # Compara médias mensais para não penalizar meses ausentes.
        media_ano = {a: statistics.mean(v) for a, v in por_ano.items()}
        resumo[regiao] = {
            "meses": len(itens),
            "ausentes": len(taxas) - len(validas),
            "taxa_media": round(statistics.mean(validas), 2),
            "taxa_dp": round(statistics.stdev(validas), 2),
            "variacao_anual_pct": round(variacao_percentual(media_ano[anos[0]], media_ano[anos[-1]]), 2),
        }
    return resumo


if __name__ == "__main__":
    print("regiao,meses,ausentes,taxa_media,taxa_dp,variacao_anual_pct")
    for regiao, r in resumo_por_regiao(list(ler())).items():
        print(f"{regiao},{r['meses']},{r['ausentes']},{r['taxa_media']:.2f},{r['taxa_dp']:.2f},{r['variacao_anual_pct']:.2f}")
