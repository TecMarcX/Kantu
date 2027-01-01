"""Recorre los retratos de los autores y las colecciones incluidas en cada perfil."""
from screens import *
errores=[]
page.on('pageerror',lambda e:errores.append(str(e)))
page.on('response',lambda r:errores.append((r.status,r.url)) if r.status>=400 else None)
page.set_default_timeout(4500)
def exponer(ruta):
    codigo=(BASE/'app.js').read_text()
    i=codigo.rfind('})();')
    ruta.fulfill(content_type='application/javascript',body=codigo[:i]+"""
    window.perfiles={mostrar,abrirRecurso,volver,db,D,retratosDeLecturas,estado:()=>vistaActual};
    """+codigo[i:])
page.route('**/app.js',exponer)
try:
    openpage(390,840)
    page.evaluate("perfiles.mostrar('readings',{zone:'C'})")
    page.locator('.mas-bibliotecas .list-row').filter(has_text='Autores del Perú').click()
    assert page.locator('.galeria-autores .autor-ficha').count()>=14
    page.locator('.galeria-autores img').first.evaluate('img=>img.decode()')
    screenshot('autores')
    page.locator('.search-input').fill('Paco Yunque')
    page.locator('.galeria-autores button').filter(has_text='César Vallejo').first.click()
    page.wait_for_selector('.autor-libros')
    screenshot('autor-vallejo')
    page.locator('.fila-libro').filter(has_text='Paco Yunque').click()
    button('Siguiente')
    page.locator('.relato-autor').click()
    button('Ficha y créditos')
    assert page.locator('.atlas-main').count()==1
    page.locator('.relato-autor').click()
    for i in range(3):
        button('Volver')
    assert page.evaluate("perfiles.estado().id==='lecpaco'")
    assert page.locator('.mini-libro').get_by_text('Parte 2 de',exact=False).count()
    for ancho,alto in [(320,680),(390,844),(800,480)]:
        page.set_viewport_size({'width':ancho,'height':alto})
        resultado=page.evaluate("""async()=>{
          const {D,mostrar,db,retratosDeLecturas}=perfiles;
          let vistas=0,obras=0,fallos=[];
          const ajusta=()=>document.documentElement.scrollWidth<=innerWidth+2;
          mostrar('autores',{zone:'C'},true);
          if(!ajusta())fallos.push('lista');
          for(const [nombre,p]of retratosDeLecturas){
           mostrar('autor',{id:p.id,zone:'C'},true);
           const entrada=document.querySelector('.retrato-atlas img');
           await entrada.decode();
           if(!entrada.naturalWidth||!ajusta())fallos.push(p.id);
           let lista=D.readings.filter(d=>d.author===nombre);
           const filas=Array.from(document.querySelectorAll('.fila-libro'));
           if(filas.length!==lista.length||filas.some((f,i)=>!f.textContent.includes(lista[i].title)))fallos.push([p.id,'obras']);
           vistas++;obras+=filas.length;
          }
          return {vistas,obras,total:D.readings.length,fallos}
        }""")
        assert resultado['total']==resultado['obras'] and not resultado['fallos'],resultado
    print(resultado,errores)
    assert not errores,errores
finally:
    browser.close()
    p.stop()
