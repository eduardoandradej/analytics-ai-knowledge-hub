"""Funções compartilhadas do catálogo do AAI Hub.

Somente biblioteca padrão. O arquivo-fonte `catalogo/recursos.yaml` é escrito
como subconjunto JSON de YAML, para ser lido sem dependências externas.
"""
from __future__ import annotations

import json
import re
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

RAIZ = Path(__file__).resolve().parents[1]
CATALOGO = RAIZ / "catalogo" / "recursos.yaml"
SCHEMA = RAIZ / "catalogo" / "schema.json"
DISCIPLINAS = RAIZ / "catalogo" / "disciplinas.json"
TEMAS = RAIZ / "catalogo" / "temas.json"

# Ordem canônica dos campos (também é a ordem das colunas do CSV).
CAMPOS = [
    "id", "titulo", "titulo_pt", "url", "url_original", "autor", "instituicao",
    "idioma", "tipo", "disciplinas", "temas", "topicos", "nivel", "prerequisitos",
    "duracao", "descricao", "justificativa", "classificacao", "prioridade",
    "acesso", "cadastro", "certificado", "custo", "licenca", "edicao",
    "status", "data_verificacao", "verificacao", "relacionados",
    "procedencia", "contribuidor",
]

# Parâmetros de rastreamento removidos na normalização de URLs.
RASTREAMENTO = re.compile(r"^(utm_.*|fbclid|gclid|mc_cid|mc_eid|trk|trkInfo|si|ref|ref_src|igshid|_hsenc|_hsmkt)$", re.I)
ENCURTADORES = {"lnkd.in", "bit.ly", "t.co", "tinyurl.com", "goo.gl", "ow.ly", "buff.ly", "youtu.be"}


def carregar_json(caminho: Path):
    return json.loads(caminho.read_text(encoding="utf-8"))


def carregar_catalogo(caminho: Path = CATALOGO) -> list[dict]:
    return carregar_json(caminho)


def ordenar_registro(r: dict) -> dict:
    extras = [k for k in r if k not in CAMPOS]
    return {k: r[k] for k in CAMPOS + extras if k in r}


def serializar(itens: list[dict]) -> str:
    itens = sorted((ordenar_registro(r) for r in itens), key=lambda r: (len(r["id"]), r["id"]))
    return json.dumps(itens, ensure_ascii=False, indent=2) + "\n"


def salvar_catalogo(itens: list[dict], caminho: Path = CATALOGO) -> None:
    caminho.write_text(serializar(itens), encoding="utf-8")


def normalizar_url(url: str) -> str:
    """Chave de comparação para detectar duplicidades.

    Minúsculas no host, sem 'www.', sem fragmento, sem parâmetros de
    rastreamento e sem barra final. Não é a URL publicada: é só a chave.
    """
    p = urlsplit(url.strip())
    host = p.netloc.lower()
    if host.startswith("www."):
        host = host[4:]
    query = urlencode(sorted((k, v) for k, v in parse_qsl(p.query, keep_blank_values=True) if not RASTREAMENTO.match(k)))
    caminho = p.path.rstrip("/") or ""
    return urlunsplit(("https", host, caminho, query, ""))


def limpar_url(url: str) -> str:
    """Remove parâmetros de rastreamento preservando o restante da URL."""
    p = urlsplit(url.strip())
    query = urlencode([(k, v) for k, v in parse_qsl(p.query, keep_blank_values=True) if not RASTREAMENTO.match(k)])
    return urlunsplit((p.scheme, p.netloc, p.path, query, ""))


def eh_encurtador(url: str) -> bool:
    return urlsplit(url).netloc.lower().removeprefix("www.") in ENCURTADORES


# --- Validação de schema (subconjunto de JSON Schema suficiente para o catálogo) ---

_TIPOS = {"string": str, "integer": int, "array": list, "object": dict, "null": type(None), "boolean": bool}


