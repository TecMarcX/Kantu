"""Pruebas de medidas, variaciones, accesibilidad y refuerzo del taller."""
from screens import *
import statistics,math,random
fallos=[]
page.set_default_timeout(5700)
page.on('pageerror',lambda e:fallos.append(str(e)))
def preparar(ruta):
 codigo=(BASE/'app.js').read_text()
 i=codigo.rindex('})();')
 ruta.fulfill(content_type='application/javascript',body=codigo[:i]+"""
 window.datosQA={abrirCurso,abrirRecurso,mostrar,volver,actualizarVista,S,leerListaDeDatos,resumenDeDatos,retoDeDatos,
                 casosDeDatos,actual:()=>vistaActual,tema:aplicarTema};
 """+codigo[i:])
page.route('**/app.js',preparar)
def abrir(z='C',g=9,t='Matemática'):
 page.evaluate("p=>datosQA.abrirCurso(...p)",[z,g,t])
 click("details.projects summary")
 page.get_by_role("button",name='Taller de datos').first.click()
def cabe():
 assert page.evaluate("document.documentElement.scrollWidth<=innerWidth+1"),page.viewport_size
 sobran=page.evaluate("""()=>Array.from(document.querySelectorAll('.taller-datos :is(h1,h2,th,td,button,b,span,output,label)')).filter(a=>a.clientWidth>1&&a.scrollWidth>a.clientWidth+2).map(a=>[a.tagName,a.className,a.innerText,a.clientWidth,a.scrollWidth])""")
 assert not sobran,sobran[:4]
def mover(n):
 page.locator('#datos-deslizar').evaluate("(el,n)=>{el.value=n;el.dispatchEvent(new Event('input',{bubbles:true}))}",n)
def valores():
 return page.locator(".datos-centro b").all_inner_texts()
def enviar(t):
 page.fill('#datos-entrada',t)
 click('#datos-corregir')
def texto(k):
 return page.locator(k).inner_text()
def probar_calculos():
 rng=random.Random(101)
 listas=[[1,1],[4,4,5,5],[1,1,1,2,2,2,3],[-99999.99,99999.99],[-1.01,-1.0],[99999.98,99999.99]]
 for n in range(300):
  listas.append([rng.randint(-9999999,9999999)/100 if n%2 else rng.randint(-5,5) for _ in range(rng.randint(2,30))])
 calculos=page.evaluate("listas=>listas.map(d=>datosQA.resumenDeDatos(d))",listas)
 for lista,d in zip(listas,calculos):
  orden=sorted(lista)
  m=len(lista)//2
  assert orden==d['orden']
  assert d['modas']==([] if len(set(orden))==len(orden) else statistics.multimode(orden))
  for dato,obj in [('inferior',statistics.median(orden[:m])),('superior',statistics.median(orden[-m:])),
                   ('mediana',statistics.median(lista)),('media',statistics.mean(lista)),
                   ('rango',max(lista)-min(lista)),('suma',sum(lista)),
                   ('muestral',statistics.stdev(lista)),('poblacional',statistics.pstdev(lista))]:
   assert math.isclose(d[dato],obj,abs_tol=1e-9),(lista,dato,d[dato],obj)
 retos=page.evaluate("""()=>[true,false].map(a=>Array.from({length:240},(_,i)=>datosQA.retoDeDatos(i,a)))""")
 for ejercicios,tipos in zip(retos,[8,5]):
  for i,r in enumerate(ejercicios):
   t=r['tipo']
   assert t==i%tipos
   datos=r['datos']
   assert min(datos)>=0 and r['pista'] and r['razon']
   orden=sorted(datos)
   if t==0: clave=statistics.mean(datos)
   if t==1: clave=statistics.median(datos)
   if t==2: clave=max(datos)-min(datos)
   if t==3: clave=statistics.mode(datos)
   if t==4: clave=int(r['pregunta'].split('sube ')[1].split()[0])/5
   if t==5: clave=statistics.median(orden[4:])-statistics.median(orden[:3])
   if t==6: clave=sum(n<=int(r['pregunta'].split(' a ')[-1].split()[0]) for n in datos)*100/len(datos)
   if t==7: clave=statistics.pvariance(datos)
   assert math.isclose(clave,r['clave'],abs_tol=1e-10),(i,t,r)
  assert len(set(r['clave'] for r in ejercicios if r['tipo']==0))>10
 print('Verificados',len(listas),'conjuntos y',sum(map(len,retos)),'ejercicios',flush=True)
def reto():
 return page.evaluate('datosQA.actual().turno.reto')
def progreso():
 return page.evaluate('datosQA.S.retosDatos.g9')
