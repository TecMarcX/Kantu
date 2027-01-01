"""Contrasta las filas del ejemplar del INS, las dos porciones y la práctica desde la interfaz."""
from screens import *
import json,re
from decimal import Decimal
filas=json.loads((ROOT/'content/peru/composicion.json').read_text())
fallos=[]
page.set_default_timeout(4800)
page.on('pageerror',lambda e:fallos.append(str(e)))
def preparar(ruta):
 codigo=(BASE/'app.js').read_text()
 i=codigo.rindex('})();')
 ruta.fulfill(content_type='application/javascript',body=codigo[:i]+"""
 window.insQA={abrirCurso,abrirRecurso,mostrar,volver,actualizarVista,S,casoINS,baseINS,
  paginaINS,porcionINS,masaINS,valorINS,actual:()=>vistaActual,notaINS,mismoNumero};
 """+codigo[i:])
page.route('**/app.js',preparar)

def cabe():
 assert page.evaluate("document.documentElement.scrollWidth<=innerWidth+1"),page.viewport_size
 sobran=page.evaluate("""()=>Array.from(document.querySelectorAll('.ins button,.ins strong,.ins-id,.ins-valor,.ins label,.ins-buscar button'))
 .filter(a=>a.clientWidth>2&&a.scrollWidth>a.clientWidth+1).map(a=>[a.className,a.innerText.slice(0,38),a.clientWidth,a.scrollWidth])""")
 assert not sobran,sobran[:6]

def abrir():
 button('Biblioteca')
 page.get_by_role('button',name='Alimentos del Perú').first.click()
 page.wait_for_selector('.ins-tarjetas')

def datos(campo):
 return page.locator(f'[data-columna="{campo}"] .ins-valor').all_inner_texts()

