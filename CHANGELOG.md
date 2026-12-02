# Histórico

O formato segue [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/).

## 0.3.0 (2026-12-02)

Posicionamento acadêmico: o AAI HUB como agregador colaborativo de conhecimento complementar, com a biblioteca temática como núcleo e uma área exclusiva e complementar para as disciplinas do MBA.

### Adicionado

- **Natureza e finalidade acadêmica** em destaque no README, com o texto oficial do projeto.
- `docs/integridade-academica.md`: princípios, as quatro naturezas de conteúdo (🏛️ oficial · ✍️ autoral · 📚 complementar · 🧪 experimentação), política de compartilhamento, autoria e citação, prevenção ao plágio, checklist e pedidos de remoção.
- **Biblioteca temática** (`04-biblioteca/README.md`) gerada do catálogo, com 19 temas (`catalogo/temas.json`) e campo `temas` em todos os 104 recursos. O acervo deixa de depender da grade do MBA: `disciplinas` pode ficar vazio quando houver tema.
- **Área das disciplinas do MBA** (`disciplinas-mba/README.md`) com índice gerado e regras de uso.
- **Acompanhamento acadêmico** por disciplina: modelos em `templates/acompanhamento/` (painel, cronograma confirmado, tópicos abordados, atividades e entregas, anotações, resumos autorais, dúvidas, exercícios e notebooks) e `scripts/nova_area_acompanhamento.py` para criar a área sob demanda. Área da Disciplina 01 criada.
- `assets/organizacao.svg`: diagrama de organização (Disciplinas · Conhecimento · Experimentação, com a FGV como referência oficial).
- Testes de integridade (`tests/test_integridade.py`): diretrizes presentes nos arquivos exigidos, texto oficial em destaque, ausência de datas não confirmadas, biblioteca e criação de áreas. Total: 35 testes.

### Alterado

- README, DISCLAIMER, CONTRIBUTING, CLAUDE.md, AGENTS.md e PROMPT_MASTER.md incorporam as diretrizes de acompanhamento acadêmico e respeito institucional.
- Disciplina 01 e índices dos módulos com selos de natureza do conteúdo e links para a área de acompanhamento.
- Roadmap passa a ser organizado por fases, sem datas.

### Removido

- Datas de calendário não oficiais (README, Disciplina 01, PROMPT_MASTER e roadmap). Datas só entram depois de confirmadas no ambiente oficial.

## 0.2.0 (2026-12-02)

### Adicionado

- **Inbox de pacotes de curadoria** (`inbox/`) e `scripts/import_package.py`: integridade (SHA-256), ZIP seguro, comparação por URL normalizada/original/título, preenchimento sem sobrescrita, conflitos para revisão humana, relatório por pacote, histórico que impede reprocessamento.
- **Modelo operacional** em `AGENTS.md` e `CLAUDE.md`: frente de pesquisa e curadoria acadêmica + frente de engenharia e manutenção, e protocolo de atualização em 10 passos.
- **Schema ampliado** do catálogo (autor, instituição, URL original, tópicos, nível, classificação, prioridade, cadastro, certificado, edição, verificação, procedência etc.) e `catalogo/disciplinas.json`.
- **Disciplina 01** completa: objetivos, pré-requisitos, mapa conceitual, Python × R lado a lado, trilhas iniciante/intermediária/avançada, estudo antes/durante/depois, glossário, exercícios e checklist.
- **10 novas referências verificadas** para Python e R (r095–r104).
- **Laboratório 01**: a mesma análise de série sintética em Python e em R, com saídas idênticas e testadas.
- `scripts/check_links.py` (links locais; verificação remota opt-in) e suíte `tests/` (27 testes).
- `requirements-dev.txt` (PyYAML opcional).

### Alterado

- README principal redesenhado: destaque da disciplina atual, tabela de disciplinas com contagens geradas, seção Explore e fluxo de evolução do hub.
- Índices de referências das 20 disciplinas e `catalogo/README.md` agora são gerados a partir do catálogo, com autoria, acesso, licença e status.
- Cabeçalhos SVG aplicados aos índices dos três módulos.
- CI: valida schema, derivados, links e testes.

### Corrigido

- r010 identificado como curso de **R** (POLEN/USP), com título original.
- Títulos originais restaurados em r001, r002 e nos links Harvard; traduções movidas para `titulo_pt`.
- Encurtadores `lnkd.in` resolvidos e preservados em `url_original` (r085–r094).

## 0.1.0: pacote inicial

Estrutura das 20 disciplinas, catálogo inicial, identidade visual e fluxo de manutenção.
