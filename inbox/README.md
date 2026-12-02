# Inbox: recepção de pacotes de conhecimento

[🏠 Início](../README.md) · [🧭 Comece aqui](../00-start-here/README.md) · [Catálogo](../catalogo/README.md) · [Modelo operacional](../AGENTS.md)

Porta de entrada de **pacotes de curadoria** (Markdown, YAML, JSON, CSV ou ZIP) produzidos pela frente de pesquisa. A frente de engenharia integra os pacotes ao catálogo único com `scripts/import_package.py`.

## Estrutura

| Caminho | Conteúdo |
|---|---|
| `pendentes/` | Pacotes recebidos e ainda não integrados (pasta, `.zip`, `.json`, `.yaml` ou `.csv`) |
| `processados/` | Pacotes já integrados, movidos automaticamente e preservados para procedência |
| `relatorios/` | Relatório de cada importação: novos, complementados, duplicados, conflitos e rejeitados |
| `historico-importacoes.json` | Registro de pacotes processados (id + SHA-256), que impede reprocessamento |
| `modelo/pacote.json` | Modelo de pacote com todos os campos aceitos |

## Formato do pacote

- **JSON/YAML:** objeto com `pacote` (metadados: `id`, `data`, `origem`, `descricao`, `contribuidor`) e `recursos` (lista de registros com os campos de [`catalogo/schema.json`](../catalogo/schema.json)). Veja o [modelo](modelo/pacote.json).
- **CSV:** uma linha por recurso, com cabeçalho igual aos nomes dos campos. Listas são separadas por `;` (ex.: `disciplinas` = `1;2`). Os metadados vão em um `pacote.json` na mesma pasta.
- **ZIP:** qualquer combinação dos formatos acima. Arquivos `.md` são preservados como notas de procedência.

Campos mínimos por recurso: `titulo`, `url`, `idioma`, `tipo` e `disciplinas`. Campos ausentes recebem `pendente` / `nao-verificado`. **Links encurtados são rejeitados**: envie o destino em `url` e o encurtador em `url_original`.

## Protocolo de integração

```bash
python scripts/import_package.py inbox/pendentes/<pacote>            # 1–4: simula e mostra o relatório
python scripts/import_package.py inbox/pendentes/<pacote> --aplicar  # 5–9: integra, regenera e registra
python scripts/validate_catalog.py && python scripts/check_links.py && python -m unittest discover -s tests
git add catalogo/ inbox/ <READMEs alterados> && git commit -m "catalogo: integra pacote <id>"     # 10
```

1. **Analisa** os arquivos recebidos.
2. **Verifica** integridade (SHA-256), estrutura e segurança do ZIP (sem caminhos absolutos, `..` ou links simbólicos).
3. **Compara** com o catálogo por URL normalizada (sem `www`, barra final ou rastreamento), por URL original e por título.
4. **Classifica** cada recurso: novo, complementado (só campos vazios), duplicado sem novidade, possível duplicata (mesmo título), conflito ou rejeitado.
5. **Preserva a procedência:** novos registros recebem `procedencia = pacote <id>`, e complementos são anotados.
6. **Não sobrescreve:** valores existentes divergentes viram *conflitos* no relatório, para revisão humana. A classificação acadêmica nunca muda sem justificativa.
7. **Integra** às disciplinas e **regenera** JSON, CSV, catálogo e índices das disciplinas.
8. **Valida:** se o catálogo resultante falhar no schema ou nas regras, nada é gravado.
9. **Registra** o relatório em `relatorios/` e o pacote no histórico, e move o pacote para `processados/`.
10. **Commit e push** para `origin/main`, conforme [docs/fluxo-git.md](../docs/fluxo-git.md).

Um pacote com o mesmo `id` ou o mesmo SHA-256 de outro já processado é recusado.

> Não coloque aqui dados pessoais, documentos restritos, credenciais ou material protegido. Veja [SECURITY.md](../SECURITY.md).
