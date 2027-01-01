"""Prueba el acceso a cada ruta y la lectura y autocorrección de sus clases."""
from screens import *
import sys,json
import pymupdf as pdf
parcial='--parcial' in sys.argv
errores=[]
page.on('pageerror',lambda e:errores.append(str(e)))
page.on('response',lambda r:errores.append((r.status,r.url))if r.status>=400 else None)
def insertar(ruta):
    codigo=(BASE/'app.js').read_text()
    fin=codigo.rfind('})();')
    ruta.fulfill(content_type='application/javascript',body=codigo[:fin]+"""
    window.superior={mostrar,D,S,db,preguntas,practicarLeccion,coincideRespuesta,temasDelCurso,abrirRecurso,abrirCurso};
    """+codigo[fin:])
page.route('**/app.js',insertar)
try:
    openpage(380,824)
    estado=page.evaluate("""()=>{
        const {D,S,mostrar,temasDelCurso,abrirRecurso}=superior;
        S.zone='U';
        const incompletas=[],faltantes=[],problemas=[];
        for(const c of D.majors) {
            abrirRecurso(c.id);
            if(!document.body.innerText.includes(c.name)) problemas.push(c.id);
            for(const materia of c.courses) {
                const curso=temasDelCurso('U',0,materia);
                if(!curso.length) {faltantes.push(materia);incompletas.push(c.id);continue;}
                if(!document.body.innerText.includes(materia))problemas.push(c.id+' '+materia);
            }
        }
        return {rutas:D.majors.length,cursos:[...new Set(D.college.map(d=>d.subject))],sin:[...new Set(faltantes)],
            completas:D.majors.length-new Set(incompletas).size,problemas,ids:D.college.map(d=>d.id)}
    }""")
    assert not estado['problemas'],estado['problemas'][:4]
    assert parcial or not estado['sin'],estado['sin']
    for clave in estado['ids']:
        with pdf.open(BASE/'fichas'/(clave+'.pdf'))as doc:
            assert len(doc)==len(doc.get_toc())==5,clave
            for hoja in doc:
                assert len(hoja.get_text())>60,(clave,hoja.number)
                for x,y,fin,pie,*_ in hoja.get_text('words'):
                    assert x>=-1 and y>=-1 and fin<=hoja.rect.width+1 and pie<=hoja.rect.height+1,(clave,hoja.number)
    resultados=page.evaluate("""async()=>{
        const {D,mostrar,coincideRespuesta,preguntas,practicarLeccion,abrirCurso}=superior;
        let preguntasRevisadas=0,fallos=[];
        for(const t of new Set(D.college.map(d=>d.subject))) {
            abrirCurso('U',0,t);
            if(!document.body.innerText.includes(t))fallos.push(t);
        }
        for(const d of D.college){
            for(const tab of ['read','sheet','solved']) {
                mostrar('lesson',{id:d.id,zone:'U',tab},true);
                const grafico=document.querySelector('img.study-img');
                if(tab!=='solved'){
                    if(!grafico)fallos.push([d.id,'sin gráfico']);
                    else {grafico.loading='eager';try{await grafico.decode()}catch(e){fallos.push([d.id,String(e)])}}
                }
                if(!document.querySelector('.study')||!document.body.innerText.includes(d.title))fallos.push([d.id,tab]);
                if(document.documentElement.scrollWidth>innerWidth+2)fallos.push([d.id,'desborde']);
            }
            if(d.sources.length<2||d.sources.some(t=>/inglés|english/i.test(t.name)))fallos.push([d.id,'fuentes en castellano']);
            superior.S.current=null;
            practicarLeccion(d);
            if(!document.querySelector('.question-text'))fallos.push([d.id,'evaluación']);
            if(d.testIds.length<3||!d.testIds.some(x=>preguntas.get(x).type==='choice')||
                !d.testIds.some(x=>preguntas.get(x).type!=='choice'))fallos.push([d.id,'práctica incompleta']);
            for(const clave of d.testIds){
                const p=preguntas.get(clave);
                const respuestas=p.type==='choice'?[p.correct]:p.answers;
                if(!respuestas.every(r=>coincideRespuesta(p,r)))fallos.push([clave,'clave']);
                if(p.type==='choice'&&p.options.some((_,j)=>j!==p.correct&&coincideRespuesta(p,j)))fallos.push([clave,'distractores']);
                preguntasRevisadas++;
            }
        }
        superior.S.current=null;
        return {preguntasRevisadas,fallos}
    }""")
    assert not resultados['fallos']and not errores,(resultados['fallos'][:7],errores[:4])
    print(estado['completas'],'de',estado['rutas'],'rutas con todos los cursos.',
          len(estado['cursos']),'cursos,',len(estado['ids']),'temas y',resultados['preguntasRevisadas'],'ejercicios correctos.')
    if parcial:print('Falta integrar',estado['sin'])
    page.evaluate("superior.abrirRecurso('medicina')")
    screenshot('ruta-medicina')
    page.evaluate("superior.abrirCurso('U',0,'Didáctica y evaluación')")
    screenshot('curso-didactica')
finally:
    browser.close()
    p.stop()
