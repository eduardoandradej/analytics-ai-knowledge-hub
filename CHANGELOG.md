# Histórico

O formato segue [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/).

## 0.5.3 (2026-12-02): disciplinas em módulos recolhíveis

### Adicionado

- Aviso vermelho **"Material complementar, não oficial"** (`assets/aviso-complementar.svg`) no topo da seção de disciplinas do README e da área das disciplinas, seguido dos textos "Área destinada à organização dos estudos..." e "As informações oficiais da FGV e de seus professores sempre prevalecem."
- Teste que garante os três módulos recolhidos, o aviso e os textos nas duas páginas (53 testes).

### Alterado

- Os três módulos passam a ser seções recolhíveis (`<details>` e `<summary>`), fechadas por padrão, com título, quantidade de disciplinas e, ao expandir, a página do módulo e a tabela de disciplinas, referências e acompanhamento. Gerado pelo `generate_catalog.py`, preservado nas próximas atualizações.
- O destaque da Disciplina 01 no README ficou em uma linha.
- Diretriz: usar seções recolhíveis em áreas extensas.

### Corrigido

- O teste de marcadores passa a ignorar exemplos em código; a diretriz que cita os marcadores entre crases causou uma falha no CI do commit anterior.

## 0.5.2 (2026-12-02): seção da biblioteca no README mais limpa

### Alterado

- No README, a seção "Biblioteca temática" passa a ter uma frase e uma tabela gerada com quatro caminhos: por tema, por formato, em português e catálogo completo. A lista corrida dos 19 temas fica só na biblioteca.

### Corrigido

- Links que apareciam crus no GitHub (`[critérios](...)` e "Comece em português") porque havia texto na mesma linha dos marcadores dos blocos gerados. Agora todo marcador fica em linha própria, e um teste garante isso (52 testes).

### Removido

- Função `bloco_temas_resumo` e os blocos `temas`, `formatos` e `contagem` do README, substituídos pelo bloco `entrada`.

## 0.5.1 (2026-12-02): conclusão da verificação do AAI-0002

### Alterado

- 7 referências validadas após a liberação de novos sites: artigo da RBDPP, roteiro e página de ensino de Francisco Rodrigues (URL canônica em `sites2.icmc.usp.br`), AI Index 2026 e as três coleções do 3Blue1Brown. O AAI-0002 fica com 39 validadas e 24 em revisão.
- Os 24 restantes exigem conferência manual no navegador; a lista está em `docs/validacao-fontes.md` (rodada 2b).

## 0.5.0 (2026-12-02): AAI-0002, Academic Essentials

Preparação para a apresentação aos colegas: **riqueza de conteúdo, simplicidade de navegação**. O README continua sendo a porta de entrada; o acervo cresce na biblioteca.

### Adicionado

