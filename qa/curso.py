"""Verificación por grado y asignatura. Abre cada tema, su gráfico y las tres pestañas."""
from screens import *
import sys,json,re,os
import pymupdf as fitz
sys.path.insert(0,str(ROOT/'tools'))
from catalog import datas
from collections import Counter
def run(g,sub,visual=True):
 def captura(nombre):
  if not os.environ.get('KANTU_LOTE'):screenshot(nombre)
 todas=[x for x in datas() if x['zone']=='C']
 arr=[x for x in todas if x['grade']==g and x['subject']==sub]
 assert len(arr),str((g,sub))+' no figura'
 assert len(set(d['title'] for d in arr))==len(arr),'Títulos repetidos'
 assert len(set(d['id'] for d in arr))==len(arr)
 if g>=7:
  for campo in ('intro','problem','research','prompt'):
   conteo=Counter(t[campo].strip() for t in todas)
   for tema in arr:
    assert conteo[tema[campo].strip()]==1,(tema['id'],campo,'repetido')
  competencias={x['competency']:x['secondary'] for x in json.loads((ROOT/'content/colegio/competencias.json').read_text())}
  enunciados={}
  for tema in arr:
   assert competencias[tema['competency']]==sub,(tema['id'],'competencia')
   assert len(tema['sections'])>=2 and len(tema['steps'])>=2 and len({fuente['url']for fuente in tema['sources']})>=2,tema['id']
   preguntas=[tema['quiz']]+tema['extras']
   clases={p.get('type','choice')for p in preguntas}
   assert len(preguntas)>=3 and 'choice' in clases and clases&{'word','number'},tema['id']
   for p in preguntas:
    clave=p['q'].strip()
    assert clave not in enunciados,(tema['id'],enunciados.get(clave),clave)
    enunciados[clave]=tema['id']
    assert not re.search(r'\b(?:primera|segunda|tercera|última) (?:opción|alternativa)\b',p['explanation'],re.I),(tema['id'],p['explanation'])
 tests=Counter();pages=0;links=0;areas=Counter()
 for i,d in enumerate(arr):
  areas[d.get('unit','Otros')]+=1
  for k in ['title','subject','competency','intro','sections','steps','quiz','research','answer','problem','sources','prompt']:assert d.get(k),(d['id'],k)
  for q in [d['quiz']]+d.get('extras',[]):
   tests[q.get('type','choice')]+=1
   assert q['q'].strip() and q['explanation'].strip()
   if q.get('type','choice')=='choice':
    assert 0<=q['correct']<len(q['options'])
    assert len(set(q['options']))==len(q['options']),(d['id'],q['options'])
   else:assert q['answers'][0]
  f=BASE/'fichas'/(d['id']+'.pdf')
  assert f.exists(),f.name
  doc=fitz.open(f);assert len(doc)==5 and len(doc.get_toc())==5
  for pg in doc:
   pages+=1
   assert len(pg.get_text())>85,(f,pg.number)
   for j in pg.get_links():
    assert j.get('uri','').startswith(('http:','https:')),(d['id'],j)
    if pg.number==4:links+=1
   for w in pg.get_text('words'):
    assert w[0]>=-1 and w[1]>=-1 and w[2]<=pg.rect.width+1 and w[3]<=pg.rect.height+1,(d['id'],pg.number,w)
  assert len(doc[-1].get_links())==len(d['sources']),(d['id'],len(doc[-1].get_links()),len(d['sources']))
  doc.close()
 print(g,sub,len(arr),'temas',sum(tests.values()),'preguntas',dict(tests),pages,'páginas',links,'citas',dict(areas))
 if not visual:return
 errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.on('response',lambda resp:errors.append(str(resp.status)+resp.url) if resp.status>=400 else None)
 def testbundle(route):
  js=(BASE/'app.js').read_text()
  route.fulfill(content_type='application/javascript',body=js[:js.rfind('})();')]+"""
   window.quality={show:mostrar,db,questions:preguntas,pages:paginas,root:irAInicio,S,lessons:lecciones,courseItems:temasDelCurso,openItem:abrirRecurso,openCourse:abrirCurso,beginLesson:practicarLeccion,beginAttempt:iniciarPrueba,sample:elegirMuestra,poolFor:seleccionarPreguntas,textMatch:coincideRespuesta,finishAttempt:terminarPrueba,grade:nombreGrado};
   """+js[js.rfind('})();'):])
 page.route('**/app.js',testbundle)
 openpage();page.evaluate('([g,t])=>{quality.S.grade=g;quality.openCourse("C",g,t);}',[g,sub]);captura('last-course')
 r=page.evaluate("""async args=>{
  const inspect=window.quality,errors=[],t=inspect.courseItems('C',args.grade,args.subject);
  for(let d of t){
    for(let tab of ['read','sheet','solved']){
      inspect.show('lesson',{id:d.id,zone:'C',tab},true);
      let el=document.querySelector('img.study-img');
      if(tab!=='solved'){
       if(!el)errors.push([d.id,tab,'missing']);
       else {el.loading='eager';try{await el.decode()}catch(e){errors.push([d.id,tab,String(e)])}}
      }
      if(!document.querySelector('.study')||!document.body.innerText.includes(d.title))errors.push([d.id,tab,'title']);
      if(document.documentElement.scrollWidth>innerWidth+2)errors.push([d.id,tab,'overflow']);
    }
    inspect.beginLesson(d);
    if(!document.querySelector('.question-text'))errors.push([d.id,'test']);
    for(let id of d.testIds){
      const q=inspect.questions.get(id),seleccion=q.type==='choice';
      const claves=seleccion?[q.correct]:q.answers;
      if(!claves.every(a=>inspect.textMatch(q,a)))errors.push([id,'respuesta o variante',claves]);
      if(seleccion&&q.options.some((_,i)=>i!==q.correct&&inspect.textMatch(q,i)))errors.push([id,'distractor']);
    }
    inspect.S.current=null;
   }
   return {errors,n:t.length}
 }""",{'grade':g,'subject':sub})
 assert r['n']==len(arr) and not r['errors'] and not errors,(r,errors[:3])
 page.evaluate("(id)=>quality.openItem(id,{tab:'sheet'})",arr[0]['id']);captura('last-sheet')
 page.evaluate("(id)=>quality.openItem(id)",arr[0]['id']);captura('last-lesson')
 print('Flujo verificado',r)
if __name__=='__main__':
 try:run(int(sys.argv[1]),sys.argv[2],'--silent' not in sys.argv)
 finally:browser.close();p.stop()
