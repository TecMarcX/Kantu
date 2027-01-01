"""Navegación, lupa y retorno desde los pares que se estudian en una misma clase."""
from screens import *
errores=[]
page.on('pageerror',lambda e:errores.append(str(e)))
page.on('response',lambda r:errores.append(r.url) if r.status>=400 else None)

def exponer(ruta):
    texto=(BASE/'app.js').read_text()
    pos=texto.rfind('})();')
    ruta.fulfill(content_type='application/javascript',body=texto[:pos]+"""
      window.visor={mostrar,db,abrirRecurso,paresAtlas,fotoAfin,comparacionDelTema,S};
    """+texto[pos:])

page.route('**/app.js',exponer)
try:
    openpage()
    pares=page.evaluate("""()=>{
      const seleccion={};
      for(const d of visor.db.values()){
        if(d.kind!=='school'||!d.seeAlso?.length||!d.photo)continue;
        const segunda=d.seeAlso.find(id=>id!==d.photo&&visor.db.get(id)?.kind==='photos'&&visor.fotoAfin(d.photo,id));
        if(!!segunda!==!!visor.comparacionDelTema(d))throw Error(d.id);
        if(segunda)seleccion[d.id]=[d.photo,segunda,visor.fotoAfin(d.photo,segunda)[2]];
      }
      return seleccion;
    }""")
    assert pares['g10ara01'][:2]==['p2705','p2706']
    assert pares['g10ara37'][:2]==['p296','p2676']
    for i,(ancho,alto,tema) in enumerate([(364,794,'g10ara01'),(320,674,'g10ara06'),(411,870,'g10arv13'),(812,475,'g10ara37'),(690,812,'g10ara53')]):
        page.set_viewport_size(dict(width=ancho,height=alto))
        page.evaluate("""([id,tamano])=>{visor.S.size=tamano;visor.mostrar('lesson',{id,zone:'C'},true)}""",[tema,1.16 if i%2 else 1])
        page.wait_for_function("""()=>document.querySelectorAll('.comparar-tema img').length===2&&[...document.querySelectorAll('.comparar-tema img')].every(i=>i.naturalWidth&&i.alt.length>1)""",timeout=4500)
        assert page.evaluate("""()=>document.documentElement.scrollWidth<=innerWidth+1&&document.querySelector('.comparar-tema').scrollWidth<=document.querySelector('.comparar-tema').clientWidth+1""")
        if not i:screenshot('arte-comparar-tema')
        titulo=page.locator('h1.title').first.inner_text()
        click('.comparar-tema')
        page.wait_for_function("""()=>document.querySelectorAll('.lens-window img').length===2&&[...document.querySelectorAll('.lens-window img')].every(img=>img.naturalWidth&&img.style.width.endsWith('px'))""",timeout=4500)
        a,b,pregunta=pares[tema]
        assert page.locator('#compare-A').input_value()==a
        assert page.locator('#compare-B').input_value()==b
        assert pregunta in page.locator('body').inner_text()
        if not i:screenshot('arte-pancho-fierro')
        button('Ampliar imagen A')
        assert page.locator('.lens-scale').all_text_contents()==['160 %','100 %']
        button('Volver')
        assert page.locator('h1.title').first.inner_text()==titulo
    assert not errores,errores
    print('Temas con comparación guiada',len(pares),'Comprobados cinco anchos, zoom y regreso a la lección.')
finally:
    browser.close()
    p.stop()
