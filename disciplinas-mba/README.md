# Disciplinas do MBA: área de acompanhamento

[🏠 Início](../README.md) · [🧭 Comece aqui](../00-start-here/README.md) · [Biblioteca temática](../04-biblioteca/README.md) · [Catálogo](../catalogo/README.md) · [Integridade acadêmica](../docs/integridade-academica.md)

![Material complementar, não oficial](../assets/aviso-complementar.svg)

Área destinada à organização dos estudos, acompanhamento acadêmico e compartilhamento de referências complementares.

**As informações oficiais da FGV e de seus professores sempre prevalecem.** Ementas, aulas, materiais, avaliações, critérios e cronogramas estão no **ambiente oficial da instituição**; esta área não os substitui, reproduz, replica nem concorre com eles.

Esta é a área **exclusiva** das 20 disciplinas do MBA, organizadas nos três módulos. Ela tem caráter **complementar e organizacional**. O núcleo do AAI HUB continua sendo a [biblioteca temática](../04-biblioteca/README.md) e o [catálogo central](../catalogo/README.md); as páginas das disciplinas funcionam como **índices contextualizados** desse acervo.

## O que cada disciplina pode reunir

| Selo | Natureza | Conteúdo | Onde |
|:-:|---|---|---|
| 🏛️ | Oficial da instituição | Apenas a indicação de onde consultar no ambiente oficial | Ambiente oficial da FGV |
| ✍️ | Autoral dos estudantes | Cronograma confirmado, lembretes e prazos, tópicos abordados, anotações, resumos autorais, dúvidas e discussões | `acompanhamento/` |
| 📚 | Complementar externo | Referências do catálogo associadas à disciplina e trilhas de estudo sugeridas | `README.md` da disciplina |
| 🧪 | Experimentação independente | Exercícios autorais, notebooks e laboratórios | `acompanhamento/exercicios-e-notebooks.md` e [laboratórios](../06-laboratorios/README.md) |

Os **tópicos efetivamente abordados** em aula ficam em `topicos-abordados.md` e nunca se confundem com as **sugestões complementares** da página da disciplina.

## Estrutura da área de acompanhamento

```text
<disciplina>/
├── README.md                      📚 trilha complementar + referências geradas do catálogo
└── acompanhamento/                ✍️ registros autorais dos estudantes
    ├── README.md                  painel da disciplina (checklist de estudos)
    ├── cronograma.md              datas confirmadas no ambiente oficial
    ├── topicos-abordados.md       assuntos efetivamente estudados, em palavras próprias
    ├── atividades-e-entregas.md   lembretes e prazos; enunciados oficiais ficam na FGV
    ├── anotacoes-de-estudo.md     anotações individuais assinadas
    ├── resumos-autorais.md        sínteses com as próprias palavras
    ├── duvidas-e-discussoes.md    questões conceituais para discussão coletiva
    └── exercicios-e-notebooks.md  🧪 exercícios e experimentos autorais
```

Para criar a área de uma disciplina a partir dos [modelos](../templates/acompanhamento/):

```bash
python scripts/nova_area_acompanhamento.py 2      # cria a área da disciplina 02
```

As áreas são criadas **sob demanda**, quando a disciplina começar, para evitar pastas vazias. Datas só entram depois de confirmadas no ambiente oficial.

## Disciplinas

Clique em um módulo para expandir.

<!-- disciplinas:inicio -->
<details>
<summary><b>📁 Módulo I | Análise de Dados em Segurança Pública</b> · 8 disciplinas</summary>

[Página do módulo](../01-analise-de-dados/README.md)

