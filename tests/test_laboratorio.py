"""Testes do laboratório 01 (Python e, se disponível, equivalência com R)."""
import importlib.util
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

LAB = Path(__file__).resolve().parents[1] / "06-laboratorios" / "01-fundamentos-python-r"


def carregar(nome):
    spec = importlib.util.spec_from_file_location(nome, LAB / f"{nome}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestLaboratorio01(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.a = carregar("analise")
        cls.g = carregar("gerar_dados")

    def test_taxa(self):
        self.assertAlmostEqual(self.a.taxa_por_100mil(50, 500_000), 10.0)
        self.assertIsNone(self.a.taxa_por_100mil(None, 500_000))
        self.assertIsNone(self.a.taxa_por_100mil(5, 0))

    def test_variacao(self):
        self.assertAlmostEqual(self.a.variacao_percentual(100, 90), -10.0)
        self.assertIsNone(self.a.variacao_percentual(0, 5))
        self.assertIsNone(self.a.variacao_percentual(None, 5))

    def test_media_movel(self):
        self.assertEqual(self.a.media_movel([1, 2, 3, 4], 2), [None, 1.5, 2.5, 3.5])
        self.assertEqual(self.a.media_movel([1, None, 3], 2), [None, None, None])

    def test_dados_reproduziveis(self):
        import csv
        with open(LAB / "dados" / "serie_sintetica.csv", encoding="utf-8") as f:
            versionado = [dict(l) for l in csv.DictReader(f)]
        gerado = [{k: str(v) for k, v in l.items()} for l in self.g.gerar()]
        self.assertEqual(versionado, gerado)

    def test_resumo_esperado(self):
        r = self.a.resumo_por_regiao(list(self.a.ler()))
        self.assertEqual(r["Regiao A"]["ausentes"], 1)
        self.assertEqual(r["Regiao B"]["taxa_media"], 11.56)

    @unittest.skipUnless(shutil.which("Rscript"), "Rscript não instalado")
    def test_python_igual_a_r(self):
        py = subprocess.run([sys.executable, "analise.py"], cwd=LAB, capture_output=True, text=True, check=True).stdout
        r = subprocess.run(["Rscript", "analise.R"], cwd=LAB, capture_output=True, text=True, check=True).stdout
        self.assertEqual(py, r)


if __name__ == "__main__":
    unittest.main()
