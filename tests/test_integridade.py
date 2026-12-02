"""Garante as diretrizes de integridade acadêmica e a arquitetura da área das disciplinas."""
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
DOC = "docs/integridade-academica.md"
OBRIGATORIOS = ["README.md", "DISCLAIMER.md", "CONTRIBUTING.md", "CLAUDE.md", "AGENTS.md", "PROMPT_MASTER.md",
                "disciplinas-mba/README.md"]
DATA = re.compile(r"\b\d{2}/\d{2}/20\d{2}\b")


class TestDiretrizes(unittest.TestCase):
    def test_documento_existe(self):
        texto = (RAIZ / DOC).read_text(encoding="utf-8")
        for termo in ("sempre prevalecem", "Política de compartilhamento", "plágio", "🏛️", "✍️", "📚", "🧪"):
            self.assertIn(termo, texto)

    def test_diretrizes_nos_arquivos(self):
        for nome in OBRIGATORIOS:
            texto = (RAIZ / nome).read_text(encoding="utf-8")
            self.assertTrue("integridade-academica.md" in texto, f"{nome} não aponta para {DOC}")
            self.assertRegex(texto, r"prevalec", f"{nome} não afirma a prevalência das informações oficiais")

    def test_readme_texto_oficial_em_destaque(self):
        texto = (RAIZ / "README.md").read_text(encoding="utf-8")
        self.assertIn("## 🎓 Natureza e finalidade acadêmica", texto)
        self.assertLess(texto.index("Natureza e finalidade acadêmica"), texto.index("## 🎓 Disciplinas do MBA"))
        self.assertIn("não possui a finalidade de substituir, reproduzir, replicar ou concorrer", texto)

    def test_modelos_com_aviso(self):
        for modelo in (RAIZ / "templates/acompanhamento").glob("*.md"):
            texto = modelo.read_text(encoding="utf-8")
            self.assertIn("integridade-academica.md", texto, modelo.name)
            self.assertTrue("ambiente oficial" in texto or "Experimentação independente" in texto, modelo.name)

    def test_sem_calendario_nao_confirmado(self):
        """Datas de aula só entram após confirmação oficial; nenhuma está confirmada."""
        alvos = [RAIZ / "README.md", RAIZ / "PROMPT_MASTER.md", RAIZ / "docs/roadmap.md"]
        alvos += list((RAIZ / "disciplinas-mba").rglob("*.md"))
        for d in json.loads((RAIZ / "catalogo/disciplinas.json").read_text(encoding="utf-8"))["disciplinas"]:
            alvos += list((RAIZ / d["caminho"]).rglob("*.md"))
        achados = [f"{p.relative_to(RAIZ)}: {m}" for p in alvos for m in DATA.findall(p.read_text(encoding="utf-8"))]
        self.assertEqual(achados, [])

    def test_biblioteca_e_nucleo(self):
        temas = json.loads((RAIZ / "catalogo/temas.json").read_text(encoding="utf-8"))["temas"]
        bib = (RAIZ / "04-biblioteca/README.md").read_text(encoding="utf-8")
        for t in temas:
            self.assertIn(f'<a id="{t["slug"]}"></a>', bib)
        catalogo = json.loads((RAIZ / "catalogo/recursos.yaml").read_text(encoding="utf-8"))
        self.assertTrue(all(r.get("temas") for r in catalogo), "todo recurso deve ter tema")


class TestNovaArea(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.repo = self.tmp / "repo"
        shutil.copytree(RAIZ, self.repo, ignore=shutil.ignore_patterns(".git", "__pycache__"))

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def rodar(self, n):
        return subprocess.run([sys.executable, "scripts/nova_area_acompanhamento.py", str(n)], cwd=self.repo,
                              capture_output=True, text=True)

    def test_cria_area_e_nao_sobrescreve(self):
        r = self.rodar(2)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        area = self.repo / "01-analise-de-dados/02-data-science/acompanhamento"
        modelos = sorted(p.name for p in (self.repo / "templates/acompanhamento").glob("*.md"))
        self.assertEqual(sorted(p.name for p in area.glob("*.md")), modelos)
        for p in area.glob("*.md"):
            self.assertNotIn("{{", p.read_text(encoding="utf-8"), p.name)
        self.assertIn("02. Data Science", (area / "README.md").read_text(encoding="utf-8"))
        gen = subprocess.run([sys.executable, "scripts/generate_catalog.py"], cwd=self.repo, capture_output=True, text=True)
        self.assertEqual(gen.returncode, 0, gen.stdout)
        links = subprocess.run([sys.executable, "scripts/check_links.py"], cwd=self.repo, capture_output=True, text=True)
        self.assertEqual(links.returncode, 0, links.stdout)
        self.assertNotEqual(self.rodar(2).returncode, 0)

    def test_disciplina_invalida(self):
        self.assertNotEqual(self.rodar(21).returncode, 0)


if __name__ == "__main__":
    unittest.main()
