"""Revisa claves, alternativas, explicaciones y navegación de cada pregunta de admisión."""
from screens import *
errores=[]
page.on('pageerror',lambda e:errores.append(str(e)))
page.on('response',lambda r:errores.append(r.url) if r.status>=400 else None)

def instrumentar(r):
    js=(BASE/'app.js').read_text()
    corte=js.rfind('})();')
    r.fulfill(content_type='application/javascript',body=js[:corte]+"""
    window.controlBanco={D,mostrar,coincideRespuesta,preguntas,areasPractica};
    """+js[corte:])
page.route('**/app.js',instrumentar)
try:
    openpage(320,690)
    estado=page.evaluate("""()=>{
        const {D,mostrar,preguntas,coincideRespuesta,areasPractica}=controlBanco;
        let enunciados=new Set(), cantidad={}, fallos=[];
        for(const d of D.bank){
            const q=preguntas.get(d.id);
            if(!areasPractica.includes(d.subject))fallos.push([d.id,'materia']);
            if(!q||q.type!=='choice'||q.options.length!==5||new Set(q.options).size!==5)fallos.push([d.id,'alternativas']);
            if(enunciados.has(q.q))fallos.push([d.id,'enunciado repetido']);
            enunciados.add(q.q);
            if(![1,2,3].includes(q.level)||q.steps.length<2||q.explanation.length<40)fallos.push([d.id,'solución']);
            if(!q.sources.length || q.sources.some(s=>!s.url.startsWith('https://')||/inglés|english/i.test(s.name)))fallos.push([d.id,'fuente']);
            for(let j=0;j<5;j++)if(coincideRespuesta(q,j)!==(j===q.correct))fallos.push([q.id,j]);
            mostrar('question',{zone:'A',id:q.id,pick:q.correct},true);
            if(document.querySelector('.solution p')?.textContent.trim()!==q.options[q.correct].trim())fallos.push([d.id,'texto de la clave']);
            if(!document.querySelector('#feedback .right'))fallos.push([d.id,'evaluación']);
            if(document.documentElement.scrollWidth>innerWidth+2)fallos.push([d.id,'desborde']);
            cantidad[d.subject]=(cantidad[d.subject]||0)+1;
        }
        return {n:enunciados.size,cantidad,fallos:fallos.slice(0,12)};
    }""")
    print(estado,flush=True)
    assert not errores and not estado['fallos'],errores
    page.set_viewport_size({'width':390,'height':844})
    page.evaluate("""()=>controlBanco.mostrar('question',{zone:'A',id:'a7002'},true)""")
    page.locator('.answers .alt').nth(page.evaluate("controlBanco.preguntas.get('a7002').correct")).click()
    page.wait_for_selector('#feedback .right')
    assert '38' in page.locator('#feedback .solution').inner_text()
    screenshot('banco-economia')
    assert not errores,errores
finally:
    browser.close()
    p.stop()
