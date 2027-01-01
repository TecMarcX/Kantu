"""Prueba de gráficas, accesibilidad y retos del taller de funciones."""
from screens import *

fallos=[]
page.on('pageerror',lambda e:fallos.append(str(e)))
page.set_default_timeout(4500)
def preparar(ruta):
 codigo=(BASE/'app.js').read_text()
 i=codigo.rindex('})();')
 ruta.fulfill(content_type='application/javascript',body=codigo[:i]+"""
 window.fnQA={mostrar,abrirCurso,abrirRecurso,volver,actualizarVista,curvaDelTema,D,S,
  casosDeCurva,opcionesCurva,casoCurva,planoCurva,curvaInicial,valorCurva,mismoNumero,tablaCurva,actual:()=>vistaActual};
 """+codigo[i:])
page.route('**/app.js',preparar)
def cabe():
 problemas=page.evaluate("""()=>[document.documentElement,...document.querySelectorAll('.fn button,.fn label,.fn td,.fn th,.fn output,.fn .fn-formula,.fn input,.fn-plano')]
 .filter(el=>el.clientWidth>2&&el.scrollWidth>el.clientWidth+2)
 .map(el=>[el.className,el.scrollWidth,el.clientWidth,el.innerText.slice(0,60)])""")
 assert not problemas,(page.viewport_size,problemas[:5])
def deslizar(clave,valor):
 page.locator('#fn-'+clave).fill(str(valor))
def abrir(familia='parabola'):
 page.evaluate("f=>fnQA.mostrar('graficador',{grade:11,zone:'C',familia:f},true)",familia)
 page.wait_for_selector('.fn-plano svg')

