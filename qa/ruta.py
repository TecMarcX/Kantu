"""Verifica la secuencia de instrucciones y la llegada con y sin paradas."""
from screens import *
fallos=[]
page.on('pageerror',lambda error:fallos.append(str(error)))
def acceso(ruta):
 texto=(BASE/'app.js').read_text()
 i=texto.rfind('})();')
 ruta.fulfill(content_type='application/javascript',body=texto[:i]+""" window.caminata={openCourse:abrirCurso,show:mostrar,get mapa(){return vistaActual.mapa},S,crearRuta,resolverRuta,vecinoRuta}; """+texto[i:])
page.route('**/app.js',acceso)
def abrir():
 page.evaluate("caminata.openCourse('C',5,'Competencias transversales')")
 click('details.projects summary')
 page.get_by_role('button',name='La ruta del chasqui',exact=False).first.click(timeout=4000)
def validacion():
 assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
 assert page.evaluate("Array.from(document.querySelectorAll('.ch-celda')).every(e=>e.offsetWidth>34&&e.offsetHeight>30)")
def paso(n):
 button('Añadir hacia '+['arriba','derecha','abajo','izquierda'][n])
def repeticiones(n):
 for i in range(1,n):button('Repetir la siguiente flecha. Ahora '+str(i))
def secuencia():
 m=page.evaluate("()=>{let m=caminata.mapa;return caminata.resolverRuta(m,m.inicio,m.carta===-1)}")
 while m:
  d=m[0];veces=0
  while m and m[0]==d and veces<4:
   m.pop(0);veces+=1
  repeticiones(veces);paso(d)
try:
 openpage(390,844)
 abrir();validacion()
 screenshot('chasqui')
 button('Pista')
 assert 'posición actual' in page.locator('.ch-aviso').inner_text()
 paso(3);button('Paso')
 assert 'sale del plano' in page.locator('.ch-aviso').inner_text()
 click('.ch-bloque')
 assert page.evaluate("caminata.mapa.programa[0].dir===0")
 button('Deshacer último bloque')
 paso(1);paso(0);paso(1)
 for _ in range(3):button('Paso')
 assert 'cerro' in page.locator('.ch-aviso').inner_text()
 screenshot('chasqui-error')
 button('Borrar ruta')
 repeticiones(4);paso(1);repeticiones(2);paso(0)
 screenshot('chasqui-programa')
 button('Ejecutar');button('Pausar')
 assert page.evaluate("caminata.mapa.estado==='pausa'")
 button('Continuar')
 page.wait_for_selector('.ch-aviso.ok',timeout=6500)
 assert page.evaluate("caminata.S.rutas[5]")=={'nivel':1,'cortas':1,'solo':0}
 screenshot('chasqui-llegada')
 button('Siguiente ruta')
 for i in range(2):
  secuencia()
  n=page.evaluate('caminata.mapa.minimo')
  for _ in range(n):button('Paso')
  assert page.locator('.ch-aviso.ok').count()
  button('Siguiente ruta')
 assert page.evaluate('caminata.mapa.carta')>=0
 screenshot('chasqui-mensaje')
 secuencia()
 for _ in range(page.evaluate('caminata.mapa.minimo')):button('Paso')
 assert page.locator('.ch-aviso.ok').count()
 page.reload()
 page.wait_for_selector('button[data-course]')
 abrir()
 assert page.evaluate('caminata.mapa.nivel')==4
 for ancho in (320,360,390,418,680):
  page.set_viewport_size({'width':ancho,'height':785})
  for g in (1,5,11):
   page.evaluate("g=>{caminata.S.rutas[g]={nivel:10,cortas:0,solo:0};caminata.show('chasqui',{grade:g,zone:'C'},true)}",g);validacion()
 assert page.evaluate("""()=>{for(let g=1;g<=11;g++)for(let i=0;i<500;i++){
   const m=caminata.crearRuta(g,i),pasos=caminata.resolverRuta(m,m.inicio,m.carta===-1);
   if(!pasos||pasos.length!==m.minimo||m.minimo>21)return false;
   let pos=m.inicio,tiene=m.carta===-1;
   for(const dir of pasos){
    pos=caminata.vecinoRuta(m,pos,dir);
    if(pos<0||m.bloqueos.includes(pos))return false;
    if(pos===m.carta)tiene=true;
   }
   if(pos!==m.fin||!tiene)return false;
 }return true}""")
 assert not fallos,fallos
 print('5 500 mapas con solución. Probados movimientos, obstáculos, pausa, repeticiones, mensaje, avance persistente y cinco anchos.')
finally:browser.close();p.stop()
