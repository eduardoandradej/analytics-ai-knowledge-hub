"""Importa um pacote de curadoria do inbox para o catálogo.

Fluxo (ver inbox/README.md):
  1. analisa os arquivos e verifica integridade (SHA-256) e estrutura;
  2. compara com o catálogo (URL normalizada, URL original e título);
  3. classifica cada recurso: novo, complemento de registro existente,
     duplicado sem novidade, conflito ou rejeitado;
  4. nunca sobrescreve valores existentes: só preenche campos ausentes;
     divergências viram conflitos para revisão humana;
  5. com --aplicar: grava catálogo, derivados, relatório e histórico,
     e move o pacote para inbox/processados/.

Uso:
  python scripts/import_package.py inbox/pendentes/<pacote>            # simulação
  python scripts/import_package.py inbox/pendentes/<pacote> --aplicar  # integra
Aceita pasta, .zip, .json, .yaml/.yml ou .csv.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import hashlib
import io
import json
import shutil
import sys
import tempfile
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import catalogo_lib as lib  # noqa: E402

INBOX = lib.RAIZ / "inbox"
HISTORICO = INBOX / "historico-importacoes.json"
LIMITE_ZIP = 50 * 1024 * 1024
CAMPOS_LISTA = {"disciplinas", "temas", "topicos", "relacionados"}
PADROES = {"status": "pendente", "acesso": "nao-verificado", "licenca": "nao-verificado"}
# Campos que nunca são alterados por importação, mesmo se ausentes no registro.
PROTEGIDOS = {"id"}


class ErroPacote(Exception):
    pass


# --- leitura -----------------------------------------------------------------

def sha256_de(caminho: Path) -> str:
    h = hashlib.sha256()
    arquivos = [caminho] if caminho.is_file() else sorted(p for p in caminho.rglob("*") if p.is_file())
    for p in arquivos:
        if caminho.is_dir():
            h.update(str(p.relative_to(caminho)).encode())
        h.update(p.read_bytes())
    return h.hexdigest()


def extrair_zip(arquivo: Path, destino: Path) -> Path:
    with zipfile.ZipFile(arquivo) as z:
        total = 0
        for info in z.infolist():
            nome = Path(info.filename)
            if nome.is_absolute() or ".." in nome.parts:
                raise ErroPacote(f"caminho inseguro no ZIP: {info.filename}")
            if (info.external_attr >> 16) & 0o170000 == 0o120000:
                raise ErroPacote(f"link simbólico no ZIP: {info.filename}")
            total += info.file_size
            if total > LIMITE_ZIP:
                raise ErroPacote("ZIP excede 50 MB descompactado")
        z.extractall(destino)
    filhos = [p for p in destino.iterdir() if not p.name.startswith(("__MACOSX", "."))]
    return filhos[0] if len(filhos) == 1 and filhos[0].is_dir() else destino


def ler_yaml(texto: str):
    try:
        return json.loads(texto)
    except json.JSONDecodeError:
        try:
            import yaml  # opcional
        except ImportError as e:
            raise ErroPacote("YAML não-JSON requer PyYAML (pip install -r requirements-dev.txt)") from e
        return yaml.safe_load(texto)


def converter_csv(texto: str) -> list[dict]:
    itens = []
    for linha in csv.DictReader(io.StringIO(texto.lstrip("﻿"))):
        r = {}
        for k, v in linha.items():
            if k is None or v is None or not v.strip():
                continue
            k, v = k.strip(), v.strip()
            if k in CAMPOS_LISTA:
                partes = [p.strip() for p in v.replace(",", ";").split(";") if p.strip()]
                r[k] = [int(p) for p in partes] if k == "disciplinas" else partes
            elif k == "prioridade":
                r[k] = int(v)
            else:
                r[k] = v
        itens.append(r)
    return itens


def ler_arquivo(p: Path):
    texto = p.read_text(encoding="utf-8")
    if p.suffix == ".csv":
        return {"recursos": converter_csv(texto)}
    dados = ler_yaml(texto) if p.suffix in (".yaml", ".yml") else json.loads(texto)
    return {"recursos": dados} if isinstance(dados, list) else dados


def ler_pacote(caminho: Path, tmp: Path) -> tuple[dict, list[dict], list[str]]:
    """Retorna (metadados, recursos, arquivos_lidos)."""
    if caminho.suffix == ".zip":
        caminho = extrair_zip(caminho, tmp)
    if caminho.is_file():
        arquivos = [caminho]
    else:
        arquivos = sorted(p for p in caminho.rglob("*") if p.suffix in (".json", ".yaml", ".yml", ".csv") and p.is_file())
    if not arquivos:
        raise ErroPacote("nenhum arquivo .json/.yaml/.csv encontrado no pacote")
    meta, recursos, lidos = {}, [], []
    for p in arquivos:
        dados = ler_arquivo(p)
        if not isinstance(dados, dict):
            raise ErroPacote(f"{p.name}: estrutura não reconhecida")
        if "pacote" in dados:
            if meta:
                raise ErroPacote("mais de um bloco 'pacote' encontrado")
            meta = dados["pacote"]
        lista = dados.get("recursos", [])
        if not isinstance(lista, list):
            raise ErroPacote(f"{p.name}: 'recursos' deve ser uma lista")
        for r in lista:
            if isinstance(r, dict):
                r = dict(r)
                r["_arquivo"] = p.name
                recursos.append(r)
        lidos.append(p.name)
    if not meta.get("id"):
        meta["id"] = caminho.stem
    return meta, recursos, lidos


# --- comparação --------------------------------------------------------------

def preparar(r: dict, meta: dict) -> tuple[dict | None, list[str]]:
    avisos = []
    # Campos nulos ou vazios equivalem a campos ausentes (não são informação nova).
    r = {k: v for k, v in r.items() if not k.startswith("_") and v not in (None, "", [])}
    for k in [k for k in r if k not in lib.CAMPOS]:
        avisos.append(f"campo ignorado '{k}'")
        r.pop(k)
    r.pop("id", None)
    if not r.get("url") or not r.get("titulo"):
        return None, ["sem título ou URL"]
    url = r["url"].strip()
    if lib.eh_encurtador(url):
        return None, [f"URL encurtada ({url}): resolva o destino e envie em 'url', mantendo o encurtador em 'url_original'"]
    limpa = lib.limpar_url(url)
    if limpa != url:
        r.setdefault("url_original", url)
        avisos.append("parâmetros de rastreamento removidos")
    r["url"] = limpa
    for k, v in PADROES.items():
        r.setdefault(k, v)
    r.setdefault("procedencia", f"pacote {meta['id']}")
    if meta.get("contribuidor"):
        r.setdefault("contribuidor", meta["contribuidor"])
    return r, avisos


def localizar(r: dict, itens: list[dict]) -> tuple[dict | None, str]:
    chaves = {lib.normalizar_url(r["url"])}
    if r.get("url_original"):
        chaves.add(lib.normalizar_url(r["url_original"]))
    for e in itens:
        alvo = {lib.normalizar_url(e["url"])}
        if e.get("url_original"):
            alvo.add(lib.normalizar_url(e["url_original"]))
        if chaves & alvo:
            return e, "url"
    titulo = r["titulo"].casefold().strip()
    for e in itens:
        if e["titulo"].casefold().strip() == titulo:
            return e, "titulo"
    return None, ""


def vazio(campo: str, valor) -> bool:
    """Valor ainda não informado no catálogo (pode ser preenchido sem revisão)."""
    if valor in (None, "", []) or valor == "nao-verificado":
        return True
    return campo == "status" and valor == "pendente"


def comparar(pacote: list[dict], itens: list[dict], meta: dict) -> dict:
    novos_itens = json.loads(json.dumps(itens))
    rel = {"novos": [], "complementados": [], "duplicados": [], "conflitos": [], "possiveis_duplicatas": [], "rejeitados": [], "avisos": []}
    for bruto in pacote:
        origem = bruto.get("_arquivo", "?")
        r, avisos = preparar(bruto, meta)
        nome = bruto.get("titulo") or bruto.get("url") or "?"
        if r is None:
            rel["rejeitados"].append({"recurso": nome, "arquivo": origem, "motivo": "; ".join(avisos)})
            continue
        rel["avisos"] += [f"{nome}: {a}" for a in avisos]
        existente, criterio = localizar(r, novos_itens)
        if existente is None:
            r["id"] = lib.proximo_id(novos_itens)
            novos_itens.append(r)
            rel["novos"].append({"id": r["id"], "titulo": r["titulo"]})
            continue
        if criterio == "titulo":
            r["id"] = lib.proximo_id(novos_itens)
            novos_itens.append(r)
            rel["novos"].append({"id": r["id"], "titulo": r["titulo"]})
            rel["possiveis_duplicatas"].append({"novo": r["id"], "existente": existente["id"], "titulo": r["titulo"]})
            continue
        preenchidos, divergencias = [], []
        for k, v in r.items():
            if k in PROTEGIDOS or k in ("procedencia", "contribuidor"):
                continue
            if k in PADROES and v == PADROES[k]:
                continue  # valor padrão do importador não é informação nova
            atual = existente.get(k)
            if atual == v:
                continue
            if vazio(k, atual):
                existente[k] = v
                preenchidos.append(k)
            else:
                divergencias.append({"campo": k, "catalogo": atual, "pacote": v})
        if preenchidos:
            nota = f"complementado pelo pacote {meta['id']}"
            existente["procedencia"] = f"{existente.get('procedencia', '')}; {nota}".strip("; ")
            rel["complementados"].append({"id": existente["id"], "campos": preenchidos})
        if divergencias:
            rel["conflitos"].append({"id": existente["id"], "titulo": existente["titulo"], "divergencias": divergencias})
        if not preenchidos and not divergencias:
            rel["duplicados"].append({"id": existente["id"], "titulo": existente["titulo"]})
    rel["erros_validacao"] = lib.validar_schema(novos_itens) + lib.validar_regras(novos_itens)
    return {"catalogo": novos_itens, "relatorio": rel}


# --- relatório e histórico ---------------------------------------------------

def carregar_historico() -> list[dict]:
    return lib.carregar_json(HISTORICO) if HISTORICO.exists() else []


def relatorio_md(meta: dict, sha: str, lidos: list[str], rel: dict, aplicado: bool) -> str:
    def fmt(v):
        return json.dumps(v, ensure_ascii=False) if not isinstance(v, str) else v
    L = [f"# Importação: {meta['id']}", "",
         f"- Data do pacote: {meta.get('data', 'não informada')}",
         f"- Origem: {meta.get('origem', 'não informada')}",
         f"- Descrição: {meta.get('descricao', 'não informada')}",
         f"- SHA-256: `{sha}`",
         f"- Arquivos lidos: {', '.join(lidos)}",
         f"- Resultado: {'aplicado ao catálogo' if aplicado else 'simulação (nada gravado)'}", ""]
    secoes = [("Novos", rel["novos"], lambda x: f"- `{x['id']}` {x['titulo']}"),
              ("Complementados (somente campos vazios)", rel["complementados"], lambda x: f"- `{x['id']}`: {', '.join(x['campos'])}"),
              ("Duplicados sem novidade", rel["duplicados"], lambda x: f"- `{x['id']}` {x['titulo']}"),
              ("Possíveis duplicatas (mesmo título, URL diferente): revisar", rel["possiveis_duplicatas"], lambda x: f"- `{x['novo']}` × `{x['existente']}` {x['titulo']}"),
              ("Rejeitados", rel["rejeitados"], lambda x: f"- {x['recurso']} ({x['arquivo']}): {x['motivo']}"),
              ("Avisos", rel["avisos"], lambda x: f"- {x}")]
    for titulo, lista, f in secoes:
        L += [f"## {titulo} ({len(lista)})", ""] + ([f(x) for x in lista] or ["- nenhum"]) + [""]
    L += [f"## Conflitos para revisão humana ({len(rel['conflitos'])})", "",
          "Valores existentes **não** foram alterados. Ajuste manualmente se a mudança for justificada.", ""]
    for c in rel["conflitos"]:
        L.append(f"- `{c['id']}` {c['titulo']}")
        L += [f"  - `{d['campo']}`: catálogo = {fmt(d['catalogo'])} · pacote = {fmt(d['pacote'])}" for d in c["divergencias"]]
    if not rel["conflitos"]:
        L.append("- nenhum")
    L += ["", f"## Erros de validação ({len(rel['erros_validacao'])})", ""] + ([f"- {e}" for e in rel["erros_validacao"]] or ["- nenhum"])
    return "\n".join(L) + "\n"


def importar(caminho: Path, aplicar: bool = False, hoje: str | None = None) -> tuple[int, str]:
    caminho = caminho.resolve()
    if not caminho.exists():
        raise ErroPacote(f"pacote não encontrado: {caminho}")
    sha = sha256_de(caminho)
    with tempfile.TemporaryDirectory() as tmp:
        meta, recursos, lidos = ler_pacote(caminho, Path(tmp))
    historico = carregar_historico()
    for h in historico:
        if h["sha256"] == sha or h["id"] == meta["id"]:
            raise ErroPacote(f"pacote já processado em {h['data_importacao']} (id {h['id']}); nada a fazer")
    res = comparar(recursos, lib.carregar_catalogo(), meta)
    rel = res["relatorio"]
    pode = aplicar and not rel["erros_validacao"]
    texto = relatorio_md(meta, sha, lidos, rel, pode)
    if pode:
        lib.salvar_catalogo(res["catalogo"])
        import generate_catalog
        generate_catalog.main([])
        (INBOX / "relatorios").mkdir(exist_ok=True)
        (INBOX / "relatorios" / f"{meta['id']}.md").write_text(texto, encoding="utf-8")
        historico.append({
            "id": meta["id"], "sha256": sha, "data_importacao": hoje or dt.date.today().isoformat(),
            "data_pacote": meta.get("data"), "origem": meta.get("origem"), "arquivos": lidos,
            "novos": [x["id"] for x in rel["novos"]], "complementados": [x["id"] for x in rel["complementados"]],
            "duplicados": [x["id"] for x in rel["duplicados"]], "conflitos": [x["id"] for x in rel["conflitos"]],
            "rejeitados": len(rel["rejeitados"]),
        })
        HISTORICO.write_text(json.dumps(historico, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        destino = INBOX / "processados" / caminho.name
        if caminho.is_relative_to(INBOX / "pendentes") and not destino.exists():
            destino.parent.mkdir(exist_ok=True)
            shutil.move(str(caminho), destino)
    return (1 if rel["erros_validacao"] else 0), texto


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pacote", type=Path)
    ap.add_argument("--aplicar", action="store_true", help="grava as alterações (padrão: simulação)")
    args = ap.parse_args(argv)
    try:
        codigo, texto = importar(args.pacote, args.aplicar)
    except ErroPacote as e:
        print(f"Erro: {e}")
        return 2
    print(texto)
    return codigo


if __name__ == "__main__":
    sys.exit(main())