| # | Disciplina | Referências complementares | Validadas | Acompanhamento |
|:-:|---|:-:|:-:|:-:|
| 01 | [Programação (Python e R)](../01-analise-de-dados/01-programacao-python-r/README.md) | 34 | 30 | [abrir](../01-analise-de-dados/01-programacao-python-r/acompanhamento/README.md) |
| 02 | [Data Science aplicada à segurança](../01-analise-de-dados/02-data-science/README.md) | 58 | 25 |  |
| 03 | [Bancos de dados relacionais](../01-analise-de-dados/03-bancos-relacionais/README.md) | 4 | 0 |  |
| 04 | [Bancos de dados não relacionais](../01-analise-de-dados/04-bancos-nao-relacionais/README.md) | 3 | 0 |  |
| 05 | [Machine Learning supervisionado](../01-analise-de-dados/05-ml-supervisionado/README.md) | 33 | 14 |  |
| 06 | [Machine Learning não supervisionado](../01-analise-de-dados/06-ml-nao-supervisionado/README.md) | 14 | 5 |  |
| 07 | [Inteligência espacial e GeoAnalytics](../01-analise-de-dados/07-geoanalytics/README.md) | 6 | 2 |  |
| 08 | [Análise de Redes Sociais (SNA)](../01-analise-de-dados/08-analise-redes-sociais/README.md) | 5 | 3 |  |

</details>

<details>
<summary><b>📁 Módulo II | Inteligência Artificial e Algoritmos</b> · 6 disciplinas</summary>

[Página do módulo](../02-inteligencia-artificial/README.md)

| # | Disciplina | Referências complementares | Validadas | Acompanhamento |
|:-:|---|:-:|:-:|:-:|
| 09 | [Fundamentos de IA e redes neurais](../02-inteligencia-artificial/09-fundamentos-ia-redes-neurais/README.md) | 28 | 11 |  |
| 10 | [Processamento de Linguagem Natural](../02-inteligencia-artificial/10-nlp/README.md) | 9 | 3 |  |
| 11 | [IA generativa e reconstruções criminais](../02-inteligencia-artificial/11-ia-generativa/README.md) | 24 | 17 |  |
| 12 | [Engenharia de dados](../02-inteligencia-artificial/12-engenharia-de-dados/README.md) | 12 | 2 |  |
| 13 | [Big Data Analytics para segurança](../02-inteligencia-artificial/13-big-data-analytics/README.md) | 7 | 1 |  |
| 14 | [ML-Ops e soluções inteligentes](../02-inteligencia-artificial/14-mlops/README.md) | 9 | 4 |  |

</details>

<details>
<summary><b>📁 Módulo III | Inovação e Aplicações Analíticas</b> · 6 disciplinas</summary>

[Página do módulo](../03-inovacao-e-aplicacoes/README.md)

| # | Disciplina | Referências complementares | Validadas | Acompanhamento |
|:-:|---|:-:|:-:|:-:|
| 15 | [Visualização de dados](../03-inovacao-e-aplicacoes/15-visualizacao-de-dados/README.md) | 5 | 2 |  |
| 16 | [Aplicações de IA em diferentes mercados](../03-inovacao-e-aplicacoes/16-aplicacoes-de-ia/README.md) | 11 | 5 |  |
| 17 | [Gestão do conhecimento e informação](../03-inovacao-e-aplicacoes/17-gestao-do-conhecimento/README.md) | 5 | 1 |  |
| 18 | [Análises para inteligência e operações](../03-inovacao-e-aplicacoes/18-inteligencia-e-operacoes/README.md) | 12 | 3 |  |
| 19 | [Projeto Aplicado I: modelagem](../03-inovacao-e-aplicacoes/19-projeto-aplicado-i/README.md) | 7 | 1 |  |
| 20 | [Projeto Aplicado II: impacto operacional](../03-inovacao-e-aplicacoes/20-projeto-aplicado-ii/README.md) | 12 | 4 |  |

</details>
<!-- disciplinas:fim -->

## Regras essenciais

- Escreva com as próprias palavras e assine. Cite toda ideia de terceiros.
- Não publique slides, apostilas, gravações ou avaliações sem autorização expressa, nem respostas de avaliações em andamento.
- Em caso de divergência com o ambiente oficial, **o oficial prevalece**: corrija o registro aqui.

Política completa: [docs/integridade-academica.md](../docs/integridade-academica.md).
