// Las preguntas apuntan a una parte concreta de la edición guardada en el equipo.
function obrasConPreguntas(){
 return D.readings.filter(d=>d.pruebaLiteraria?.length);
}
function avanceEnObra(d){
 const historial=d.pruebaLiteraria.map(id=>S.logs[id]).filter(Boolean);
 const seguras=historial.filter(x=>x.last&&!x.assist).length;
 return {vistas:historial.length,seguras,estado:!historial.length?'pendiente':seguras===d.pruebaLiteraria.length?'logrado':'refuerzo'};
}
function botonObras(){
 const obras=obrasConPreguntas();
 if(!obras.length)return '';
 const total=obras.reduce((n,d)=>n+d.pruebaLiteraria.length,0);
 return filaConEnlace('Literatura peruana',contar(obras.length,'obra')+' · '+contar(total,'pregunta')+' de admisión','book-open-text',()=>mostrar('literatura',{zone:'A'}),'','acceso-obras');
}
function practicaDeObra(d){
 if(!d.pruebaLiteraria?.length)return '';
 const a=avanceEnObra(d),n=d.pruebaLiteraria.length;
 return filaConEnlace('Practicar para Admisión',a.vistas?a.seguras+' de '+n+' aciertos sin ayuda':n+' preguntas con solución y pasaje de consulta','target',()=>iniciarPrueba(d.pruebaLiteraria.slice(),d.title,'A'),'','practica-de-obra');
}
function verTextoDeSolucion(q){
 if(q.kind!=='bank'||!q.readingId||!q.parteObra)return '';
 const d=db.get(q.readingId);
 if(!d)return '';
 const aclaracion=d.partesLibro>1?' · Parte '+q.parteObra:'';
 return filaConEnlace('Comprobar en el texto',d.title+aclaracion,'book-open-text',()=>abrirRecurso(d.id,{lecturaGuiada:q.parteObra-1,ejercicioObra:q.id,enfocarPasaje:true,zone:'A'}),'','pasaje-de-obra');
}
function vistaLiteratura(){
 const obras=obrasConPreguntas(), filtro=vistaActual.estado||'', autor=vistaActual.autor||'';
 const totales=obras.map(d=>avanceEnObra(d)),listos=totales.filter(a=>a.estado==='logrado').length;
 const autores=sinRepetidos(obras.map(d=>d.author)).sort(porNombre);
 const elegir=(k,t)=>{vistaActual[k]=t;vistaActual.take=12;actualizarVista(0)};
 const tarjeta=d=>{
  const a=avanceEnObra(d),n=d.pruebaLiteraria.length;
  const estado=a.vistas?a.seguras+' de '+n+' aciertos sin ayuda':n+' preguntas';
  const practicar=()=>iniciarPrueba(d.pruebaLiteraria.slice(),d.title,'A');
  return `<article class="obra-y-prueba" data-obra="${d.id}">
  ${crearBoton(portadaPeru(d)+'<span class="grow"><small>'+escapar(d.genero)+'</small><b>'+escapar(d.title)+'</b><span>'+escapar(d.author)+'</span></span>',()=>abrirRecurso(d.id,{zone:'A'}),'portada-prueba')}
  <div class="line estado-obra"><small>${estado}</small>${a.estado==='logrado'?crearIcono('check-check',19,'good'):''}</div>
  <div class="row-buttons">${crearBoton(crearIcono('book-open',17)+'Leer',()=>abrirRecurso(d.id,{zone:'A'}),'outline wide leer-obra')}
  ${crearBoton(crearIcono('target',17)+(a.estado==='logrado'?'Repetir':'Practicar'),practicar,'solid wide probar-obra')}</div></article>`;
 };
 return {bar:barraInterior('Literatura peruana'),cls:'article',body:`
  <div class="entrada-textos"><div class="line">${crearEtiqueta('Admisión')}<b>${listos} de ${obras.length} obras</b></div>
   <h1>Del libro al examen</h1>
   <p>Lee sin conexión o empieza por las preguntas. Cada solución te lleva al pasaje que la sustenta.</p>
   ${barraAvance(listos,obras.length,'Obras con todas las respuestas correctas sin ayuda')}
   <details class="como-avanzo"><summary>Cómo se mide el avance</summary>Se toma tu última respuesta a cada pregunta. Una obra queda lograda cuando aciertas todas sin usar pistas. Si ya empezaste y aún falta algún acierto, la encontrarás en «Por reforzar».</details>
  </div>
  ${campoBusqueda('Buscar título o autor')}
  <div class="criterios-libro filtros-lit">
  <div>${selector('Avance',[['','Todas'],['pendiente','Sin empezar'],['refuerzo','Por reforzar'],['logrado','Logradas']],filtro,t=>elegir('estado',t),'estado-obra')}</div>
  <div>${selector('Autoría',[['','Todas'],...autores.map(a=>[a,a])],autor,t=>elegir('autor',t),'filtro-obra')}</div>
  </div>
  ${zonaFiltrada(()=>{
    const lista=filtrarPor(obras,vistaActual.query,d=>[d.title,d.author,d.genero].join(' ')).filter(d=>(!autor||autor===d.author)&&(!filtro||avanceEnObra(d).estado===filtro));
    const limpiar=()=>{Object.assign(vistaActual,{autor:'',query:'',estado:'',take:12});actualizarVista(0)};
    return encabezado(contar(lista.length,'obra'),crearBoton('Limpiar',limpiar,'plain'))+
      (lista.length?paginar(lista,tarjeta,'practicas-literarias',12):sinContenido('book-open','Sin coincidencias','Prueba con otra búsqueda o cambia el filtro.'));
  })}`};
}
