"""Comprueba todas las locuciones de escucha y el orden de los audios de cada dictado."""
from screens import *
import json,sys
sys.path.insert(0,str(ROOT/'tools'))
from catalog import datas
from voz_castellana import armar,INDICE
completo='--completo' in sys.argv
simular='--ensayo' in sys.argv
catalogo,textos=armar(datas())
publicadas=json.loads(INDICE.read_text()) if INDICE.exists() else {}
if completo:
    assert catalogo==publicadas,(len(catalogo),len(publicadas))
if not simular:
    assert publicadas,'Falta el catálogo de voz en castellano'
    codigos={h for datos in publicadas.values() for h in datos['escucha']+datos['dictado']}
    assert codigos=={p.stem for p in (BASE/'escucha').glob('*.ogg')}
    for n in codigos:
        with (BASE/'escucha'/(n+'.ogg')).open('rb')as archivo:
            inicio=archivo.read(65)
            assert inicio.startswith(b'OggS') and b'vorbis' in inicio,n
errores=[]
page.on('pageerror',lambda e:errores.append(str(e)))
def control(ruta):
    js=(BASE/'app.js').read_text()
    i=js.rfind('})();')
    ruta.fulfill(content_type='application/javascript',body=js[:i]+""" window.vozQA={D,S,db,abrirRecurso,mostrar,usarPistas,oracionesDictado,leerEnVozAlta};"""+js[i:])
page.route('**/app.js',control)
page.add_init_script(script="""window.emitido=[];window.Kantu={ritmo:t=>window.ritmo=t,vozCastellana:(serie,texto)=>{emitido.push([serie,texto]);window.onVoice(true)},read:t=>{emitido.push(['equipo',t]);window.onVoice(true)},stop:()=>window.onVoice(false),hasPack:()=>false,night:()=>{}};""")
try:
    openpage(320,764)
    usada=catalogo if simular else publicadas
    def revisar():
        fallos=page.evaluate("""([catalogo,ensayo])=>{
          const {db,oracionesDictado,usarPistas}=vozQA,fallos=[];
          for(const [id,item] of Object.entries(catalogo)){
            const f=db.get(id),t=f.audioText;
            if(ensayo)Object.assign(f,{escuchaLocal:item.escucha,dictadoLocal:item.dictado});
            if(!t||JSON.stringify(f.escuchaLocal)!==JSON.stringify(item.escucha))fallos.push([id,'escucha']);
            if(!f.dictadoLocal||JSON.stringify(f.dictadoLocal)!==JSON.stringify(item.dictado)||f.dictadoLocal.length!==oracionesDictado(t).length)fallos.push([id,'dictado']);
          }
          for(const codigo of [[],['../a'],[null],[undefined],['0123456789abcdef0123','../']]){
            if(usarPistas(codigo))fallos.push(['se aceptó una lista inválida']);
          }
          return fallos;
        }""",[usada,simular])
        assert not fallos,(len(fallos),fallos[:6])
    revisar()
    tema='g03coo01'
    muestra=usada[tema]
    page.evaluate("id=>vozQA.abrirRecurso(id)",tema)
    click('.oral-box .oral-player')
    assert page.evaluate("emitido.at(-1)[0]")==','.join(muestra['escucha'])
    button('Detener')
    click('.oral-box .dictar')
    button('Pausada')
    button('Escuchar audio')
    assert page.evaluate("ritmo")==75
    assert page.evaluate("emitido.at(-1)")==[muestra['dictado'][0],textos[muestra['dictado'][0]]]
    button('Detener')
    page.locator('#entrada-dictado').fill('palabra de prueba')
    button('Comparar mi dictado')
    button('Escuchar audio')
    assert page.evaluate("emitido.at(-1)[0]")==muestra['dictado'][0]
    button('Detener')
    assert page.evaluate("document.documentElement.scrollWidth<=innerWidth+1")
    page.evaluate("vozQA.mostrar('settings',{})")
    selector=page.get_by_role('group',name='Voz de los dictados en español')
    selector.get_by_role('button',name='Android').click(timeout=2500)
    page.reload();page.wait_for_selector('#nav button')
    revisar()
    page.evaluate("id=>vozQA.abrirRecurso(id)",tema)
    click('.oral-box .oral-player')
    assert page.evaluate('emitido.at(-1)[0]')=='equipo'
    button('Detener')
    page.evaluate("vozQA.mostrar('settings',{})")
    selector.get_by_role('button',name='Kantu').click(timeout=2500)
    page.evaluate("vozQA.leerEnVozAlta('La ficha se puede leer con la voz del equipo.')")
    assert page.evaluate('emitido.at(-1)[0]')=='equipo'
    assert not errores,errores
    print('Voz de práctica en castellano',len(usada),'lecturas y',sum(len(v['dictado']) for v in usada.values()),'dictados.','Ensayo' if simular else 'Audios verificados')
finally:
    browser.close()
    p.stop()
