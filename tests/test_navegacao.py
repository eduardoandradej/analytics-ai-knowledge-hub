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


class TestFormatos(unittest.TestCase):
    """Navegação por formato gerada do catálogo: validados primeiro, português antes."""

    @classmethod
    def setUpClass(cls):
        sys.path.insert(0, str(RAIZ / "scripts"))
        import generate_catalog as g
        import catalogo_lib as lib
        cls.g, cls.itens = g, lib.carregar_catalogo()

    def pagina(self, slug):
        return (RAIZ / "04-biblioteca" / f"{slug}.md").read_text(encoding="utf-8")

    def test_cada_recurso_na_sua_pagina(self):
        for f in self.g.FORMATOS:
            t = self.pagina(f["slug"])
            self.assertIn("](../README.md)", t)
            for r in self.itens:
                presente = f"<sub>`{r['id']}`</sub>" in t
                self.assertEqual(presente, self.g.formato_de(r) is f, f"{r['id']} em {f['slug']}")

    def test_validados_primeiro_e_portugues_antes(self):
        for f in self.g.FORMATOS:
            t = self.pagina(f["slug"])
            if f["slug"] != "artigos-e-relatorios":
                self.assertLess(t.index('<a id="portugues">'), t.index('<a id="outros-idiomas">'))
            for tabela in re.split(r"\n## ", t)[1:]:
                status = [("✅" in l) for l in tabela.split("\n") if l.startswith("| [") or l.startswith("| ⭐")]
                self.assertEqual(status, sorted(status, reverse=True), f"{f['slug']}: validados devem vir primeiro")

    def test_preprints_separados(self):
        t = self.pagina("artigos-e-relatorios")
        pre = t[t.index('<a id="preprints">'):t.index('<a id="relatorios">')]
        pub = t[t.index('<a id="publicados">'):t.index('<a id="preprints">')]
        self.assertNotIn("arxiv.org", pub)
        self.assertIn("arxiv.org", pre)

    def test_comece_em_portugues(self):
        t = (RAIZ / "04-biblioteca/README.md").read_text(encoding="utf-8")
        bloco = t[t.index("<!-- portugues:inicio -->"):t.index("<!-- portugues:fim -->")]
        ids = re.findall(r"<sub>`(r\d+)`</sub>", bloco)
        self.assertGreaterEqual(len(ids), 5)
        por_id = {r["id"]: r for r in self.itens}
        for i in ids:
            self.assertEqual((por_id[i]["status"], por_id[i]["idioma"]), ("validado", "pt"), i)
        guia = GUIA.read_text(encoding="utf-8")
        self.assertIn("04-biblioteca/README.md#comece-em-portugues", guia)
        for i in re.findall(r"`(r\d+)`", guia[guia.index("Primeira visita: por onde começar"):]):
            self.assertEqual(por_id[i]["status"], "validado", f"guia sugere {i} não validado")

    def test_marcadores_em_linha_propria(self):
        """Texto na mesma linha de um marcador aparece cru no GitHub."""
        problemas = []
        for md in RAIZ.rglob("*.md"):
            if ".git" in md.parts:
                continue
            for n, linha in enumerate(md.read_text(encoding="utf-8").split("\n"), 1):
                linha = re.sub(r"`[^`]+`", "", linha)  # exemplos em código não são marcadores
                if re.search(r"<!-- [a-z-]+:(inicio|fim) -->", linha) and not re.fullmatch(r"<!-- [a-z-]+:(inicio|fim) -->", linha.strip()):
                    problemas.append(f"{md.relative_to(RAIZ)}:{n}")
        self.assertEqual(problemas, [])

    def test_disciplinas_recolhiveis(self):
        """Três módulos fechados por padrão, aviso e textos preservados, no README e na área das disciplinas."""
        for arquivo, prefixo in (("README.md", ""), ("disciplinas-mba/README.md", "../")):
            t = (RAIZ / arquivo).read_text(encoding="utf-8")
            bloco = t[t.index("<!-- disciplinas:inicio -->"):t.index("<!-- disciplinas:fim -->")]
            self.assertEqual(bloco.count("<details>"), 3, arquivo)
            self.assertEqual(bloco.count("</details>"), 3, arquivo)
            self.assertNotIn("<details open", bloco, f"{arquivo}: módulos devem iniciar recolhidos")
            for n in ("I", "II", "III"):
                self.assertIn(f"Módulo {n} |", bloco)
            self.assertIn(f"]({prefixo}assets/aviso-complementar.svg)", t)
            self.assertIn("Área destinada à organização dos estudos, acompanhamento acadêmico e compartilhamento de referências complementares.", t)
            self.assertIn("As informações oficiais da FGV e de seus professores sempre prevalecem.", t)
            self.assertLess(t.index("aviso-complementar.svg"), t.index("<!-- disciplinas:inicio -->"))

    def test_readme_com_chamada_compacta(self):
        t = (RAIZ / "README.md").read_text(encoding="utf-8")
        self.assertEqual(t.count("04-biblioteca/videoaulas.md"), 1, "apenas uma chamada compacta no README")
