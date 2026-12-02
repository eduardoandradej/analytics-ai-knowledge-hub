"""Gera as exportações e índices derivados do catálogo.

Fonte única: catalogo/recursos.yaml. Derivados:
  - catalogo/recursos.json e catalogo/recursos.csv
  - catalogo/README.md (catálogo navegável por disciplina)
  - blocos <!-- catalogo:inicio/fim --> nos README das disciplinas
  - bloco <!-- disciplinas:inicio/fim --> no README principal

Uso:
  python scripts/generate_catalog.py          # grava os arquivos
  python scripts/generate_catalog.py --check  # falha se algo estiver desatualizado
"""
from __future__ import annotations

import csv
import io
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from catalogo_lib import CAMPOS, DISCIPLINAS, RAIZ, carregar_catalogo, carregar_json, serializar  # noqa: E402

STATUS = {"validado": "✅ validado", "revisar": "🔎 revisar", "pendente": "⏳ pendente", "indisponivel": "⛔ indisponível"}
ACESSO = {
    "integral-sem-cadastro": "Livre, sem cadastro",
    "cadastro-opcional": "Livre, cadastro opcional",
    "integral-com-cadastro": "Livre com cadastro",
    "certificado-pago-opcional": "Livre; certificado pago",
    "parcial": "Parcial",
    "auxilio-financeiro": "Auxílio financeiro",
    "pago": "Pago",
    "nao-verificado": "Não verificado",
}
CLASSE = {"essencial": 1, "altamente-recomendado": 2, "complementar": 3, "aprofundamento": 4, "em-avaliacao": 5, "historico": 6}
IDIOMA = {"pt": "🇧🇷 pt", "en": "🇬🇧 en", "es": "es", "multi": "🌐 multi"}


def esc(texto: str) -> str:
    return str(texto).replace("|", "\\|").replace("\n", " ")


def ordem(r: dict):
    return (r.get("prioridade", 9), CLASSE.get(r.get("classificacao", ""), 7), {"validado": 0, "revisar": 1}.get(r["status"], 2), r["id"])


def gerar_csv(itens: list[dict]) -> str:
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=CAMPOS, lineterminator="\n")
    w.writeheader()
    for r in itens:
        w.writerow({k: ("; ".join(map(str, v)) if isinstance(v, list) else ("" if v is None else v)) for k, v in r.items() if k in CAMPOS})
    return "\ufeff" + buf.getvalue()


def tabela(itens: list[dict], prefixo_catalogo: str) -> list[str]:
    linhas = ["| Recurso | Autoria | Idioma | Tipo | Acesso | Licença | Status |", "|---|---|---|---|---|---|---|"]
    for r in sorted(itens, key=ordem):
        autoria = " · ".join(x for x in (r.get("autor"), r.get("instituicao")) if x) or "—"
        destaque = "⭐ " if r.get("classificacao") == "essencial" else ""
        linhas.append(
            f"| {destaque}[{esc(r['titulo'])}]({r['url']}) <sub>`{r['id']}`</sub> | {esc(autoria)} | {IDIOMA.get(r['idioma'], r['idioma'])} | "
            f"{r['tipo']} | {ACESSO[r['acesso']]} | {esc(r['licenca'])} | {STATUS[r['status']]} |"
        )
    return linhas


def gerar_readme_catalogo(itens: list[dict], meta: dict) -> str:
    status = Counter(r["status"] for r in itens)
    validados = status.get("validado", 0)
    linhas = [
        "# Catálogo de referências",
        "",
        "> Arquivo gerado por `scripts/generate_catalog.py` a partir de `recursos.yaml`. Não edite à mão.",
        "",
        f"**{len(itens)} referências** · ✅ {validados} validadas · 🔎 {status.get('revisar', 0)} em revisão · "
        f"⏳ {status.get('pendente', 0)} pendentes · ⛔ {status.get('indisponivel', 0)} indisponíveis",
        "",
        "Exportações: [JSON](recursos.json) · [CSV](recursos.csv) · [Schema](schema.json). "
        "Critérios: [validação de fontes](../docs/validacao-fontes.md). ⭐ = essencial para a disciplina.",
        "",
        "Acesso e licença são classificados separadamente: conteúdo gratuito não implica direito de redistribuição.",
        "",
        "## Sumário",
        "",
    ]
    por_disc = {d["numero"]: [r for r in itens if d["numero"] in r["disciplinas"]] for d in meta["disciplinas"]}
    for d in meta["disciplinas"]:
        n = d["numero"]
        linhas.append(f"- [{n:02d}. {d['titulo']}](#d{n:02d}) — {len(por_disc[n])} referências")
    for d in meta["disciplinas"]:
        n = d["numero"]
        linhas += ["", f'<a id="d{n:02d}"></a>', "", f"## {n:02d}. {d['titulo']}", "",
                   f"[Página da disciplina](../{d['caminho']}/README.md)", ""]
        linhas += tabela(por_disc[n], "")
    return "\n".join(linhas) + "\n"


