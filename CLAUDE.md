# Instruções permanentes: AAI Hub

Leia `PROMPT_MASTER.md`, `AGENTS.md` (modelo operacional e protocolo do `inbox/`), `SECURITY.md`, `CONTRIBUTING.md` e `docs/fluxo-git.md`. Preserve a identidade Analytics & AI Knowledge Hub (AAI Hub), a sequência das 20 disciplinas e a fonte única de verdade no catálogo (`catalogo/recursos.yaml`). Não invente fontes, testes ou metadados. Pesquise fontes primárias e confirme acesso e licença antes de marcar `validado`. Use português brasileiro e preserve títulos originais (tradução opcional em `titulo_pt`).

## Papel do Claude Code

Frente de **engenharia, integração, testes e manutenção**. A frente de pesquisa e curadoria acadêmica (ChatGPT) entrega pacotes estruturados em `inbox/pendentes/`. Integre-os com `scripts/import_package.py`, sem sobrescrever dados existentes sem avaliação e sem alterar classificação acadêmica sem justificativa. Pesquisas complementares próprias são bem-vindas quando verificáveis.

- AAI Hub é a única identidade externa. Não use nomes internos de metodologia em arquivos, commits, branches, documentação ou pacotes.
- Prioridade: qualidade acadêmica, não quantidade de links.
- Arquivos derivados (`recursos.json`, `recursos.csv`, `catalogo/README.md`, blocos `<!-- catalogo -->` e `<!-- disciplinas -->` dos README) são gerados: não edite à mão.

## Git

Trabalhe na `main` conforme `docs/fluxo-git.md`. Antes de alterar, verifique o estado local e remoto e preserve alterações de outros colaboradores. Valide, revise o diff, faça commits descritivos por conjunto de alterações e atualize o `CHANGELOG.md` quando apropriado. Faça push para `origin main` apenas quando o remoto **privado** correto e a permissão de escrita estiverem confirmados. Nunca use force push, contorne proteções, envie segredos, documentos restritos ou dados sensíveis, ou altere a visibilidade sem autorização. Informe arquivos alterados, testes executados, commits e o resultado real do push. Se algo bloquear, registre a causa.
