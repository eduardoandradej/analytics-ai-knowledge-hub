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
from catalogo_lib import CAMPOS, DISCIPLINAS, RAIZ, TEMAS, carregar_catalogo, carregar_json, serializar  # noqa: E402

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


VAZIO = ""  # célula sem informação (sem travessões na redação)
TIPO = {"documentacao": "📘 Documentação", "plataforma": "🎓 Plataforma", "repositorio": "🗂️ Repositório", "dataset": "🗃️ Dados",
        "pesquisa": "🔬 Pesquisa", "governanca": "⚖️ Governança", "blog": "📰 Blog", "instituicao": "🏛️ Instituição"}


def autoria(r: dict) -> str:
    partes = []
    for x in (r.get("autor"), r.get("instituicao")):
        if x and x not in partes:
            partes.append(x)
    return " · ".join(partes) or VAZIO


def esc(texto: str) -> str:
    return str(texto).replace("|", "\\|").replace("\n", " ")


def ordem(r: dict):
    """Validados primeiro; depois prioridade e classificação."""
    return ({"validado": 0, "revisar": 1}.get(r["status"], 2), r.get("prioridade", 9), CLASSE.get(r.get("classificacao", ""), 7), r["id"])


def eh_podcast(r: dict) -> bool:
    return "podcast" in [t.lower() for t in r.get("topicos", [])]


def eh_preprint(r: dict) -> bool:
    return "arxiv.org" in r["url"] or bool({"arxiv", "preprint"} & {t.lower() for t in r.get("topicos", [])})


# Navegação por formato: páginas especializadas geradas em 04-biblioteca/.
FORMATOS = [
    {"slug": "videoaulas", "curto": "Videoaulas", "icone": "🎬", "titulo": "Videoaulas e playlists",
     "descricao": "Aulas em vídeo, playlists e canais de aulas. Coleções de aulas nem sempre são playlists do YouTube: confira a página de origem.",
     "filtro": lambda r: r["tipo"] in ("playlist", "video", "aula") or (r["tipo"] == "canal" and not eh_podcast(r))},
    {"slug": "podcasts", "curto": "Podcasts", "icone": "🎙️", "titulo": "Podcasts",
     "descricao": "Programas em áudio sobre dados, IA e tecnologia, para ouvir no seu ritmo.", "filtro": eh_podcast},
    {"slug": "cursos", "curto": "Cursos", "icone": "🎓", "titulo": "Cursos",
     "descricao": "Cursos abertos de universidades e escolas de governo. Verifique cadastro e oferta vigente em cada fonte.",
     "filtro": lambda r: r["tipo"] in ("curso", "laboratorio")},
    {"slug": "livros", "curto": "Livros", "icone": "📖", "titulo": "Livros",
     "descricao": "Livros abertos e sugestões de leitura. Livros comerciais aparecem apenas como sugestão de aquisição: o AAI HUB não hospeda cópias.",
     "filtro": lambda r: r["tipo"] == "livro"},
    {"slug": "artigos-e-relatorios", "curto": "Artigos e relatórios", "icone": "📄", "titulo": "Artigos e relatórios",
     "descricao": "Artigos publicados, preprints e relatórios institucionais, separados para não confundir revisão por pares com divulgação prévia.",
     "filtro": lambda r: r["tipo"] in ("artigo", "relatorio")},
]


def formato_de(r: dict) -> dict | None:
    return next((f for f in FORMATOS if f["filtro"](r)), None)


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
        autoria_txt = autoria(r)
        destaque = "⭐ " if r.get("classificacao") == "essencial" else ""
        linhas.append(
            f"| {destaque}[{esc(r['titulo'])}]({r['url']}) <sub>`{r['id']}`</sub> | {esc(autoria_txt)} | {IDIOMA.get(r['idioma'], r['idioma'])} | "
            f"{r['tipo']} | {ACESSO[r['acesso']]} | {esc(r['licenca'])} | {STATUS[r['status']]} |"
        )
    return linhas


