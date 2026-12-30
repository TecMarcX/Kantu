"""Asociaciones curatoriales revisadas por tema. Admite fotos y láminas publicadas."""
from pathlib import Path
import sys, json,re
root=Path('content/peru')
def data(p):return json.loads(p.read_text()) if p.exists() else {}
lines=root/'temas_laminas.tsv'
current={x.split()[0]:x.split()[1:] for x in lines.read_text().splitlines() if x.strip()}
index={d['id'] for d in data(root/'atlas.json')}
known={d['id'] for d in data(root/'laminas.json')}
for file in sys.argv[1:]:
 rows=data(Path(file));assert rows
 assert len(set(k[:3] for k in rows))==1
 num=int(next(iter(rows))[1:3])
 doc=root/'aportes'/('vinculos'+str(num)+'.json')
 meta=data(doc)
 for k,ids in rows.items():
  assert re.fullmatch('g[0-9]{2}[a-z0-9]+',k)
  photos=[id for id in ids if id in index]
  posters=[id for id in ids if id in known]
  assert set(ids)==set(photos+posters),(k,ids)
  if photos:
   m=meta.setdefault(k,{})
   m.setdefault('photo',photos[0])
   other=list(dict.fromkeys(m.get('seeAlso',[])+photos))
   m['seeAlso']=[id for id in other if id!=m['photo']]
  if posters:current[k]=list(dict.fromkeys(current.get(k,[])+posters))
 if meta:doc.write_text(json.dumps(meta,indent=1,ensure_ascii=False)+'\n')
 print(file,len(rows),'entradas verificadas')
lines.write_text(''.join(' '.join([k]+v)+'\n'for k,v in current.items()))
