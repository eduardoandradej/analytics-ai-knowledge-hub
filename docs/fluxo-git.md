# Fluxo Git — main

[🏠 Início](../README.md) · [🧭 Comece aqui](../00-start-here/README.md)

O proprietário deseja que o Claude Code trabalhe na branch `main` e faça push ao final de cada alteração validada, quando o remoto privado correto estiver configurado e a sessão autorizar escrita.

Antes de alterar: `git status --short`, `git remote -v`, `git branch --show-current`, `git fetch origin`. Não sobrescreva alterações locais, não misture repositórios e não use force push. Se houver divergência, conflito, branch protegida ou remoto não confirmado, interrompa o push e reporte.

```bash
git switch main
git pull --ff-only origin main
python scripts/validate_catalog.py
python scripts/generate_catalog.py
python scripts/check_links.py
python -m unittest discover -s tests
git diff --check
git status --short
# stage apenas arquivos revisados, explicitamente
git add README.md catalogo/ scripts/
git diff --cached --stat
git diff --cached --check
git commit -m "docs: atualiza catálogo de conhecimento"
git push origin main
```

A lista de arquivos no git add é ilustrativa. Inspecione o diff e inclua somente os arquivos pretendidos. Não faça commit vazio; confirme sucesso pelo retorno do Git. Nunca crie remoto ou altere visibilidade sem autorização. Se a política exigir PR, respeite-a.
