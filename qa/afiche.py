"""Edición, contraste, persistencia y copia local de afiches de Arte y Cultura."""
from screens import *
from base64 import b64decode
from struct import unpack
errores=[]
page.on('pageerror',lambda e:errores.append(str(e)))
def preparar(r):
    js=(BASE/'app.js').read_text()
    n=js.rfind('})();')
    r.fulfill(content_type='application/javascript',body=js[:n]+"""
    window.diseno={S,mostrar,abrirCurso,desafioDeAfiche,razonAfiche,luces:luzAfiche,nuevoAfiche,pngDeAfiche,
      get reto(){return vistaActual.retoAfiche},
      activar(){esAndroid=true;window.Kantu={night:()=>{},afiche:png=>window.salida=png}},
      terminar(){esAndroid=false;delete window.Kantu}};
    """+js[n:])
page.route('**/app.js',preparar)
def ver(grado):
    page.evaluate("g=>diseno.abrirCurso('C',g,'Arte y Cultura')",grado)
    click('details.projects summary')
    page.get_by_role('button',name='Diseña un afiche',exact=False).first.click(timeout=3500)
    page.wait_for_selector('#afi-lienzo',timeout=2200)
def sin_desborde():
    assert page.evaluate("document.documentElement.scrollWidth<=innerWidth+1")
def salida():
    data=b64decode(page.evaluate("window.salida"),validate=True)
    assert data[:8]==b'\x89PNG\r\n\x1a\n' and len(data)<=1500000
    w,h=unpack('>II',data[16:24])
    assert w==1200 and h==1500,(w,h)
    return w,h
try:
    openpage()
    ver(8)
    screenshot('afiche')
    val=page.evaluate("""()=>{
      const {desafioDeAfiche,razonAfiche,luces}=diseno;
      if(luces('#000000')!==0||Math.abs(luces('#ffffff')-1)>1e-12)return 'extremos';
      for(let i=0;i<8;i++)for(let j=0;j<8;j++){
        const v=razonAfiche(i,j);
        if(!(v>=1&&v<=21)||v!==razonAfiche(j,i)||((i===j)!==(v===1)))return 'cálculo';
      }
      for(let i=0;i<256;i++){
        const {opciones,fondo,meta,clave}=desafioDeAfiche(i);
        let buenas=opciones.filter(t=>razonAfiche(t,fondo)>=meta);
        if(buenas.length!==1||buenas[0]!==clave||new Set(opciones).size!==3||opciones.includes(fondo))return i;
      }
      return 'ok';
    }""")
    assert val=='ok',val
    titulo='Mi región · «Mar y río»'
    page.fill('#afi-titulo',titulo)
    assert titulo in page.locator('#afi-lienzo').get_attribute('aria-label')
    button('Al centro')
    button('Copiar al B')
    button('Copiar')
    assert page.locator('#afi-titulo').input_value()==titulo
    page.fill('#afi-titulo','<b>Mi cartel & mi voz</b>')
    button('Afiche A')
    assert page.locator('#afi-titulo').input_value()==titulo
    button('Color')
    button('Fondo Noche')
    button('Tinta Noche')
    assert 'Contraste bajo' in page.inner_text('.afi-resultado') and '1 a 1' in page.inner_text('.afi-resultado')
    button('Guardar imagen PNG')
    assert page.get_by_role('button',name='Guardar igual').count()==1
    button('Cancelar')
    button('Tinta Marfil')
    button('Intercambiar colores')
    assert '13,16 a 1' in page.inner_text('.afi-resultado')
    for ancho,alto in [(320,645),(390,844),(768,1024),(960,630)]:
        page.set_viewport_size({'width':ancho,'height':alto})
        sin_desborde()
        if ancho in [320,768]:screenshot('afiche-color'+str(ancho))
    page.set_viewport_size({'width':390,'height':844})
    button('Diseño')
    page.evaluate("diseno.activar()")
    tamaños=[]
    for lugar in ['Andes','Costa','Amazonía']:
        button(lugar)
        page.evaluate("window.salida=null")
        button('Guardar afiche como imagen')
        tamaños.append(salida())
        if lugar!='Andes':screenshot('afiche-'+lugar.lower().replace('í','i'))
    page.evaluate('diseno.terminar()')
    with page.expect_download(timeout=5000)as guarda:
        button('Guardar imagen PNG')
    copia=Path(guarda.value.path()).read_bytes()
    assert unpack('>II',copia[16:24])==(1200,1500)
    button('Reto')
    for n in range(4):
        valor=page.evaluate("diseno.reto")
        assert valor['numero']==n
        k=valor['opciones'].index(valor['clave'])
        if n==0:
            page.locator('.afi-tinta').nth((k+1)%3).click()
            assert 'Aún falta' in page.inner_text('.afi-resultado')
            screenshot('afiche-falta')
        page.locator('.afi-tinta').nth(k).click()
        assert 'Lograste' in page.inner_text('.afi-resultado')
        sin_desborde()
        if n==0:screenshot('afiche-logrado')
        button('Siguiente reto')
    openpage(320,645)
    ver(8)
    assert page.locator('#afi-titulo').input_value()==titulo
    assert page.evaluate("diseno.S.afiches[8].primero===3 && diseno.S.afiches[8].resueltos===4")
    button('Afiche B')
    assert page.locator('#afi-titulo').input_value()=='<b>Mi cartel & mi voz</b>'
    sin_desborde()
    page.evaluate("diseno.mostrar('afiche',{zone:'C',grade:4})")
    assert page.locator('#afi-titulo').input_value()=='Arte en la plaza'
    assert not errores,errores
    print('64 pares, 256 retos de contraste, 2 borradores por grado, PNG',tamaños,'y 4 anchos de pantalla')
finally:
    browser.close()
    p.stop()
