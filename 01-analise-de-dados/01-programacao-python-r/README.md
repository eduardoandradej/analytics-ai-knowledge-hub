# 01. Programação (Python e R)

![Módulo 01](../../assets/modulo-1.svg)

[🏠 Início](../../README.md) · [🧭 Comece aqui](../../00-start-here/README.md) · [Área das disciplinas](../../disciplinas-mba/README.md) · [Módulo](../README.md) · [✍️ Acompanhamento](acompanhamento/README.md) · [Catálogo](../../catalogo/README.md#d01) · [🧪 Laboratório](../../06-laboratorios/01-fundamentos-python-r/README.md)

> 📚 **Trilha complementar** construída pelos estudantes a partir de fontes externas. **Não é a ementa oficial** nem reproduz o conteúdo das aulas.
> 🏛️ Ementa, materiais, atividades, avaliações e datas: **ambiente oficial da FGV**, que sempre prevalece.
> ✍️ Tópicos efetivamente abordados, anotações, resumos e lembretes da turma: [área de acompanhamento](acompanhamento/README.md).
> Regras: [integridade acadêmica](../../docs/integridade-academica.md).

## 📚 Objetivos da trilha complementar

Ao final da trilha você deve conseguir:

1. Escrever programas pequenos e legíveis em **Python** e em **R**: variáveis, tipos, condicionais, laços, funções e tratamento de erros.
2. Escolher a estrutura de dados adequada: listas, dicionários e conjuntos (Python); vetores, listas e *data frames* (R).
3. Ler, limpar, transformar, resumir e visualizar dados tabulares com **pandas** e com o **tidyverse**.
4. Organizar o trabalho de forma reprodutível: projetos, ambientes, Git, notebooks e relatórios (Jupyter/Quarto).
5. Testar e depurar o próprio código e reconhecer quando um resultado é suspeito.

## Pré-requisitos

- Lógica básica e familiaridade com planilhas. Não é preciso ter programado antes.
- Ambiente: Python 3.11+ e R 4.3+ instalados localmente. Alternativas sem instalação: Google Colab (Python) e Posit Cloud (R), ambos com cadastro.
- Recomendado: ler a [trilha preparatória](../../00-start-here/trilha-preparatoria.md), sobretudo terminal e Git.

## Mapa conceitual

```mermaid
flowchart LR
  A[Pensamento computacional] --> B[Tipos e variáveis]
  B --> C[Controle de fluxo]
  C --> D[Funções]
  D --> E[Estruturas de dados]
  E --> F[Dados tabulares]
  F --> G[Transformação<br/>pandas · dplyr]
  F --> H[Visualização<br/>Matplotlib · ggplot2]
  G --> I[Relatório reprodutível<br/>Jupyter · Quarto]
  H --> I
  D --> J[Testes e depuração]
  J --> I
  K[Git e terminal] --> I
```

## Python e R lado a lado

| Conceito | Python | R |
|---|---|---|
| Atribuição | `x = 10` | `x <- 10` |
| Coleção básica | `lista = [1, 2, 3]` | `v <- c(1, 2, 3)` (vetor) |
| Índice inicial | `0` | `1` |
| Dicionário / lista nomeada | `{"uf": "RJ"}` | `list(uf = "RJ")` |
| Função | `def f(x): return x * 2` | `f <- function(x) x * 2` |
| Operação vetorizada | `np.array(v) * 2` | `v * 2` (nativo) |
| Tabela | `pandas.DataFrame` | `data.frame` / `tibble` |
| Filtrar linhas | `df[df["n"] > 5]` / `df.query("n > 5")` | `dplyr::filter(df, n > 5)` |
| Agrupar e resumir | `df.groupby("uf")["n"].sum()` | `df \|> group_by(uf) \|> summarise(n = sum(n))` |
| Ausente | `None`, `NaN`, `pd.NA` | `NA`, `NULL` |
| Pacotes | `pip install pandas` | `install.packages("dplyr")` |
| Ajuda | `help(len)` | `?length` |

## 📚 Trilhas

Os códigos (`r0xx`) remetem ao [catálogo](../../catalogo/README.md#d01). ⭐ marca o núcleo recomendado.

### 🟢 Iniciante: primeiras 3–4 semanas

| Etapa | Python | R |
|---|---|---|
| Fundamentos | ⭐ [CS50P](https://cs50.harvard.edu/python/) (r001), aulas 0–4 · ⭐ [Tutorial oficial em português](https://docs.python.org/pt-br/3/tutorial/) (r095) | ⭐ [CS50R](https://cs50.harvard.edu/r/) (r002), primeiras aulas · [POLEN/USP](https://sites.usp.br/pen/curso-polen/) (r010) |
| Livro-texto | [Think Python 3e](https://allendowney.github.io/ThinkPython/) (r044) | [Hands-On Programming with R](https://rstudio-education.github.io/hopr/) (r097) |
| Em português | [Curso de Python para Ciência de Dados, ICMC-USP](https://github.com/icmc-data/Curso-de-Python-2024) (r009) | ⭐ [R para Ciência de Dados, 2ª ed.](https://pt.r4ds.hadley.nz/) (r103) |
| Ferramentas | [The Missing Semester](https://missing.csail.mit.edu/) (r104): terminal e Git | idem |

### 🟡 Intermediário: durante a disciplina

| Etapa | Python | R |
|---|---|---|
| Dados tabulares | ⭐ [Python for Data Analysis 3E](https://wesmckinney.com/book/) (r035) | ⭐ [R for Data Science 2e](https://r4ds.hadley.nz/) (r034) |
| Laboratório guiado | [Programming with Python](https://swcarpentry.github.io/python-novice-inflammation/) (r101) | [R for Reproducible Scientific Analysis](https://swcarpentry.github.io/r-novice-gapminder/) (r102) |
| Rigor computacional | [MIT 6.100L](https://ocw.mit.edu/courses/6-100l-introduction-to-cs-and-programming-using-python-fall-2022/) (r100): algoritmos e complexidade | [An Introduction to R](https://cran.r-project.org/doc/manuals/r-release/R-intro.html) (r096): R base |
| Ecossistema científico | [Python Data Science Handbook](https://jakevdp.github.io/PythonDataScienceHandbook/) (r099) | n/a |

### 🔴 Avançado: depois da disciplina

- [Advanced R](https://adv-r.hadley.nz/) (r098): ambientes, programação funcional, OO e desempenho.
- CS50P aulas 5–9 (testes, I/O, regex, POO) e projeto final (r001).
- [OSSU Computer Science](https://github.com/ossu/computer-science) (r079): currículo completo de computação.

## Estudo antes, durante e depois

| Momento | O que fazer |
|---|---|
| **Antes** das aulas | Instalar Python, R, VS Code/RStudio e Git. Fazer a primeira aula do CS50P e a do CS50R. Ler o capítulo "Whole game" do R4DS (r034/r103). |
| **Durante** | Após cada aula, registrar os tópicos em [acompanhamento](acompanhamento/topicos-abordados.md) e praticar os conceitos nas duas linguagens com material próprio. Fazer o [laboratório 01](../../06-laboratorios/01-fundamentos-python-r/README.md). Registrar dúvidas como Issues. |
| **Depois** | [Resumo autoral](acompanhamento/resumos-autorais.md) de uma página, um notebook reprodutível com dados públicos agregados e revisão por um colega (PR). |

## Glossário essencial

| Termo | Definição curta |
|---|---|
| Algoritmo | Sequência finita e precisa de passos que resolve um problema. |
| Tipo de dado | Natureza de um valor (inteiro, real, texto, lógico), que define as operações válidas. |
| Vetorização | Aplicar uma operação a uma coleção inteira sem laço explícito. É nativa em R e vem do NumPy em Python. |
| *Data frame* | Tabela em que cada coluna é uma variável e cada linha uma observação. |
| *Tidy data* | Organização em que cada variável é uma coluna, cada observação uma linha e cada valor uma célula. |
| Ambiente virtual | Isolamento das versões de pacotes de um projeto (`venv`, `renv`). |
| Reprodutibilidade | Outra pessoa obtém os mesmos resultados com o mesmo código, dados e ambiente. |
| Teste unitário | Verificação automática de que uma função produz a saída esperada. |
| Depuração | Processo de localizar e corrigir a causa de um erro. |
| Semente aleatória | Valor inicial que torna reproduzível uma sequência pseudoaleatória. |

## 🧪 Prática independente

- **Laboratório 01, [Fundamentos em Python e R](../../06-laboratorios/01-fundamentos-python-r/README.md):** a mesma análise de uma série sintética de indicadores, nas duas linguagens, com testes.
- **Exercícios propostos:**
  1. Escreva `taxa_por_100mil(ocorrencias, populacao)` em Python e em R, com testes para população zero e valores ausentes.
  2. Leia um CSV público agregado (ex.: [ISP Dados](https://www.ispdados.rj.gov.br/)), calcule a variação mensal e produza um gráfico de linha.
  3. Reescreva um laço `for` como operação vetorizada e compare os tempos.
- **Regra:** use apenas dados públicos agregados ou sintéticos. Nunca use informações institucionais restritas ou pessoais.

## Checklist de conclusão

- [ ] Python e R instalados e funcionando em um projeto versionado com Git.
- [ ] Sei criar e chamar funções, com testes, nas duas linguagens.
- [ ] Sei filtrar, agrupar, resumir e juntar tabelas com pandas e dplyr.
- [ ] Produzi um gráfico legível com Matplotlib/seaborn e com ggplot2.
- [ ] Entreguei um notebook ou relatório Quarto reprodutível, com fonte e licença dos dados.
- [ ] Revisei o trabalho de um colega via PR.

## 📚 Referências

<!-- catalogo:inicio -->
<a id="referencias"></a>

_34 referências no catálogo · ✅ 30 validadas. Lista gerada automaticamente; para sugerir ou corrigir, edite `catalogo/recursos.yaml` ou abra uma Issue._

| Recurso | Autoria | Idioma | Tipo | Acesso | Licença | Status |
|---|---|---|---|---|---|---|
| ⭐ [CS50's Introduction to Programming with Python](https://cs50.harvard.edu/python/) <sub>`r001`</sub> | David J. Malan · Harvard University | 🇬🇧 en | curso | Livre, sem cadastro | CC BY-NC-SA 4.0 | ✅ validado |
| ⭐ [CS50's Introduction to Programming with R](https://cs50.harvard.edu/r/) <sub>`r002`</sub> | Carter Zenke; David J. Malan · Harvard University | 🇬🇧 en | curso | Livre, sem cadastro | CC BY-NC-SA 4.0 | ✅ validado |
| ⭐ [R for Data Science (2e)](https://r4ds.hadley.nz/) <sub>`r034`</sub> | Hadley Wickham; Mine Çetinkaya-Rundel; Garrett Grolemund | 🇬🇧 en | livro | Livre, sem cadastro | CC BY-NC-ND 3.0 | ✅ validado |
| ⭐ [O tutorial do Python](https://docs.python.org/pt-br/3/tutorial/) <sub>`r095`</sub> | Python Software Foundation | 🇧🇷 pt | documentacao | Livre, sem cadastro | PSF License v2 (exemplos de código: BSD Zero Clause) | ✅ validado |
| ⭐ [R para Ciência de Dados (2ª edição)](https://pt.r4ds.hadley.nz/) <sub>`r103`</sub> | Hadley Wickham; Mine Çetinkaya-Rundel; Garrett Grolemund (tradução da comunidade R no Brasil) | 🇧🇷 pt | livro | Livre, sem cadastro | CC BY-NC-ND 3.0 | ✅ validado |
| [Curso de Python 3 - Mundo 1: Fundamentos](https://www.youtube.com/playlist?list=PLHz_AreHm4dlKP6QQCekuIPky1CiwmdI6) <sub>`r105`</sub> | Gustavo Guanabara · Curso em Vídeo | 🇧🇷 pt | playlist | Livre, sem cadastro | nao-informada | ✅ validado |
| ⭐ [Python for Data Analysis, 3E](https://wesmckinney.com/book/) <sub>`r035`</sub> | Wes McKinney | 🇬🇧 en | livro | Livre, sem cadastro | Texto com direitos reservados (Open Access HTML); código MIT | ✅ validado |
| [Curso de Python para Ciência de Dados (2024)](https://github.com/icmc-data/Curso-de-Python-2024) <sub>`r009`</sub> | Grupo DATA · ICMC-USP | 🇧🇷 pt | curso | Livre, sem cadastro | nao-informada | ✅ validado |
| [Curso de Introdução à análise de dados no R (POLEN)](https://sites.usp.br/pen/curso-polen/) <sub>`r010`</sub> | POLEN (Política Externa em Números) · USP | 🇧🇷 pt | curso | Livre, sem cadastro | nao-informada | ✅ validado |
| [Think Python (3rd edition)](https://greenteapress.com/wp/think-python-3rd-edition/) <sub>`r044`</sub> | Allen B. Downey · Green Tea Press | 🇬🇧 en | livro | Livre, sem cadastro | CC BY-NC-SA 4.0 | ✅ validado |
| [An Introduction to R](https://cran.r-project.org/doc/manuals/r-release/R-intro.html) <sub>`r096`</sub> | W. N. Venables; D. M. Smith; R Core Team · The R Project (CRAN) | 🇬🇧 en | documentacao | Livre, sem cadastro | Cópias literais permitidas conforme aviso de copyright do manual | ✅ validado |
| [Hands-On Programming with R](https://rstudio-education.github.io/hopr/) <sub>`r097`</sub> | Garrett Grolemund | 🇬🇧 en | livro | Livre, sem cadastro | CC BY-NC-ND 4.0 | ✅ validado |
| [The Missing Semester of Your CS Education](https://missing.csail.mit.edu/) <sub>`r104`</sub> | Anish Athalye; Jon Gjengset; Jose Javier Gonzalez Ortiz · MIT CSAIL | 🇬🇧 en | curso | Livre, sem cadastro | CC BY-NC-SA | ✅ validado |
| [Ciência de Dados em R](https://curso-r.github.io/livro-material/) <sub>`r125`</sub> | Athos Damiani, Beatriz Milz, Caio Lente, Daniel Falbel, Fernando Correa, Julio Trecenti e outros · Curso-R | 🇧🇷 pt | livro | Livre, sem cadastro | nao-informada | ✅ validado |
| [Introdução ao R](https://nedur.ufpr.br/cursos/introducao-r/) <sub>`r153`</sub> | UFPR (NEDUR) | 🇧🇷 pt | curso | Livre, sem cadastro | CC BY-NC-SA 4.0 | ✅ validado |
| [Curso de Python 3 - Mundo 3: Estruturas Compostas](https://www.youtube.com/playlist?list=PLHz_AreHm4dksnH2jVTIVNviIMBVYyFnH) <sub>`r106`</sub> | Gustavo Guanabara · Curso em Vídeo | 🇧🇷 pt | playlist | Livre, sem cadastro | nao-informada | ✅ validado |
| [Python Data Science Handbook](https://jakevdp.github.io/PythonDataScienceHandbook/) <sub>`r099`</sub> | Jake VanderPlas | 🇬🇧 en | livro | Livre, sem cadastro | Texto CC BY-NC-ND 3.0 US; código MIT | ✅ validado |
| [Introduction to CS and Programming using Python (6.100L, Fall 2022)](https://ocw.mit.edu/courses/6-100l-introduction-to-cs-and-programming-using-python-fall-2022/) <sub>`r100`</sub> | Ana Bell · MIT OpenCourseWare | 🇬🇧 en | curso | Livre, sem cadastro | CC BY-NC-SA 4.0 | ✅ validado |
| [CS50 (YouTube)](https://www.youtube.com/@cs50) <sub>`r054`</sub> | Harvard University | 🇬🇧 en | canal | Livre, sem cadastro | CC BY-NC-SA 4.0 | ✅ validado |
| [Programming with Python](https://swcarpentry.github.io/python-novice-inflammation/) <sub>`r101`</sub> | The Carpentries (Software Carpentry) | 🇬🇧 en | laboratorio | Livre, sem cadastro | CC BY 4.0 | ✅ validado |
| [R for Reproducible Scientific Analysis](https://swcarpentry.github.io/r-novice-gapminder/) <sub>`r102`</sub> | The Carpentries (Software Carpentry) | 🇬🇧 en | laboratorio | Livre, sem cadastro | CC BY 4.0 | ✅ validado |
| [UNIVESP](https://www.youtube.com/@univesptv) <sub>`r012`</sub> | Universidade Virtual do Estado de São Paulo | 🇧🇷 pt | canal | Livre, sem cadastro | nao-informada | ✅ validado |
| [Curso em Vídeo](https://www.youtube.com/@CursoemVideo) <sub>`r048`</sub> |  | 🇧🇷 pt | canal | Livre, sem cadastro | nao-informada | ✅ validado |
| [Programação Dinâmica](https://www.youtube.com/@pgdinamica) <sub>`r049`</sub> |  | 🇧🇷 pt | canal | Livre, sem cadastro | nao-informada | ✅ validado |
| [Filipe Deschamps](https://www.youtube.com/@FilipeDeschamps) <sub>`r052`</sub> |  | 🇧🇷 pt | canal | Livre, sem cadastro | nao-informada | ✅ validado |
| [Advanced R (2nd edition)](https://adv-r.hadley.nz/) <sub>`r098`</sub> | Hadley Wickham · Chapman & Hall/CRC (R Series) | 🇬🇧 en | livro | Livre, sem cadastro | CC BY-NC-SA 4.0 | ✅ validado |
| [Open Source Society University: Computer Science](https://github.com/ossu/computer-science) <sub>`r079`</sub> | OSSU (projeto comunitário) | 🇬🇧 en | repositorio | Livre, sem cadastro | MIT | ✅ validado |
| [CE083: Estatística Computacional I](https://cursos.leg.ufpr.br/ce083/index.html) <sub>`r152`</sub> | Fernando de Pol Mayer · UFPR (LEG) | 🇧🇷 pt | curso | Livre, sem cadastro | CC BY-NC-SA 4.0 | ✅ validado |
| [Data 8: The Foundations of Data Science](https://data8.org/) <sub>`r120`</sub> | UC Berkeley | 🇬🇧 en | curso | Livre, sem cadastro | Materiais MIT/BSD/CC; livro-texto CC BY-NC-ND 4.0 | ✅ validado |
| [Statistics and Machine Learning in R](https://www.youtube.com/playlist?list=PLblh5JKOoLUJJpBNfk8_YadPwDTO2SCbx) <sub>`r147`</sub> | Josh Starmer (StatQuest) · StatQuest | 🇬🇧 en | playlist | Livre, sem cadastro | nao-informada | ✅ validado |
| [Kaggle Learn](https://www.kaggle.com/learn) <sub>`r027`</sub> | Kaggle (Google) | 🇬🇧 en | plataforma | Não verificado | nao-verificado | 🔎 revisar |
| [Roadmap.sh](https://roadmap.sh/) <sub>`r083`</sub> |  | 🇬🇧 en | plataforma | Não verificado | nao-verificado | 🔎 revisar |
| [Uma Introdução ao Ambiente Estatístico R](https://www.leg.ufpr.br/~paulojus/Rembrapa/) <sub>`r126`</sub> | UFPR | 🇧🇷 pt | livro | Não verificado | nao-verificado | 🔎 revisar |
| [Aprendendo com Python](https://www.escolavirtual.gov.br/curso/629/governoto) <sub>`r128`</sub> | Enap | 🇧🇷 pt | curso | Não verificado | nao-verificado | 🔎 revisar |

[🏠 Início](../../README.md) · [🧭 Comece aqui](../../00-start-here/README.md) · [📚 Biblioteca temática](../../04-biblioteca/README.md) · [🎓 Disciplinas do MBA](../../disciplinas-mba/README.md) · [💡 Sugerir material](../../00-start-here/colaborar-sem-git.md)
<!-- catalogo:fim -->

## Contribuição

Indique materiais via Issues; veja o [guia](../../CONTRIBUTING.md). Pacotes de curadoria entram pelo [inbox](../../inbox/README.md).
