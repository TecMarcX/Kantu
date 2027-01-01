"""Ejercita la bandeja abierta y las fronteras del clasificador, sin acceso a la red."""
from screens import *
errores=[]
page.on('pageerror',lambda e:errores.append(str(e)))
page.on('response',lambda r:errores.append(r.url) if r.status>=400 else None)

def prueba(ruta):
    guion=(BASE/'app.js').read_text()
    i=guion.rfind('})();')
    ruta.fulfill(content_type='application/javascript',body=guion[:i]+"""
    window.protoQA={mostrar,medidasPrototipo,planoBandeja,datosSensor,D,volver,S,vista:()=>vistaActual};
    """+guion[i:])

page.route('**/app.js',prueba)
def ancho():
    assert page.evaluate("document.documentElement.scrollWidth<=innerWidth+1")
def texto():
    return page.locator('.pr-resultado').inner_text()
try:
    openpage(390,844)
    casos=page.evaluate(r"""()=>{
      const {medidasPrototipo,planoBandeja,datosSensor}=protoQA;
      let n=0;
      for(let largo=8;largo<=17;largo++)for(let ancho=6;ancho<=12;ancho++)
      for(let alto=3;alto<=8;alto++)for(let espesor=1;espesor<=2;espesor++){
        const b={largo,ancho,alto,espesor},m=medidasPrototipo(b);
        const base=largo*ancho,material=base*espesor+(alto-espesor)*(2*largo*espesor+2*(ancho-2*espesor)*espesor);
        if(m.volumen!==base*alto-material||m.limite!==(largo-2*espesor)*10||m.volumen<=0)throw Error(JSON.stringify(b));
        for(let vista of ['modelo','planta','frente']){
          const svg=planoBandeja({...b,vista});
          if(!svg.includes('role="img"')||/NaN|Infinity|undefined/.test(svg))throw Error(svg);
          for(const [,x,y] of svg.matchAll(/(\d+\.\d{2}),(\d+\.\d{2})/g)){
            if(+x<1||+x>339||+y<1||+y>187)throw Error(svg);
          }
        }
        for(const incluir of [true,false]){
          const r=datosSensor(m.limite,{tope:m.limite,incluir});
          const destinos=['Bandeja',incluir?'Bandeja':'Otra caja','Otra caja','Revisar'];
          if(r.some((c,i)=>c.resultado!==destinos[i]||c.esperado!==['Bandeja','Bandeja','Otra caja','Revisar'][i]))throw Error(JSON.stringify(r));
        }
        n++;
      }
      return n;
    }""")
    assert casos==840
    clave=page.evaluate("""()=>protoQA.D.college.find(d=>d.subject==='Diseño arquitectónico'&&d.title.includes('planta')).id""")
    page.evaluate("id=>protoQA.mostrar('lesson',{zone:'U',id})",clave)
    page.get_by_text('Taller de prototipos',exact=True).first.click(timeout=4000)
    assert '240 cm³' in texto()
    screenshot('bandeja-3d')
    button('Planta')
    assert 'planta' in page.locator('.pr-figura svg').get_attribute('aria-label')
    button('Frente')
    assert page.locator('.pr-figura polyline').count()==1
    button('3D')
    click('#pr-guardar')
    click('#pr-espesor-mas')
    assert '96 cm³' in texto() and '144 cm³ menos' in texto()
    assert page.locator('#pr-espesor-mas').is_disabled()
    button('Probar el sensor')
    button('Paso a paso')
    assert page.locator('tbody td').first.inner_text()=='Bandeja'
    button('Probar todo')
    assert page.locator('.pr-error').count()==1
    for _ in range(2):
        click('#pr-tope-menos')
    button('Probar todo')
    assert page.locator('.pr-error th').inner_text()=='80 mm'
    button('Menor o igual')
    button('Probar todo')
    assert not page.locator('.pr-error').count()
    assert 'cuatro decisiones' in page.locator('.pr-pruebas p').inner_text()
    screenshot('bandeja-sensor')
    for w in (320,390,720):
        page.set_viewport_size({'width':w,'height':780})
        for tam in (1.0,1.3):
            page.evaluate('v=>protoQA.S.size=v',tam)
            button('Bandeja 3D')
            ancho()
            button('Clasificador')
            ancho()
    click('#pr-reinicio')
    assert '100 mm' in texto()
    page.evaluate('()=>{protoQA.S.size=1;protoQA.volver()}')
    assert page.evaluate('protoQA.vista().id')==clave
    if page.evaluate("protoQA.D.school.some(x=>x.id==='g11trd13')"):
        page.evaluate("protoQA.mostrar('lesson',{zone:'C',id:'g11trd13'})")
        page.get_by_text('Taller de prototipos',exact=True).first.click(timeout=4000)
        assert page.locator('.pr-pruebas').count()
        ancho()
    assert not errores,errores
    print(casos,'modelos, tres vistas, comparación, cuatro entradas de sensor y navegación verificadas.')
finally:
    browser.close()
    p.stop()
