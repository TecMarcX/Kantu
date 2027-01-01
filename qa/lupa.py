from screens import *
errors=[]
page.on('pageerror',lambda e:errors.append(str(e)))
page.on('response',lambda r:errors.append(str(r.url)) if r.status>=400 else None)
def expose(route):
 script=(BASE/'app.js').read_text()
 i=script.rfind('})();')
 route.fulfill(content_type='application/javascript',body=script[:i]+""" window.KQ={show:mostrar,db,openItem:abrirRecurso,atlasPairs:paresAtlas,comparisonPartner:parejaDeFoto,S}; """+script[i:])
page.route('**/app.js',expose)
def load():
 page.wait_for_function("""()=>[...document.querySelectorAll('.lens-window img')].every(img=>img.naturalWidth&&img.style.width.endsWith('px'))""",timeout=4500)
def level(which=0):return page.locator('.lens-scale').nth(which).text_content()
def fit():
 assert page.evaluate("document.documentElement.scrollWidth<=innerWidth+1"),page.viewport_size
 assert page.evaluate("""[...document.querySelectorAll('.lens-toolbar')].every(d=>d.scrollWidth<=d.clientWidth+1)""")
try:
 openpage(374,816)
 page.evaluate("KQ.openItem('p211')")
 click('.atlas-main');load();fit()
 assert level()=='100 %'
 button('Ampliar imagen');assert level()=='160 %'
 button('Ajustar imagen')
 port=page.locator('#large-atlas')
 cdp=page.context.new_cdp_session(page)
 rect=port.bounding_box()
 def dispatch(kind,dist):
  points=[] if not dist else [dict(x=rect['x']+rect['width']/2+j*dist,y=rect['y']+rect['height']/2,id=idx+1)for idx,j in enumerate([-1,1])]
  cdp.send('Input.dispatchTouchEvent',{'type':kind,'touchPoints':points})
 dispatch('touchStart',36)
 for step in (40,48,56,60,72):dispatch('touchMove',step)
 dispatch('touchEnd',0);assert 193<=int(level().split()[0])<=207,level()
 button('Ajustar imagen')
 port.dblclick();assert level()=='250 %',level()
 port.press('ArrowRight')
 screenshot('atlas-zoom')
 button('Cerrar')
 page.get_by_role('button',name='Comparar dos imágenes',exact=False).first.click(timeout=4000)
 load();fit()
 assert page.locator('#compare-B').input_value()=='p212'
 screenshot('atlas-comparar')
 button('Ampliar imagen A');assert level()=='160 %'and level(1)=='100 %'
 for _ in range(3):button('Ampliar imagen A')
 assert level()=='600 %';button('Reducir imagen A');assert level()=='375 %'
 button('Ajustar imagen A')
 page.locator('#compare-B').select_option('p218');load()
 assert page.locator('#compare-B').input_value()=='p218'
 button('Ficha y créditos de Una reconstrucción del Señor de Sipán')
 assert page.locator('.title').first.inner_text()=='Una reconstrucción del Señor de Sipán'
 assert page.evaluate("KQ.atlasPairs.length>=120&&Array.from(KQ.atlasPairs).every(p=>Array.isArray(p)&&p.length===3&&p[0]!==p[1]&&KQ.db.has(p[0])&&KQ.db.has(p[1]))")
 parejas=page.evaluate("KQ.atlasPairs")
 assert len({tuple(sorted((a,b)))for a,b,_ in parejas})==len(parejas)
 for foto,otra,pregunta in parejas:
  if max(int(foto[1:]),int(otra[1:]))<1200:continue
  page.evaluate("""([a,b])=>KQ.show('comparePhotos',{id:a,second:b,zone:'C'},true)""",[foto,otra])
  load();fit()
  assert pregunta in page.locator('body').inner_text(),foto
  assert page.locator('#compare-A').input_value()==foto
  assert page.locator('#compare-B').input_value()==otra
  if foto=='p1206':screenshot('puertas-antiguas')
  if foto=='p1212':screenshot('acropolis')
  if foto=='p1728':screenshot('comunidades')
  if foto=='p1706':screenshot('dos-pinturas')
 print('Comparaciones guiadas',len(parejas))
 for width,height in ((320,720),(420,770),(680,452),(865,655)):
  page.set_viewport_size(dict(width=width,height=height))
  page.evaluate("""()=>{KQ.S.size=1.16;KQ.show('comparePhotos',{id:'p296',second:'p257',zone:'C'},true)}""")
  load();fit()
  button('Ampliar imagen B');assert level(1)=='160 %'
 assert not errors,errors
 print('Fotos con ampliación y paneo. Comparación en ambos sentidos con cambio de ficha y cinco tamaños verificados.')
finally:browser.close();p.stop()