def _checar(valor, regra: dict, caminho: str, erros: list[str]) -> None:
    tipos = regra.get("type")
    if tipos:
        tipos = [tipos] if isinstance(tipos, str) else tipos
        ok = any(isinstance(valor, _TIPOS[t]) and not (t == "integer" and isinstance(valor, bool)) for t in tipos)
        if not ok:
            erros.append(f"{caminho}: tipo inválido ({type(valor).__name__}), esperado {tipos}")
            return
    if "enum" in regra and valor not in regra["enum"]:
        erros.append(f"{caminho}: valor {valor!r} fora de {regra['enum']}")
    if isinstance(valor, str):
        if "pattern" in regra and not re.search(regra["pattern"], valor):
            erros.append(f"{caminho}: {valor!r} não corresponde a {regra['pattern']}")
        if len(valor) < regra.get("minLength", 0):
            erros.append(f"{caminho}: texto curto demais")
    if isinstance(valor, int) and not isinstance(valor, bool):
        if "minimum" in regra and valor < regra["minimum"]:
            erros.append(f"{caminho}: {valor} < {regra['minimum']}")
        if "maximum" in regra and valor > regra["maximum"]:
            erros.append(f"{caminho}: {valor} > {regra['maximum']}")
    if isinstance(valor, list):
        if len(valor) < regra.get("minItems", 0):
            erros.append(f"{caminho}: lista vazia")
        if regra.get("uniqueItems") and len(set(map(json.dumps, valor))) != len(valor):
            erros.append(f"{caminho}: itens repetidos")
        for i, v in enumerate(valor):
            _checar(v, regra.get("items", {}), f"{caminho}[{i}]", erros)
    if isinstance(valor, dict):
        for campo in regra.get("required", []):
            if campo not in valor:
                erros.append(f"{caminho}: campo obrigatório ausente '{campo}'")
        props = regra.get("properties", {})
        for k, v in valor.items():
            if k in props:
                _checar(v, props[k], f"{caminho}.{k}", erros)
            elif regra.get("additionalProperties") is False:
                erros.append(f"{caminho}: campo não previsto '{k}'")


def validar_schema(itens, schema: dict | None = None) -> list[str]:
    schema = schema or carregar_json(SCHEMA)
    erros: list[str] = []
    _checar(itens, schema, "catalogo", erros)
    return erros


def validar_regras(itens: list[dict], exigir_cobertura: bool = True) -> list[str]:
    """Regras semânticas que o schema não expressa."""
    erros: list[str] = []
    ids, urls = {}, {}
    for r in itens:
        rid = r.get("id", "?")
        if rid in ids:
            erros.append(f"{rid}: ID duplicado")
        ids[rid] = r
        chave = normalizar_url(r.get("url", ""))
        if chave in urls:
            erros.append(f"{rid}: URL duplicada de {urls[chave]} ({r['url']})")
        urls[chave] = rid
        if eh_encurtador(r.get("url", "")):
            erros.append(f"{rid}: URL canônica não pode ser encurtador; use 'url_original' para a procedência")
        if any(RASTREAMENTO.match(k) for k, _ in parse_qsl(urlsplit(r.get("url", "")).query)):
            erros.append(f"{rid}: URL contém parâmetros de rastreamento")
        if r.get("status") == "validado":
            if not r.get("data_verificacao"):
                erros.append(f"{rid}: validado sem data_verificacao")
            if r.get("acesso") == "nao-verificado":
                erros.append(f"{rid}: validado com acesso não verificado")
            if r.get("licenca") == "nao-verificado":
                erros.append(f"{rid}: validado com licença não verificada (use 'nao-informada' se a fonte não declarar)")
            if not r.get("verificacao"):
                erros.append(f"{rid}: validado sem evidência em 'verificacao'")
    temas = {t["slug"] for t in carregar_json(TEMAS)["temas"]}
    for r in itens:
        if not r.get("disciplinas") and not r.get("temas"):
            erros.append(f"{r['id']}: sem disciplina nem tema (o recurso ficaria fora de todos os índices)")
        for tema in r.get("temas", []):
            if tema not in temas:
                erros.append(f"{r['id']}: tema desconhecido '{tema}' (ver catalogo/temas.json)")
        for rel in r.get("relacionados", []):
            if rel not in ids:
                erros.append(f"{r['id']}: relacionado inexistente {rel}")
    if exigir_cobertura:
        faltam = set(range(1, 21)) - {n for r in itens for n in r.get("disciplinas", [])}
        if faltam:
            erros.append(f"disciplinas sem referência: {sorted(faltam)}")
    return erros


def proximo_id(itens: list[dict]) -> str:
    maior = max((int(r["id"][1:]) for r in itens), default=0)
    return f"r{maior + 1:03d}"
