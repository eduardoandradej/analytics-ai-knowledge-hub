"""Experiência do usuário: chamada inicial, guia para iniciantes e links de retorno."""
import re
import subprocess
import sys
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
GUIA = RAIZ / "00-start-here" / "README.md"
LINK = re.compile(r"\]\(([^)\s]+)\)")


def destinos(md: Path) -> set[Path]:
    saida = set()
    for alvo in LINK.findall(md.read_text(encoding="utf-8")):
        if re.match(r"^[a-z]+:", alvo) or alvo.startswith("#"):
            continue
        saida.add((md.parent / alvo.split("#")[0]).resolve())
    return saida


class TestNavegacao(unittest.TestCase):
    def test_chamada_no_topo_do_readme(self):
        t = (RAIZ / "README.md").read_text(encoding="utf-8")
        menu = t.index("</div>")
        chamada = t.index("## 🧭 Primeira vez por aqui?")
        self.assertLess(menu, chamada)
        self.assertLess(chamada, t.index("## 🎓 Natureza e finalidade acadêmica"))
        self.assertNotIn("## ", t[menu:chamada], "nada deve vir entre o menu e a chamada")
        self.assertIn("[📖 Como utilizar este repositório — Comece aqui](00-start-here/README.md)", t)
        self.assertIn("[**🧭 Comece aqui**](00-start-here/README.md)", t[:menu])

    def test_guia_leva_a_todas_as_areas(self):
        alvo = destinos(GUIA)
        for area in ["04-biblioteca", "catalogo", "disciplinas-mba", "05-trilhas-complementares", "06-laboratorios",
                     "07-datasets", "08-projetos-colaborativos", "09-ferramentas", "10-comunidade"]:
            self.assertIn((RAIZ / area / "README.md").resolve(), alvo, area)
        for doc in ["00-start-here/colaborar-sem-git.md", "00-start-here/trilha-preparatoria.md", "docs/integridade-academica.md"]:
            self.assertIn((RAIZ / doc).resolve(), alvo, doc)

    def test_guia_sem_comandos_git(self):
        t = GUIA.read_text(encoding="utf-8")
        self.assertNotRegex(t, r"```(bash|sh|shell)")
        self.assertNotRegex(t, r"\bgit (clone|commit|push|pull|add)\b")
        self.assertIn("sempre prevalecem", t)

    def test_trilha_original_preservada(self):
        t = (RAIZ / "00-start-here" / "trilha-preparatoria.md").read_text(encoding="utf-8")
        for termo in ["Git, GitHub, Linux, ambientes virtuais e Jupyter", "tipos, controle de fluxo, funções, estruturas",
                      "autovalores", "derivadas, gradientes, otimização", "grafos", "causalidade, Bayes e séries temporais",
                      "SQL, APIs, Docker e metodologia científica"]:
            self.assertIn(termo, t)

    def test_links_de_retorno(self):
        """Toda página principal leva de volta ao início e ao guia."""
        paginas = [p for p in RAIZ.rglob("README.md")
                   if p != RAIZ / "README.md" and not {".git", "templates", "processados", "pendentes", ".github"} & set(p.relative_to(RAIZ).parts)]
        self.assertGreater(len(paginas), 30)
        for p in paginas:
            alvo = destinos(p)
            self.assertIn((RAIZ / "README.md").resolve(), alvo, f"{p.relative_to(RAIZ)} sem link para o início")
            if p != GUIA:
                self.assertIn(GUIA.resolve(), alvo, f"{p.relative_to(RAIZ)} sem link para o guia")

    def test_ancoras_validas(self):
        r = subprocess.run([sys.executable, "scripts/check_links.py"], cwd=RAIZ, capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout)

    def test_mantenedor_discreto(self):
        """Identidade coletiva: cartão sóbrio só no rodapé; nada pessoal no corpo do README."""
        t = (RAIZ / "README.md").read_text(encoding="utf-8")
        self.assertNotIn("autor.png", t, "sem fotografia na página principal")
        rodape = t.rindex("\n---\n")
        self.assertNotIn("docs/mantenedor.md", t[:rodape], "a identificação fica só no rodapé")
        self.assertIn("Idealizador e mantenedor do AAI HUB", t[rodape:])
        self.assertNotRegex(t.lower(), r"linkedin|instagram|twitter|facebook")
        pagina = (RAIZ / "docs/mantenedor.md").read_text(encoding="utf-8")
        self.assertIn("](../README.md)", pagina)
        self.assertNotIn("—", pagina)
        self.assertNotRegex(pagina.lower(), r"linkedin|instagram|twitter|facebook")

    def test_slug_github(self):
        sys.path.insert(0, str(RAIZ / "scripts"))
        from check_links import slug_github
        self.assertEqual(slug_github("📚 Referências"), "-referências")
        self.assertEqual(slug_github("1. Primeiro acesso — 5 minutos"), "1-primeiro-acesso--5-minutos")


if __name__ == "__main__":
    unittest.main()
