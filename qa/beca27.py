"""Prueba la guía y los cálculos educativos de la convocatoria 2027 de Pronabec."""
from screens import *

errores=[]
page.on('pageerror',lambda e:errores.append(str(e)))
page.on('response',lambda r:errores.append(str(r.url)) if r.status>=400 else None)
page.set_default_timeout(4200)


def ir(nombre):
    page.get_by_role('button',name=nombre,exact=False).first.click()


def seguir():
    page.locator('#nav button').first.wait_for(state='visible')
    button('Admisión')
    ir('Beca 18')


def ancho():
    for w in (320,360,390,768,1024):
        page.set_viewport_size({'width':w,'height':844})
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),w
        assert page.evaluate("""()=>Array.from(document.querySelectorAll('#main button,#main select,#main label')).filter(el=>el.clientWidth).every(el=>el.scrollWidth<=el.clientWidth+2)"""),w
    page.set_viewport_size({'width':390,'height':844})


def factor(clave,valor):
    page.locator('[data-factor="'+clave+'"]').select_option(str(valor))


def resumen():
    return page.locator('#b27-suma').inner_text()


try:
    openpage()
    seguir()
    ir('Mi lista de postulación')
    assert '7 ene. al 25 feb.' in page.locator('#main').inner_text()
    ancho()
    screenshot('beca27-guia')
    marcas=page.locator('.b27-tarea input')
    assert marcas.count()==6
    marcas.nth(0).check()
    marcas.nth(2).check()
    assert '2 de 6' in page.locator('#b27-avance').inner_text()
    button('Segundo momento')
    assert '0 de 6' in page.locator('#b27-avance').inner_text()
    assert '7 al 30 abr.' in page.locator('#main').inner_text()
    marcas.nth(5).check()
    page.reload()
    seguir()
    ir('Mi lista de postulación')
    assert marcas.nth(5).is_checked()
    assert '1 de 6' in page.locator('#b27-avance').inner_text()
    button('Primer momento')
    assert marcas.nth(2).is_checked() and not marcas.nth(5).is_checked()
    ir('Ver el cronograma original')
    assert '17' in page.locator('#main').inner_text()
    page.reload()
    seguir()
    ir('Calcula un puntaje')
    ancho()
    assert '121 de 170' in resumen() and '96 puntos' in resumen()
    screenshot('beca27-puntaje')
    factor('lectura',20)
    assert 'Falta un acierto.' in resumen() and 'de 170' not in resumen()
    factor('matematica',22)
    assert '115 de 170' in resumen()
    factor('modalidad',1)
    factor('matematica',13)
    assert '66 puntos' in resumen() and '97 de 170' in resumen()
    factor('lectura',0)
    factor('matematica',0)
    assert 'Faltan 33 aciertos.' in resumen()
    factor('lectura',30)
    factor('matematica',30)
    click('.b27-opciones summary')
    factor('condiciones',20)
    factor('regional',20)
    assert '170 de 170' in resumen()
    factor('gestion',5)
    assert '165 de 170' in resumen()
    ancho()
    page.evaluate("""()=>{document.documentElement.dataset.theme='dark';document.documentElement.dataset.zoom='xl';document.documentElement.style.fontSize='21px';}""")
    ancho()
    screenshot('beca27-oscuro')
    button('Restablecer el ejemplo')
    assert '121 de 170' in resumen()
    assert not errores,errores
    print('Beca 18 de 2027 verificada. Dos momentos, persistencia independiente, enlace por página, dos umbrales, límites 0 y 170, cinco anchos y letra grande.')
finally:
    browser.close()
    p.stop()
