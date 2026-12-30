"""Compara la lectura en voz alta, la transcripción móvil y los PDF."""
from screens import *
import json,pymupdf,re
errors=[]
page.on('pageerror',lambda e:errors.append(str(e)))
def expose(route):
 js=(BASE/'app.js').read_text()
 route.fulfill(content_type='application/javascript',body=js[:js.rfind('})();')]+"""
   window.KQ={show:mostrar,openItem:abrirRecurso,S,openCourse:abrirCurso,start(){esAndroid=true;window.Kantu={read:text=>{window.justRead=text;window.onVoice(true)},stop:()=>window.onVoice(false)}}};
   """+js[js.rfind('})();'):])
page.route('**/app.js',expose)
try:
 a=[d for d in json.loads((ROOT/'content/peru/ampliacion.json').read_text()) if d.get('audioText')]
 assert a
 def clean(t):return re.sub(r'\s+','',t).lower()
 for d in a:
  with pymupdf.open(BASE/'fichas'/(d['id']+'.pdf')) as f:
   assert clean(d['audioText']) in clean(f[1].get_text()),d['id']
 openpage(340,770)
 page.evaluate("KQ.openItem('g03coo01')")
 click('.oral-box summary')
 page.evaluate('KQ.start()')
 button('Escuchar audio')
 assert page.evaluate('window.justRead')==page.locator('.oral-box details p').text_content()
 assert page.evaluate("document.documentElement.scrollWidth<=innerWidth+1")
 click('.oral-player')
 screenshot('oral')
 assert not errors,errors
 print(len(a),'audios de estudio con texto completo en segunda página PDF. Botones y transcripción probados.')
finally:browser.close();p.stop()
