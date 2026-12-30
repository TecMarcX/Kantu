"""Verificación del material realmente empaquetado y sus referencias internas."""
from pathlib import Path
import sys,hashlib,json,zipfile,re
from collections import Counter
base=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base/'tools'))
from indice_inicial import desplegar
path=Path(sys.argv[1]) if len(sys.argv)>1 else base/'dist/Kantu-Peru.apk'
strict='--final' in sys.argv
def check(url):
 assert re.fullmatch(r'(?:(?:http|https)://)\S+',url),url
def qacheck(q):
 assert q['q'].strip() and (q.get('explanation') or q.get('steps')),(q['q'],list(q))
 if q.get('type','choice')=='choice':
  assert 0<=q['correct']<len(q['options']) and len(set(q['options']))==len(q['options']),q
 else:assert q['answers'][0].strip(),q
with zipfile.ZipFile(path) as z:
 files={x.filename:x for x in z.infolist() if not x.is_dir()}
 assert 'classes.dex' in files and 'AndroidManifest.xml' in files
 def asset(name):
  s='assets/'+name
  assert s in files and files[s].file_size>0,name
  if name.endswith(('.pdf','.mp4')):assert not files[s].compress_type
  return s
 for name in ('index.html','app.js','app.css','data.js','art/portadas.png','art/kantu.svg'):asset(name)
 raw=z.read(asset('data.js')).decode()
 data=json.loads(raw.split('window.KD=',1)[1].rstrip(';\n '))
 data=desplegar(data)
 for i in data.get('indices',[]):assert json.loads(z.read(asset(i)))
 mapped={}
 manifests=json.loads(z.read(asset('descargas.json')))
 for i in data.get('fragments',[]):
  block=json.loads(z.read(asset(i)).decode())
  for kind,ids in block.items():
   if kind not in mapped:mapped[kind]={e['id']:e for e in data[kind]}
   for key,props in ids.items():mapped[kind][key].update(props)
 print('Revisión',path.name,'archivos',len(files),'tamaño',round(path.stat().st_size/1e6,2),'MB')
 ids=set()
 for kind in ('school','college','bank','majors','schools','books','readings','photos','peru','videos','exams','resources','guides','experiments','printed','shelf'):
  for d in data[kind]:
   assert d.get('id') and d['id'] not in ids,(kind,d.get('id'))
   ids.add(d['id'])
   for p in ('image','path','poster','pdf'):
    if p in d:asset(d[p])
   if kind in ('readings','peru','exams','resources','schools'):check(d['url'])
   if kind in ('college','school','bank'):
    for a in d.get('sources',[]):check(a['url'])
   if kind in ('college','school'):
    if kind=='school':assert len(d['extras'])>=2,d['id']
    for q in [d['quiz']]+d.get('extras',[]):qacheck(q)
    asset('fichas/'+d['id']+'.pdf')
    asset(d['artInfo']['path'] if 'artInfo' in d else data['map'][d['id']]['path'])
    assert len(d['pdfInfo'] if 'pdfInfo' in d else data['pdfindex'][d['id']])==5,d['id']
   if kind=='bank':qacheck(d)
   if kind=='guides':
    assert all(1<=r[2]<=d['pages'] and 1<=r[0]<=6 for r in d['toc']),d['id']
    assert list(dict.fromkeys(t[2] for t in d['toc']))==list(range(1,d['pages']+1)),d['id']
   if kind=='videos':
    voice=json.loads(z.read(asset(d['path']+'.json')))
    assert len(voice)==len(d['steps']) and all(v.strip() for v in voice),d['id']
   if kind=='books':asset('libros/'+d['id']+'.pdf')
   if kind=='shelf':
    check(d['url']);check(d['source'])
    if 'pdf' in d:
     assert d.get('permission') and hashlib.sha256(z.read(asset(d['pdf']))).hexdigest()==d['sha256'],d['id']
    else:assert manifests[d['ref']]['sha256']==d['sha256']
   if kind=='photos':assert hashlib.sha256(z.read(asset(d['image']))).hexdigest()==d['sha256']
 for form in data['forms']:
  item=next(x for x in data['shelf']if x['id']==form['doc'])
  assert form['fingerprint']==item['sha256']
  assert form['last']<=item['pages'] and len(form['key'])==len(form['points'])==form['length']
  assert all(v in form['options']for v in form['key'])
  assert all(0<=p[2]<=p[0]<=form['last'] and 0<=p[1]<1000 for p in form['points'])
 for v in data['vocab']:
  for w in v['items']:asset(w['image'])
 totals={}
 for g in range(1,12):
  a=[d for d in data['school'] if d['grade']==g]
  c=Counter(d['subject'] for d in a)
  totals[g]=dict(c)
  if strict:assert min(c.values())>=20 and len(c)>=(10 if g<=6 else 12),(g,c)
  print(g,len(a),sum(1+len(d['extras']) for d in a),dict(c))
 if strict:
  for m in data['majors']:assert not set(m['courses'])-set(v['subject'] for v in data['college']),m['name']
 print('Unidades',len(data['college']),'en',len({d['subject'] for d in data['college']}),'cursos de carrera. Banco',len(data['bank']),'en',len({q['subject'] for q in data['bank']}),'materias.')
 print('Videos',len(data['videos']),'láminas',len(data['printed']),'fotos',len(data['photos']),'lecturas',len(data['readings']),'estudios',len(data['peru']))
 print('PDF',sum(x.endswith('.pdf') for x in files))
 assert z.testzip()==None
 with path.open('rb') as file:digest=hashlib.file_digest(file,'sha256').hexdigest()
 path.with_suffix('.sha256').write_text(digest+'  '+path.name+'\n')
 print('Archivo y referencias verificados.')