def gerar_readme_catalogo(itens: list[dict], meta: dict) -> str:
    status = Counter(r["status"] for r in itens)
    validados = status.get("validado", 0)
    linhas = [
        "# Catálogo de referências",
        "",
        "[🏠 Início](../README.md) · [🧭 Comece aqui](../00-start-here/README.md) · [📚 Biblioteca temática](../04-biblioteca/README.md) · "
        "[🎓 Disciplinas do MBA](../disciplinas-mba/README.md) · [💡 Sugerir material](../00-start-here/colaborar-sem-git.md)",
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
        "Novo por aqui? Veja [como ler os registros do catálogo](../00-start-here/README.md#encontrar). "
        "Para navegar por assunto, prefira a [biblioteca temática](../04-biblioteca/README.md).",
        "",
        '<a id="sumario"></a>',
        "",
        "## Sumário",
        "",
    ]
    por_disc = {d["numero"]: [r for r in itens if d["numero"] in r["disciplinas"]] for d in meta["disciplinas"]}
    for d in meta["disciplinas"]:
        n = d["numero"]
        linhas.append(f"- [{n:02d}. {d['titulo']}](#d{n:02d}): {len(por_disc[n])} referências")
    for d in meta["disciplinas"]:
        n = d["numero"]
        linhas += ["", f'<a id="d{n:02d}"></a>', "", f"## {n:02d}. {d['titulo']}", "",
                   f"[Página da disciplina](../{d['caminho']}/README.md)", ""]
        linhas += tabela(por_disc[n], "")
        linhas += ["", "[↑ Sumário](#sumario) · [🏠 Início](../README.md)"]
    return "\n".join(linhas) + "\n"


def bloco_disciplina(itens: list[dict], n: int) -> str:
    sel = [r for r in itens if n in r["disciplinas"]]
    val = sum(r["status"] == "validado" for r in sel)
    linhas = ['<a id="referencias"></a>', "", f"_{len(sel)} referências no catálogo · ✅ {val} validadas. Lista gerada automaticamente; "
              "para sugerir ou corrigir, edite `catalogo/recursos.yaml` ou abra uma Issue._", ""]
    linhas += tabela(sel, "../../catalogo/")
    linhas += ["", "[🏠 Início](../../README.md) · [🧭 Comece aqui](../../00-start-here/README.md) · "
               "[📚 Biblioteca temática](../../04-biblioteca/README.md) · [🎓 Disciplinas do MBA](../../disciplinas-mba/README.md) · "
               "[💡 Sugerir material](../../00-start-here/colaborar-sem-git.md)"]
    return "\n".join(linhas)


ROMANOS = {1: "I", 2: "II", 3: "III"}


def bloco_principal(itens: list[dict], meta: dict, prefixo: str = "") -> str:
    """Módulos recolhíveis (<details>), fechados por padrão, para manter a página enxuta."""
    linhas = []
    for m in meta["modulos"]:
        discs = [d for d in meta["disciplinas"] if d["modulo"] == m["numero"]]
        linhas += ["<details>",
                   f"<summary><b>📁 Módulo {ROMANOS.get(m['numero'], m['numero'])} | {m['titulo']}</b> · {len(discs)} disciplinas</summary>",
                   "",
                   f"[Página do módulo]({prefixo}{m['caminho']}/README.md)",
                   "",
                   "| # | Disciplina | Referências complementares | Validadas | Acompanhamento |", "|:-:|---|:-:|:-:|:-:|"]
        for d in discs:
            sel = [r for r in itens if d["numero"] in r["disciplinas"]]
            val = sum(r["status"] == "validado" for r in sel)
            acomp = RAIZ / d["caminho"] / "acompanhamento" / "README.md"
            link = f"[abrir]({prefixo}{d['caminho']}/acompanhamento/README.md)" if acomp.exists() else VAZIO
            linhas.append(f"| {d['numero']:02d} | [{d['titulo']}]({prefixo}{d['caminho']}/README.md) | {len(sel)} | {val} | {link} |")
        linhas += ["", "</details>", ""]
    return "\n".join(linhas).strip("\n")


def tabela_tema(itens: list[dict]) -> list[str]:
    linhas = ["| Recurso | Autoria | Idioma | Tipo | Acesso | Status | Disciplinas |", "|---|---|---|---|---|---|---|"]
    for r in sorted(itens, key=ordem):
        autoria_txt = autoria(r)
        destaque = "⭐ " if r.get("classificacao") == "essencial" else ""
        disc = ", ".join(f"{n:02d}" for n in r["disciplinas"]) or VAZIO
        linhas.append(f"| {destaque}[{esc(r['titulo'])}]({r['url']}) <sub>`{r['id']}`</sub> | {esc(autoria_txt)} | "
                      f"{IDIOMA.get(r['idioma'], r['idioma'])} | {r['tipo']} | {ACESSO[r['acesso']]} | {STATUS[r['status']]} | {disc} |")
    return linhas


