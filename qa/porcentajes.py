"""Contrasta cada cálculo de la feria con una fórmula independiente en centésimos."""
from screens import *
from decimal import Decimal
import re
fallos=[]
page.on('pageerror',lambda e:fallos.append(str(e)))
def incluir(ruta):
 guion=(BASE/'app.js').read_text()
 i=guion.rfind('})();')
 ruta.fulfill(content_type='application/javascript',body=guion[:i]+""" window.pruebaFeria={abrirCurso,get caso(){return vistaActual.porcentajes.prueba},S,casoPorcentaje}; """+guion[i:])
page.route('**/app.js',incluir)
def abrir():
 page.evaluate("pruebaFeria.abrirCurso('C',6,'Matemática')")
 click('details.projects summary')
 page.get_by_role('button',name='¿Cuánto pago?',exact=False).first.click(timeout=4000)
def comprobar():
 assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
def poner(dato):
 page.fill('#precio-resultado',dato)
 button('Comprobar')
def mover(nombre,n):
 page.locator('#precio-'+nombre).evaluate("(el,n)=>{el.value=n;el.dispatchEvent(new Event('input',{bubbles:true}))}",n)
try:
 openpage(390,844)
 abrir()
 comprobar()
 assert page.locator('.marcada').count()==25
 assert page.locator('.precio-resultados strong').inner_text()=='S/ 60,00'
 screenshot('feria')
 for i in [0,1,15,99,100]:
  mover('parte',i)
  assert page.locator('.marcada').count()==i
  assert page.locator('.precio-resultados strong').inner_text()=='S/ '+format(80*(100-i)/100,'.2f').replace('.',',')
 mover('base',125)
 button('Aumento')
 assert page.locator('.precio-resultados strong').inner_text()=='S/ 250,00'
 mover('parte',23)
 assert page.locator('.precio-resultados strong').inner_text()=='S/ 153,75'
 for ancho in [320,348,375,406,650,960]:
  page.set_viewport_size({'width':ancho,'height':795})
  comprobar()
 page.set_viewport_size({'width':365,'height':778})
 button('Resuelve')
 poner('a')
 assert 'Escribe solo' in page.locator('#precio-ayuda').inner_text()
 poner('60')
 assert 'cuánto se ahorra' in page.locator('#precio-ayuda').inner_text()
 screenshot('feria-pista')
 poner('20,00')
 assert 'Correcto' in page.locator('#precio-ayuda.win').inner_text()
 for i in range(1,10):
  button('Siguiente reto')
  caso=page.evaluate('pruebaFeria.caso')
  dato=str(caso['clave']) if caso['esPorcentaje'] else format(caso['clave']/100,'.2f')
  poner(dato.replace('.',',') if i%2==1 else dato)
  comprobar()
  assert 'Correcto' in page.locator('#precio-ayuda.win').inner_text()
 assert page.evaluate('pruebaFeria.S.porcentajes[6]')=={'resueltos':10,'primero':9}
 page.reload()
 page.wait_for_selector('button[data-course]')
 abrir()
 button('Resuelve')
 assert page.evaluate('pruebaFeria.caso.indice')==10
 casos=page.evaluate("Array.from({length:1500},(_,i)=>pruebaFeria.casoPorcentaje(6+i%6,i))")
 for i,x in enumerate(casos):
  montos=[Decimal(v.replace(',','.')) for v in re.findall(r'S/ (\d+,\d\d)',x['pregunta'])]
  base=montos[0]
  por=Decimal(x['porcentaje'])
  if x['esPorcentaje']:
   esperado=100*(base-montos[1])/base
  else:
   t=por/100
   esperado=100*base*[t,1-t,1+t,0,1-t*t][i%5]
  assert esperado==x['clave'],(i,x,esperado)
 assert not fallos,fallos
 print('Feria de porcentajes verificada en seis anchos, 1500 casos, pistas y continuidad')
finally:
 browser.close();p.stop()
