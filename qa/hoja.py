"""Comprueba el taller de fórmulas, la respuesta de los gráficos y el progreso."""
from screens import *
import statistics,math
fallos=[]
page.set_default_timeout(6500)
page.on('pageerror',lambda e:fallos.append(str(e)))
def exponer(ruta):
    codigo=(BASE/'app.js').read_text()
    i=codigo.rfind('})();')
    ruta.fulfill(content_type='application/javascript',body=codigo[:i]+""" window.tablaQA={S,abrirCurso,mostrar,volver,actualizarVista,retoDeHoja,revisarHoja,evaluarHoja,get caso(){return vistaActual.hoja.retos}};
    """+codigo[i:])
page.route('**/app.js',exponer)
def abrir(zona='C',grado=8,curso='Competencias transversales'):
    page.evaluate("args=>tablaQA.abrirCurso(...args)",[zona,grado,curso])
    click('details.projects summary')
    page.get_by_role('button',name='Hoja de cálculo').first.click()
def ancho():
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),page.viewport_size
    assert page.evaluate("Array.from(document.querySelectorAll('.hoja-teclas button,.hoja-tabla button,.hoja-titulo')).every(a=>a.scrollWidth<=a.clientWidth+1)")
def tecla(t):click('[data-tecla="'+t+'"]')
def celda(t):click('[data-dato="'+t+'"]')
def poner(t):page.fill('#hoja-formula',t)
def valor():return page.locator('#hoja-valor').inner_text()
def mandar():click('[data-hoja="probar"]')
try:
    openpage()
    abrir()
    ancho()
    assert valor()=='60' and page.locator('.referencia').count()==4
    screenshot('hoja-entrada')
    page.fill('[data-dato="B2"]','90')
    assert valor()=='138'
    page.fill('[data-dato="B2"]','-8')
    assert valor()=='138'
    assert page.locator('.hoja-barra b').first.inner_text()=='90'
    button('Revistas')
    assert page.locator('.hoja-barra b').first.inner_text()=='7'
    assert valor()=='138'
    poner('=promedio( C2 : C5 )')
    assert valor()=='8,25'
    page.locator('.hoja-figura').scroll_into_view_if_needed()
    screenshot('hoja-grafico')
    poner('=MEDIANA( C5:C2 )')
    assert valor()=='8'
    poner('=5/0')
    assert 'dividir entre cero' in page.locator('#hoja-nota').inner_text()
    click('[data-hoja="reiniciar"]')
    assert valor()=='60'
    page.set_viewport_size({'width':320,'height':770})
    button('Resuelve')
    ancho()
    tecla('SUMA');celda('B2');tecla(':');celda('B5');tecla(')')
    assert page.input_value('#hoja-formula')=='=SUMA(B2:B5)'
    screenshot('hoja-tocar')
    tecla('borrar')
    assert valor()=='—'
    tecla(')')
    correcto=valor()
    poner('='+correcto)
    mandar()
    assert 'referencias' in page.locator('#hoja-aviso').inner_text()
    poner('=B2-B2+'+correcto)
    mandar()
    assert 'cambian' in page.locator('#hoja-aviso').inner_text()
    page.get_by_text('Ver una fórmula posible').first.click()
    assert '=SUMA(B2:B5)' in page.locator('.hoja-guia').first.inner_text()
    page.reload()
    abrir()
    button('Resuelve')
    assert page.evaluate('tablaQA.caso.intentos')==2
    poner('=B5+B2+B3+B4')
    mandar()
    assert page.locator('.hoja-aviso.acierto').count()==1
    assert page.locator('#hoja-formula').is_editable()==False
    screenshot('hoja-correccion')
    for i in range(1,14):
        page.set_viewport_size({'width':[320,360,390,412,768][i%5],'height':850})
        click('[data-hoja="otra"]')
        if i==1:click('[data-hoja="pista"]')
        ancho()
        formula=page.evaluate('tablaQA.caso.reto.modelo')
        poner(formula)
        mandar()
        assert page.locator('.hoja-aviso.acierto').count()==1,(i,formula)
        ancho()
    assert page.evaluate('tablaQA.S.hojas["8"].resueltas')==14
    assert page.evaluate('tablaQA.S.hojas["8"].directas')==12
    page.reload()
    abrir('C',8,'Matemática')
    button('Resuelve')
    assert 'Serie 2' in page.locator('.hoja-pregunta').inner_text()
    abrir('U',0,'Estadística descriptiva')
    assert valor()=='60'
    button('Resuelve')
    assert 'Serie 1' in page.locator('.hoja-pregunta').inner_text()
    combinaciones=page.evaluate("""()=>{
     const datos=tablaQA.retoDeHoja('ejemplo',0).datos;
     for(const texto of ['','B2','==','2+2','=B1','=SUMA(A2:C2)','=B2:Z6','=B2:C5','=MAX()','=SUMA(B2:)', '=C3/(C2-C2)','=3/','=2 C2','=B2C3','=9'.padEnd(121,'9'),'=0/0','=DESCONOCIDA(B2)']){
      let acepta=false;
      try{tablaQA.evaluarHoja(texto,datos);acepta=true;}catch(e){}
      if(acepta)throw Error(texto);
     }
     for(const [texto,result] of [['=sumA(B2; C2; -1,5)',17.5],['=(B2+C2)*3',57],['=MEDIANA(B2;2;3)',3],['=CONTAR(B2:C5)',8],['=PROMEDIO(B2;SUMA(C2:C3))',15],['=B2×C3+4÷2',134],['=-3,5--1,5',-2]]){
      if(tablaQA.evaluarHoja(texto,datos).valor!==result)throw Error(texto);
     }
     const lista=[];
     for(const g of [7,8,9,10,11,'universidad'])for(let k=0;k<42;k++){
      const t=tablaQA.retoDeHoja(g,k);
      const resultado=tablaQA.revisarHoja(t.modelo,t);
      if(resultado.error||!tablaQA.revisarHoja('=B2-B2+'+resultado.valor,t).error)throw Error(t.modelo);
      lista.push([k,t.datos,resultado.valor]);
     }
     return lista;
    }""")
    for k,d,v in combinaciones:
        b=[d['B'+str(j)] for j in range(2,6)]
        c=[d['C'+str(j)] for j in range(2,6)]
        pagos=[x*y for x,y in zip(b,c)]
        claves=[sum(b),c[1]-b[1],pagos[2],statistics.mean(c),max(c),min(b),
                sum(b+c),max(c)-min(c),100*c[1]/b[1],statistics.median(b),
                sum(pagos[:2]),100*(c[0]-b[0])/b[0],sum(b)-sum(c),500-sum(pagos)]
        assert math.isclose(claves[k%14],v,abs_tol=1e-7),(k,d,v,claves[k%14])
    assert not fallos,fallos
    print('Hoja de cálculo verificada en',len(combinaciones),'tablas, 14 consignas, teclado, gráfico, corrección y progreso.')
finally:
    browser.close()
    p.stop()