def probar_retos():
 button('Resolver retos')
 screenshot('datos-pregunta')
 inicial=reto()
 assert inicial['tipo']==0 and inicial['clave']==4
 enviar('cinco')
 assert 'Escribe' in texto('#datos-respuesta') and not progreso().get('fallos')
 enviar('4/0')
 assert 'Escribe' in texto('#datos-respuesta')
 enviar('0')
 assert progreso()['fallos']==1
 screenshot('datos-ayuda')
 enviar('1')
 click('.datos-reto summary')
 assert inicial['razon'] in texto('.datos-reto')
 button('Explorar')
 button('Resolver retos')
 assert reto()==inicial and progreso()['fallos']==2
 enviar('8/2')
 assert progreso()==dict(resueltos=1,directos=0,refuerzo=0,siguiente=1),progreso()
 click('[data-serie=siguiente]')
 assert reto()['tipo']==0 and reto()['datos']!=inicial['datos']
 button('Pista')
 segundo=reto()
 openpage()
 abrir()
 button('Resolver retos')
 assert reto()==segundo and progreso()['ayuda']
 enviar(str(segundo['clave']))
 assert progreso()==dict(resueltos=2,directos=0,refuerzo=-1,siguiente=1)
 for i in range(1,10):
  click('[data-serie=siguiente]')
  r=reto()
  assert r['tipo']==i%8
  page.fill('#datos-entrada',str(r['clave']).replace('.',','))
  page.press('#datos-entrada','Enter')
  assert progreso()['directos']==i and progreso()['resueltos']==i+2
  assert r['razon'] in texto('.datos-reto')
  cabe()
 assert '27182,81' not in page.evaluate('JSON.stringify(localStorage)')
def probar_exploracion():
 screenshot('datos-grafico')
 assert valores()==['20','18']
 mover(21)
 assert valores()==['17','18'] and 'baja 3. La mediana se mantiene' in texto('#datos-cambio')
 page.select_option('#datos-indice','0')
 mover(19)
 assert valores()==['18','18']
 click('#datos-reiniciar')
 assert valores()==['20','18']
 page.select_option('#datos-ejemplo','espera')
 assert valores()==['7','5,5']
 mover(33)
 assert valores()==['10','5,5'] and 'sube 3' in texto('#datos-cambio')
 for t in ['1',' ','1;',';1;2','1; ;2','1 2c','1,1 2.345','NaN 1','3 100000','1,2,3','0 '*31]:
  page.fill('#datos-lista',t)
  assert page.is_visible('#datos-aviso') and not page.is_visible('#datos-muestra'),t
 for t in ['1,5  -2  3,5','1.5 ; −2; 3.5','1,5\n-2\n3.5']:
  page.fill('#datos-lista',t)
  assert valores()==['1','1,5'],t
 click('#datos-resumen details summary')
 click('.datos-dispersion summary')
 assert texto('.datos-tabla tbody tr:last-child td:last-child')=='3'
 page.fill('#datos-lista','-99999,99 99999,99')
 mover(99999.98)
 assert valores()==['≈ −0,01','−0,005'],valores()
 for ancho in (320,390,700,860):
  page.set_viewport_size(dict(width=ancho,height=810))
  page.evaluate("()=>{datosQA.S.size=1.25;datosQA.S.theme='noche';datosQA.actualizarVista()}")
  for valoreslista in ['-99999,99 '*30,'-99999,99 99999,99 0,01 0 0,02','1 2 3 4']:
   page.fill('#datos-lista',valoreslista)
   if not page.is_visible('.datos-tabla'):click('#datos-resumen details summary')
   if not page.is_visible('.datos-dispersion p'):click('.datos-dispersion summary')
   assert page.locator('.datos-puntos circle').count()==len(valoreslista.split())
   cabe()
  if ancho==320:screenshot('datos-noche')
 page.set_viewport_size(dict(width=390,height=844))
 page.evaluate("()=>{datosQA.S.size=1;datosQA.S.theme='dia';datosQA.actualizarVista()}")
 page.fill('#datos-lista','27182,81 31415,92')
try:
 openpage()
 probar_calculos()
 abrir()
 probar_exploracion()
 probar_retos()
 abrir('C',5)
 assert not page.locator('.datos-dispersion').count()
 abrir('U',0,'Estadística descriptiva')
 assert page.locator('.datos-dispersion').count()
 page.evaluate("datosQA.mostrar('bank',{zone:'A',subject:'Aritmética'})")
 page.get_by_role('button',name='Taller de datos').first.click()
 button('Resolver retos')
 assert page.evaluate('datosQA.S.retosDatos.A.resueltos')==0 and progreso()['resueltos']==11
 assert not fallos,fallos
 print('Taller de datos verificado en Colegio, Admisión y Universidad. Se conservaron las pistas y los aciertos por separado.')
finally:
 browser.close()
 p.stop()
