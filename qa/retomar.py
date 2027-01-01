"""Verifica que el último tema terminado conserva respuestas, pistas y rectificaciones."""
import sys
from screens import BASE, browser, openpage, page, p, screenshot


def instrumento(ruta):
    guion = (BASE / 'app.js').read_text()
    posicion = guion.rfind('})();')
    assert posicion > 0
    ruta.fulfill(content_type='application/javascript', body=guion[:posicion] + """
    window.revisar={S,mostrar,temasDelCurso,preguntas,resumenDelGrado,registrarRespuesta,guardarProgreso};
    """ + guion[posicion:])


def retomar(grado, curso):
    errores = []
    page.on('pageerror', lambda e: errores.append(str(e)))
    page.route('**/app.js', instrumento)
    openpage()
    parametros = [grado, curso]
    resultados = page.evaluate("""([g,curso])=>{
        const {S,temasDelCurso,preguntas,registrarRespuesta,guardarProgreso}=revisar;
        S.grade=g; S.gradosCastellano=[g]; S.englishGrades=[g];
        const temas=temasDelCurso('C',g,curso);
        const ficha=temas[temas.length-1];
        const ronda=ficha.testIds.slice(0,3).map(id=>preguntas.get(id));
        const solucion=q=>q.type==='choice'?q.correct:q.answers[0];
        const intento=ronda.map((q,i)=>registrarRespuesta(q,i===2?'':solucion(q),i===1));
        S.done=[ficha.id]; guardarProgreso();
        return intento;
    }""", parametros)
    assert resultados == [True, True, False], resultados
    for fase, esperado in enumerate([[1, 3, 1, 1, 1, 1], [1, 3, 2, 1, 0, 2]]):
        page.reload(wait_until='load')
        page.wait_for_selector('#nav button', timeout=5000)
        valores = page.evaluate("""([g,curso,fase])=>{
            const {S,temasDelCurso,preguntas,resumenDelGrado,registrarRespuesta,guardarProgreso}=revisar;
            const temas=temasDelCurso('C',g,curso), ficha=temas[temas.length-1];
            const q=preguntas.get(ficha.testIds[2]);
            const r=resumenDelGrado(g).filas.find(f=>f.materia===curso);
            const valores=[r.vistos,r.respondidas,r.propias,r.pistas,r.pendientes,S.logs[q.id].tried];
            if(!fase){
                registrarRespuesta(q,q.type==='choice'?q.correct:q.answers[0]);
                guardarProgreso();
            }
            return valores;
        }""", parametros+[fase])
        assert valores == esperado, (curso, fase, valores)
    page.evaluate("g=>revisar.mostrar('informe',{grade:g,zone:'C'})", grado)
    screenshot('avance-tras-retomar')
    assert not errores, errores[:3]
    print('Conservó avance, uso de pistas y corrección tras dos recargas', grado, curso)


try:
    if len(sys.argv) == 1:
        retomar(11, 'Matemática')
    else:
        retomar(int(sys.argv[1]), sys.argv[2])
finally:
    browser.close()
    p.stop()
