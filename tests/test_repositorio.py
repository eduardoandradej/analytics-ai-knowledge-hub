"""Verificações gerais: links locais, SVG, segredos e termos internos."""
import re
import subprocess
import sys
import unittest
import xml.dom.minidom
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
TEXTO = {".md", ".py", ".R", ".json", ".yaml", ".yml", ".csv", ".svg", ".txt", ".toml"}
SEGREDOS = [
    r"AKIA[0-9A-Z]{16}", r"gh[pousr]_[A-Za-z0-9]{36,}", r"github_pat_[A-Za-z0-9_]{40,}", r"sk-[A-Za-z0-9_-]{32,}",
    r"sk-ant-[A-Za-z0-9_-]{20,}", r"-----BEGIN [A-Z ]*PRIVATE KEY-----", r"xox[baprs]-[A-Za-z0-9-]{10,}", r"AIza[0-9A-Za-z_-]{35}",
]
# Nome interno da metodologia de pesquisa: não deve aparecer no repositório.
INTERNOS = [r"\bD" + "CA\\b", r"Data\s+" + "Carving"]


def arquivos():
    for p in RAIZ.rglob("*"):
        if p.is_file() and ".git" not in p.parts and "__pycache__" not in p.parts and p.suffix in TEXTO:
            yield p


class TestRepositorio(unittest.TestCase):
    def test_links_locais(self):
        r = subprocess.run([sys.executable, "scripts/check_links.py"], cwd=RAIZ, capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout)

    def test_svg_bem_formados(self):
        for svg in (RAIZ / "assets").glob("*.svg"):
            xml.dom.minidom.parse(str(svg))

    def test_sem_segredos(self):
        achados = [f"{p.relative_to(RAIZ)}: {m.group(0)[:12]}…" for p in arquivos()
                   for padrao in SEGREDOS for m in re.finditer(padrao, p.read_text(encoding="utf-8", errors="ignore"))]
        self.assertEqual(achados, [])

    def test_sem_termos_internos(self):
        achados = [str(p.relative_to(RAIZ)) for p in arquivos()
                   if any(re.search(t, p.read_text(encoding="utf-8", errors="ignore"), re.I) for t in INTERNOS)]
        self.assertEqual(achados, [])

    def test_sem_pdf_versionado(self):
        r = subprocess.run(["git", "ls-files", "*.pdf"], cwd=RAIZ, capture_output=True, text=True)
        self.assertEqual(r.stdout.strip(), "")


if __name__ == "__main__":
    unittest.main()


class TestHigiene(unittest.TestCase):
    """O AAI HUB deve crescer em conhecimento, não em complexidade desnecessária."""

    def rastreados(self):
        r = subprocess.run(["git", "ls-files"], cwd=RAIZ, capture_output=True, text=True, check=True)
        return r.stdout.split()

    def test_sem_temporarios_versionados(self):
        proibidos = re.compile(r"(\.DS_Store|Thumbs\.db|\.swp|~|\.pyc|\.log|\.tmp|\.bak|\.Rhistory|\.RData|\.ipynb_checkpoints/|__pycache__/)$|"
                               r"(^|/)(\.venv|venv|\.idea|\.vscode|tmp)/")
        self.assertEqual([f for f in self.rastreados() if proibidos.search(f)], [])

    def test_sem_arquivos_orfaos(self):
        """Assets, modelos e documentos precisam ser referenciados por alguma página."""
        orfaos = arquivos_orfaos(self.rastreados())
        self.assertEqual(orfaos, [])

    def test_detector_de_orfaos(self):
        self.assertEqual(arquivos_orfaos(["README.md", "assets/inexistente-xyz.svg"]), ["assets/inexistente-xyz.svg"])


def arquivos_orfaos(arquivos):
    textos = {f: (RAIZ / f).read_text(encoding="utf-8", errors="ignore") for f in arquivos
              if Path(f).suffix in {".md", ".py", ".yml", ".json"} and not f.startswith("tests/") and (RAIZ / f).exists()}
    candidatos = [f for f in arquivos if re.match(r"^(assets/[^/]+\.(?:svg|png)|templates/[^/]+\.md|docs/[^/]+\.md)$", f)]
    return [f for f in candidatos if not any(Path(f).name in t for g, t in textos.items() if g != f)]
