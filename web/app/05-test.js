function iniciarRetoDiario(z,g){
 let llave=diaLocal()+z+(z==='C'?g:z==='U'?S.major:S.univ);
 let banco=seleccionarPreguntas({zone:z,grade:g,major:S.major,univ:S.univ});
 if(!banco.length){mensajeCorto('Elige otro curso para practicar.');return;}
 let completados=S.daily[llave];
 let coleccion=elegirMuestra(banco,Math.min(5,banco.length),z==='A'?db.get(S.univ):null,false,completados?Math.random:azarConSemilla(llave));
 iniciarPrueba(coleccion,completados?'Práctica extra':'Reto del día',z,'learn',0,completados?'':llave);
}
function practicarLeccion(d){iniciarPrueba(d.testIds.slice(),d.title,d.zone,'learn',0,'',d.id);}
function iniciarPrueba(identificadores,tituloVisible,z,modalidad='learn',minutos=0,diario='',leccion=''){
 const valido=sinRepetidos(identificadores.filter(k=>preguntas.has(k)));
 if(!valido.length){mensajeCorto('No hay preguntas disponibles. Cambia la selección.');return;}
 const comienzo=()=>{
   const ahora=Date.now();
   S.current={ids:valido,title:tituloVisible,zone:z,mode:modalidad,daily:diario,lesson:leccion,at:0,start:ahora,limit:minutos?ahora+minutos*60000:0,answers:{},checked:{},helps:{},flags:{}};
   guardarProgreso();mostrar('test',{zone:z});
 };
 if(S.current){
   dialogo('Hay una prueba en curso',`<p>${escapar(S.current.title)}. Llevas ${Object.keys(S.current.answers).length} de ${S.current.ids.length} respuestas.</p>
    <div class="button-stack">${crearBoton('Continuar la prueba guardada',()=>{cerrarDialogo();reanudarPrueba()},'solid wide')}
    ${crearBoton('Descartar y empezar otra',()=>confirmarAccion('¿Descartar esta prueba?','Perderás las respuestas en curso. Los resultados anteriores se conservan.','Descartar',comienzo),'outline wide')}</div>`);
 }else comienzo();
}
function reanudarPrueba(){if(S.current){mostrar('test',{zone:S.current.zone});revisarReloj();}}
function salirDePrueba(){
 if(!S.current){volverDePrueba();return;}
 dialogo('Salir de la prueba',`<p>${S.current.limit?'El tiempo seguirá corriendo. Puedes volver desde Práctica.':'Podrás continuar desde Práctica con las respuestas guardadas.'}</p>
 <div class="button-stack">${crearBoton('Guardar y salir',()=>{guardarProgreso();volverDePrueba()},'solid wide')}
 ${crearBoton('Terminar y corregir',()=>confirmarEntrega(),'outline wide')}
 ${crearBoton('Seguir respondiendo',()=>cerrarDialogo(),'plain wide')}</div>`);
}
function volverDePrueba(){
 cerrarDialogo(false);
 if(historialVistas.length){vistaActual=historialVistas.pop();actualizarVista(vistaActual.scroll||0,true);}else irAInicio('practice');
}
function tiempoRestante(a){let restante=Math.max(0,Math.ceil((a.limit-Date.now())/1000));return Math.floor(restante/60)+':'+String(restante%60).padStart(2,'0');}
function revisarReloj(){
 const a=S.current;
 if(!a||!a.limit)return;
 if(Date.now()>=a.limit){terminarPrueba(true);return;}
 const el=$('#remaining');if(el){el.textContent=tiempoRestante(a);el.classList.toggle('warn',a.limit-Date.now()<60000);}
}
function mostrarOpciones(q,seleccionar,revelado,funcion){
 return `<div class="answers" role="group" aria-label="Alternativas">${q.options.map((rotuloVisible,i)=>{
   let estadoLocal=(seleccionar===i?' selected':'')+(revelado?(i===q.correct?' correct':seleccionar===i?' wrong':''):'');
   return crearBoton(`<span class="letter">${String.fromCharCode(65+i)}</span><span class="grow">${escapar(rotuloVisible)}</span>${revelado&&q.correct===i?crearIcono('circle-check',20):revelado&&seleccionar===i?crearIcono('circle-x',20):seleccionar===i?crearIcono('check',20):''}`,()=>funcion(i),'alt'+estadoLocal,`aria-pressed="${seleccionar===i}" ${revelado?'disabled':''}`)
 }).join('')}</div>`;
}
function explicarRespuesta(){
 const area=$('#feedback');if(!area)return;
 const b=area.getBoundingClientRect();
 if(b.top>innerHeight*.65)window.scrollBy(0,b.top-innerHeight*.32);
}
function marcaCorreccion(acierto){
 return `<div class="response ${acierto?'right':'miss'}" role="status">${crearIcono(acierto?'circle-check':'circle-x',23)}<b>${acierto?'¡Correcto!':'Revisemos la respuesta'}</b></div>`;
}
function vistaPrueba(){
 let a=S.current;
 if(!a)return {bar:barraInterior('Práctica'),body:sinContenido('check','Prueba finalizada','Revisa tus resultados en Mi avance.')};
 const vigente=a.ids[a.at],q=preguntas.get(vigente),aprender=a.mode==='learn',completados=!!a.checked[vigente],guardado=a.answers[vigente],n=a.ids.length;
 const campo=q.type!=='choice',respuesta=guardado===undefined?'':guardado;
 function asignar(valorActual){
    if(a.limit&&Date.now()>=a.limit){terminarPrueba(true);return;}
    let s=valorActual;
    if(typeof s==='string')s=s.slice(0,170);
    if(s===undefined||String(s).trim()==='')delete a.answers[vigente];else a.answers[vigente]=s;
    guardarProgreso();
 }
 const enteroInicial=q.type==='number'&&q.zone==='C'&&q.grade<=3&&q.answers.every(valor=>/^\d+$/.test(valor));
 const ayudaNumero=enteroInicial?'Escribe solo el número.':q.zone==='C'&&q.grade<=4?'Usa solo números. Puedes escribir una fracción como 3/4.':permitePotencias(q)?'Sin unidades. Puedes usar 0,25 o 0.25, 3/4, 12 500 o una potencia como 2,5 × 10^3 (2,5e3).':'Sin unidades. Usa coma o punto decimal, o una fracción como 3/4. Para los miles, se acepta 12 500 o 12500.';
 const contenidoVista=campo?`<label for="write" class="select-label">${q.type==='number'?'Escribe el resultado':'Escribe la palabra o frase'}</label>
 <div class="write-row"><input type="text" maxlength="170" id="write" ${enteroInicial?'inputmode="numeric"':''} lang="${q.subject==='Inglés'?'en':'es-PE'}" enterkeyhint="done" autocomplete="off" autocapitalize="none" spellcheck="false" value="${escapar(respuesta)}" placeholder="${q.type==='number'?'Ingresa el número':'Tu respuesta'}" ${completados?'disabled':''} ${accion(e=>asignar(e.target.value),'input')}></div>
 ${q.type==='number'?`<p class="fine">${ayudaNumero}</p>`:q.strict?`<p class="fine">Cuida las tildes y las mayúsculas.</p>`:''}`:
 mostrarOpciones(q,guardado,completados,i=>{asignar(i);actualizarVista()});
 const final=a.at===n-1;
 const siguiente=()=>{if(final){confirmarEntrega();}else{a.at++;guardarProgreso();actualizarVista(0,true);}};
 function enviarPrueba(){
    if(a!==S.current)return;
    if(a.limit&&Date.now()>=a.limit){terminarPrueba(true);return;}
    if(campo&&!completados)asignar($('#write').value);
    if(aprender&&!completados){
     let dato=a.answers[vigente];
     if(dato===undefined){$('#test-error').textContent=campo?'Escribe una respuesta para comprobarla.':'Elige una alternativa.';return;}
     a.checked[vigente]=true;guardarProgreso();actualizarVista();explicarRespuesta();
    }else siguiente();
 }
 const indicador=!!a.flags[vigente];
 const barra=`<div class="top inner test-bar">${botonIcono('x','Salir de la prueba',salirDePrueba)}
 <div class="grow"><b>${aprender?'Práctica':'Simulacro'}</b><small>${a.at+1} de ${n}</small></div>
 ${a.limit?`<div class="time">${crearIcono('timer',18)}<b id="remaining">${tiempoRestante(a)}</b></div>`:''}
 ${botonIcono('flag',indicador?'Quitar marca':'Marcar para revisar',()=>{a.flags[vigente]=!indicador;guardarProgreso();actualizarVista()},indicador?'favorited':'',`aria-pressed="${indicador}"`)}
 ${botonIcono('layout-grid','Ver preguntas',mostrarPanel)}</div>`;
 const p=`${barraAvance(a.at+1,n,'Pregunta actual')}<div class="line test-context">${crearEtiqueta(q.subject)}<span>${q.type==='number'?'Cálculo':q.type==='word'?'Completar':'Marcar'}</span></div>
 ${bloqueTextoAdmision(q,!a.at||preguntas.get(a.ids[a.at-1])?.topic!==q.topic)}
 <h1 class="question-text">${escapar(q.q)}</h1>
 <form ${accion(enviarPrueba,'submit')}>${contenidoVista}<div id="test-error" role="alert"></div>
 ${aprender&&!completados&&!a.helps[vigente]&&(q.hint||(q.steps||[]).length>1)?crearBoton(crearIcono('lightbulb',18)+'Dame una pista',()=>{a.helps[vigente]=true;guardarProgreso();actualizarVista()},'plain hint'):''}
 ${aprender&&!completados&&q.lesson?crearBoton(crearIcono('book-open',18)+'Consultar el tema',()=>consultarLectura(a,q),'plain hint read-help'):''}
 ${aprender&&a.helps[vigente]&&!completados?aviso(escapar(q.hint||q.steps[0]),'lightbulb','idea'):''}
 ${completados?`<div id="feedback">${marcaCorreccion(coincideRespuesta(q,guardado))}${mostrarSolucion(q,false)}</div>`:''}
 <div class="test-controls">${a.at?botonIcono('chevron-left','Pregunta anterior',()=>{a.at--;guardarProgreso();actualizarVista(0,true)},'outline'):''}
 <button type="submit" class="solid wide">${aprender&&!completados?'Comprobar':final?'Terminar':'Siguiente'}${crearIcono(aprender&&!completados?'check':'arrow-right',18)}</button></div>
 ${n>1&&aprender&&!completados?crearBoton(final?'Entregar la prueba':'Saltar por ahora',siguiente,'plain wide'):''}</form>`;
 return {bar:barra,body:p,cls:'article test-content',hideNav:true,after:()=>{if(a.limit){relojPrueba=setInterval(revisarReloj,600);revisarReloj();}}};
}
function mostrarPanel(){
 const a=S.current;if(!a)return;
 let n=Object.keys(a.answers).length;
 dialogo('Preguntas',`<p class="small">${n} de ${a.ids.length} respondidas. La bandera indica que quieres revisar una pregunta.</p>
 <div class="answer-grid">${a.ids.map((id,i)=>{
  const respondidas=a.answers[id]!==undefined;
  return crearBoton(String(i+1)+(a.flags[id]?crearIcono('flag',12):respondidas?crearIcono('check',13):''),()=>{a.at=i;guardarProgreso();actualizarVista(0,true)},(respondidas?'answered ':'')+(a.at===i?'here':''),`aria-label="Pregunta ${i+1}${respondidas?', respondida':''}${a.flags[id]?', marcada':''}"`)
 }).join('')}</div>
 ${crearBoton('Terminar y corregir',confirmarEntrega,'solid wide')}`);
}
function confirmarEntrega(){
 let a=S.current;if(!a)return;
 const faltantes=a.ids.filter(id=>a.answers[id]===undefined).length;
 if(!faltantes&&a.mode==='learn'){terminarPrueba();return;}
 dialogo('¿Terminar la prueba?',`<p>${faltantes?'Te quedan '+contar(faltantes,'pregunta sin responder','preguntas sin responder')+'. Puedes revisarlas o entregar así.':'Respondiste todas las preguntas. Al terminar podrás revisar tu resultado y las explicaciones.'}</p>
 <div class="button-stack">${crearBoton('Entregar y corregir',()=>terminarPrueba(),'solid wide') }${crearBoton('Revisar preguntas',mostrarPanel,'outline wide')}</div>`);
}
function terminarPrueba(vencido=false){
 const a=S.current;if(!a)return;
 const indiceActual=Date.now();
 let correcta=0,errores=[],enBlanco=0,conPista=0;
 a.ids.forEach(id=>{
   let dato=a.answers[id],q=preguntas.get(id);
   if(dato===undefined)enBlanco++;
   const apoyoExtra=!!(a.helps[id]||a.consults&&a.consults[id]);if(apoyoExtra)conPista++;
   if(registrarRespuesta(q,dato,apoyoExtra))correcta++;else errores.push(id);
 });
 let porcentaje=Math.round(correcta/a.ids.length*100);
 const elemento={...a,expired:vencido,at:indiceActual,correct:correcta,wrong:errores,blank:enBlanco,withHint:conPista,pct:porcentaje,elapsed:Math.round((Math.min(indiceActual,a.limit||indiceActual)-a.start)/1000)};
 S.attempts.unshift(elemento);S.attempts=S.attempts.slice(0,100);
 if(a.daily)S.daily[a.daily]=correcta+' de '+a.ids.length+' aciertos';
 if(a.lesson&&!errores.length&&!S.done.includes(a.lesson))S.done.push(a.lesson);
 S.current=null;guardarProgreso();
 if(vistaActual.name==='test')mostrar('result',{run:elemento,zone:a.zone},true);
 else{actualizarVista();mensajeCorto('Terminó el tiempo. Revisa Mi avance.');}
}
function consejoRepaso(q){
 if(!q)return '';
 if(q.lesson)return filaConEnlace(q.topic,q.subject+' · Releer el tema y su ejemplo','book-open',()=>abrirRecurso(q.lesson));
 if(q.repasar?.length)return temasParaRepasar(q);
 let pares=D.bank.filter(x=>x.subject===q.subject&&x.topic===q.topic&&x.id!==q.id);
 if(pares.length)return filaConEnlace(q.topic,'Prueba otro ejercicio de este tema','rotate-ccw',()=>iniciarPrueba(mezclar(pares).slice(0,3).map(p=>p.id),q.topic,'A'));
 return filaConEnlace(q.topic,'Revisar el problema resuelto','book-open',()=>abrirRecurso(q.id,{reveal:true}));
}
function anilloPuntaje(porcentaje){
 return `<div class="ring"><svg viewBox="0 0 104 104" aria-hidden="true"><circle cx="52" cy="52" r="46" fill="none" stroke="var(--soft)" stroke-width="9"/><circle cx="52" cy="52" r="46" fill="none" stroke="var(--accent)" stroke-width="9" stroke-linecap="round" stroke-dasharray="${porcentaje*2.89} 290" transform="rotate(-90,52,52)"/></svg><strong>${porcentaje}%</strong></div>`;
}
function vistaResultado(){
 const a=vistaActual.run;let fallo=a.wrong.map(id=>preguntas.get(id)).filter(Boolean),n=a.ids.length;
 const grupos=agrupar(a.ids,id=>preguntas.get(id).subject);
 const cuando=fechaCorta(a.at);
 let mayoria=Array.from(grupos).map(([t,identificadores])=>({t,ids:identificadores,num:identificadores.filter(id=>a.wrong.includes(id)).length})).sort((a,b)=>b.num-a.num);
 const ejemplo=fallo.find(q=>q.subject===mayoria[0].t);
 const tiempo=Math.max(0,a.elapsed);
 const tituloVisible=a.expired?'Se acabó el tiempo':a.correct===n?'¡Lo lograste!':'Tu resultado';
 return {bar:barraInterior('Resultados'),cls:'article',body:`
 <section class="score">${anilloPuntaje(a.pct)}<div><h1>${tituloVisible}</h1><p>${escapar(a.title)}</p><small>${escapar(cuando)} · ${Math.floor(tiempo/60)} min ${tiempo%60} s</small></div></section>
 <div class="numbers"><div><b>${a.correct}</b>Aciertos</div><div><b>${n-a.correct-a.blank}</b>Errores</div><div><b>${a.blank}</b>En blanco</div></div>
 <p class="small muted">${a.correct} de ${n} aciertos. Cada pregunta vale lo mismo. ${a.withHint?'Usaste ayuda en '+contar(a.withHint,'pregunta')+'. ':''}${a.zone==='A'?'Este porcentaje no predice un ingreso.':''}</p>
 <div class="button-stack">${crearBoton(crearIcono('list-checks',20)+'Revisar respuestas',()=>mostrar('review',{run:a,zone:a.zone}),'solid wide')}
 ${fallo.length?crearBoton(crearIcono('rotate-ccw',19)+'Reintentar errores ('+fallo.length+')',()=>iniciarPrueba(a.wrong,'Reintento de '+a.title,a.zone,'learn',0,'',a.lesson),'outline wide'):''}</div>
 ${ejemplo?encabezado('Recomendación')+aviso('Empieza por <b>'+escapar(mayoria[0].t)+'</b>. Repasa la explicación y prueba de nuevo sin pista.','lightbulb','idea')+consejoRepaso(ejemplo):
 aviso('Para comprobar que lo recuerdas, intenta explicarlo con un ejemplo distinto.','lightbulb','idea')}
 ${enlaceRepaso(a.zone,a.zone==='C'?(preguntas.get(a.ids[0]).grade||S.grade):0,grupos.size===1?mayoria[0].t:'')}
 ${encabezado('Rendimiento por curso')}
 ${mayoria.map(x=>`<div class="breakdown"><div class="line"><span>${escapar(x.t)}</span><b>${x.ids.length-x.num}/${x.ids.length}</b></div>${barraAvance(x.ids.length-x.num,x.ids.length,x.t)}</div>`).join('')}
 ${a.lesson&&db.has(a.lesson)?filaConEnlace('Volver al tema',db.get(a.lesson).title,'book-open',()=>abrirRecurso(a.lesson)):''}
 ${crearBoton('Nueva práctica',()=>irAInicio('practice'),'plain wide')}`};
}
function vistaRevision(){
 const a=vistaActual.run;
 const filtro=vistaActual.filter||'all';
 const renglones=a.ids.filter(id=>preguntas.has(id)&&(filtro==='all'||(filtro==='bad'?a.wrong.includes(id):a.flags[id])));
 return {bar:barraInterior('Revisión'),cls:'article',body:`${grupoFiltros([['all','Todas'],['bad','Errores'],['flags','Marcadas']],filtro,v=>{vistaActual.filter=v;actualizarVista(0)})}
 ${!renglones.length?sinContenido('check-check','No hay preguntas en este grupo'):renglones.map((id,i)=>{
  let q=preguntas.get(id),errores=a.wrong.includes(id),dato=a.answers[id],numeroActual=a.ids.indexOf(id)+1;
  return `<details class="details review" ${i===0?'open':''}><summary>${crearIcono(errores?'circle-x':'circle-check',21,errores?'warn':'good')}<span class="grow">${numeroActual}. ${escapar(q.topic)}</span>${crearIcono('chevron-down',18)}</summary>
  ${bloqueTextoAdmision(q,false)}<p>${escapar(q.q)}</p><p class="your-answer ${errores?'warn':'good'}">Tu respuesta · ${dato===undefined?'En blanco':escapar(q.type==='choice'?q.options[dato]:dato)}</p>
  ${mostrarSolucion(q)}
  ${q.lesson?filaConEnlace('Abrir tema',q.subject,'book-open',()=>abrirRecurso(q.lesson)):bloqueIA(q)}</details>`;
 }).join('')}`};
}

// Ayuda opcional en prácticas. En un simulacro se mantiene la pregunta sin consulta.
function consultarLectura(a,q){
 if(a!==S.current||a.mode!=='learn'||!q.lesson||!db.has(q.lesson))return;
 const d=db.get(q.lesson);
 if(!a.consults)a.consults={};
 a.consults[q.id]=true;guardarProgreso();
 const contenidoVista=`<h3>${escapar(d.title)}</h3><p>${escapar(d.intro)}</p>
 ${d.audioText?'<blockquote>'+escapar(d.audioText)+'</blockquote>':''}
 ${datosEstudio(d)}
 ${d.sections.map(apartado=>`<h4>${escapar(apartado.title)}</h4><p>${escapar(apartado.text)}</p>`).join('')}
 <aside class="fine">Esta pregunta se registrará como práctica con ayuda.</aside>
 <div class="button-stack">${crearBoton('Volver a la pregunta',()=>cerrarDialogo(),'solid wide')}</div>`;
 dialogo('Consultar el tema',contenidoVista,'help-reader');
}
