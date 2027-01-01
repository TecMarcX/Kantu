// Un recorrido breve por temas del catálogo que ya cuentan en el progreso de cada carrera.
function inicioCarrera(carrera){
 const plan=carrera.inicio;
 if(!plan)return '';
 const hechas=plan.pasos.filter(p=>S.done.includes(p.tema)).length;
 const documento=plan.material&&db.get(plan.material);
 return `<section class="inicio-carrera" aria-label="Plan breve">
  <div class="line"><h2>Para empezar</h2><span>${hechas} de ${plan.pasos.length} temas</span></div>
  <div class="inicio-pasos">${plan.pasos.map(({tema,consigna},i)=>{
   const d=db.get(tema),hecho=S.done.includes(tema);
   return crearBoton(`<span class="paso-num${hecho?' hecho':''}">${hecho?crearIcono('check',18):i+1}</span>
    <span class="grow"><b>${escapar(consigna)}</b><small>${escapar(d.subject)}${hecho?' · Estudiado':''}</small></span>
    ${crearIcono('chevron-right',18,'dim')}`,()=>abrirRecurso(tema,{major:carrera.id}),'list-row',`data-tema-ruta="${tema}"`);
  }).join('')}</div>
  <p class="aplicacion-carrera"><b>Ponlo en práctica</b> ${escapar(plan.aplicacion)}</p>
  ${documento?filaConEnlace(documento.title,'Lectura sugerida · pág. '+plan.pagina,'book-marked',()=>abrirRecurso(documento.id,{sourcePage:plan.pagina})):''}
 </section>`;
}
