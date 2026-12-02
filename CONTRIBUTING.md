# Como contribuir

## Indicar um recurso

Abra uma Issue ("Indicar recurso") com título original, autoria, URL original, disciplina, idioma, nível, condições de acesso, licença e justificativa acadêmica. Revisores conferem qualidade, licença e duplicidades. Não envie arquivos de terceiros sem autorização.

## Editar o catálogo

O catálogo único é `catalogo/recursos.yaml` (subconjunto JSON de YAML). Os campos estão em [`catalogo/schema.json`](catalogo/schema.json). Omita campos desconhecidos; nunca invente metadados.

```bash
python scripts/validate_catalog.py
python scripts/generate_catalog.py   # atualiza JSON, CSV e índices das disciplinas
python scripts/check_links.py
python -m unittest discover -s tests
```

Revise o diff antes do commit. Não edite à mão os arquivos derivados (`recursos.json`, `recursos.csv`, `catalogo/README.md` e os blocos gerados dos README).

## Pacotes de curadoria

Lotes de referências entram pelo [inbox](inbox/README.md), com `scripts/import_package.py`.

## Fluxo

Contribuições por PR são bem-vindas; a manutenção autorizada do proprietário pode usar a `main` diretamente ([fluxo Git](docs/fluxo-git.md)). Nunca contorne proteções de branch.