- **63 referências** do pacote AAI-0002 (r105 a r167), importadas e verificadas uma a uma: 32 validadas e 31 em revisão nesta versão, com o motivo registrado. Ver [validação de fontes](docs/validacao-fontes.md#rodada-2-2026-12-02-pacote-aai-0002-e-pendências-da-rodada-1).
- **Navegação por formato**, gerada do catálogo: [videoaulas](04-biblioteca/videoaulas.md), [podcasts](04-biblioteca/podcasts.md), [cursos](04-biblioteca/cursos.md), [livros](04-biblioteca/livros.md) e [artigos e relatórios](04-biblioteca/artigos-e-relatorios.md). Validados aparecem primeiro e o português vem antes; artigos são separados entre publicados, preprints e relatórios institucionais.
- **🇧🇷 Comece em português** na biblioteca (gerado: validados, em português e recomendados) e **Primeira visita** no guia (Python, R, estatística e leitura ou podcast).
- Chamada compacta "Por formato" na seção da biblioteca do README, preservando a aparência aprovada.
- Tipo `relatorio` no schema.
- Diretrizes permanentes em CLAUDE.md e AGENTS.md: "Organização: riqueza de conteúdo, simplicidade de navegação" e "Acessibilidade linguística".
- Testes da navegação por formato (51 testes).

### Alterado

- Todas as tabelas geradas mostram primeiro os recursos validados.
- r085, r086, r087 e r090 (Harvard) validados com título original e licença; o r089 continua em revisão.
- Importador: campos nulos ou vazios passam a ser tratados como ausentes.
- Autoria sem repetições ("UNIVESP · UNIVESP") e tipos com rótulos legíveis nas tabelas geradas.

### Corrigido

- Travessões removidos de campos do catálogo e dos textos gerados.

## 0.4.3 (2026-12-02): cartão do mantenedor no rodapé

### Alterado

- O link "Idealizador e mantenedor" do rodapé, discreto demais, virou um cartão sóbrio: ícone neutro de pessoa (sem fotografia), "Eduardo Andrade", "Idealizador e mantenedor do AAI HUB" e o ícone do Credly. O corpo do README continua sem destaques pessoais.
- `docs/mantenedor.md` com link para as certificações no Credly, único perfil externo.
- Diretriz de identidade coletiva e teste atualizados para o novo formato.
- Rodapé (aviso e cartão) alinhado à esquerda.

### Adicionado

- `assets/avatar.svg` (ícone neutro de pessoa) e `assets/icone-credly.svg` (ícone de certificação).

## 0.4.2 (2026-12-02): idealizador e mantenedor

### Adicionado

- `docs/mantenedor.md`: página informativa com a fotografia (`assets/autor.png`, reutilizada do repositório do autor) e a mini-bio aprovada de Eduardo Andrade, com link de retorno à página principal.
- Link discreto "Idealizador e mantenedor" no rodapé do README principal, sem fotografia, banner, badge ou destaque.
- Diretriz de identidade coletiva em CLAUDE.md e AGENTS.md: o protagonismo é do conhecimento e da comunidade. Teste correspondente em `tests/test_navegacao.py`.
- `check_links.py` passa a verificar também links e imagens em HTML (`<a href>`, `<img src>`). O teste de arquivos órfãos agora cobre também imagens PNG.

## 0.4.1 (2026-12-02): higiene e manutenção do repositório

O AAI HUB deve crescer em conhecimento, não em complexidade desnecessária.

### Adicionado

- Diretriz permanente de **higiene e manutenção** em CLAUDE.md e AGENTS.md.
- Testes de higiene em `tests/test_repositorio.py`: nenhum arquivo temporário versionado e nenhum asset, modelo ou documento órfão, com autoteste do detector. Total: 45 testes.
- `.gitignore` ampliado: caches Python, R/Quarto, arquivos de sistema e editores, temporários e logs, organizados por categoria.

### Alterado

- `assets/roadmap.svg` sem datas especulativas (fases 1–6), alinhado ao roadmap por fases.
- `assets/mapa-conceitual.svg`, órfão desde a 0.3.0, volta a ser usado como abertura da biblioteca temática.
- Modelos `laboratorio`, `projeto`, `artigo` e `disciplina` passam a ser referenciados no CONTRIBUTING (seção "Modelos"). O modelo de projeto é referenciado também em Projetos colaborativos.
- Disciplinas 02–20: "Prática sugerida" antes das referências, para que o rodapé de navegação feche a página.

### Removido

- `assets/organograma.svg`: substituído por `assets/organizacao.svg`, que cumpre o mesmo papel ("Organização").
- `templates/recurso.md`: duplicava o modelo de Issue "Indicar recurso" e `inbox/modelo/pacote.json`.
- `docs/google-drive.md`: sem referências; o conteúdo foi incorporado ao CONTRIBUTING ("Planilhas").
- `06-laboratorios/estatistica-sintetica.py`: exemplo mínimo sem documentação, coberto pelo Laboratório 01 (média, desvio-padrão e dados sintéticos com semente).
- `tests/__init__.py`: arquivo vazio, desnecessário para `unittest discover`.
- Seção "Contribuição" repetida nas disciplinas 02–20, já coberta pelo rodapé gerado ("Sugerir material").

## 0.4.0 (2026-12-02): AAI-0001, guia de navegação e integração dos participantes

Primeira atualização de experiência do usuário: o colega deve conseguir entrar no AAI HUB sem conhecer Git, encontrar conhecimento de qualidade e, aos poucos, sentir-se confortável para contribuir. *Do visitante ao pesquisador. Do pesquisador ao colaborador. Do colaborador ao inovador.*

### Adicionado

- Chamada **"🧭 Primeira vez por aqui?"** em destaque no README, logo após o menu, com atalhos "Quero… / Vá direto para", e link **🧭 Comece aqui** no menu.
- `00-start-here/README.md`: **Como utilizar este repositório**, com primeiro acesso, "o que deseja fazer hoje", como ler os registros do catálogo, jornada em sete etapas, exemplo de primeira semana, MBA e FGV, laboratórios, colaboração, **uso pelo celular**, **glossário rápido** e dúvidas frequentes. Tem sumário com âncoras.
- `00-start-here/colaborar-sem-git.md`: como sugerir materiais pelo navegador, com os modelos de Issue.
- `assets/jornada-aai.svg`: jornada de aprendizagem.
- `.github/ISSUE_TEMPLATE/config.yml` com atalhos para o guia e a integridade acadêmica. Modelos de link quebrado, correção e projeto reescritos para iniciantes.
- `docs/manutencao.md`: relatório de manutenção para atualizações documentais (registra a AAI-0001).
- `check_links.py` passa a validar **âncoras** (`#...`) com a regra de identificadores do GitHub.
- `tests/test_navegacao.py`: chamada no topo, guia sem comandos Git, caminhos para todas as áreas, trilha original preservada, links de retorno e âncoras. Total: 42 testes.

### Alterado

- A trilha preparatória original foi preservada integralmente em `00-start-here/trilha-preparatoria.md`. Os links (README/Explore e Disciplina 01) agora distinguem o guia geral da trilha.
- Navegação padronizada **🏠 Início · 🧭 Comece aqui** no topo de 45 páginas, incluindo módulos, disciplinas, seções, documentos e o painel de acompanhamento.
- Páginas geradas (catálogo, biblioteca e referências das disciplinas) com links **↑ Sumário / ↑ Temas** e rodapé de navegação. As mudanças foram feitas no gerador.
- AGENTS.md: protocolo para pacotes documentais (integração direta, sem o importador do catálogo). CONTRIBUTING aponta para a colaboração sem Git.

### Corrigido

- Link quebrado `#referências` na área de acompanhamento (títulos com emoji geram âncora diferente no GitHub). Agora há a âncora explícita `#referencias` no bloco gerado.
- O painel de acompanhamento não tinha link de volta ao início.

### Catálogo

- Nenhuma alteração de dados (104 referências, mesmos registros).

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
