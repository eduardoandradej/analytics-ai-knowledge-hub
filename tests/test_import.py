"""Testes do importador de pacotes (executados numa cópia temporária do repositório)."""
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]


class TestImportacao(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.repo = self.tmp / "repo"
        shutil.copytree(RAIZ, self.repo, ignore=shutil.ignore_patterns(".git", "__pycache__"))
        self.pendentes = self.repo / "inbox" / "pendentes"

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def rodar(self, alvo, *args):
        return subprocess.run([sys.executable, "scripts/import_package.py", str(alvo), *args],
                              cwd=self.repo, capture_output=True, text=True)

    def catalogo(self):
        return json.loads((self.repo / "catalogo/recursos.yaml").read_text(encoding="utf-8"))

    def pacote(self, nome, recursos, pid=None):
        d = self.pendentes / nome
        d.mkdir()
        (d / "pacote.json").write_text(json.dumps({"pacote": {"id": pid or nome, "data": "2026-12-10", "origem": "teste"},
                                                   "recursos": recursos}, ensure_ascii=False), encoding="utf-8")
        return d

    def test_fluxo_completo(self):
        antes = self.catalogo()
        r4ds = next(r for r in antes if r["id"] == "r034")
        kaggle = next(r for r in antes if r["id"] == "r027")
        recursos = [
            {"titulo": "Novo recurso", "url": "https://example.org/novo?utm_source=x", "idioma": "pt", "tipo": "livro", "disciplinas": [1]},
            {"titulo": "dup", "url": r4ds["url"].replace("https://", "https://www.") + "?utm_campaign=y", "idioma": "en", "tipo": "livro",
             "disciplinas": [1], "licenca": "CC BY 4.0", "classificacao": "complementar"},
            {"titulo": kaggle["titulo"], "url": kaggle["url"], "idioma": "en", "tipo": "plataforma", "disciplinas": [1, 2],
             "acesso": "cadastro-opcional", "campo_estranho": 1},
            {"titulo": "Encurtado", "url": "https://lnkd.in/abc", "idioma": "en", "tipo": "video", "disciplinas": [11]},
            {"titulo": "Com nulos", "url": "https://example.org/nulos", "idioma": "pt", "tipo": "curso", "disciplinas": [1],
             "topicos": None, "autor": "", "temas": []},
        ]
        pac = self.pacote("2026-12-10-teste", recursos)
        sim = self.rodar(pac)
        self.assertEqual(sim.returncode, 0, sim.stdout + sim.stderr)
        self.assertIn("simulação", sim.stdout)
        self.assertEqual(self.catalogo(), antes, "simulação não pode gravar")

        r = self.rodar(pac, "--aplicar")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        depois = {x["id"]: x for x in self.catalogo()}
        novo = [x for x in depois.values() if x["titulo"] == "Novo recurso"][0]
        self.assertEqual(novo["url"], "https://example.org/novo")
        self.assertEqual(novo["url_original"], "https://example.org/novo?utm_source=x")
        self.assertEqual(novo["status"], "pendente")
        self.assertIn("2026-12-10-teste", novo["procedencia"])
        # Não sobrescreve licença nem classificação existentes.
        self.assertEqual(depois["r034"]["licenca"], r4ds["licenca"])
        self.assertEqual(depois["r034"]["classificacao"], r4ds["classificacao"])
        # Preenche campo antes não verificado; disciplinas divergentes viram conflito.
        self.assertEqual(depois["r027"]["acesso"], "cadastro-opcional")
        self.assertEqual(depois["r027"]["disciplinas"], kaggle["disciplinas"])
        self.assertNotIn("campo_estranho", depois["r027"])
        self.assertEqual(len(depois), len(antes) + 2)
        nulos = [x for x in depois.values() if x["titulo"] == "Com nulos"][0]
        self.assertNotIn("topicos", nulos)
        self.assertNotIn("autor", nulos)
        rel = (self.repo / "inbox/relatorios/2026-12-10-teste.md").read_text(encoding="utf-8")
        self.assertIn("Conflitos", rel)
        self.assertIn("`licenca`", rel)
        self.assertIn("Rejeitados (1)", rel)
        hist = json.loads((self.repo / "inbox/historico-importacoes.json").read_text(encoding="utf-8"))
        self.assertEqual(hist[-1]["id"], "2026-12-10-teste")
        self.assertTrue((self.repo / "inbox/processados/2026-12-10-teste").exists())
        self.assertFalse(pac.exists())
        ok = subprocess.run([sys.executable, "scripts/generate_catalog.py", "--check"], cwd=self.repo, capture_output=True, text=True)
        self.assertEqual(ok.returncode, 0, ok.stdout)
        # Reprocessamento é recusado (mesmo id).
        de_novo = self.pacote("outra-pasta", recursos, pid="2026-12-10-teste")
        self.assertEqual(self.rodar(de_novo, "--aplicar").returncode, 2)

    def test_csv_e_zip(self):
        d = self.tmp / "zipfonte"
        d.mkdir()
        (d / "pacote.json").write_text(json.dumps({"pacote": {"id": "zip-1"}}), encoding="utf-8")
        (d / "recursos.csv").write_text("titulo,url,idioma,tipo,disciplinas,topicos\nCSV item,https://example.org/csv,pt,curso,1;3,sql; git\n", encoding="utf-8")
        z = self.pendentes / "zip-1.zip"
        with zipfile.ZipFile(z, "w") as f:
            for p in d.iterdir():
                f.write(p, f"zip-1/{p.name}")
        r = self.rodar(z, "--aplicar")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        item = [x for x in self.catalogo() if x["titulo"] == "CSV item"][0]
        self.assertEqual(item["disciplinas"], [1, 3])
        self.assertEqual(item["topicos"], ["sql", "git"])

    def test_zip_inseguro(self):
        z = self.pendentes / "mau.zip"
        with zipfile.ZipFile(z, "w") as f:
            f.writestr("../fora.json", "[]")
        r = self.rodar(z)
        self.assertEqual(r.returncode, 2)
        self.assertIn("inseguro", r.stdout)

    def test_invalido_nao_grava(self):
        antes = self.catalogo()
        pac = self.pacote("ruim", [{"titulo": "X", "url": "https://example.org/x", "idioma": "xx", "tipo": "curso", "disciplinas": [1]}])
        r = self.rodar(pac, "--aplicar")
        self.assertEqual(r.returncode, 1)
        self.assertEqual(self.catalogo(), antes)
        self.assertTrue(pac.exists())


if __name__ == "__main__":
    unittest.main()
