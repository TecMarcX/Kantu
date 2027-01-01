"""Fórmulas con criterios de la hoja interactiva y su corrección al cambiar una fila."""
from screens import *
import math,statistics
from decimal import Decimal,ROUND_HALF_UP
fallos=[]
page.set_default_timeout(5200)
page.on('pageerror',lambda e:fallos.append(str(e)))
def exponer(ruta):
    codigo=(BASE/'app.js').read_text()
    i=codigo.rfind('})();')
    ruta.fulfill(content_type='application/javascript',body=codigo[:i]+""" window.hojaQA={S,abrirCurso,mostrar,volver,actualizarVista,retoDeHoja,revisarHoja,evaluarHoja,get caso(){return vistaActual.hoja.avanza}};
    """+codigo[i:])
page.route('**/app.js',exponer)
def esperado(k,d):
    b=[d['B'+str(j)] for j in range(2,6)]
    c=[d['C'+str(j)] for j in range(2,6)]
    pares=list(zip(b,c))
    pago=sum(x*y for x,y in pares)
    asistentes=[y for x,y in pares if x>=20]
    def red(num,den,lugares=2):
        escala=Decimal(10)**-lugares
        return float((Decimal(num)/den).quantize(escala,rounding=ROUND_HALF_UP))
    return [sum(x>=20 for x in b),sum(x for x,y in pares if y<=5),sum(y for x,y in pares if x>15),
        pago,max(0,20-c[0]),b[0]+(c[0] if b[0]>=20 else 0),sum(x>=20 and y>=35 for x,y in pares),
        sum(y for x,y in pares if x>=20 and y<18),abs(c[0]-c[1]),red(pago*88,100,1),
        int(b[2]>=20 and c[2]>=15),b[1]+c[1] if b[1]<12 or c[1]<8 else 0,
        sum(y>c[0] for y in c),sum(x for x,y in pares if y==c[1]),statistics.mean(asistentes or [0]),
        max([y for x,y in pares if x>=15] or [0]),min([y for x,y in pares if x>18] or [0]),
        red(sum(c)*100,sum(b)),red(pago,sum(b)),sum(x for x,y in pares if y>=10 and x<=25)][k]
def revisar():
    casos=page.evaluate("""()=>{
      const d=hojaQA.retoDeHoja('ejemplo',0).datos;
      const ej=f=>hojaQA.evaluarHoja(f,d).valor;
      for(const f of ['=SI(0;5)','=(1+2','="2"','=SUMAR.SI(C2:C5;">1";B2:B4)','=CONTAR.SI(C2:C5;"c")',
       '=SUMA.PRODUCTO(B2:B4;C2:C5)','=ABS(C5:B2)','=REDONDEAR(C2;22)','=SI(1;5/0;3)','=NO()',
       '=PROMEDIO.SI(B2:B5;">600")','=SUMA.SI(B2:B5;4)','=Y()','=B2>=','=B2^2','=B2<>4<>3',
       '=SUMAR.SI.CONJUNTO(B2:B5;C2:C5;20;B2:B3;1)']){
       let aceptada=false;try{ej(f);aceptada=true;}catch(e){}if(aceptada)throw Error(f);
      }
      for(const [f,r]of [['=CONTAR.SI(B2:B5;">=12")',3],['=SI(B2>8;B2;1/0)',12],['=SI(0;1/0;88)',88],
       ['=SUMAR.SI(B2:B5;"<"&B3;C2:C5)',13],['=SUMAPRODUCTO(B2:B5;C2:C5)',522],
       ['=CONTAR.SI.CONJUNTO(B2:B5;">11";C2:C5;"<=10")',2],['=REDONDEAR(-1,005;2)',-1.01],
       ['=PROMEDIO.SI.CONJUNTO(B2:B5;C2:C5;">6";C2:C5;"<10")',16],['=REDONDEAR(35;-1)',40],
       ['=SI(Y($C$2=7;NO(B2<>12));$C3;0)',11],['=SI(O(B2≥20;C2≤7);4;8)',4]]){
       if(ej(f)!==r)throw Error(f+' dio '+ej(f)+' esperado '+r);
      }
      const lista=[];
      for(const grado of ['10','11','universidad','9'])for(let j=0;j<240;j++){
       const t=hojaQA.retoDeHoja('avanza-'+grado,j),k=j%20;
       const r=hojaQA.revisarHoja(t.modelo,t);
       if(r.error||!hojaQA.revisarHoja('=B2-B2+'+r.valor,t).error)throw Error(t.modelo+' '+JSON.stringify(r));
       lista.push([k,t.datos,r.valor]);
      }
      return lista;
    }""")
    for k,d,v in casos:
        assert math.isclose(v,esperado(k,d),abs_tol=1e-8),(k,d,v,esperado(k,d))
    return len(casos)
def abrir():
    page.evaluate("hojaQA.abrirCurso('C',10,'Matemática')")
    click('details.projects summary')
    page.get_by_role('button',name='Hoja de cálculo').first.click()
def ancho():
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
    fuera=page.evaluate("""Array.from(document.querySelectorAll('.hoja-condicion button, .hoja-signos button, .hoja-pregunta,.hoja-guia p')).filter(n=>n.clientWidth>0&&n.scrollWidth>n.clientWidth+1).map(n=>n.innerText)""")
    assert not fuera,fuera
try:
    openpage()
    n=revisar()
    abrir()
    button('Avanza')
    for j in range(20):
        page.set_viewport_size({'width':[320,360,390,412,768][j%5],'height':850})
        ancho()
        if j==0:
            screenshot('hoja-avanzar')
            click('[data-hoja="pista"]')
            page.fill('#hoja-formula','=CONTAR.SI(B2:B5;">20")')
            click('[data-hoja="probar"]')
            assert page.locator('.hoja-aviso.revisa').count()==1
            page.reload()
            abrir()
            button('Avanza')
            assert page.evaluate('hojaQA.caso.intentos')==1
            assert page.locator('#hoja-pista').count()==1
        if j==4:
            page.locator('.hoja-condicion').scroll_into_view_if_needed()
            screenshot('hoja-funciones')
        page.fill('#hoja-formula',page.evaluate('hojaQA.caso.reto.modelo'))
        click('[data-hoja="probar"]')
        assert page.locator('.hoja-aviso.acierto').count()==1,j
        ancho()
        click('[data-hoja="otra"]')
    assert page.evaluate('hojaQA.S.hojas["avanza-10"].resueltas')==20
    assert page.evaluate('hojaQA.S.hojas["avanza-10"].directas')==19
    assert 'Serie 2' in page.locator('.hoja-pregunta').inner_text()
    button('Resuelve')
    assert 'Reto 1 de 14' in page.locator('.hoja-pregunta').inner_text()
    assert not fallos,fallos
    print('Hoja avanzada comprobada con',n,'tablas, 20 consignas, condiciones, límites y progreso por nivel.')
finally:
    browser.close()
    p.stop()
