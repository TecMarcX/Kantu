// Meta escolar de siete días. Se conserva una por grado. Solo cuentan los
// últimos aciertos individuales de cada pregunta desde el inicio de la meta.
function temasParaLaSemana(grado,materia,cuantos){
 const origen=temasDelCurso('C',grado,materia).filter(t=>t.testIds.length);
 const pendientes=origen.map(t=>{
   const registros=t.testIds.map(id=>S.logs[id]).filter(Boolean);
   const reparar=registros.filter(o=>!o.last||o.assist).length;
   const actualizar=registros.some(o=>pendientesRepaso(o)<=indiceDia());
   const prioridad=reparar?0:actualizar?1:registros.length<t.testIds.length?2:3;
   return {t,prioridad,reparar};
 });
 pendientes.sort((a,b)=>a.prioridad-b.prioridad||b.reparar-a.reparar);
 const elegidos=[],unidades=new Set();
 for(const k of [0,1,2,3]){
   const parte=pendientes.filter(p=>p.prioridad===k);
   for(const p of parte){
     if(elegidos.length===cuantos)return elegidos;
     if(unidades.has(p.t.unit))continue;
     unidades.add(p.t.unit);elegidos.push(p.t.id);
   }
   for(const p of parte){
     if(elegidos.length===cuantos)return elegidos;
     if(!elegidos.includes(p.t.id))elegidos.push(p.t.id);
   }
 }
 return elegidos;
}
function semanaDelGrado(g){
 const meta=(S.metas||{})[g];
 if(!meta||!Array.isArray(meta.temas)||!meta.temas.length)return null;
 const filas=meta.temas.map((id,i)=>{
   const t=db.get(id);
   if(!t||t.zone!=='C'||t.grade!==g||t.subject!==meta.materia)return null;
   const aciertos=t.testIds.filter(id=>{
     const dato=S.logs[id];return dato&&dato.when>=meta.inicio&&dato.last&&!dato.assist;
   }).length;
   const dia=meta.temas.length===1?0:Math.floor(6*i/(meta.temas.length-1));
   const fecha=new Date(meta.inicio);
   fecha.setDate(fecha.getDate()+dia);
   return {t,dia,fecha,aciertos,hecho:aciertos===t.testIds.length};
 }).filter(Boolean);
 if(!filas.length)return null;
 const dias=indiceDia()-indiceDia(meta.inicio);
 const final=new Date(meta.inicio);final.setDate(final.getDate()+6);
 return {meta,filas,dias,final,total:filas.length,hechos:filas.filter(v=>v.hecho).length};
}
function enlaceMeta(grado,materia=''){
 const plan=semanaDelGrado(grado);
 const detalle=plan?plan.meta.materia+' · '+plan.hechos+' de '+contar(plan.total,'tema'):'Elige un curso y practica durante siete días';
 return filaConEnlace('Mi meta semanal',detalle,'goal',()=>mostrar('metaSemanal',{zone:'C',grade:grado,subject:materia}));
}
function vistaMetaSemanal(){
 const v=vistaActual,g=v.grade||S.grade,plan=semanaDelGrado(g);
 const grado=selector('Grado',gradosDisponibles.map(t=>[t,nombreGrado(t)]),g,t=>{v.grade=Number(t);v.subject='';v.configurar=false;v.cantidad=3;actualizarVista(0)},'semana-grado');
 const bar=barraInterior('Mi meta semanal');
 if(!plan||v.configurar){
   const cursos=clasesDelGrado(g).filter(t=>temasDelCurso('C',g,t).length>=3&&cursoEnPractica(t));
   if(!cursos.length)return {bar,cls:'article',body:grado+aviso('Este grado todavía no tiene cursos con tres temas disponibles. Elige otro grado.')};
   const materia=cursos.includes(v.subject)?v.subject:cursos[0];
   const topes=[3,5,7].filter(t=>t<=temasDelCurso('C',g,materia).length);
   const cuantos=topes.includes(v.cantidad)?v.cantidad:3;
   const ids=temasParaLaSemana(g,materia,cuantos);
   const guardar=()=>{
      const metas=S.metas||(S.metas={});
      metas[g]={temas:ids,inicio:Date.now(),materia};
      v.configurar=false;v.subject=materia;guardarProgreso();actualizarVista(0,true);
   };
   function iniciar(){
     if(plan&&plan.hechos<plan.total)confirmarAccion('¿Cambiar de meta?','Se sustituirá la lista de esta semana para este grado. Conservarás tu historial de respuestas y tus notas.','Usar la nueva meta',guardar);
     else guardar();
   }
   return {bar,cls:'article meta-semanal',body:`
     <section class="meta-intro"><span>${crearIcono('calendar-check',29)}</span>
      <div><h2>Organiza siete días</h2><p>Elige cuántos temas quieres resolver. Tendrás una fecha sugerida para cada uno.</p></div></section>
     ${grado}
     ${selector('Curso',cursos.map(t=>[t,t]),materia,t=>{v.subject=t;actualizarVista()},'semana-curso')}
     <p class="select-label">Temas para esta semana</p>
     ${selectorSegmentado(topes.map(t=>[t,t+' temas']),cuantos,t=>{v.cantidad=t;actualizarVista()},'opciones-semana','Cantidad de temas')}
     ${encabezado('Propuesta de estudio')}
     <p class="fine">Primero aparecen los temas con errores o pistas. Luego se incluyen repasos y temas por explorar.</p>
     <ol class="temas-semana">${ids.map(id=>`<li>${escapar(db.get(id).title)}</li>`).join('')}</ol>
     ${crearBoton(crearIcono('flag',18)+(plan?'Usar esta meta':'Empezar mi meta'),iniciar,'solid wide')}
     ${plan?crearBoton('Mantener la meta actual',()=>{v.configurar=false;actualizarVista(0)},'plain wide'):''}
     <p class="fine">La meta se guarda en tu dispositivo. Solo cuentan las respuestas que des después de empezarla.</p>`};
 }
 const logro=plan.hechos===plan.total;
 const cambiar=()=>{v.subject=plan.meta.materia;v.cantidad=plan.total;v.configurar=true;actualizarVista(0,true)};
 const estado=logro?'¡Meta lograda!':plan.dias>=7?'Terminó la semana':plan.dias>0?'Día '+(plan.dias+1)+' de 7':'Comienza tu semana';
 return {bar,cls:'article meta-semanal',body:`
   ${grado}
   <div class="meta-resumen">
    <div class="line"><strong>${escapar(plan.meta.materia)}</strong>${crearIcono(logro?'trophy':'goal',28)}</div>
    <h2>${estado}</h2><p>${fechaCorta(plan.meta.inicio)} al ${fechaCorta(plan.final)}</p>
    ${barraAvance(plan.hechos,plan.total,'Avance de la meta semanal')}
    <p><b>${plan.hechos} de ${plan.total}</b> temas resueltos sin pistas</p>
   </div>
   <p class="fine">${logro?'Ya resolviste las preguntas de los temas de esta semana. Puedes proponerte otra meta.':plan.dias>=7?'Puedes seguir practicando a tu ritmo o preparar otra meta. Tu avance se conserva.':'Las fechas son una sugerencia. Puedes adelantar o retomar un tema cuando quieras.'}</p>
   <div class="agenda-semana">${plan.filas.map(f=>`<section class="tema-semana ${f.hecho?'termine':''}">
     <span class="fecha-semana"><small>${['DOM','LUN','MAR','MIÉ','JUE','VIE','SÁB'][f.fecha.getDay()]}</small><b>${f.fecha.getDate()}</b></span>
     <div><h3>${escapar(f.t.title)}</h3>
       <p>${f.hecho?crearIcono('circle-check-big',16)+'Resuelto':f.aciertos+' de '+f.t.testIds.length+' aciertos sin pista'}</p>
       <div class="acciones-semana">
         ${crearBoton('Estudiar',()=>abrirRecurso(f.t.id),'plain')}
         ${crearBoton(f.hecho?'Repetir':'Practicar',()=>practicarLeccion(f.t),'outline')}
       </div>
     </div>
   </section>`).join('')}</div>
   ${aviso('Se usa el intento más reciente de cada pregunta desde el inicio de la meta. Si fallas o usas una pista al repetir, la pregunta queda para repasar.')}
   ${crearBoton(logro?'Elegir otra meta':'Cambiar mi meta',cambiar,'outline wide')}
 `};
}
