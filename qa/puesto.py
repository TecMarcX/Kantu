"""Costos de un lote al contado, cálculo inverso, ayudas y avance local."""
from screens import *
from decimal import Decimal
import math
fallos=[]
page.on('pageerror',lambda e:fallos.append(str(e)))
def incluir(ruta):
 guion=(BASE/'app.js').read_text()
 i=guion.rfind('})();')
 ruta.fulfill(content_type='application/javascript',body=guion[:i]+"""window.mercado={S,abrirCurso,casoDePuesto,calcularLote,get caso(){return vistaActual.puesto.prueba}};"""+guion[i:])
page.route('**/app.js',incluir)
def abrir():
 page.evaluate("""mercado.abrirCurso('C',8,'Educación para el Trabajo')""")
 click('details.projects summary')
 page.get_by_role('button',name='Mi puesto en la feria',exact=False).first.click(timeout=4000)
def caja():
 return page.locator('#merc-diferencia').inner_text()
def poner(dato):
 page.fill('#merc-respuesta',dato)
 button('Comprobar')
def mover(nombre,n):
 page.locator('#merc-'+nombre).evaluate("(el,n)=>{el.value=n;el.dispatchEvent(new Event('input',{bubbles:true}))}",n)
def ancho():
 assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
def en_soles(c):
 return 'S/ '+format(Decimal(c)/100,'.2f').replace('.',',')
try:
 openpage()
 abrir();ancho()
 assert caja()=='S/ 10,00'
 screenshot('puesto')
 button('Guardar plan')
 mover('ventas',9)
 assert caja()=='S/ 5,00'
 assert 'baja en S/ 15,00' in page.locator('.merc-observacion').inner_text()
 mover('produccion',6)
 assert page.input_value('#merc-ventas')=='6'
 assert caja()=='S/ 0,00'
 mover('precio',50)
 assert 'al menos S/ 3,00' in page.locator('.merc-meta').inner_text()
 button('Macetas')
 assert page.locator('.merc-tabla').count()==0 and caja()=='S/ 12,00'
 button('Postales')
 assert caja()=='S/ 15,00'
 click('.merc .details summary')
 assert '36 unidades' in page.locator('.merc-cuenta').inner_text()
 button('Reiniciar')
 assert page.locator('.merc-tabla').count()==0 and caja()=='S/ 10,00'
 mover('variable',0);mover('fijo',0);mover('ventas',0)
 assert 'costo es cero' in page.locator('.merc-meta').inner_text()
 button('Bolsas')
 assert caja()=='S/ 2,00'
 button('Resuelve')
 poner('abc')
 assert page.evaluate('mercado.caso.intentos')==0
 poner('26')
 assert 'solo lo que se vendió' in page.locator('#merc-ayuda').inner_text()
 screenshot('puesto-pista')
 poner('22')
 assert 'Paso a paso' in page.locator('#merc-ayuda').inner_text()
 poner('32,00')
 assert 'Correcto' in page.locator('#merc-ayuda.win').inner_text()
 page.press('#merc-respuesta','Enter')
 for i in range(1,12):
  button('Siguiente reto')
  caso=page.evaluate('mercado.caso')
  if caso['entero']:
   poner('4,4')
   assert 'enteras' in page.locator('#merc-ayuda').inner_text()
  dato=str(caso['clave']) if caso['entero'] else format(Decimal(caso['clave'])/100,'.2f')
  poner(dato.replace('.',',') if i%2 else dato)
  assert 'Correcto' in page.locator('#merc-ayuda.win').inner_text()
  ancho()
 assert page.evaluate('mercado.S.puestos[8]')=={'resueltos':12,'primero':11}
 page.reload()
 page.wait_for_selector('button[data-course]')
 abrir();button('Resuelve')
 assert page.evaluate('mercado.caso.indice')==12
 for g in range(7,12):
  casos=page.evaluate("""g=>Array.from({length:1000},(_,i)=>{let c=mercado.casoDePuesto(g,i);return [c.lote,c.clave,c.entero,c.solucion]})""",g)
  for i,(r,k,unidad,sol) in enumerate(casos):
   n,v,gasto,precio=r['produccion'],r['ventas'],r['variable']*r['produccion']+r['fijo'],r['precio']
   assert 0<v<=n
   meta=math.ceil(Decimal(gasto)/precio)
   esperado=[gasto,v*precio,(n-v)*r['variable'],meta,math.ceil(Decimal(gasto)/n),gasto-precio*n][i%6]
   assert unidad==(i%6==3) and k==esperado and k>0 and (not unidad or k<=n),(g,i,r,k,esperado)
   assert (str(k) if unidad else en_soles(k)) in sol,(i,k,sol)
 for w in (320,360,412,768):
  page.set_viewport_size({'width':w,'height':760})
  page.evaluate("mercado.S.size=1.27;mercado.S.theme='noche'")
  button('Simula');button('Reiniciar');button('Guardar plan')
  mover('produccion',50);mover('ventas',50);mover('precio',1500)
  ancho()
  if w==320:
   page.evaluate('scrollTo(0,0)')
   screenshot('puesto-estrecho')
  button('Resuelve');ancho()
 assert not fallos,fallos
 print('Puesto de feria verificado. Cinco grados, 5000 retos, metas, saldo, comparación, pistas y continuidad.')
finally:
 browser.close();p.stop()
