from catalog import *
refs=rd(PERU/'fuentes_investigacion.json')
mes='enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre'.split()
studies=[]
for row in (PERU/'estudios.txt').read_text().strip().splitlines():
 if not row or row.startswith('#'):continue
 i,title,intro,method,finding,q,resp,keys,subs=row.split('|')
 ref=refs[int(i)]
 date=ref['date']
 if date.startswith('20'):
  y,m,d=date.split('-');date=f'{int(d)} de {mes[int(m)-1]} de {y}'
 studies.append(dict(id='inv'+str(i).zfill(2),title=title,org='INEI' if int(i)<21 else 'PUCP',original=ref['title'],date=date,url=ref['url'],intro=intro,method=method,finding=finding,challenge=q,answer=resp,keys=keys.split('~'),subjects=subs.split('~')))
assert len({d['id'] for d in studies})==len(studies)
print(len(studies),'estudios y análisis')
savej(PERU/'investigaciones.json',studies)
