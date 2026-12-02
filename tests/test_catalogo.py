"""Testes do catálogo e dos scripts de validação/geração."""
import json
import subprocess
import sys
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "scripts"))
import catalogo_lib as lib  # noqa: E402


class TestCatalogo(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.itens = lib.carregar_catalogo()

    def test_schema_e_regras(self):
        self.assertEqual(lib.validar_schema(self.itens) + lib.validar_regras(self.itens), [])

    def test_fonte_em_ordem_canonica(self):
        self.assertEqual(lib.CATALOGO.read_text(encoding="utf-8"), lib.serializar(self.itens),
                         "recursos.yaml fora da ordem canônica; rode generate_catalog.py após salvar via catalogo_lib")

    def test_json_igual_a_fonte(self):
        self.assertEqual(json.loads((RAIZ / "catalogo/recursos.json").read_text(encoding="utf-8")), self.itens)

    def test_derivados_em_dia(self):
        r = subprocess.run([sys.executable, "scripts/generate_catalog.py", "--check"], cwd=RAIZ, capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout)

    def test_disciplina_01_priorizada(self):
        d1 = [r for r in self.itens if 1 in r["disciplinas"]]
        self.assertGreaterEqual(sum(r["status"] == "validado" for r in d1), 20)
        self.assertTrue(any(r["idioma"] == "pt" and r["status"] == "validado" for r in d1))

    def test_disciplinas_json_consistente(self):
        meta = lib.carregar_json(lib.DISCIPLINAS)
        self.assertEqual([d["numero"] for d in meta["disciplinas"]], list(range(1, 21)))
        for d in meta["disciplinas"]:
            self.assertTrue((RAIZ / d["caminho"] / "README.md").exists(), d["caminho"])


class TestRegras(unittest.TestCase):
    base = {"id": "r001", "titulo": "Teste", "url": "https://example.org/a", "idioma": "pt", "tipo": "curso",
            "disciplinas": list(range(1, 21)), "status": "pendente", "acesso": "nao-verificado", "licenca": "nao-verificado"}

    def erros(self, *itens):
        return lib.validar_schema(list(itens)) + lib.validar_regras(list(itens))

    def test_valido(self):
        self.assertEqual(self.erros(dict(self.base)), [])

    def test_url_duplicada_normalizada(self):
        b = dict(self.base, id="r002", url="https://www.example.org/a/?utm_source=x")
        self.assertTrue(any("duplicada" in e for e in self.erros(dict(self.base), b)))

    def test_rastreamento_e_encurtador(self):
        self.assertTrue(any("rastreamento" in e for e in self.erros(dict(self.base, url="https://example.org/a?utm_source=li"))))
        self.assertTrue(any("encurtador" in e for e in self.erros(dict(self.base, url="https://lnkd.in/abc"))))

    def test_validado_exige_evidencias(self):
        e = self.erros(dict(self.base, status="validado"))
        for trecho in ("data_verificacao", "acesso", "licença", "evidência"):
            self.assertTrue(any(trecho in x for x in e), trecho)

    def test_enum_e_campo_desconhecido(self):
        self.assertTrue(self.erros(dict(self.base, acesso="gratis")))
        self.assertTrue(self.erros(dict(self.base, campo_inventado=1)))

    def test_normalizacao(self):
        self.assertEqual(lib.normalizar_url("https://WWW.Ex.org/a/?b=1&utm_medium=x#frag"), "https://ex.org/a?b=1")
        self.assertEqual(lib.limpar_url("https://ex.org/a?si=XYZ&list=PL1"), "https://ex.org/a?list=PL1")


if __name__ == "__main__":
    unittest.main()
