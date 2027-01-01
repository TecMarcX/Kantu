// Para estudiar una lectura se mantienen sus marcas al cambiar de pregunta.
// No se escriben datos del pasaje en la cuenta de progreso.
const parrafosMarcados=new Set();
function esTextoDeAdmision(d){
 return d?.kind==='bank'&&d.subject==='Habilidad verbal'&&d.topic.startsWith('Lectura · ');
}
function gruposTextosAdmision(){
 return Array.from(agrupar(D.bank.filter(esTextoDeAdmision),q=>q.topic).values());
}
function accesoTextosAdmision(){
 const n=gruposTextosAdmision().length;
 return n?filaConEnlace('Comprensión de lectura',contar(n,'texto')+' · 5 preguntas por lectura','book-open-text',()=>mostrar('comprension',{zone:'A'})):'';
}
function bloqueTextoAdmision(q,abierto=true,mostrarHabilidad=true){
 if(!esTextoDeAdmision(q))return '';
 // Al tocar una alternativa se vuelve a dibujar el formulario. Conserva
 // el panel tal como lo dejó el lector para que las respuestas no salten.
 const panel=document.querySelector('.test-content .base-lectora[data-pregunta="'+q.id+'"]');
 if(panel&&vistaActual.name==='test')abierto=panel.open;
 const parrafos=q.textoBase;
 const titulo=q.topic.slice('Lectura · '.length);
 const clave=i=>q.topic+' · '+i;
 function alternar(i,boton){
  const id=clave(i);
  const activo=!parrafosMarcados.has(id);
  if(activo)parrafosMarcados.add(id);else parrafosMarcados.delete(id);
  const marca=boton.closest('.base-lectora').dataset.lectura;
  for(const copia of document.querySelectorAll('.base-lectora')){
   if(copia.dataset.lectura===marca){
    const enlace=copia.querySelector('[data-parrafo="'+i+'"]');
    enlace?.setAttribute('aria-pressed',String(activo));
   }
  }
 }
 return `<details class="base-lectora" data-pregunta="${escapar(q.id)}" data-lectura="${escapar(q.topic)}" ${abierto?'open':''}>
  <summary>${crearIcono('book-open-text',20)}<span><small>Texto de práctica</small><b>${escapar(titulo)}</b></span>${crearIcono('chevron-down',18)}</summary>
  <div class="line indicacion-base"><span>Toca un párrafo para resaltarlo.</span>${controlLectura(parrafos.join('\n\n'))}</div>
  <div class="bloque-parrafos">${parrafos.map((p,i)=>crearBoton(`<span class="numero-parrafo" aria-hidden="true">${i+1}</span><span>${escapar(p)}</span>`,(_,boton)=>alternar(i,boton),'parrafo-base',`data-parrafo="${i}" aria-pressed="${parrafosMarcados.has(clave(i))}"`)).join('')}</div>
  <footer>Kantu · Texto original para practicar. Los casos y las cifras son ilustrativos. Los resaltados duran esta sesión.</footer>
 </details>${mostrarHabilidad?`<p class="habilidad-lectora">${escapar(q.habilidad)}</p>`:''}`;
}
function vistaTextosAdmision(){
 const grupos=gruposTextosAdmision(),todos=grupos.length;
 let vistos=grupos.filter(g=>g.every(q=>S.logs[q.id]?.tried)).length;
 const filtro=vistaActual.filtro||'todos';
 const visibles=grupos.filter(g=>filtro==='todos'||(filtro==='pendientes'?g.some(q=>!S.logs[q.id]?.tried):g.some(q=>S.logs[q.id]?.tried&&(!S.logs[q.id].last||S.logs[q.id].assist))));
 return {bar:barraInterior('Comprensión de lectura'),cls:'article sala-textos',body:`
  <section class="entrada-textos">
   <div class="line">${crearEtiqueta('Habilidad verbal','book-open-text')}<b>${vistos} de ${todos}</b></div>
   <h1>Lee, marca y sustenta</h1>
   <p>Resuelve cinco preguntas por texto. Puedes usar pistas o medir tu tiempo en un simulacro de ocho minutos.</p>
   ${barraAvance(vistos,todos,'Textos con todas las preguntas intentadas')}
  </section>
  ${grupoFiltros([['todos','Todos'],['pendientes','Por terminar'],['repaso','Para repasar']],filtro,v=>{vistaActual.filtro=v;actualizarVista(0)})}
  ${visibles.length?`<div class="grupos-lectores">${visibles.map(coleccion=>{
   const q=coleccion[0],n=grupos.indexOf(coleccion),resultados=coleccion.map(d=>S.logs[d.id]);
   const intentados=resultados.filter(r=>r?.tried).length;
   const logrados=resultados.filter(r=>r?.last&&!r.assist).length;
   const estado=intentados?logrados+' de 5 sin ayuda':'5 preguntas';
   const titulo=q.topic.slice('Lectura · '.length);
   return crearBoton(`<span class="orden-texto">${String(n+1).padStart(2,'0')}</span><span class="crecer-texto"><b>${escapar(titulo)}</b><small>${escapar(estado)} · ${q.textoBase.length} párrafos</small></span>${crearIcono('chevron-right',19,'dim')}`,()=>mostrar('questions',{zone:'A',topic:q.topic,subject:q.subject,ids:coleccion.map(k=>k.id)}),'fila-texto',`data-grupo-lector="${n}"`);
  }).join('')}</div>`:aviso(filtro==='repaso'?'Aquí verás las lecturas con respuestas equivocadas o resueltas con ayuda.':'Ya respondiste todas las preguntas de estas lecturas.','book-open')}
  <p class="fine">Prácticas originales de Kantu. El tiempo sugerido sirve para entrenar. Cada universidad determina el formato y la duración de su examen.</p>`};
}
