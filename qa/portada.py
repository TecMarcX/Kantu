"""Capturas para el repositorio, con perfil local vacío y datos de esta edición."""
from screens import *
salida=ROOT/'docs'
salida.mkdir(exist_ok=True)
def tomar(nombre):
    page.evaluate("document.fonts.ready")
    page.wait_for_timeout(220)
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
    page.screenshot(path=str(salida/(nombre+'.png')))
try:
    openpage(390,844)
    page.evaluate("""()=>{
        const datos=JSON.parse(localStorage.getItem('kantu.v1')||'{}');
        datos.grade=6;datos.primary=6;datos.zone='C';localStorage.setItem('kantu.v1',JSON.stringify(datos));
    }""")
    page.reload(wait_until='load')
    page.wait_for_selector('.course-tile')
    tomar('colegio')
    button('Admisión')
    tomar('admision')
    button('Universidad')
    tomar('universidad')
    button('Colegio')
    page.locator('.course-tile[data-course="Matemática"]').click()
    click('details.projects summary')
    page.get_by_role('button',name='¿Cuánto pago?',exact=False).first.click()
    tomar('actividad')
    print('Capturas del grado, el taller y la educación superior guardadas.')
finally:
    browser.close();p.stop()
