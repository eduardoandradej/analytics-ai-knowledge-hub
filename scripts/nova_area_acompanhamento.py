"""Cria a área de acompanhamento de uma disciplina a partir dos modelos.

Uso: python scripts/nova_area_acompanhamento.py <número da disciplina>

Copia templates/acompanhamento/ para <disciplina>/acompanhamento/,
preenchendo número, título e caminhos relativos. Nunca sobrescreve uma
área existente. Não insere datas: o cronograma só recebe datas confirmadas
no ambiente oficial.
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from catalogo_lib import DISCIPLINAS, RAIZ, carregar_json  # noqa: E402

MODELOS = RAIZ / "templates" / "acompanhamento"


def criar(numero: int) -> Path:
    meta = {d["numero"]: d for d in carregar_json(DISCIPLINAS)["disciplinas"]}
    if numero not in meta:
        raise SystemExit(f"Disciplina inexistente: {numero} (use 1 a 20)")
    d = meta[numero]
    destino = RAIZ / d["caminho"] / "acompanhamento"
    if destino.exists():
        raise SystemExit(f"Já existe: {destino.relative_to(RAIZ)} (nada foi alterado)")
    raiz_rel = os.path.relpath(RAIZ, destino).replace(os.sep, "/") + "/"
    trocas = {"{{NN}}": f"{numero:02d}", "{{TITULO}}": d["titulo"], "{{RAIZ}}": raiz_rel, "{{DISC}}": "../"}
    destino.mkdir()
    for modelo in sorted(MODELOS.glob("*.md")):
        texto = modelo.read_text(encoding="utf-8")
        for k, v in trocas.items():
            texto = texto.replace(k, v)
        (destino / modelo.name).write_text(texto, encoding="utf-8")
    return destino


if __name__ == "__main__":
    if len(sys.argv) != 2 or not sys.argv[1].isdigit():
        raise SystemExit(__doc__)
    print(f"Criada: {criar(int(sys.argv[1])).relative_to(RAIZ)}")
