"""Voz incluida, preferencia del usuario, reproducción y acceso de respaldo."""
from screens import *
import json,sys
sys.path.insert(0,str(ROOT/'tools'))
from locuciones import indice, entradas
catalogo=json.loads((BASE/'data.js').read_text().removeprefix('window.KD=').rstrip(';\n '))
audios=catalogo['locuciones']
assert audios==indice(catalogo) and len(audios)>1500
if '--completo' in sys.argv:assert set(audios)==set(entradas(catalogo))
for llave in audios.values():
 with (BASE/'voces'/(llave+'.ogg')).open('rb')as f:
  inicio=f.read(64)
  assert inicio.startswith(b'OggS')and b'vorbis'in inicio
fallos=[]
page.on('pageerror',lambda e:fallos.append(str(e)))
def agregar(ruta):
 js=(BASE/'app.js').read_text()
 posicion=js.rfind('})();')
 ruta.fulfill(content_type='application/javascript',body=js[:posicion]+""" window.verVoz={D,S,abrirRecurso,mostrar,pronunciarIngles}; """+js[posicion:])
page.route('**/app.js',agregar)
page.add_init_script(script="""window.oido=[];window.Kantu={ritmo:t=>window.ritmo=t,fraseEnIngles:(n,t)=>{oido.push([n,t]);onVoice(true)},english:t=>{oido.push(['sistema',t]);onVoice(true)},read:t=>oido.push(['es',t]),stop:()=>onVoice(false),night:()=>{},hasPack:()=>false};""")
try:
 openpage(320,740)
 page.evaluate("verVoz.abrirRecurso('g07ino03')")
 click('.phrase-player .list-row')
 primero=page.evaluate("verVoz.D.phrases.g07ino03[0]")
 assert page.evaluate("oido.at(-1)")==[audios[primero],primero]
 click('.phrase-player .dictar')
 button('Rápida');button('Escuchar audio')
 assert page.evaluate("ritmo")==125 and page.evaluate("oido.at(-1)")==[audios[primero],primero]
 button('Detener')
 page.evaluate("verVoz.mostrar('settings',{})")
 voz=page.get_by_role('group',name='Voz de Inglés')
 voz.get_by_role('button',name='Android').click(timeout=3000)
 assert page.evaluate("verVoz.S.vozIngles==='equipo'")
 page.reload();page.wait_for_selector('#nav button')
 page.evaluate("verVoz.abrirRecurso('g07ino03')")
 click('.phrase-player .list-row')
 assert page.evaluate("oido.at(-1)")==['sistema',primero]
 page.evaluate("verVoz.mostrar('settings',{})")
 voz.get_by_role('button',name='Kantu').click(timeout=3000)
 page.evaluate("verVoz.mostrar('words',{group:0,zone:'C'})")
 button('Pronunciar')
 n,t=page.evaluate("oido.at(-1)")
 assert audios[t]==n
 page.evaluate("verVoz.pronunciarIngles('Ejemplo técnico sin archivo local')")
 assert page.evaluate("oido.at(-1)[0]")== 'sistema'
 assert not fallos,fallos
 print('Voz incluida de Inglés. Archivos comprobados',len(audios),'frases y vocabulario',len(entradas(catalogo)))
finally:browser.close();p.stop()
