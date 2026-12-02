# Instruções permanentes: AAI Hub

Leia `PROMPT_MASTER.md`, `AGENTS.md` (modelo operacional e protocolo do `inbox/`), `SECURITY.md`, `CONTRIBUTING.md` e `docs/fluxo-git.md`. Preserve a identidade Analytics & AI Knowledge Hub (AAI Hub), a sequência das 20 disciplinas e a fonte única de verdade no catálogo (`catalogo/recursos.yaml`). Não invente fontes, testes ou metadados. Pesquise fontes primárias e confirme acesso e licença antes de marcar `validado`. Use português brasileiro e preserve títulos originais (tradução opcional em `titulo_pt`).

## Posicionamento e integridade acadêmica

O AAI HUB é, prioritariamente, um **agregador colaborativo de conhecimento acadêmico, científico e tecnológico complementar**. O núcleo do projeto é a biblioteca temática (`04-biblioteca/`) com o catálogo central, e o acervo não se limita à grade do MBA. A área das 20 disciplinas (`disciplinas-mba/` e páginas dos módulos) é complementar e organizacional: as páginas funcionam como índices contextualizados do catálogo, e cada disciplina pode ter `acompanhamento/` com registros autorais.

- **Nunca** reproduza materiais institucionais protegidos (aulas, slides, apostilas, gravações, avaliações) sem autorização expressa registrada, nem publique respostas de avaliações em andamento.
- Diferencie sempre: 🏛️ oficial da instituição (apenas indicado) · ✍️ autoral dos estudantes · 📚 complementar externo · 🧪 experimentação independente.
- **As informações oficiais da FGV e de seus professores sempre prevalecem.** Não registre datas ou calendários não confirmados no ambiente oficial.
- Evite duplicar referências e criar estruturas pedagógicas desnecessárias. Crie áreas de acompanhamento sob demanda (`scripts/nova_area_acompanhamento.py`).
- Política completa: `docs/integridade-academica.md`.

## Papel do Claude Code

Frente de **engenharia, integração, testes e manutenção**. A frente de pesquisa e curadoria acadêmica (ChatGPT) entrega pacotes estruturados em `inbox/pendentes/`. Integre-os com `scripts/import_package.py`, sem sobrescrever dados existentes sem avaliação e sem alterar classificação acadêmica sem justificativa. Pesquisas complementares próprias são bem-vindas quando verificáveis.

- AAI Hub é a única identidade externa. Não use nomes internos de metodologia em arquivos, commits, branches, documentação ou pacotes.
- Prioridade: qualidade acadêmica, não quantidade de links.
- **Identidade coletiva:** o protagonismo é do conhecimento e da comunidade, não do idealizador. A identificação do mantenedor é apenas informativa: um cartão sóbrio no rodapé do README (ícone neutro, sem fotografia, nome "Eduardo Andrade", "Idealizador e mantenedor do AAI HUB" e o ícone do Credly), levando a `docs/mantenedor.md`. Não use banners, badges, fotografias ou destaques pessoais no corpo da página principal, nem cargos ou vínculos profissionais. O único perfil externo é o Credly.
- Arquivos derivados (`recursos.json`, `recursos.csv`, `catalogo/README.md` e os blocos `<!-- catalogo -->`, `<!-- disciplinas -->`, `<!-- biblioteca -->`, `<!-- portugues -->`, `<!-- formatos -->` e `<!-- entrada -->` dos README, e as páginas por formato em `04-biblioteca/`) são gerados: não edite à mão.

## Organização: riqueza de conteúdo, simplicidade de navegação

O acervo pode chegar a 500 ou 1.000 referências; a navegação deve continuar simples. O README principal é a **porta de entrada** da biblioteca, não a biblioteca inteira.