def bloco_disciplina(itens: list[dict], n: int) -> str:
    sel = [r for r in itens if n in r["disciplinas"]]
    val = sum(r["status"] == "validado" for r in sel)
    linhas = [f"_{len(sel)} referências no catálogo · ✅ {val} validadas. Lista gerada automaticamente; "
              "para sugerir ou corrigir, edite `catalogo/recursos.yaml` ou abra uma Issue._", ""]
    linhas += tabela(sel, "../../catalogo/")
    return "\n".join(linhas)


def bloco_principal(itens: list[dict], meta: dict) -> str:
    linhas = []
    for m in meta["modulos"]:
        linhas += ["", f"### Módulo {m['numero']} · [{m['titulo']}]({m['caminho']}/README.md)", "",
                   "| # | Disciplina | Referências | Validadas |", "|:-:|---|:-:|:-:|"]
        for d in (d for d in meta["disciplinas"] if d["modulo"] == m["numero"]):
            sel = [r for r in itens if d["numero"] in r["disciplinas"]]
            val = sum(r["status"] == "validado" for r in sel)
            linhas.append(f"| {d['numero']:02d} | [{d['titulo']}]({d['caminho']}/README.md) | {len(sel)} | {val} |")
    return "\n".join(linhas).strip("\n")


def substituir_bloco(texto: str, nome: str, conteudo: str) -> str:
    padrao = re.compile(rf"(<!-- {nome}:inicio -->)(.*?)(<!-- {nome}:fim -->)", re.S)
    if not padrao.search(texto):
        raise SystemExit(f"marcadores '{nome}' ausentes")
    return padrao.sub(lambda m: m.group(1) + "\n" + conteudo + "\n" + m.group(3), texto, count=1)


def saidas(itens: list[dict]) -> dict[Path, str]:
    meta = carregar_json(DISCIPLINAS)
    res = {
        RAIZ / "catalogo/recursos.json": serializar(itens),
        RAIZ / "catalogo/recursos.csv": gerar_csv(carregar_json_ordenado(itens)),
        RAIZ / "catalogo/README.md": gerar_readme_catalogo(itens, meta),
    }
    for d in meta["disciplinas"]:
        p = RAIZ / d["caminho"] / "README.md"
        res[p] = substituir_bloco(p.read_text(encoding="utf-8"), "catalogo", bloco_disciplina(itens, d["numero"]))
    p = RAIZ / "README.md"
    res[p] = substituir_bloco(p.read_text(encoding="utf-8"), "disciplinas", bloco_principal(itens, meta))
    total = len(itens)
    val = sum(r["status"] == "validado" for r in itens)
    res[p] = substituir_bloco(res[p], "contagem", f"{total} referências · {val} validadas")
    return res


def carregar_json_ordenado(itens):
    import json
    return json.loads(serializar(itens))


def main(argv: list[str] | None = None) -> int:
    checar = "--check" in (sys.argv[1:] if argv is None else argv)
    itens = carregar_catalogo()
    desatualizados = []
    for caminho, conteudo in saidas(itens).items():
        atual = caminho.read_text(encoding="utf-8") if caminho.exists() else None
        if atual != conteudo:
            desatualizados.append(caminho.relative_to(RAIZ))
            if not checar:
                caminho.write_text(conteudo, encoding="utf-8")
    if checar and desatualizados:
        print("Arquivos derivados desatualizados (rode scripts/generate_catalog.py):")
        for c in desatualizados:
            print(" -", c)
        return 1
    print(("Derivados atualizados: " + ", ".join(map(str, desatualizados))) if desatualizados and not checar
          else "Derivados em dia.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
