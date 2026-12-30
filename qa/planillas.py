"""Prueba con el cuadernillo real temporal, sin empaquetar sus páginas en Kantu."""
from screens import *
import json,pymupdf as pdf
errors=[]
page.on('pageerror',lambda e:errors.append(str(e)))
page.on('response',lambda r:errors.append(r.url) if r.status>=400 else None)
def part(s):page.get_by_role('button',name=s,exact=False).first.click(timeout=3500)
mem={}
def render(r):
 ident,num=r.request.url.rsplit('/',2)[-2:]
 pg=int(num.split('.')[0])
 if (ident,pg) not in mem:
  path=ROOT/'tmp/colecciones'/(ident+'.pdf')
  with pdf.open(path) as doc:
   image=doc[pg-1].get_pixmap(matrix=pdf.Matrix(1.75,1.75)).tobytes()
   mem[(ident,pg)]=image
 r.fulfill(body=mem[(ident,pg)],content_type='image/png')
page.route('**/hoja/**/*.png',render)
page.add_init_script(script="""window.files={};window.Kantu={night:()=>{},stop:()=>{},position:()=>0,hasPack:s=>!!files[s],storage:()=>JSON.stringify({apk:651000000,free:5000000000,downloads:files,used:Object.values(files).reduce((a,v)=>a+v,0)}),pdf:s=>files[s]=1763222,importPDF:()=>{}}""")
def check():
 page.wait_for_function("document.querySelector('#pb-img').naturalWidth>100",timeout=4500)
 assert page.evaluate('document.body.scrollWidth<=innerWidth+2')
 assert page.evaluate('document.querySelector("#pb-page").clientHeight>76')
 assert page.evaluate('document.documentElement.scrollHeight<=innerHeight+5'),page.evaluate('[document.documentElement.scrollHeight,innerHeight]')
def state():return page.evaluate("JSON.parse(localStorage.getItem('kantu.v1'))")
try:
 openpage()
 button('Admisión');part('Beca 18')
 screenshot('becas')
 for idx,year in enumerate([2025,2024,2023]):
  part('Beca 18 · '+str(year))
  part('Descargar PDF');button('Descargar y abrir')
  page.evaluate('wakeKantu()')
  button('Empezar práctica')
  check()
  if idx==0:
   screenshot('becas-practica')
   for w,h in [(320,656),(844,390),(768,1024),(390,844)]:
    page.set_viewport_size({'width':w,'height':h});page.wait_for_timeout(120);check()
   button('Ampliar');check()
   button('B');assert page.locator('.pb-answer.selected').inner_text()=='B'
   button('B');assert page.locator('.pb-answer.selected').count()==0
  button('C');button('Marcar duda');button('Siguiente');button('D')
  button('Volver');part('Continuar · 2/60');check()
  page.evaluate("document.querySelector('#notice').classList.remove('live')")
  button('Hoja de respuestas')
  if not idx:screenshot('becas-hoja')
  part('Pregunta 31,')
  button('Lectura');check()
  button('Pregunta')
  button('Terminar');button('Corregir')
  a=state()['paperHistory'][0]
  assert a['right']==1 and a['wrong']==1 and a['blank']==58 and a['flags']['0']
  if not idx:screenshot('becas-result')
  button('Errores');part('Marcaste D')
  check()
  if idx==0:
   button('Explicar');page.wait_for_selector('.pb-reason')
   assert 'S/ 600' in page.locator('.pb-reason').inner_text()
   screenshot('beca-explica')
   button('Cerrar')
  button('Volver');button('Volver');button('Volver')
 assert len(state()['paperHistory'])==3
 button('Mi avance');part('Beca 18 · 2025')
 assert page.locator('main').inner_text().find('1 de 60 aciertos')>=0
 button('Inicio');button('Admisión');part('Pruebas y temarios oficiales')
 part('Científica del Sur · Examen modelo 2023.1')
 part('Descargar PDF');button('Descargar y abrir')
 page.evaluate('wakeKantu()')
 button('Empezar práctica')
 check()
 assert page.locator('.pb-answer').count()==5
 button('D');button('Hoja de respuestas');part('Pregunta 51,')
 check()
 assert 'N.º 1 del PDF' in page.locator('.pb-header').inner_text()
 for w,h in [(320,656),(844,390),(768,1024),(390,844)]:
  page.set_viewport_size({'width':w,'height':h});page.wait_for_timeout(140);check()
 screenshot('modelo-ucsur')
 button('A');button('Volver');part('Continuar · 2/100')
 button('Hoja de respuestas');part('Pregunta 71,')
 check()
 assert 'N.º 21 del PDF' in page.locator('.pb-header').inner_text()
 button('Hoja de respuestas');part('Pregunta 100,')
 button('E')
 button('Terminar');button('Corregir')
 registro=state()['paperHistory'][0]
 assert registro['right']==3 and registro['wrong']==0 and registro['blank']==97,registro
 screenshot('modelo-resultado')
 assert not errors,errors
 print('Formularios Pronabec 2023–25 y Científica 2023.1, corrección, estados, historial y lectura validados.')
finally:
 browser.close();p.stop()