| Camada | Papel |
|---|---|
| README principal | Apresentação, identidade visual e navegação intuitiva. Preserve a aparência aprovada; acréscimos só como chamadas compactas. |
| Biblioteca temática (`04-biblioteca/README.md`) | Organização do conhecimento por assunto e "Comece em português". |
| Páginas por formato (`04-biblioteca/videoaulas.md`, `podcasts.md`, `cursos.md`, `livros.md`, `artigos-e-relatorios.md`) | Índices especializados, **gerados** do catálogo, com validados primeiro e português antes. |
| Disciplinas | Acompanhamento acadêmico e referências complementares. |
| Catálogo central | Fonte única de informações, sem duplicidades. |

- Cada novo elemento precisa de finalidade clara: nada de pastas ou páginas sem conteúdo relevante. Novos índices são **gerados** pelo `generate_catalog.py`, nunca mantidos à mão.
- Consistência visual em cabeçalhos, diagramas e elementos gráficos; navegação amigável para quem nunca usou o GitHub.
- Curadoria responsável: fontes legítimas, respeito à autoria, nenhum material pirata. Livros comerciais entram só como sugestão de leitura ou aquisição por link legítimo, sem cópias. Distinga artigos publicados, preprints e relatórios institucionais.
- Sem travessões na redação dos textos novos.
- Em áreas extensas, use seções recolhíveis nativas do GitHub (`<details>` e `<summary>`), fechadas por padrão, para o visitante expandir só o que deseja explorar. Nos blocos gerados, os marcadores `<!-- nome:inicio -->` e `<!-- nome:fim -->` ficam sempre em linha própria.

## Acessibilidade linguística

Para reduzir a barreira do idioma, priorize nesta ordem: (1) materiais originais em português e fontes brasileiras; (2) traduções autorizadas ou legendas em português; (3) referências internacionais essenciais, com contextualização autoral em português. Não presuma legendas nem traduções; registre o que foi verificado. Mantenha o índice **Comece em português** (validados primeiro) na biblioteca e no guia. Não imponha cotas que reduzam a qualidade. Para notícias sobre livros, confirme a ficha bibliográfica e a página oficial da editora antes de validar.

## Higiene e manutenção do repositório

O AAI HUB deve crescer em conhecimento, não em complexidade desnecessária. Leveza, clareza e organização vêm antes de qualquer acréscimo. Em **toda** atualização:

1. Avalie a organização e procure arquivos temporários, duplicados, obsoletos, redundantes ou sem finalidade definida.
2. Antes de remover, verifique dependências e referências (`git grep`), relevância histórica e uso por scripts e testes. Remova apenas o que for comprovadamente desnecessário. O histórico do Git preserva o conteúdo removido.
3. **Preserve** os registros de auditoria (`inbox/historico-importacoes.json`, `inbox/relatorios/`, `inbox/processados/`, `docs/manutencao.md`, `docs/validacao-fontes.md`, CHANGELOG), a procedência das referências (`procedencia`, `url_original`), os arquivos de reprodutibilidade (dados sintéticos, scripts e testes de laboratórios) e as contribuições autorais.
4. Prefira mesclar a criar: um parágrafo útil vai para um documento existente, em vez de ganhar arquivo próprio. Crie estruturas sob demanda, não por antecipação.
5. Mantenha o `.gitignore` atualizado para impedir o versionamento de temporários, caches, segredos e documentos restritos.
6. Registre as remoções relevantes no CHANGELOG (seção "Removido") e em `docs/manutencao.md`.
7. Execute todos os testes antes do commit e do push. `tests/test_repositorio.py` falha se houver temporários versionados ou assets, modelos e documentos sem nenhuma referência.

## Git

Trabalhe na `main` conforme `docs/fluxo-git.md`. Antes de alterar, verifique o estado local e remoto e preserve alterações de outros colaboradores. Valide, revise o diff, faça commits descritivos por conjunto de alterações e atualize o `CHANGELOG.md` quando apropriado. Faça push para `origin main` apenas quando o remoto **privado** correto e a permissão de escrita estiverem confirmados. Nunca use force push, contorne proteções, envie segredos, documentos restritos ou dados sensíveis, ou altere a visibilidade sem autorização. Informe arquivos alterados, testes executados, commits e o resultado real do push. Se algo bloquear, registre a causa.
