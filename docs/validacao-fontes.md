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

## Rodada 2: 2026-12-02 (pacote AAI-0002 e pendências da rodada 1)

Método: as 63 fontes do pacote foram baixadas diretamente; títulos e canais do YouTube conferidos via oEmbed; licenças e condições de acesso lidas na própria página; artigos conferidos na página do arXiv (autores, data, licença e comentários dos autores). Nenhum código das fontes foi executado. O pacote foi importado como recebido (todos em revisão) e só depois as verificações foram aplicadas, registro a registro.

**Resultado do pacote:** 32 validados e 31 em revisão.

| Situação | Registros | Motivo |
|---|---|---|
| ✅ Validados | Playlists e vídeos (Curso em Vídeo, UNIVESP, StatQuest, Stat 110), canal Francisco Rodrigues, índice StatQuest, MIT 18.06SC, podcasts Data Hackers, Hipsters e Practical AI, Data 8, CS246 e CS224W (acesso parcial: vídeos só para matriculados), livros Ciência de Dados em R e Estatística Básica (CeMEAI), cursos CE083 e Introdução ao R (UFPR), 9 preprints do arXiv, Atlas da Violência 2026 e Mapa da Segurança Pública 2026 | Título, autoria, acesso e licença (ou ausência de licença declarada) conferidos na fonte |
| 🔎 Bloqueio automatizado (HTTP 403) | Stat 110 (site), 3 livros O'Reilly, artigo na SciELO | Conferir manualmente; não é indisponibilidade |
| 🔎 Conteúdo por JavaScript | 8 cursos da Escola Virtual, 3 coleções do 3Blue1Brown, Data Skeptic | Título, oferta, cadastro ou tópico não confirmados |
| 🔎 Redirecionamento fora da rede liberada | 2 páginas do ICMC (para sites2.icmc.usp.br) e o DOI da RBDPP (para revista.ibraspp.com.br) | Conferir e atualizar a URL canônica |
| 🔎 Sem resposta | Materiais de Estatística (UFPR) e Introdução ao Ambiente R (LEG/UFPR) | Falha possivelmente temporária; repetir |
| 🔎 Ficha bibliográfica pendente | 3 livros apresentados por notícias (ICMC, Jornal da USP, UFMG) | Confirmar editora e ficha antes de validar |
| 🔎 Pertinência a avaliar | Grade de disciplinas do ICMC, índice do e-Disciplinas, Data 100, CMU 15-445, AI Index 2026 | Acesso às aulas ou licença não confirmados; avaliar itens específicos |

Ajustes feitos na verificação, sempre registrados em `verificacao`:
- títulos originais restaurados (ex.: "Curso de Python 3 - Mundo 1: Fundamentos");
- tipo `relatorio` criado e aplicado aos três relatórios institucionais, que o pacote trazia como `pesquisa`;
- classificação inicial atribuída onde o pacote não a informava, para compor o "Comece em português";
- relações registradas entre os três registros do Stat 110 e entre os três de Francisco Rodrigues.

**Pendências da rodada 1 agora alcançáveis:** r085, r086 e r087 validados ("The Science and Implications of Generative AI", Harvard Kennedy School, CC BY 4.0); r090 validado ("The Basics of Generative AI"); r089 continua em revisão (conteúdo por JavaScript).

### Rodada 2b: 2026-12-02 (sites liberados para concluir)

Com `sites2.icmc.usp.br` e `revista.ibraspp.com.br` liberados:
- **Validados (7):**
  - o artigo da RBDPP (publicado, CC BY 4.0);
  - o roteiro e a página de ensino de Francisco Rodrigues, com a URL canônica atualizada para `sites2.icmc.usp.br` e a anterior mantida em `url_original`;
  - o AI Index 2026, com link direto para o PDF sem cadastro;
  - as três coleções do 3Blue1Brown, cujo endereço `/topics/<tema>` redireciona para a coleção listada no site.

**Situação final do AAI-0002:** 39 validados e 24 em revisão. Os 24 restantes dependem de **conferência manual no navegador**. Duas tentativas automáticas foram recusadas pela política do ambiente e não foram contornadas: o acesso com identificação de navegador às páginas que bloqueiam robôs e a consulta direta à API da Escola Virtual.

| Conferência manual | Registros |
|---|---|
| Páginas que bloqueiam acesso automatizado | Stat 110 (r110, r119), O'Reilly (r130 a r132), SciELO (r163) |
| Cursos da Escola Virtual (abrir a página e anotar título, carga horária e cadastro) | r128, r129, r157 a r162 |
| Servidores sem resposta (repetir) | r126, r154 |
| Ficha bibliográfica e editora dos livros noticiados | r165 (registro bibliográfico indica LTC, 3ª ed., 2025), r166, r167 |
| Acesso às aulas ou licença não confirmados; pertinência | r117, r121, r122, r155, r156 |
