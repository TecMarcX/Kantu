// La hoja lee el PDF que cada estudiante descargó de la institución. Las marcas se guardan aparte.
function definicionHoja(id){return (D.forms||[]).find(v=>v.doc===id)}
function pruebasEnPdf(){return S.paperSessions||(S.paperSessions={})}
function historialEnPdf(limite=3,filtro=''){
 const historial=(S.paperHistory||[]).filter(a=>!filtro||a.doc===filtro);
 if(!historial.length)return '';
 return encabezado('Prácticas con PDF')+'<div class="lines">'+historial.slice(0,limite).map(a=>{
  let f=definicionHoja(a.doc);
  return f?filaConEnlace(f.name+' · '+a.right+'/'+f.length,new Date(a.date).toLocaleDateString('es-PE')+' · '+a.blank+' sin responder','clipboard-check',()=>mostrar('paperResult',{zone:'A',record:a})):'';}).join('')+'</div>';
}
// Permite revisar cada razonamiento aun si el alumno libera el PDF de la institución.
function cuadernoSoluciones(f){
 const id='sol'+f.doc.slice(4);
 return db.has(id)?filaConEnlace('Solucionario de Kantu',db.get(id).pages+' páginas · Hoja para imprimir y explicaciones','book-open-text',()=>abrirRecurso(id)):'';
}
function explicarEnPdf(f,n,intentoActual){
 const pareja=f.solutions&&f.solutions[n];
 if(!pareja)return;
 const [tituloVisible,cadena]=pareja;
 const nota=(f.observaciones||{})[n+1],fuentes=(f.referencias||{})[n+1]||[];
 const tuRespuesta=intentoActual.answers[n],aciertos=f.key[n];
 let rotuloVisible=tuRespuesta?'Elegiste '+tuRespuesta:'Sin respuesta';
 const numeroPregunta=numeroDelCuadernillo(f,n),competencia=etiquetaHoja(f,n);
 const indicaciones=`Enséñame «${tituloVisible}» para una práctica de ${competencia.toLowerCase()} en el Perú. Mi referencia es la pregunta ${numeroPregunta} de ${f.name}. Propón un ejercicio nuevo sin dar la respuesta. Espera mi intento, revisa mi razonamiento y señala el primer paso que necesite corregir. Al final dame otra forma de verificarlo.`;
 dialogo('Pregunta '+numeroPregunta+' · '+competencia,`
 <div class="line">${crearEtiqueta('Clave '+aciertos,'circle-check')}<span class="fine">${rotuloVisible}</span></div>
 ${nota?aviso(nota+'. El puntaje utiliza la clave publicada.','info','idea'):''}
 <h2 class="pb-why">${escapar(tituloVisible)}</h2><p class="pb-reason">${escapar(cadena)}</p>
 <div class="line fine"><span>Explicación de Kantu</span>${controlLectura(tituloVisible+'. '+cadena)}</div>
${fuentes.length?`<div class="lines pb-fuentes">${fuentes.map(fuente=>enlaceExterno(fuente.name,fuente.url,fuente.info)).join('')}</div>`:''}
 ${bloqueIA({zone:'A'},indicaciones)}
 ${cuadernoSoluciones(f)}`,'pb-explain')
}
function opcionesDeExamen(){
 const grupos=(D.forms||[]).filter(f=>f.group!=='Beca 18');
 dialogo('Exámenes para marcar',`<p class="small">Elige un cuadernillo para responder en pantalla. También puedes imprimir la hoja de Kantu y revisar las soluciones sin descargar el examen.</p>
 <div class="lines">${grupos.map(f=>{
    const a=pruebasEnPdf()[f.doc];
    const avance=a?'Continuar · '+Object.keys(a.answers).length+'/'+f.length:f.group+' · '+f.length+' preguntas';
    return filaConEnlace(f.name,avance,a?'history':'notebook-tabs',()=>{cerrarDialogo(false);abrirRecurso(f.doc)});
 }).join('')}</div>`);
}
function vistaBecas(){
 const formularios=(D.forms||[]).filter(d=>d.group==='Beca 18');
 const enlaces=['pub_prtem07','pub_prb11','pub_prb12','pub_prb13'].map(id=>db.get(id)).filter(Boolean);
 const estado=estadoAlmacenamiento();
 return {bar:barraInterior('Beca 18'),cls:'article',body:`
 <div class="grant-box">${crearEtiqueta('Pronabec','graduation-cap')}<h1 class="title">Beca 18</h1>
 <p>Organiza tu postulación y practica con los cuadernillos publicados. Marca las respuestas, vuelve al texto y revisa tus aciertos por competencia.</p></div>
 ${portadaGuia27()}
 ${encabezado('Exámenes de preselección')}
 <div class="lines">${formularios.map(f=>{
  const d=db.get(f.doc),sesion=pruebasEnPdf()[d.id],listo=!!estado.downloads[d.ref];
  const pistaActual=sesion?Object.keys(sesion.answers).length+' de '+f.length+' respondidas':f.length+' preguntas';
  return filaConEnlace(f.name,pistaActual+' · '+(listo?'PDF descargado':pesoArchivo(d.size)),sesion?'history':'files',()=>abrirRecurso(d.id));
 }).join('')}</div>
 <p class="fine">La primera vez necesitas descargar o elegir el PDF original. Kantu coteja las respuestas con las claves de cada edición. Es una práctica independiente y no determina el resultado de una postulación.</p>
 ${encabezado('Documentos de 2027')}
 <div class="lines">${enlaces.map(d=>filaConEnlace(d.title.replace('Beca 18 · ',''),d.org+' · '+pesoArchivo(d.size),'file-text',()=>abrirRecurso(d.id))).join('')}
 ${enlaceExterno('Portal de Beca 18','https://www.pronabec.gob.pe/beca-18/','Consulta las actualizaciones del concurso')}</div>
 ${historialEnPdf(6)}`};
}
function accesoHoja(d,local){
 const f=definicionHoja(d.id);
 if(!f)return '';
 const sesion=pruebasEnPdf()[d.id];
 function comienzo(){
  if(!sesion)pruebasEnPdf()[d.id]={doc:d.id,hash:f.fingerprint,at:0,answers:{},flags:{},start:Date.now(),active:0};
  guardarProgreso();mostrar('paper',{zone:'A',id:d.id,scale:1});
 }
 return `<div class="paper-help"><b>${crearIcono('notebook-tabs',19)} Hoja de respuestas</b><p>${f.length} preguntas · ${f.labels.length>2?f.labels.length+' áreas':f.labels.map(r=>escapar(r[1])).join(' y ')}. Puedes dejar preguntas en blanco o marcarlas para revisar.</p>
 ${f.minutos?`<p class="fine">El examen dura ${f.minutos} minutos. Practica a tu ritmo. En la escala de práctica, cada acierto suma 1 punto, cada error resta ${String(f.descuento).replace('.',',')} y las omisiones valen 0.</p>`:''}
 ${f.renumerar?'<p class="fine">El PDF numera cada parte del 1 al 50. La hoja usa del 1 al 100. Por ejemplo, la marca 51 corresponde a la primera pregunta de la segunda parte.</p>':''}
 ${local?crearBoton(crearIcono('pen-line',17)+(sesion?'Continuar · '+Object.keys(sesion.answers).length+'/'+f.length:'Empezar práctica'),comienzo,'solid wide'):'<p class="fine">Descarga el cuadernillo o elige el original para activar la práctica.</p>'}
 </div>${cuadernoSoluciones(f)}${historialEnPdf(2,d.id)}`;
}
function estadisticasHoja(f,a,primero=0,ultimo=f.length){
 const salientes={right:0,wrong:0,blank:0};
 for(let j=primero;j<ultimo;j++)salientes[!a.answers[j]?'blank':f.key[j]===a.answers[j]?'right':'wrong']++;
 return salientes
}
function numeroDelCuadernillo(f,indice){
 if(!f.renumerar)return indice+1;
 let primera=1;
 for(const [numero] of f.labels)if(indice+1>=numero)primera=numero;
 return indice+2-primera;
}
function etiquetaHoja(f,posicion){
 let t=f.labels[0][1];
 for(let pareja of f.labels){if(posicion+1>=pareja[0])t=pareja[1];}
 return t;
}
function pruebaEnHoja(){
 const f=definicionHoja(vistaActual.id),d=db.get(vistaActual.id);
 const repaso=!!vistaActual.record;
 const a=repaso?vistaActual.record:pruebasEnPdf()[vistaActual.id];
 if(!f||!a||a.hash!==f.fingerprint||!esAndroid||!window.Kantu.hasPack(d.ref)){
  return {bar:barraInterior('Práctica con PDF'),body:aviso('Vuelve a abrir el original de esta edición para ver las preguntas.')+filaConEnlace(d.title,'Ver en la biblioteca','file-text',()=>abrirRecurso(d.id))};
 }
 const n=repaso?vistaActual.at:a.at;
 const punto=f.points[n],numeroPagina=vistaActual.folio||punto[0],elegido=a.answers[n],botonGuardar=a.flags[n];
 const enLectura=punto[2]&&numeroPagina===punto[2]&&vistaActual.folio;
 const enPregunta=numeroPagina===punto[0]&&!enLectura;
 const dosColumnas=f.dobleColumna&&enPregunta&&!(f.anchoCompleto||[]).includes(n+1);
 const anchos=dosColumnas?[100,205,253,315]:f.dobleColumna?[100,106,172,253]:[100,f.renumerar?134:117,172,253];
 const desplazamiento=siguiente=>{
   if(siguiente<0||siguiente>=f.length)return;
   vistaActual.folio=0;
   if(repaso)vistaActual.at=siguiente;else{a.at=siguiente;guardarProgreso();}
   actualizarVista(0);
 };
 const saltar=p=>{if(p>=0&&p<=f.last){vistaActual.folio=p;actualizarVista(0)}};
 let guardados=Object.keys(a.answers).length;
 function hoja(){
  let usar=vistaActual.subset||'all';
  let duplas=[['all','Todas'],['doubt','Con duda'],[repaso?'miss':'blank',repaso?'Por repasar':'En blanco']];
  let cuadricula=[];
  for(let i=0;i<f.length;i++){
    if(usar==='doubt'&&!a.flags[i]||usar==='blank'&&a.answers[i]||usar==='miss'&&a.answers[i]===f.key[i])continue;
    const color=repaso?a.answers[i]===f.key[i]?'good':a.answers[i]?'bad':'':a.answers[i]?'selected':'';
    const descripcionCorta='Pregunta '+(i+1)+(a.answers[i]?', marcaste '+a.answers[i]:', en blanco')+(a.flags[i]?', con duda':'');
    cuadricula.push(crearBoton(`<b>${i+1}</b><span>${a.answers[i]||'–'}</span>${a.flags[i]?crearIcono('bookmark',12):''}`,()=>desplazamiento(i),'pb-cell '+color+(i===n?' current':''),`aria-label="${descripcionCorta}"`));
  }
  dialogo('Hoja de respuestas',`<p class="small">Respondidas ${guardados}/${f.length} · Con duda ${Object.keys(a.flags).length}</p>
   ${grupoFiltros(duplas,usar,v=>{vistaActual.subset=v;hoja()})}
   ${cuadricula.length?'<div class="pb-grid">'+cuadricula.join('')+'</div>':'<p>No hay preguntas en este grupo.</p>'}
   ${!repaso?crearBoton('Terminar y corregir',terminar,'solid wide'):''}`,'pb-modal');
 }
 function terminar(){
  const totalEnBlanco=f.length-guardados;
  confirmarAccion('Terminar práctica',totalEnBlanco?'Quedan '+totalEnBlanco+' sin responder. Las preguntas en blanco se mostrarán por separado.':'Ya marcaste todas las respuestas. Puedes consultar tus aciertos por competencia.','Corregir',()=>{
    let historial=S.paperHistory||(S.paperHistory=[]);
    Object.assign(a,estadisticasHoja(f,a),{date:Date.now()});
    historial.unshift(a);S.paperHistory=historial.slice(0,60);
    contarActividad(Math.max(1,guardados));
    delete pruebasEnPdf()[d.id];guardarProgreso();
    mostrar('paperResult',{record:a,zone:'A'},true);
  });
 }
 function elegirOpcion(v){
    if(repaso)return;
    if(a.answers[n]===v)delete a.answers[n];else a.answers[n]=v;
    guardarProgreso();guardados=Object.keys(a.answers).length;
    $$('.pb-answer').forEach(el=>{
      const encendido=el.innerText.trim()===a.answers[n];
      el.classList.toggle('selected',encendido);el.setAttribute('aria-pressed',String(encendido));
    });
    $('.pb-track').innerHTML=barraAvance(guardados,f.length);
 }
 const bloque=etiquetaHoja(f,n);
 const marcador=f.renumerar?'N.º '+numeroDelCuadernillo(f,n)+' del PDF · ':'';
 const origenHorizontal=punto[3]===undefined?89:Math.max(5,punto[3]-11);
 const enfocar=enPregunta?`<span class="pb-pointer" style="top:${punto[1]/10}%;left:${origenHorizontal/10}%" aria-hidden="true"></span>`:'';
 const tituloVisible=repaso?'Revisar · '+(n+1):f.name;
 const volverHoja=()=>{if(!repaso){guardarProgreso();mensajeCorto('Tus marcas se guardaron en este dispositivo.');}volver()};
 const utensilios=botonIcono('list-ordered','Hoja de respuestas',hoja)+(repaso?f.solutions&&f.solutions[n]?crearBoton('Explicar',()=>explicarEnPdf(f,n,a),'plain'):'' :crearBoton('Terminar',terminar,'plain'));
 const reintentar=()=>actualizarVista(0);
 const foto=d.ref.split('/').pop().replace('.pdf','');
 const descripcion=repaso?(elegido===f.key[n]?'Respuesta correcta':(elegido?'Marcaste '+elegido:'En blanco')+' · Clave '+f.key[n]):'';
 const estado=repaso?`<span class="pb-note ${elegido===f.key[n]?'correct':''}">${descripcion}</span>`:crearBoton(crearIcono(botonGuardar?'bookmark-check':'bookmark',16)+(botonGuardar?'Con duda':'Duda'),()=>{
  if(a.flags[n])delete a.flags[n];else a.flags[n]=true;
  guardarProgreso();
  const encendido=a.flags[n],el=$('.pb-flag');el.setAttribute('aria-pressed',String(!!encendido));
  el.innerHTML=crearIcono(encendido?'bookmark-check':'bookmark',16)+(encendido?'Con duda':'Duda');
 },'pb-flag',`aria-label="Marcar duda" aria-pressed="${!!botonGuardar}"`);
 function alFinalizar(){
  const puntajeTotal=$('#pb-page'),imagenActual=$('#pb-img');
  const aplicar=()=>{
    if(!puntajeTotal.isConnected)return;
    if(dosColumnas||f.dobleColumna&&enPregunta&&vistaActual.scale>1){
     puntajeTotal.scrollLeft=Math.max(0,imagenActual.clientWidth*origenHorizontal/1000-9);
    }else puntajeTotal.scrollLeft=vistaActual.scale===1?(imagenActual.clientWidth-puntajeTotal.clientWidth)/2:Math.max(0,imagenActual.clientWidth*.086-13);
    puntajeTotal.scrollTop=enPregunta?Math.max(0,imagenActual.clientHeight*punto[1]/1000-18):0;
  };
  imagenActual.addEventListener('load',aplicar);
  imagenActual.addEventListener('error',()=>{$('#pb-error').hidden=false;imagenActual.hidden=true;});
  if(imagenActual.complete){if(imagenActual.naturalWidth)aplicar();else{$('#pb-error').hidden=false;imagenActual.hidden=true;}}
  if(window.ResizeObserver){
   let soloLectura=new ResizeObserver(()=>{if(!puntajeTotal.isConnected)soloLectura.disconnect();else if(imagenActual.naturalWidth)aplicar()});soloLectura.observe(puntajeTotal);
  }
 }
 return {bar:barraInterior(tituloVisible,utensilios,volverHoja),cls:'pb-practice',hideNav:true,after:alFinalizar,body:`
 <div class="pb-header"><span>${escapar(bloque)} · ${marcador}<b>${n+1}/${f.length}</b></span>${estado}</div>
 <div class="pb-track">${barraAvance(repaso?n+1:guardados,f.length)}</div>
 <div class="pb-stage"><div id="pb-page" tabindex="0" aria-label="Página del cuadernillo" class="pb-page">
 <div class="pb-scroll" style="width:${anchos[vistaActual.scale||0]}%">${enfocar}<img id="pb-img" alt="Página ${numeroPagina} de ${escapar(f.name)}" src="hoja/${foto}/${numeroPagina}.png" style="width:100%"></div>
 <div id="pb-error" hidden>${aviso('No se pudo abrir esta página. Comprueba el PDF en la biblioteca.') }${crearBoton('Volver a cargar',reintentar,'plain wide')}</div>
 </div></div>
 <div class="pb-folio">
 ${botonIcono('chevron-left','Página anterior',()=>saltar(numeroPagina-1),'',numeroPagina<=1?'disabled':'')}
 <b>Pág. ${numeroPagina}</b>
 ${botonIcono('chevron-right','Página siguiente',()=>saltar(numeroPagina+1),'',numeroPagina>=f.last?'disabled':'')}
 ${punto[2]&&enPregunta?crearBoton('Lectura',()=>saltar(punto[2]),'plain'):!enPregunta?crearBoton('Pregunta',()=>saltar(0),'plain'):''}
 ${botonIcono('zoom-out','Reducir',()=>{vistaActual.scale=(vistaActual.scale||0)-1;actualizarVista(0)},'',!vistaActual.scale?'disabled':'')}
 ${botonIcono('zoom-in','Ampliar',()=>{vistaActual.scale=(vistaActual.scale||0)+1;actualizarVista(0)},'',vistaActual.scale===3?'disabled':'')}
 </div>
 <div class="pb-answers" role="group" aria-label="Opciones, pregunta ${n+1}">
 ${f.options.split('').map(v=>crearBoton(v,()=>elegirOpcion(v),'pb-answer '+(repaso?(f.key[n]===v?'good':v===elegido?'bad':''):v===elegido?'selected':''),`aria-pressed="${elegido===v}" ${repaso?'disabled':''}`)).join('')}
 </div>
 <div class="pb-next">${crearBoton(crearIcono('chevron-left',20)+'Anterior',()=>desplazamiento(n-1),'outline',n===0?'disabled':'')}
 ${n+1===f.length?crearBoton(repaso?'Ver resultado':'Corregir',repaso?volver:terminar,'solid'):crearBoton('Siguiente'+crearIcono('chevron-right',20),()=>desplazamiento(n+1),'solid')}</div>`};
}
function practicarDesdePruebaBeca(f,a){
 if(f.group!=='Beca 18'||f.length!==60||f.labels.length!==2||f.labels[1][0]!==31)return '';
 const porArea=new Map(f.labels.map(([inicio,nombre])=>[nombre,estadisticasHoja(f,a,inicio-1,inicio+29).right]));
 if(!porArea.has('Lectura')||!porArea.has('Matemática'))return '';
 return filaConEnlace('Probar con mis aciertos','Simula el puntaje con las reglas de 2027','calculator',()=>mostrar('puntajeBeca',{zone:'A',pruebaBeca:{nombre:f.name,lectura:porArea.get('Lectura'),matematica:porArea.get('Matemática')}}));
}
function resultadoEnHoja(){
 const a=vistaActual.record,f=definicionHoja(a.doc),d=db.get(a.doc);
 const listo=esAndroid&&window.Kantu.hasPack(d.ref);
 const porcentaje=Math.round(100*a.right/f.length);
 const filtro=vistaActual.results||'all';
 const elegirOpcion=llave=>{vistaActual.results=llave;actualizarVista()};
 const observaciones=f.observaciones||{};
 const filtros=[['all','Todas'],['wrong','Errores'],['blank','En blanco'],['marked','Con duda']];
 if(Object.keys(observaciones).length)filtros.push(['revisar','Para contrastar']);
 const puntos=f.descuento===undefined?'':String(a.right-a.wrong*f.descuento).replace('.',',');
 const identificadores=Array.from({length:f.length},(_,i)=>i).filter(i=>filtro==='all'||filtro==='wrong'&&a.answers[i]&&a.answers[i]!==f.key[i]||filtro==='blank'&&!a.answers[i]||filtro==='marked'&&a.flags[i]||filtro==='revisar'&&observaciones[i+1]);
 const abrir=i=>mostrar('paper',{zone:'A',id:a.doc,record:a,at:i,scale:1});
 return {bar:barraInterior('Resultado'),cls:'article',body:`
 ${crearEtiqueta(f.name,'clipboard-check')}
 <div class="score summary">${anilloPuntaje(porcentaje)}<div><h2>${a.right} de ${f.length} aciertos</h2><p>${contar(a.wrong,'incorrecta')} · ${a.blank} en blanco</p></div></div>
 ${puntos?`<div class="paper-help pb-puntaje"><b>${puntos} de ${f.length} puntos de práctica</b><p>${contar(a.right,'acierto')} menos ${contar(a.wrong,'error','errores')} × ${String(f.descuento).replace('.',',')}. El cálculo usa la clave publicada. El resultado es orientativo.</p></div>`:'<p class="fine">Comparación con las claves publicadas. Esta proporción de aciertos es una referencia para estudiar.</p>'}
 ${f.labels.length>4?`<details class="pb-areas"><summary>Resultados por área · ${f.labels.length}</summary>`:''}
 ${f.labels.length>4?'':encabezado('Por competencia')}
 ${f.labels.map(([primero,rotuloVisible],j)=>{
   const inferior=primero-1,altoValor=(f.labels[j+1]||[f.length+1])[0]-1;
   const estadisticas=estadisticasHoja(f,a,inferior,altoValor);
   return `<div class="breakdown"><div class="line"><b>${escapar(rotuloVisible)}</b><b>${estadisticas.right}/${altoValor-inferior}</b></div>${barraAvance(estadisticas.right,altoValor-inferior,rotuloVisible)}<small>${contar(estadisticas.wrong,'incorrecta')} · ${estadisticas.blank} en blanco</small></div>`;
 }).join('')}
 ${f.labels.length>4?'</details>':''}
 ${f.claveExterna?filaConEnlace('Consultar la clave publicada',db.get(f.claveExterna).title,'file-check',()=>abrirRecurso(f.claveExterna)):filaConEnlace('Consultar el cuadernillo',listo?'Ver las claves en el PDF original':'Volver a obtener el PDF','file-text',()=>listo?leerPdf(d.ref,d.title,f.last+1,d.toc):abrirRecurso(d.id))}
 ${practicarDesdePruebaBeca(f,a)}
 ${cuadernoSoluciones(f)}
 ${encabezado('Tus respuestas')}
 ${grupoFiltros(filtros,filtro,elegirOpcion)}
 ${filtro==='revisar'?'<p class="fine">Una clave puede admitir otra interpretación. Toca una fila para ver la explicación y las fuentes disponibles.</p>':''}
 <div class="lines">${identificadores.map(i=>{
  let ok=a.answers[i]===f.key[i];
  return crearBoton(`<span class="pb-chip ${ok?'good':a.answers[i]?'bad':''}">${i+1}</span><span class="grow"><b>${a.answers[i]?'Marcaste '+a.answers[i]:'En blanco'} · Clave ${f.key[i]}</b><small>${escapar(etiquetaHoja(f,i))}${f.renumerar?' · N.º '+numeroDelCuadernillo(f,i):''} · Pág. ${f.points[i][0]}${a.flags[i]?' · Con duda':''}${observaciones[i+1]?' · Para contrastar':''}</small></span>${crearIcono(ok?'circle-check':'chevron-right',20)}`,()=>listo&&filtro!=='revisar'?abrir(i):f.solutions&&f.solutions[i]?explicarEnPdf(f,i,a):abrirRecurso(d.id),'list-row');
 }).join('')||'<p>No hay preguntas en este grupo.</p>'}</div>`};
}