try:
 openpage()
 page.evaluate("fnQA.abrirCurso('C',10,'Matemática')")
 click('details.projects summary')
 page.get_by_role('button',name='Graficador de funciones').first.click()
 screenshot('funciones-inicio')
 assert page.input_value('#fn-familia')=='parabola'
 cabe()
 resultados=page.evaluate("""()=>{
  let n=0,instancias=new Set(),puntos=0,pruebas=0;
  function exigir(b,c){if(!b)throw new Error(JSON.stringify(c))}
  const {casoCurva,planoCurva,curvaInicial,valorCurva,mismoNumero,tablaCurva}=fnQA;
  for(const familia of ['recta','parabola','potencia','reciproca']){
   for(let i=0;i<360;i++){
    let r=casoCurva(familia,i),{a,h,k,b,x}=r.f;
    let y=({recta:a*x+k,parabola:a*Math.pow(x-h,2)+k,potencia:a*Math.pow(b,x-h)+k,reciproca:a/(x-h)+k})[familia];
    exigir(Number.isFinite(y)&&y===valorCurva(r.f,x)&&Math.abs(y)<=4*r.paso,r);
    exigir(r.pista&&r.razon&&!r.razon.includes('undefined'),r);
    if(r.tipo===2){
     exigir(mismoNumero(String(y).replace('.',','),r.clave)&&mismoNumero(String(4*y)+'/4',r.clave),r);
     exigir(!mismoNumero(y+1,r.clave),r);
    }else{
     const buenas=r.esquema.valores.filter(v=>valorCurva({...r.inicial,[r.campo]:v},x)===y);
     exigir(buenas.length===1&&buenas[0]===r.clave&&r.clave!==r.inicial[r.campo],r);
     exigir(r.esquema.valores.includes(r.inicial[r.campo])&&r.metas[0][1]===y,r);
    }
    instancias.add([familia,r.campo,r.f.a,r.f.h,r.f.k,familia==='potencia'?b:'',x].join(','));
    n++;
   }
   const f=curvaInicial(familia);
   for(let i=-24;i<=24;i++){
    f.x=i/4;let t=tablaCurva(f,null);
    exigir(t.includes('fn-elegido'),[i,t]);
    let grafico=planoCurva(f,1,null,[]);
    exigir(!/NaN|Infinity|undefined/.test(grafico),f);
    if(familia==='reciproca'){
     const principal=grafico.split('fn-principal" d="')[1].split('"')[0];
     exigir(principal.split('M').length===3,principal);
     exigir((valorCurva(f,f.x)===null)===(i===0),f);
    }
    puntos++;
   }
  }
  const temas={};
  for(const d of [...fnQA.D.school,...fnQA.D.college]){
   const f=fnQA.curvaDelTema(d);
   if(f)temas[f]=(temas[f]||0)+1;
  }
  return {n,configuraciones:instancias.size,puntos,temas};
 }""")
 print(resultados,flush=True)
 # Valores de control en el punto inicial, calculados a partir de los casos de cada ficha.
 esperados={
  7:{34:6,35:8,36:[4,4],38:10,39:-6,41:8},
  8:{33:11.5,34:0,36:[8,11],42:4.8,43:4,46:6},
  9:{45:2.25,46:4,47:[12,4],48:[3,-1],49:0,50:-3,51:19,52:5,53:21,54:[5,5]},
  10:{50:-2,51:[-1,15],52:[1,2],53:2,54:8,57:5,58:[9,4.5],59:[4,4]},
  11:{31:6,32:20,37:0,38:[2,2],40:[4,4],41:[9,3],44:[6.5,6.5],49:72,52:80,55:[0,16],57:[160,80],58:19,60:95,66:[1024,1024],72:[16,16]}}
 llaves={f'g{g:02d}mar{n:02d}':r for g,casos in esperados.items() for n,r in casos.items()}
 calculados=page.evaluate("""()=>{
  const res={};
  for(const [id,[f,x,paso,nota,g]]of Object.entries(fnQA.casosDeCurva)){
   const v=fnQA.valorCurva(f,x);
   if(!nota||Math.abs(v)>4*paso)throw new Error(id);
   for(const o of fnQA.opcionesCurva({...f,original:f})){
    if(!o.valores.includes(f[o.campo]))throw new Error(id+' '+o.campo);
   }
   res[id]=g?[v,fnQA.valorCurva(g,x)]:v;
   if(fnQA.D.school.some(d=>d.grade===11)&&!fnQA.D.school.some(d=>d.id===id))throw new Error(id);
  }
  return res;
 }""")
 assert llaves==calculados,{k:v for k,v in llaves.items() if calculados.get(k)!=v}
 print(len(calculados),'gráficas de fichas validadas',flush=True)
 click('#fn-fijar')
 deslizar('k',6)
 assert page.locator('.fn-copia').count()==1
 assert page.inner_text('#fn-k-valor')=='2'
 for w in [320,360,390,768]:
  page.set_viewport_size({'width':w,'height':810})
  for f in ['recta','reciproca','potencia','parabola']:
   page.select_option('#fn-familia',f)
   cabe()
   if f!='recta':deslizar('h',0)
   deslizar('a',0)
   deslizar('k',8)
   deslizar('x',48)
   cabe()
   click('#fn-aleja')
   cabe()
   if w==320 and f=='potencia':screenshot('funciones-estrecho')
   if w==390 and f=='parabola':screenshot('funciones-comparar')
 page.set_viewport_size({'width':390,'height':844})
 page.select_option('#fn-familia','reciproca')
 deslizar('x',24)
 assert 'Sin valor' in page.inner_text('#fn-punto')
 assert page.locator('#fn-dibujo .fn-bola').count()==0
 page.evaluate("fnQA.S.theme='noche';fnQA.actualizarVista(0)")
 screenshot('funciones-excluido')
 click('#fn-inicio')
 page.locator('#fn-dibujo').click(position={'x':100,'y':100})
 assert page.input_value('#fn-x')!='32'
 page.evaluate("fnQA.S.theme='dia';fnQA.actualizarVista(0)")
 abrir()
 button('Resolver retos')
 screenshot('funciones-reto')
 cabe()
 click('#fn-comprobar')
 assert 'rombo' in page.inner_text('#fn-aviso')
 click('#fn-comprobar')
 assert page.get_by_text('Ver el desarrollo').count()
 page.reload(wait_until='load')
 page.wait_for_selector('#nav button')
 abrir()
 button('Resolver retos')
 assert not page.locator('#fn-pista').count()
 assert page.get_by_text('Ver el desarrollo').count()
 for tipo in ['parabola','recta','reciproca','potencia']:
  page.select_option('#fn-familia',tipo)
  for j in range(4 if tipo=='parabola' else 3):
   r=page.evaluate("fnQA.actual().turno.caso")
   if r['tipo']==2:
    click('#fn-comprobar')
    assert 'Escribe' in page.inner_text('#fn-aviso')
    page.fill('#fn-entrada',str(r['clave']).replace('.',','))
    page.press('#fn-entrada','Enter')
   else:
    deslizar(r['campo'],r['esquema']['valores'].index(r['clave']))
    click('#fn-comprobar')
   assert page.locator('#fn-siguiente').count(),r
   if j==0 and tipo=='parabola':
    screenshot('funciones-solucion')
    assert 'con apoyo' in page.inner_text('#fn-aviso')
    assert 'Probar con otros' in page.inner_text('#fn-siguiente')
   cabe()
   click('#fn-siguiente')
   if j==0 and tipo=='parabola':
    assert page.evaluate('fnQA.actual().turno.refuerzo')
    assert page.evaluate('fnQA.actual().turno.caso.tipo')==r['tipo']
    assert page.evaluate('fnQA.actual().turno.caso.f')!=r['f']
   if tipo=='potencia' and j==0:
    page.set_viewport_size({'width':320,'height':780})
    cabe()
 assert page.evaluate('fnQA.S.retosCurva.g11_parabola.directos')==3
 assert page.evaluate('fnQA.S.retosCurva.g11_recta.resueltos')==3
 button('Explorar')
 page.select_option('#fn-familia','recta')
 button('Resolver retos')
 assert page.evaluate('fnQA.actual().turno.caso.f.familia')=='recta'
 assert page.evaluate('fnQA.actual().turno.numero')==3
 for zona,curso in [('U','Matemática básica'),('A','Álgebra')]:
  page.evaluate("""([zone,subject])=>zone==='U'?fnQA.abrirCurso('U',0,subject):fnQA.mostrar('bank',{zone,subject})""",[zona,curso])
  if zona=='U':click('details.projects summary')
  page.get_by_role('button',name='Graficador de funciones').first.click()
  button('Resolver retos')
  assert page.evaluate('fnQA.actual().turno.numero')==0
  cabe()
 page.evaluate("fnQA.abrirRecurso('g10mar58')")
 button('Resuelto')
 page.get_by_role('button',name='Graficador de funciones').first.click()
 assert page.locator('.fn-contexto').count() and 'Pucallpa' in page.inner_text('.fn-contexto')
 assert '4,5' in page.inner_text('#fn-punto')
 page.evaluate('fnQA.S.size=1.3;fnQA.actualizarVista(0)')
 cabe()
 screenshot('funciones-caso')
 page.select_option('#fn-familia','potencia')
 assert not page.locator('.fn-contexto').count()
 click('#fn-inicio')
 assert page.input_value('#fn-familia')=='parabola'
 assert 'Pucallpa' in page.inner_text('.fn-contexto')
 assert not fallos,fallos[:3]
 print('Graficador comprobado en cuatro anchos. Punto móvil, comparación, guardado y 13 retos.')
finally:
 browser.close()
 p.stop()
