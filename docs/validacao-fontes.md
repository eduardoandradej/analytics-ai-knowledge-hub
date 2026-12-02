# Validação de fontes

[🏠 Início](../README.md) · [🧭 Comece aqui](../00-start-here/README.md)

## Critérios

Uma referência só recebe `status: validado` quando **todos** os itens abaixo foram conferidos na própria fonte (página oficial, repositório ou documento do autor):

1. **Título original** e autoria/instituição. Traduções vão em `titulo_pt`.
2. **URL canônica**: destino final, sem encurtadores nem parâmetros de rastreamento. O link recebido fica em `url_original`.
3. **Acesso**, na escala do PROMPT MASTER: integral sem cadastro → cadastro opcional → integral com cadastro → certificado pago opcional → parcial → auxílio financeiro → pago.
4. **Licença declarada**, classificada separadamente do acesso. Use `nao-informada` quando a fonte não declara. Leitura gratuita **não** implica direito de redistribuição.
5. **Data** (`data_verificacao`) e **evidência** (`verificacao`): o que foi lido e onde.

Use `revisar` quando a página responde mas algum item não pôde ser confirmado (conteúdo renderizado por JavaScript, destino fora do alcance etc.). Diferencie falha temporária, login, paywall, bloqueio automatizado e indisponibilidade (`scripts/check_links.py --rede`). Uma única falha não elimina uma fonte.

## Rodada 1: 2026-12-02 (Disciplina 01 e links encurtados)

Método: download direto das páginas, leitura do título, da autoria e dos avisos de licença/acesso no próprio HTML, e oEmbed do YouTube para títulos de vídeos. Nenhum código das fontes foi executado.

### Referências existentes da Disciplina 01 (15)

| ID | Resultado | Observação |
|---|---|---|
| r001 | ✅ validado | Título original corrigido; licença CC BY-NC-SA 4.0 na página `/license/` |
| r002 | ✅ validado | Instrutores Carter Zenke e David J. Malan; CC BY-NC-SA 4.0 |
| r009 | ✅ validado | Curso gratuito (README); repositório sem licença declarada |
| r010 | ✅ validado | **Correção:** é um curso de introdução ao **R** (POLEN/USP), não genérico; título original restaurado |
| r012 | ✅ validado | Canal acessível; falta selecionar playlists específicas |
| r027 | 🔎 revisar | Página renderizada por JavaScript; cadastro para exercícios não confirmado |
| r034 | ✅ validado | R4DS 2e; CC BY-NC-ND 3.0; autoria conferida |
| r035 | ✅ validado | Open Access HTML; texto com direitos reservados, código MIT |
| r044 | ✅ validado | Think Python 3e; CC BY-NC-SA 4.0 |
| r048, r049, r052 | ✅ validado | Canais acessíveis; recomendar playlists específicas |
| r054 | ✅ validado | Canal CS50; CC BY-NC-SA 4.0 declarada |
| r079 | ✅ validado | OSSU; licença MIT |
| r083 | 🔎 revisar | Acessível; não confirmado se todos os roteiros dispensam cadastro |

### Links encurtados fornecidos pelo proprietário (10)

Todos os dez resolveram para os destinos candidatos do catálogo, na ordem original. O encurtador foi preservado em `url_original`.

| Encurtador | ID | Destino | Resultado |
|---|---|---|---|
| lnkd.in/e9rWNjBE | r085 | generative-ai-course.hks.harvard.edu/1-how-genai-works/class-1 | 🔎 revisar (host ainda não acessado) |
| lnkd.in/e5nekvS2 | r086 | …/2-using-genai/class-4 | 🔎 revisar |
| lnkd.in/exsX5tP7 | r087 | …/2-using-genai/class-5 | 🔎 revisar |
| lnkd.in/erdwPRvu | r088 | Playlist "Generative AI in Teaching & Learning" (Harvard – Office of the VPAL) | ✅ validado |
| lnkd.in/eWXskwWG | r089 | hbsp.harvard.edu/educator-training/teaching-with-ai | 🔎 revisar |
| lnkd.in/eSCJ62Bi | r090 | sites.google.com/g.harvard.edu/hksslate-genai/the-basics-of-generative-ai | 🔎 revisar |
| lnkd.in/eYg6vdCr | r091 | "Artificial Intelligence - CS50x 2026" (aulas dubladas em português) | ✅ validado |
| lnkd.in/eJH4DWQR | r092 | "Week 10 - CS50" (Extension, Spring 2025: IA) | ✅ validado |
| lnkd.in/eeh7QXUM | r093 | "GPT-4 - How does it work, and how do I build apps with it? - CS50 Tech Talk" | ✅ validado |
| lnkd.in/e3JbSFi7 | r094 | "Large Language Models and The End of Programming - CS50 Tech Talk with Dr. Matt Welsh" | ✅ validado |

### Novas referências da Disciplina 01 (10, todas validadas)

r095 Tutorial oficial do Python (pt-BR) · r096 An Introduction to R (CRAN) · r097 Hands-On Programming with R · r098 Advanced R 2e · r099 Python Data Science Handbook · r100 MIT 6.100L (Fall 2022) · r101 Software Carpentry: Programming with Python · r102 Software Carpentry: R for Reproducible Scientific Analysis · r103 R para Ciência de Dados 2ª ed. (tradução da comunidade brasileira) · r104 The Missing Semester (MIT CSAIL).

Candidatas não incluídas nesta rodada: `livro.curso-r.com` (sem resposta, a repetir) e outras fontes cujos hosts ainda não estavam na rede liberada do ambiente (Python for Everybody, documentação do pandas/NumPy/Polars, tidyverse, Quarto, Happy Git with R). Ficam para a próxima rodada; ver [backlog](backlog.md).
