# Como contribuir

[🏠 Início](README.md) · [🧭 Comece aqui](00-start-here/README.md) · [Integridade acadêmica](docs/integridade-academica.md) · [Segurança](SECURITY.md)

> 🧭 **Nunca usou Git ou GitHub?** Você pode sugerir materiais pelo navegador: veja [Como colaborar sem saber Git](00-start-here/colaborar-sem-git.md) e o [guia de navegação](00-start-here/README.md). Este documento detalha o fluxo completo para quem quiser ir além.

O AAI HUB é um **agregador colaborativo de conhecimento complementar**. O núcleo é a [biblioteca temática](04-biblioteca/README.md) e o [catálogo central](catalogo/README.md). A [área das disciplinas do MBA](disciplinas-mba/README.md) é complementar e organizacional.

## Antes de contribuir: integridade acadêmica

- 🏛️ **Conteúdo oficial da FGV** (aulas, slides, apostilas, gravações, avaliações, critérios, cronogramas) **não é reproduzido** sem autorização expressa. As informações oficiais sempre prevalecem.
- ✍️ **Registros autorais** (tópicos abordados, anotações, resumos, dúvidas) são escritos com as próprias palavras, assinados e com fontes citadas.
- 📚 **Conteúdo externo** entra no catálogo por link, com autoria, acesso e licença verificados.
- 🧪 **Experimentos** usam código autoral ou de licença compatível e dados sintéticos ou públicos agregados.
- ⛔ Nunca publique respostas de avaliações em andamento, material obtido ilegalmente, dados pessoais ou informações policiais restritas.

Leia a política completa em [docs/integridade-academica.md](docs/integridade-academica.md).

## Indicar um recurso

Abra uma Issue ("Indicar recurso") com título original, autoria, URL original, tema(s), disciplina(s) se houver, idioma, nível, condições de acesso, licença e justificativa acadêmica. Revisores conferem qualidade, licença e duplicidades. O acervo **não se limita à grade do MBA**: recursos sem disciplina associada são bem-vindos se tiverem um tema.

## Contribuir com o acompanhamento de uma disciplina

Use os arquivos de `acompanhamento/` da disciplina. Se a área ainda não existir, crie-a a partir dos [modelos](templates/acompanhamento/):

```bash
python scripts/nova_area_acompanhamento.py <número>
```

Datas e prazos só entram depois de confirmados no ambiente oficial. Para assinar e citar, siga os modelos.

## Editar o catálogo

O catálogo único é `catalogo/recursos.yaml` (subconjunto JSON de YAML). Os campos estão em [`catalogo/schema.json`](catalogo/schema.json) e os temas em [`catalogo/temas.json`](catalogo/temas.json). Omita campos desconhecidos; nunca invente metadados.

```bash
python scripts/validate_catalog.py
python scripts/generate_catalog.py   # atualiza JSON, CSV, biblioteca e índices das disciplinas
python scripts/check_links.py
python -m unittest discover -s tests
```

Revise o diff antes do commit. Não edite à mão os arquivos derivados (`recursos.json`, `recursos.csv`, `catalogo/README.md` e os blocos gerados dos README).

## Pacotes de curadoria

Lotes de referências entram pelo [inbox](inbox/README.md), com `scripts/import_package.py`.

## Modelos

[Laboratório](templates/laboratorio.md) · [Projeto](templates/projeto.md) · [Resumo de artigo](templates/artigo.md) · [Página de disciplina](templates/disciplina.md) · [Acompanhamento de disciplina](templates/acompanhamento/) · [Pacote de curadoria](inbox/modelo/pacote.json)

## Planilhas (Google Drive/Sheets)

O GitHub é a fonte única de verdade. Para filtrar o acervo em planilha, importe `catalogo/recursos.csv` no Google Sheets. Sugestões recebidas por Drive são revisadas e incorporadas ao catálogo via Git; não há sincronização automática, e material restrito não é enviado.

## Fluxo

Contribuições por PR são bem-vindas; a manutenção autorizada do proprietário pode usar a `main` diretamente ([fluxo Git](docs/fluxo-git.md)). Revisores devem recusar conteúdo que pareça transcrição de material institucional ou solução de avaliação em andamento. Nunca contorne proteções de branch.