try:
 openpage()
 abrir()
 screenshot('ins-comparar')
 cabe()
 assert datos(3)==['2,8 g','5,2 g'],datos(3)
 assert datos(7)==['Sin dato','10,4 g'],datos(7)
 page.fill('#ins-masa0','150')
 page.fill('#ins-masa1','50')
 assert datos(3)==['4,2 g','2,6 g'],datos(3)
 click('[data-columna="3"]')
 screenshot('ins-calculo')
 assert '1,6 g más' in page.inner_text('.ins-calculo')
 page.evaluate("insQA.volver()")
 click('.ins-elige')
 page.fill('.search-input','canihua')
 screenshot('ins-buscar')
 cabe()
 assert page.locator('.ins-alimento').count()>3
 page.fill('.search-input','SE1')
 click('.ins-alimento')
 assert 'Aguadito de pollo' in page.inner_text('.ins-elige >> nth=0')
 button('Resolver retos')
 screenshot('ins-reto')
 cabe()
 assert page.evaluate("insQA.baseINS().filas.length")==len(filas)==2228
 assert page.evaluate("insQA.baseINS().porClave.size")==2228
 assert page.evaluate("insQA.baseINS().filas.every(d=>!insQA.notaINS(d).includes('undefined')&&d.valores.length===22)")
 for texto in ['','5,00','-2','1e3','5000,1','0','sin dato','NaN','1,5.7','10 kg','/']:
  assert page.evaluate("s=>insQA.masaINS(s)",texto) is None
 resultados=page.evaluate("""()=>insQA.baseINS().filas.map(d=>[d.codigo,d.pagina,d.estrato,d.valores.map(n=>insQA.valorINS(insQA.porcionINS(n,136.7)))])""")
 for real,original in zip(resultados,filas):
  assert real[:3]==[original[0],original[1],original[3]]
  for n,m in zip(real[-1],original[4:]):
   if m is None:assert n=='Sin dato'
   else:assert Decimal(n.replace(',','.'))==Decimal(str(m))*Decimal('1.367'),(original[0],m,n)
 def enviar(texto):
  page.fill('#ins-entrada',texto)
  click('#ins-corregir')
 enviar('0/0')
 assert 'solo el valor' in page.inner_text('#ins-respuesta')
 enviar('0')
 assert page.evaluate('insQA.actual().turnoINS.fallos')==1
 enviar('12')
 assert page.locator('details summary').count()
 enviar('28/5')
 assert 'con apoyo' in page.inner_text('#ins-respuesta')
 click('#ins-siguiente')
 assert page.evaluate('insQA.actual().turnoINS.refuerzo')
 assert 'Quinua cocida' not in page.inner_text('.ins-datos')
 enviar(page.evaluate('insQA.actual().turnoINS.reto.clave').replace(',','.'))
 assert 'primer intento' in page.inner_text('#ins-respuesta')
 click('#ins-siguiente')
 click('#ins-pista')
 assert page.locator('.datos-razon').count()
 enviar(page.evaluate('insQA.actual().turnoINS.reto.clave'))
 assert page.evaluate("Object.values(insQA.S.retosINS)[0].directos")==1
 # Cubrir 12 pares, seis tipos y cantidades variables con aritmética decimal independiente.
 preparados=page.evaluate("""()=>[false,true].flatMap(nivel=>Array.from({length:nivel?576:192},(_,i)=>{
  const r=insQA.casoINS(i,nivel);
  if(/NaN|undefined|null/.test(r.razon+r.pregunta)||!insQA.mismoNumero(r.clave,r.clave))throw Error(r.titulo);
  return [r.tipo,r.masas,r.clave,r.filas.map(d=>d.valores[r.campo])];
 }))""")
 for tipo,(x,y),clave,muestra in preparados:
  a,b=(list(map(lambda q:Decimal(str(q)),muestra))+[0])[:2]
  calculo=[a*x/100,abs(a-b),(a*x+b*y)/100,a/1000,x,(a+3*b)/4][tipo]
  assert Decimal(clave.replace(',','.'))==calculo,(tipo,x,y,clave,muestra,calculo)
 button('Comparar')
 page.fill('#ins-masa1','-1')
 assert page.locator('.ins-error').count() and not page.locator('.ins-fila').count()
 page.get_by_role('button',name='Ambas porciones de 150 gramos').click()
 assert page.input_value('#ins-masa0')==page.input_value('#ins-masa1')=='150'
 click('.ins-elige')
 page.select_option('#ins-grupo','T')
 page.fill('.search-input','pallar')
 assert page.locator('.ins-alimento').count()==5
 page.select_option('#ins-grupo','')
 page.fill('.search-input','A 53')
 click('.ins-alimento')
 assert 'Quinua cocida' in page.locator('.ins-elige').first.inner_text()
 for n,longitud in enumerate([8,9,6,7]):
  page.select_option('#ins-lista',str(n))
  assert page.locator('.ins-fila').count()==longitud
 click('[data-columna="15"]')
 click('.ins-operacion .plain')
 assert 'Página citada 19' in page.inner_text('main')
 assert 'incluido en la aplicación' in page.inner_text('main')
 page.evaluate('insQA.volver()')
 for ancho,alto in [(320,690),(360,800),(430,900),(980,730)]:
  page.set_viewport_size(dict(width=ancho,height=alto))
  page.evaluate("""()=>{const q=insQA; q.S.theme='noche';q.S.size=1.25;
   const a=q.baseINS().filas.slice().sort((u,v)=>v.titulo.length-u.titulo.length);
   const v=q.actual();v.claves=[a[0].clave,a[1].clave];v.gramos=['5000','4999,9'];v.lista=1;q.actualizarVista(0)}""")
  cabe()
  button('Resolver retos')
  cabe()
  button('Comparar')
  if ancho in (320,980):screenshot('ins-ancho'+str(ancho))
 page.evaluate("()=>{insQA.S.theme='dia';insQA.S.size=1;insQA.actualizarVista(0)}")
 page.set_viewport_size(dict(width=390,height=844))
 for z,g,t in [('U',0,'Nutrición humana'),('C',4,'Ciencia y Tecnología'),('C',10,'Educación Física')]:
  page.evaluate("arg=>insQA.abrirCurso(...arg)",[z,g,t])
  click("details.projects summary")
  page.get_by_role('button',name='Alimentos del Perú').first.click()
  cabe()
  assert page.locator('#ins-masa0').count()
 page.evaluate("insQA.abrirRecurso('g10efs14')")
 page.get_by_role('button',name='Alimentos del Perú').first.click()
 assert 'Pallar cocido' in page.locator('.ins-elige').first.inner_text()
 assert datos(3)==['7,7 g','2,8 g']
 for clave,columna,valores in [('u525',2,['79 g','11,5 g']),('u526',5,['27,64 g','18,3 g']),('u527',0,['156 kcal','121 kcal']),
                                ('u528',3,None),('u529',3,['4,2 g','7,7 g']),('u530',20,['97,4 mg','Sin dato']),
                                ('u531',0,['38 kcal','45 kcal']),('u535',20,['347,5 mg','97,4 mg'])]:
  page.evaluate('id=>insQA.abrirRecurso(id)',clave)
  page.get_by_role('button',name='Alimentos del Perú').first.click()
  assert datos(columna) and (valores is None or datos(columna)==valores),(clave,datos(columna))
 assert not fallos,fallos
 print('Alimentos del Perú · 2228 filas, 49016 celdas,',len(preparados),'retos y 4 tamaños verificados.')
finally:
 browser.close()
 p.stop()
