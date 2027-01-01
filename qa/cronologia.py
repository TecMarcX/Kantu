"""Secuencias históricas, revisión de posiciones, fuentes y progreso."""
from screens import *

fallos=[]
page.set_default_timeout(5000)
page.on('pageerror',lambda e:fallos.append(str(e)))
page.on('response',lambda r:fallos.append(str(r.url))if r.status>=400 else None)
def exponer(ruta):
    codigo=(BASE/'app.js').read_text()
    pos=codigo.rfind('})();')
    ruta.fulfill(content_type='application/javascript',body=codigo[:pos]+"""
        window.prueba={S,db,recorridosHistoricos,mostrar,irAInicio,volver};
    """+codigo[pos:])
page.route('**/app.js',exponer)
def ancho():
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),page.viewport_size
def marcar(n):click(f'[data-sucesos="{n}"]')
def serie(n):click(f'[data-serie="{n}"]')
try:
    openpage(390,844)
    page.evaluate("prueba.S.grade=6;prueba.S.primary=6;prueba.irAInicio('home')")
    click('.course-tile[data-course="Personal Social"]')
    click('details.projects summary')
    page.get_by_role('button',name='Ordena la historia').first.click()
    assert page.locator('[data-serie]').count()==6
    screenshot('tiempo-inicio')
    assert page.evaluate("""()=>prueba.recorridosHistoricos.every(([nombre,foto,grado,tarea,hechos])=>{
      const fechas=hechos.map(h=>(h[0].includes('a. C.')?-1:1)*Number(h[0].match(/[0-9]+/g).at(-1)));
      return prueba.db.get(foto).image&&hechos.length===4&&new Set(hechos.map(h=>h[1])).size===4&&
        hechos.every((h,i)=>prueba.db.get(h[3]).sources.length>=2&&(!i||fechas[i]>=fechas[i-1]));
    })""")
    serie(2)
    assert not page.locator('button.solid').first.is_enabled()
    marcar(1)
    marcar(1)
    assert not page.locator('.con-num').count()
    marcar(1)
    marcar(0)
    screenshot('tiempo-ronda')
    marcar(2)
    marcar(3)
    button('Comprobar orden')
    assert page.locator('#resultado-tiempo').get_by_text('2 de 4 en su lugar').count()==1
    assert page.locator('.corregir').count()==2
    screenshot('tiempo-correccion')
    click('[data-fuente="g05psh19"]')
    assert 'Trujillo' in page.locator('#main').inner_text()
    page.evaluate('prueba.volver()')
    button('Volver a practicar')
    button('Pista · Mostrar las fechas')
    assert '1820' in page.locator('#main').inner_text()
    for i in range(4):marcar(i)
    button('Comprobar orden')
    assert not page.evaluate('prueba.S.cronologia[2].sinAyuda')
    button('Elegir otra línea de tiempo')
    for n in range(6):
        page.set_viewport_size({'width':[320,360,390,480,768,1024][n],'height':815})
        ancho()
        serie(n)
        ancho()
        for i in range(4):marcar(i)
        button('Comprobar orden')
        assert page.locator('.tiempo-linea .acierto').count()==4
        ancho()
        button('Elegir otra línea de tiempo')
    page.reload()
    page.wait_for_selector('#nav button')
    page.evaluate("prueba.mostrar('cronologia',{zone:'C',grade:6})")
    assert '6 de 6' in page.locator('#main').inner_text()
    page.evaluate("prueba.S.grade=7;prueba.S.secondary=7;prueba.irAInicio('home')")
    click('.course-tile[data-course="Ciencias Sociales"]')
    click('details.projects summary')
    page.get_by_role('button',name='Ordena la historia').first.click()
    assert page.locator('[data-serie]').count()==4
    screenshot('tiempo-secundaria')
    for n in range(6,10):
        page.set_viewport_size({'width':[320,360,390,728][n-6],'height':810})
        serie(n)
        ancho()
        for i in range(4):marcar(i)
        button('Comprobar orden')
        assert page.locator('.tiempo-linea .acierto').count()==4
        ancho()
        if n==6:screenshot('tiempo-antiguo')
        if n==9:
            button('Siguiente ronda')
            assert 'Mediterráneo' in page.locator('#main').inner_text()
            page.evaluate('prueba.volver()')
        else:button('Elegir otra línea de tiempo')
    page.evaluate("prueba.mostrar('cronologia',{zone:'C',grade:7})")
    assert '4 de 4' in page.locator('#main').inner_text()
    grados=page.evaluate("""()=>prueba.recorridosHistoricos.map(r=>r[2])""")
    assert grados.count(8)>=6
    for g in sorted({valor for valor in grados if valor>=8}):
        rondas=[i for i,v in enumerate(grados) if v==g]
        page.evaluate("g=>{prueba.S.grade=g;prueba.S.secondary=g;prueba.irAInicio('home')}",g)
        click('.course-tile[data-course="Ciencias Sociales"]')
        click('details.projects summary')
        page.get_by_role('button',name='Ordena la historia').first.click()
        assert page.locator('[data-serie]').count()==len(rondas)
        for j,n in enumerate(rondas):
            page.set_viewport_size({'width':[320,360,390,728,1024][j%5],'height':810})
            serie(n)
            ancho()
            for i in range(4):marcar(i)
            button('Comprobar orden')
            assert page.locator('.tiempo-linea .acierto').count()==4
            ancho()
            if n==rondas[-1]:
                screenshot('tiempo-secundaria-'+str(g-6))
                button('Siguiente ronda')
                nombre=page.evaluate('id=>prueba.recorridosHistoricos[id][0]',rondas[0])
                assert nombre in page.locator('#main').inner_text()
                page.evaluate('prueba.volver()')
            else:button('Elegir otra línea de tiempo')
        page.evaluate("g=>prueba.mostrar('cronologia',{zone:'C',grade:g})",g)
        assert f'{len(rondas)} de {len(rondas)}' in page.locator('#main').inner_text()
    assert not fallos,fallos
    print(len(grados),'recorridos,',4*len(grados),'sucesos, secuencia, pista, corrección, regreso de fuente y progreso guardado.')
finally:
    browser.close()
    p.stop()
