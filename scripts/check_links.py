"""Verifica links.

Padrão (offline): links e imagens relativos em todos os .md apontam para
arquivos existentes. Usado no CI.

--rede (opt-in): consulta as URLs do catálogo e classifica o resultado,
sem alterar o catálogo. Diferencia falha temporária, login/bloqueio,
indisponibilidade e redirecionamento. Uma única falha não justifica remover
uma fonte: registre e repita depois.

Uso:
  python scripts/check_links.py
  python scripts/check_links.py --rede [--ids r001,r002] [--saida relatorio.md]
"""
from __future__ import annotations

import argparse
import re
import socket
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import unquote

sys.path.insert(0, str(Path(__file__).resolve().parent))
from catalogo_lib import RAIZ, carregar_catalogo, normalizar_url  # noqa: E402

LINK = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)|<(?:a|img)\b[^>]*?\b(?:href|src)=\"([^\"]+)\"")
IGNORAR_DIRS = {".git", "node_modules", ".venv", "inbox/processados", "inbox/pendentes"}


def arquivos_md() -> list[Path]:
    saida = []
    for p in RAIZ.rglob("*.md"):
        rel = p.relative_to(RAIZ).as_posix()
        if any(rel == d or rel.startswith(d + "/") for d in IGNORAR_DIRS):
            continue
        saida.append(p)
    return sorted(saida)


def slug_github(titulo: str) -> str:
    """Aproxima o identificador que o GitHub gera para um título Markdown."""
    titulo = re.sub(r"<[^>]+>", "", titulo).strip().lower()
    titulo = re.sub(r"[^\w\- ]", "", titulo, flags=re.UNICODE)
    return titulo.replace(" ", "-")


def ancoras(md: Path) -> set[str]:
    texto = re.sub(r"```.*?```", "", md.read_text(encoding="utf-8"), flags=re.S)
    ids = set(re.findall(r'<a id="([^"]+)"', texto))
    vistos: dict[str, int] = {}
    for titulo in re.findall(r"^#{1,6}\s+(.+?)\s*#*$", texto, flags=re.M):
        s = slug_github(titulo)
        n = vistos.get(s, 0)
        ids.add(s if n == 0 else f"{s}-{n}")
        vistos[s] = n + 1
    return ids


def links_locais_quebrados() -> list[str]:
    erros = []
    cache: dict[Path, set[str]] = {}
    for md in arquivos_md():
        texto = re.sub(r"```.*?```", "", md.read_text(encoding="utf-8"), flags=re.S)
        texto = re.sub(r"`[^`\n]+`", "", texto)  # código inline não vira link no GitHub
        for md_alvo, html_alvo in LINK.findall(texto):
            alvo = md_alvo or html_alvo
            if re.match(r"^[a-z][a-z0-9+.-]*:", alvo, re.I) or "{{" in alvo:
                continue
            caminho, _, frag = alvo.partition("#")
            destino = (md.parent / unquote(caminho)).resolve() if caminho else md
            if not destino.exists():
                erros.append(f"{md.relative_to(RAIZ)} → {alvo}")
                continue
            if frag and destino.suffix == ".md":
                if destino not in cache:
                    cache[destino] = ancoras(destino)
                if unquote(frag).lower() not in cache[destino]:
                    erros.append(f"{md.relative_to(RAIZ)} → {alvo} (âncora inexistente)")
    return erros


def classificar(url: str, timeout: float = 20.0) -> tuple[str, str]:
    cab = {"User-Agent": "Mozilla/5.0 (AAI Hub link check)", "Accept": "text/html,*/*"}
    try:
        req = urllib.request.Request(url, headers=cab, method="GET")
        with urllib.request.urlopen(req, timeout=timeout) as r:
            final = r.geturl()
            if normalizar_url(final) != normalizar_url(url):
                return "redirecionado", final
            return "ok", str(r.status)
    except urllib.error.HTTPError as e:
        if e.code in (401, 407):
            return "login", str(e.code)
        if e.code == 403:
            return "bloqueio-ou-login", "403 (pode ser bloqueio de acesso automatizado)"
        if e.code in (404, 410):
            return "indisponivel", str(e.code)
        if e.code == 429 or e.code >= 500:
            return "falha-temporaria", str(e.code)
        return "revisar", str(e.code)
    except (urllib.error.URLError, socket.timeout, TimeoutError, ConnectionError) as e:
        return "falha-temporaria", str(getattr(e, "reason", e))[:120]


def checar_rede(ids: set[str] | None, saida: Path | None) -> int:
    itens = [r for r in carregar_catalogo() if not ids or r["id"] in ids]
    with ThreadPoolExecutor(max_workers=6) as ex:
        resultados = list(ex.map(lambda r: (r, *classificar(r["url"])), itens))
    linhas = ["# Verificação remota de links", "", "| ID | Recurso | Resultado | Detalhe |", "|---|---|---|---|"]
    for r, res, det in resultados:
        linhas.append(f"| {r['id']} | {r['titulo'].replace('|', '/')} | {res} | {det.replace('|', '/')} |")
    texto = "\n".join(linhas) + "\n"
    if saida:
        saida.write_text(texto, encoding="utf-8")
    print(texto)
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--rede", action="store_true", help="verifica URLs do catálogo pela internet (opt-in)")
    ap.add_argument("--ids", help="IDs separados por vírgula")
    ap.add_argument("--saida", type=Path)
    a = ap.parse_args(argv)
    if a.rede:
        return checar_rede(set(a.ids.split(",")) if a.ids else None, a.saida)
    erros = links_locais_quebrados()
    if erros:
        print(f"{len(erros)} link(s) local(is) quebrado(s):")
        for e in erros:
            print(" -", e)
        return 1
    print(f"Links locais OK em {len(arquivos_md())} arquivos Markdown.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
