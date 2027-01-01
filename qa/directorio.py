"""Comprueba el directorio regional y el alcance de cada simulacro de admisión."""
from datetime import date
import json
from screens import *

fallos = []
page.on("pageerror", lambda e: fallos.append(str(e)))

def exponer(ruta):
    codigo = (BASE / "app.js").read_text()
    i = codigo.rfind("})();")
    ruta.fulfill(content_type="application/javascript", body=codigo[:i] + """
        window.dirQA = {D, S, db, mostrar, seleccionarPreguntas, elegirMuestra, distribucionElegida, muestraPorArea, configurarPrueba};
    """ + codigo[i:])

page.route("**/app.js", exponer)
try:
    openpage(320, 780)
    perfil = json.loads((ROOT / "content/admision/universities.json").read_text())
    sunedu = json.loads((ROOT / "content/admision/sunedu.json").read_text())
    corte = date.fromisoformat(sunedu["asOf"])
    todos = perfil + sunedu["postgraduate"]
    assert len(perfil) == 105 and len(sunedu["postgraduate"]) == 2
    assert len({u["region"] for u in perfil}) == 25
    for campo in ("id", "short", "name"):
        assert len({u[campo] for u in perfil}) == len(perfil)
    assert len({u["resolution"] for u in todos}) == len(todos)
    for u in todos:
        assert date.fromisoformat(u["licensed"]) <= corte, u
        assert u["resolution"].startswith("https://") and u["type"] in ("Pública", "Privada")
    datos = page.evaluate("""()=>{
        const {D,S,mostrar,seleccionarPreguntas,elegirMuestra}=dirQA;
        S.zone='A';
        const errores=[];
        const ids=new Set();let modelos=0;
        for(const d of D.schools){
            mostrar('school',{id:d.id,zone:'A'},true);
            const articulo=document.querySelector('article');
            if(!articulo?.textContent.includes(d.name)||!articulo.textContent.includes('Resolución de licenciamiento'))errores.push([d.id,'enlaces']);
            if(document.documentElement.scrollWidth>innerWidth+1)errores.push([d.id,'ancho']);
            const lista=seleccionarPreguntas({zone:'A',univ:d.id});
            const prueba=elegirMuestra(lista,100,d);
            if(prueba.length!==100||new Set(prueba).size!==100)errores.push([d.id,'muestreo']);
            if(lista.some(p=>p.subject==='Inglés'||(d.subjects.length&&!d.subjects.includes(p.subject))))errores.push([d.id,'materias']);
            if(!d.subjects.length&&lista.length!==D.bank.filter(p=>p.subject!=='Inglés').length)errores.push([d.id,'general']);
            for(const t of d.distribution?.tracks||[]){
                modelos++;
                const config={zone:'A',univ:d.id,track:t.name};
                const grupos=dirQA.distribucionElegida(config);
                const n=grupos.reduce((s,g)=>s+g.n,0);
                const banco=seleccionarPreguntas(config);
                const prueba=dirQA.muestraPorArea(banco,n,grupos);
                if(new Set(prueba).size!==n)errores.push([d.id,t.name,'repetidos']);
                for(const g of grupos){
                    if(prueba.filter(i=>g.subjects.includes(dirQA.db.get(i).subject)).length!==g.n)
                        errores.push([d.id,t.name,g.label]);
                }
                for(const nivel of [1,2,3]){
                    const b=seleccionarPreguntas({...config,level:nivel});
                    const m=dirQA.muestraPorArea(b,Math.min(100,b.length),grupos,true);
                    if(new Set(m).size!==Math.min(100,b.length)||m.some(i=>dirQA.db.get(i).level!==nivel))errores.push([d.id,t.name,nivel]);
                }
            }
            ids.add(d.short);
            ids.add(d.id);
        }
        for(const fuente of D.exams)if(!ids.has(fuente.university))errores.push([fuente.id,'institución']);
        const ingles=seleccionarPreguntas({zone:'A',univ:'unmsm',subject:'Inglés'});
        if(ingles.length!==D.bank.filter(p=>p.subject==='Inglés').length)errores.push(['Inglés','selección']);
        mostrar('schools',{zone:'A'},true);
        return {modelos,universidades:D.schools.length,documentos:D.exams.length,ingles:ingles.length,errores};
    }""")
    assert datos["universidades"] == len(perfil) and not datos["errores"], datos
    assert page.locator("#schools-region option").count() == 26
    assert page.locator("#filter-results .monogram").count() == 36
    page.locator("#filter-results .more").click()
    assert page.locator("#filter-results .monogram").count() == 72
    page.locator("#schools-region").select_option("Lima")
    page.get_by_role("button", name="Públicas", exact=True).click()
    assert page.locator("#filter-results .monogram").count() == sum(u["region"] == "Lima" and u["type"] == "Pública" for u in perfil)
    page.locator("#schools-region").select_option("")
    page.get_by_role("button", name="Todas", exact=True).click()
    page.locator("input[type=search]").fill("Huanta")
    page.get_by_text("UNAH", exact=True).first.click()
    page.get_by_role("button", name="Configurar práctica general").click()
    assert page.locator("#config-univ").input_value() == "unah"
    assert "Práctica general" in page.locator("#config-sub option:checked").inner_text()
    page.evaluate("dirQA.mostrar('schools',{zone:'A',query:'Neumann'},true)")
    assert page.locator("#filter-results details[open]").count() == 1
    assert page.locator("#filter-results .monogram").count() == 0
    assert datos["modelos"] >= 16
    page.evaluate("dirQA.mostrar('school',{zone:'A',id:'unsaac'},true)")
    page.locator("#admision-area").select_option("Área D")
    assert "Filosofía y lógica" in page.locator(".admision-conteos").inner_text()
    page.get_by_role("button", name="Practicar esta distribución (80)").click()
    assert page.locator("#admision-area").input_value() == "Área D"
    page.locator("#config-univ").select_option("unah")
    assert page.locator("#admision-area").count() == 0
    assert datos["ingles"] >= 150
    page.evaluate("dirQA.mostrar('bank',{zone:'A'},true)")
    page.locator("input[type=search]").fill("Gerundio e infinitivo")
    page.get_by_role("button",name="Practicar selección").click()
    assert page.locator("button.solid.wide.first").is_enabled()
    assert "5 preguntas disponibles" in page.locator("body").inner_text()
    assert not fallos, fallos
    print(datos)
finally:
    browser.close()
    p.stop()
