# Histórico

O formato segue [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/).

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
