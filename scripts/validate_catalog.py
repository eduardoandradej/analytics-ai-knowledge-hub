import json
from pathlib import Path
p=Path(__file__).resolve().parents[1]/'catalogo/recursos.yaml'
a=json.loads(p.read_text()); ids=set(); urls=set()
for r in a:
 assert r['id'] not in ids, r['id']; ids.add(r['id'])
 assert r['url'].startswith('https://') and r['url'] not in urls, r['url']; urls.add(r['url'])
 assert all(1<=n<=20 for n in r['disciplinas'])
 assert r['status'] in ('pendente','validado','indisponivel','revisar')
 if r['status']=='validado': assert r['data_verificacao'] and r['acesso']!='nao-verificado'
assert set(range(1,21))==set(n for r in a for n in r['disciplinas'])
print(f'{len(a)} registros; IDs, URLs, status e cobertura estrutural OK. Não verifica acesso remoto.')