def bloco_biblioteca(itens: list[dict], temas: list[dict]) -> str:
    por_tema = {t["slug"]: [r for r in itens if t["slug"] in r.get("temas", [])] for t in temas}
    linhas = [f"_{len(itens)} referências em {len(temas)} temas. Índice gerado a partir do catálogo único; "
              "um recurso pode aparecer em mais de um tema sem duplicar seus metadados._", "",
              '<a id="temas"></a>', "",
              "| Tema | Referências | Validadas |", "|---|:-:|:-:|"]
    for t in temas:
        sel = por_tema[t["slug"]]
        linhas.append(f"| {t['icone']} [{t['titulo']}](#{t['slug']}) | {len(sel)} | {sum(r['status'] == 'validado' for r in sel)} |")
    for t in temas:
        linhas += ["", f'<a id="{t["slug"]}"></a>', "", f"### {t['icone']} {t['titulo']}", "", f"_{t['descricao']}_", ""]
        linhas += tabela_tema(por_tema[t["slug"]]) if por_tema[t["slug"]] else ["_Nenhuma referência ainda: contribua!_"]
        linhas += ["", "[↑ Temas](#temas) · [🏠 Início](../README.md)"]
    return "\n".join(linhas)


NIVEL = {"iniciante": "iniciante", "intermediario": "intermediário", "avancado": "avançado", "todos": "todos"}


def bloco_entrada(itens: list[dict], temas: list[dict]) -> str:
    """Porta de entrada da biblioteca no README: quatro caminhos, sem listas longas."""
    val = sum(r["status"] == "validado" for r in itens)
    pt = len([r for r in itens if r["status"] == "validado" and r["idioma"] == "pt"
              and r.get("classificacao") in ("essencial", "altamente-recomendado")])
    formatos = " · ".join(f"[{f['curto']}](04-biblioteca/{f['slug']}.md)" for f in FORMATOS)
    return "\n".join([
        "| | Como explorar | |",
        "|:-:|---|---|",
        f"| 🗂️ | **Por tema** | [{len(temas)} temas](04-biblioteca/README.md#temas), de programação a governança de IA |",
        f"| 🎬 | **Por formato** | {formatos} |",
        f"| 🇧🇷 | **Em português** | [Comece em português](04-biblioteca/README.md#comece-em-portugues): {pt} recursos selecionados |",
        f"| 🔎 | **Catálogo completo** | [{len(itens)} referências, {val} validadas](catalogo/README.md), também em JSON e CSV |",
    ])

def nav_formatos(prefixo: str, atual: str = "") -> str:
    return " · ".join(f"**{f['icone']} {f['titulo']}**" if f["slug"] == atual else f"[{f['icone']} {f['titulo']}]({prefixo}{f['slug']}.md)"
                      for f in FORMATOS)


def tabela_formato(itens: list[dict], titulos_temas: dict, com_idioma: bool = False) -> list[str]:
    cab = "| Recurso | Autoria |" + (" Idioma |" if com_idioma else "") + " Temas | Nível | Acesso | Status |"
    linhas = [cab, "|" + "---|" * cab.count(" |")]
    for r in sorted(itens, key=ordem):
        autoria_txt = autoria(r)
        destaque = "⭐ " if r.get("classificacao") == "essencial" else ""
        temas = ", ".join(titulos_temas.get(s, s) for s in r.get("temas", [])) or VAZIO
        idioma = f" {IDIOMA.get(r['idioma'], r['idioma'])} |" if com_idioma else ""
        linhas.append(f"| {destaque}[{esc(r['titulo'])}]({r['url']}) <sub>`{r['id']}`</sub> | {esc(autoria_txt)} |{idioma} {esc(temas)} | "
                      f"{NIVEL.get(r.get('nivel', ''), VAZIO)} | {ACESSO[r['acesso']]} | {STATUS[r['status']]} |")
    return linhas


