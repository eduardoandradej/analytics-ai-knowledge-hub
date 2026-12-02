# Relatório de manutenção

[🏠 Início](../README.md) · [🧭 Comece aqui](../00-start-here/README.md) · [Histórico de versões](../CHANGELOG.md) · [Inbox](../inbox/README.md)

Registro das atualizações **documentais e de experiência do usuário**, integradas diretamente nos diretórios. Os lotes de referências do catálogo têm registro próprio em [`inbox/historico-importacoes.json`](../inbox/historico-importacoes.json) e [`inbox/relatorios/`](../inbox/relatorios/).

## AAI-0001: Guia de navegação e integração dos participantes

- **Tipo:** pacote documental (não é lote de catálogo; o importador **não** foi usado).
- **Recebido como:** `aai-hub-0001-guia-de-navegacao.zip` (`INSTRUCOES_CLAUDE.md`, `CHAMADA-README.md`, `00-start-here/` e `assets/jornada-aai.svg`).
- **Integrado em:** versão 0.4.0 (ver [CHANGELOG](../CHANGELOG.md)).
- **Arquivos do pacote integrados:** `00-start-here/README.md` (guia), `00-start-here/colaborar-sem-git.md`, `00-start-here/trilha-preparatoria.md` (trilha original preservada integralmente) e `assets/jornada-aai.svg`. A chamada foi inserida no README principal, logo após o menu. Os arquivos de instruções do pacote não foram copiados para o repositório.
- **Ajustes em relação ao pacote:**
  - o guia ganhou sumário com âncoras, seções "Usando pelo celular" e "Glossário rápido", links de retorno e linhas para integridade acadêmica e histórico de versões;
  - o guia de colaboração passou a citar os modelos de Issue existentes.
- **Melhorias adicionais:**
  - navegação padronizada (🏠 Início · 🧭 Comece aqui) nas páginas principais;
  - links "↑ Sumário/Temas" nas páginas geradas;
  - verificação de âncoras no `check_links.py`, que encontrou e corrigiu um link quebrado;
  - modelos de Issue voltados a iniciantes e `config.yml` com atalhos para o guia.
- **Catálogo:** sem alterações de dados (`recursos.yaml`, `recursos.json`, `recursos.csv`, `schema.json` e `temas.json` inalterados).
- **Verificação em tela de celular:** o README e o guia foram renderizados com um conversor Markdown local (a API de Markdown do GitHub não está disponível neste ambiente) e capturados em viewport de 390 px. Resultado: chamada visível logo após o menu e nenhuma rolagem horizontal da página. O diagrama da jornada foi movido para a seção 4 do guia, porque no topo ficava pequeno e empurrava o sumário.
- **Limitações declaradas:** essa verificação aproxima, mas não reproduz exatamente, a renderização do GitHub. Não substitui testes em dispositivos reais nem no aplicativo do GitHub. Discussions não está habilitado no repositório, por isso o guia não o menciona.

## Higiene do repositório (0.4.1)

- **Método:** inventário dos arquivos versionados, busca de referências com `git grep`, comparação de conteúdo (hash) e leitura dos arquivos candidatos.
- **Removidos:** `assets/organograma.svg`, `templates/recurso.md`, `docs/google-drive.md` (conteúdo mesclado ao CONTRIBUTING), `06-laboratorios/estatistica-sintetica.py`, `tests/__init__.py` e a seção "Contribuição" repetida em 19 páginas. Motivos no [CHANGELOG](../CHANGELOG.md).
- **Corrigidos:** `assets/roadmap.svg` (datas especulativas trocadas por fases) e `assets/mapa-conceitual.svg` (órfão, agora na biblioteca).
- **Preservados:** registros de auditoria do inbox, relatórios de validação, procedência do catálogo, dados e testes do Laboratório 01 e as áreas de acompanhamento.
- **Mantido por decisão de arquitetura:** `catalogo/recursos.json` é hoje idêntico a `catalogo/recursos.yaml`, porque a fonte é YAML escrito em sintaxe JSON. Ele continua como exportação prevista no PROMPT MASTER. Se o proprietário preferir, a fonte pode passar a ser o próprio JSON, eliminando a duplicidade.

## AAI-0002: Academic Essentials (0.5.0)

- **Tipo:** lote de catálogo (importado com `import_package.py`) mais evolução da navegação.
- **Integração:** simulação sem duplicatas, conflitos ou erros; aplicação com 63 novos registros, preservados em `inbox/processados/AAI-0002` (`pacote.json` e as notas `SELECAO.md`). O arquivo de instruções do pacote não foi copiado.
- **Avaliação de higiene:**
  - nenhum arquivo obsoleto encontrado;
  - redundâncias de conteúdo tratadas com `relacionados` em vez de exclusão: os 3 registros do Stat 110 e os 3 de Francisco Rodrigues;
  - as coleções do 3Blue1Brown convivem com o canal (r046), pois têm recortes temáticos distintos;
  - os índices novos são gerados do catálogo, sem páginas mantidas à mão.
- **Correções de redação:** travessões removidos dos campos do catálogo escritos pela manutenção e dos textos gerados. Foram mantidos apenas em textos do proprietário reproduzidos literalmente.
