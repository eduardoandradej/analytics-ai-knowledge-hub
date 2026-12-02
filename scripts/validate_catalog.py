"""Valida o catálogo (schema + regras semânticas).

Uso: python scripts/validate_catalog.py
Não verifica acesso remoto; para isso veja scripts/check_links.py --rede.
"""
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from catalogo_lib import carregar_catalogo, validar_regras, validar_schema  # noqa: E402


def main() -> int:
    itens = carregar_catalogo()
    erros = validar_schema(itens) + validar_regras(itens)
    if erros:
        print(f"{len(erros)} problema(s) no catálogo:")
        for e in erros:
            print(" -", e)
        return 1
    status = Counter(r["status"] for r in itens)
    resumo = ", ".join(f"{k}: {v}" for k, v in sorted(status.items()))
    print(f"{len(itens)} registros; schema, IDs, URLs, status e cobertura OK ({resumo}).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