def pagina_formato(itens: list[dict], f: dict, temas: list[dict]) -> str:
    titulos = {t["slug"]: t["titulo"] for t in temas}
    sel = [r for r in itens if formato_de(r) is f]
    val = sum(r["status"] == "validado" for r in sel)
    pt = [r for r in sel if r["idioma"] == "pt"]
    outros = [r for r in sel if r["idioma"] != "pt"]
    L = [f"# {f['icone']} {f['titulo']}", "", '<a id="topo"></a>', "",
         "[🏠 Início](../README.md) · [🧭 Comece aqui](../00-start-here/README.md) · [📚 Biblioteca temática](README.md)", "",
         f"**Por formato:** {nav_formatos('', f['slug'])}", "",
         "> Página gerada por `scripts/generate_catalog.py` a partir do catálogo central. Não edite à mão.", "",
         f"{f['descricao']}", "",
         f"**{len(sel)} referências** · ✅ {val} validadas · 🇧🇷 {len(pt)} em português. Validados aparecem primeiro; "
         "🔎 indica referência ainda em revisão, que deve ser conferida antes do uso. Para filtrar por tema, nível ou status, "
         "use a busca do navegador (Ctrl+F) ou a [planilha CSV](../catalogo/recursos.csv).", ""]
    if f["slug"] == "artigos-e-relatorios":
        grupos = [("publicados", "Artigos publicados", [r for r in sel if r["tipo"] == "artigo" and not eh_preprint(r)]),
                  ("preprints", "Preprints", [r for r in sel if r["tipo"] == "artigo" and eh_preprint(r)]),
                  ("relatorios", "Relatórios institucionais", [r for r in sel if r["tipo"] == "relatorio"])]
        L += ["**Nesta página:** " + " · ".join(f"[{t}](#{a}) ({len(g)})" for a, t, g in grupos), "",
              "> Preprints são versões divulgadas pelos autores antes ou fora da revisão por pares; não presuma revisão editorial."]
        for a, t, g in grupos:
            L += ["", f'<a id="{a}"></a>', "", f"## {t}", ""]
            L += tabela_formato(g, titulos, com_idioma=True) if g else ["_Nenhuma referência ainda._"]
            L += ["", "[↑ Topo](#topo)"]
    else:
        L += [f"**Nesta página:** [🇧🇷 Em português](#portugues) ({len(pt)}) · [🌐 Outros idiomas](#outros-idiomas) ({len(outros)})"]
        for a, t, g in (("portugues", "🇧🇷 Em português", pt), ("outros-idiomas", "🌐 Outros idiomas", outros)):
            L += ["", f'<a id="{a}"></a>', "", f"## {t}", ""]
            L += tabela_formato(g, titulos, com_idioma=(a != "portugues")) if g else ["_Nenhuma referência ainda: contribua!_"]
            L += ["", "[↑ Topo](#topo)"]
    L += ["", "[🏠 Início](../README.md) · [📚 Biblioteca temática](README.md) · [💡 Sugerir material](../00-start-here/colaborar-sem-git.md)"]
    return "\n".join(L) + "\n"


def bloco_portugues(itens: list[dict]) -> str:
    """Comece em português: validados, em português e recomendados."""
    sel = [r for r in itens if r["status"] == "validado" and r["idioma"] == "pt"
           and r.get("classificacao") in ("essencial", "altamente-recomendado")]
    L = ["_Recursos validados, originais em português e recomendados para começar. Autoria e acesso estão nas páginas por formato._", "",
         "| Recurso | Formato | Nível |", "|---|---|---|"]
    for r in sorted(sel, key=ordem):
        f = formato_de(r)
        fmt = f"[{f['icone']} {f['titulo']}]({f['slug']}.md)" if f else TIPO.get(r["tipo"], r["tipo"])
        destaque = "⭐ " if r.get("classificacao") == "essencial" else ""
        L.append(f"| {destaque}[{esc(r['titulo'])}]({r['url']}) <sub>`{r['id']}`</sub> | {fmt} | {NIVEL.get(r.get('nivel', ''), VAZIO)} |")
    return "\n".join(L)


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
    temas = carregar_json(TEMAS)["temas"]
    p = RAIZ / "04-biblioteca" / "README.md"
    res[p] = substituir_bloco(p.read_text(encoding="utf-8"), "biblioteca", bloco_biblioteca(itens, temas))
    res[p] = substituir_bloco(res[p], "portugues", bloco_portugues(itens))
    res[p] = substituir_bloco(res[p], "formatos", "**Por formato:** " + nav_formatos(""))
    for f in FORMATOS:
        res[RAIZ / "04-biblioteca" / f"{f['slug']}.md"] = pagina_formato(itens, f, temas)
    p = RAIZ / "disciplinas-mba" / "README.md"
    res[p] = substituir_bloco(p.read_text(encoding="utf-8"), "disciplinas", bloco_principal(itens, meta, "../"))
    p = RAIZ / "README.md"
    res[p] = substituir_bloco(p.read_text(encoding="utf-8"), "disciplinas", bloco_principal(itens, meta))
    res[p] = substituir_bloco(res[p], "entrada", bloco_entrada(itens, temas))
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
