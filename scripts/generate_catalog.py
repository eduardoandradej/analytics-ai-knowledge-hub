import json,csv
from pathlib import Path
root=Path(__file__).resolve().parents[1]
# JSON-compatible YAML: no external dependency needed.
items=json.loads((root/'catalogo/recursos.yaml').read_text())
(root/'catalogo/recursos.json').write_text(json.dumps(items,ensure_ascii=False,indent=2)+'\n')
with (root/'catalogo/recursos.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(items[0])); w.writeheader(); w.writerows(items)
lines=['# Catálogo de referências','','Lista inicial: acesso e licença ainda precisam de confirmação individual.','', '| ID | Recurso | Idioma | Tipo | Status |','|---|---|---|---|---|']
for r in items: lines.append(f"| {r['id']} | [{r['titulo']}]({r['url']}) | {r['idioma']} | {r['tipo']} | {r['status']} |")
(root/'catalogo/README.md').write_text('\n'.join(lines)+'\n')
