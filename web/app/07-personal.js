const estrategiasIA={
 tutor:['Tutor paso a paso','Explícame una idea por vez con un ejemplo de mi entorno. Primero pregúntame qué sé. Haz una pregunta breve después de cada paso y espera mi respuesta. Si fallo, dame una pista antes de explicar el error.'],
 questions:['Simular un examen','Prepara cinco ejercicios originales de dificultad creciente. Mezcla alternativas y respuesta corta. Muéstrame uno por vez, espera mi respuesta, registra mis errores y, al final, puntúa de 0 a 5 con una explicación de cada solución.'],
 memory:['Tarjetas de repaso','Crea seis tarjetas breves de recuerdo activo. Muéstrame solo el frente de una tarjeta, espera mi respuesta y explícame el reverso. Vuelve a preguntarme al final lo que no pude explicar.'],
 sources:['Investigar un tema','Propón una pregunta de investigación que pueda responder con fuentes peruanas. Distingue una fuente primaria de una secundaria, sugiere palabras de búsqueda y ayúdame a citar el documento y la página. No inventes referencias si no puedes abrirlas.'],
 oral:['Preparar una exposición','Ayúdame a ordenar una exposición de tres minutos con una pregunta inicial, un ejemplo local y una conclusión. Déjame practicar y evalúa claridad, evidencia y orden con sugerencias concretas.'],
 verify:['Revisar mi procedimiento','Espera a que te muestre mis pasos. Revisa el primero donde haya un error, señala qué supuesto falla y hazme una pregunta para corregirlo. No resuelvas lo restante hasta que lo intente.']
};
function vistaIA(){
 const seccion=vistaActual.filter||S.zone,claseRecurso=vistaActual.method||'tutor';
 function indicaciones(){let apariencia=(vistaActual.text||'').trim()||'el tema que te voy a indicar';
  let universidad=seccion==='C'?'un estudiante de '+nombreGrado(vistaActual.grade||S.grade):seccion==='A'?'una persona que se prepara para postular a '+(db.get(S.univ)||D.schools[0]).short:'un estudiante universitario de '+(db.get(S.major)||{name:'primeros ciclos'}).name;
  return 'Actúa como docente para '+universidad+' en Perú. Trabajaremos '+apariencia+'. '+estrategiasIA[claseRecurso][1]+' Ajusta el vocabulario a mi nivel. Usa ejemplos peruanos, distingue datos y suposiciones y verifica tus conclusiones.';
 }
 return {bar:barraInterior('Estudiar con IA'),body:`<p class="muted">Prepara una instrucción para copiar en el asistente que prefieras. Esta app no envía tus datos a la IA.</p>
 ${selectorSegmentado(Object.entries(etiquetaSeccion),seccion,v=>{vistaActual.filter=v;actualizarVista()},'zones','Perfil')}
 ${seccion==='C'?eleccionGrado(vistaActual.grade||S.grade,v=>{vistaActual.grade=v;actualizarVista()}):''}
 ${selector('¿Qué quieres hacer?',Object.keys(estrategiasIA).map(k=>[k,estrategiasIA[k][0]]),claseRecurso,v=>{vistaActual.method=v;actualizarVista()})}
 <label class="select-label" for="ai-topic">Tema</label><input id="ai-topic" maxlength="140" placeholder="Ej. fracciones en el mercado" value="${escapar(vistaActual.text||'')}" ${accion(e=>{vistaActual.text=e.target.value;$('#built-prompt').textContent=indicaciones()},'input')}>
 ${encabezado('Tu prompt')}<div id="built-prompt" class="prompt">${escapar(indicaciones())}</div>
 ${crearBoton(crearIcono('copy',19)+'Copiar prompt',()=>copiarTexto(indicaciones()),'solid wide')}
 ${aviso('Si eres menor, pide ayuda a un adulto. No compartas documentos, nombres, fotos ni datos privados. Contrasta las respuestas con tus fuentes.','shield-check')}
 <p class="small">En cada tema encontrarás otro prompt específico para esa lección.</p>`,cls:'article'};
}
function filaIntento(a){
 return crearBoton(`<span class="round-score">${a.pct}%</span><span class="grow"><b>${escapar(a.title)}</b><small>${fechaCorta(a.at)} · ${a.correct} de ${a.ids.length} aciertos</small></span>${crearIcono('chevron-right',18,'dim')}`,()=>mostrar('result',{run:a,zone:a.zone}),'list-row');
}
function vistaIntentos(){
 return {bar:barraInterior('Mis pruebas'),body:S.attempts.length?`<p class="small muted">Se guardan las 100 pruebas más recientes en este dispositivo.</p><div class="lines">${S.attempts.map(filaIntento).join('')}</div>`:sinContenido('history','Todavía no hay resultados','Cuando termines una prueba, aquí podrás revisar cada respuesta.',crearBoton('Ir a Práctica',()=>irAInicio('practice'),'solid'))};
}
function vistaErrores(){
 const z=vistaActual.zone||'',g=vistaActual.grade||0;
 const porResolver=preguntasRepaso(z,g);
 return {bar:barraInterior('Para repasar'),body:porResolver.length?`<p class="muted small">Preguntas que fallaste, dejaste en blanco o resolviste con una pista. Saldrán de esta lista cuando aciertes sin ayuda.</p>
 ${crearBoton(crearIcono('target',19)+'Repasar '+Math.min(30,porResolver.length),()=>iniciarPrueba(porResolver.slice(0,30),'Repaso personal',z||preguntas.get(porResolver[0]).zone),'solid wide')}
 ${encabezado(contar(porResolver.length,'pregunta'))}
 ${zonaFiltrada(()=>paginar(porResolver,id=>{const q=preguntas.get(id);
 return filaConEnlace(q.topic,etiquetaSeccion[q.zone]+' · '+q.subject,categoriaDe(q.subject)[2],()=>iniciarPrueba([q.id],q.topic,q.zone));
 }))}`:sinContenido('circle-check-big','Sin pendientes','Completa una prueba para detectar qué temas debes repasar.',crearBoton('Practicar ahora',()=>irAInicio('practice'),'solid'))};
}
function vistaAvance(){
 const z=vistaActual.filter||'';
 const n=estadisticasEstudio(z);
 const porResolver=preguntasRepaso(z);
 const completados=S.done.map(id=>db.get(id)).filter(d=>d&&(!z||d.zone===z));
 const porcentaje=n.tries?Math.round(n.right/n.tries*100):0;
 const dias=Array.from({length:7},(_,i)=>{let t=new Date();t.setDate(t.getDate()-6+i);return [diaLocal(t),'DLMMJVS'[t.getDay()]]});
 const sesiones=S.attempts.filter(a=>!z||a.zone===z);
 return {bar:barraPrincipal('Mi avance',botonIcono('settings','Ajustes',()=>mostrar('settings'))),body:`
 ${grupoFiltros([['','Todo'],...Object.entries(etiquetaSeccion)],z,v=>{vistaActual.filter=v;actualizarVista()},'progress-filters')}
 <div class="score summary">${anilloPuntaje(porcentaje)}<div><h2>${n.tries?'Aciertos':'Tu punto de partida'}</h2><p>${n.tries?n.right+' de '+contar(n.tries,'respuesta'):'Estudia y resuelve tu primera práctica.'}</p></div></div>
 <div class="numbers"><div><b>${completados.length}</b>Estudiados</div><div><b>${sesiones.length}</b>Pruebas</div><div><b>${porResolver.length}</b>Por repasar</div></div>
 ${!z||z==='C'?'<div class="carry">'+filaConEnlace('Informe por grado','Colegio · Recomendaciones y PDF','file-check',()=>mostrar('informe',{zone:'C',grade:S.grade}))+'</div>':''}
 ${!z?encabezado('Últimos 7 días')+`<div class="week">${dias.map(([fecha,rotuloVisible])=>`<div aria-label="${fecha} ${S.days[fecha]?'con actividad':'sin actividad'}"><span class="${S.days[fecha]?'on':''}">${S.days[fecha]?crearIcono('check',17):fecha.slice(-2)}</span><small>${rotuloVisible}</small></div>`).join('')}</div>`:''}
 ${porResolver.length?`<div class="carry">${filaConEnlace('Volver a practicar',contar(porResolver.length,'pregunta para repasar','preguntas para repasar'),'rotate-ccw',()=>mostrar('mistakes',{zone:z}))}</div>`:''}
 ${n.byCourse.length?encabezado('Por curso')+
 n.byCourse.slice(0,vistaActual.expand?1000:5).map(a=>`<div class="breakdown"><div class="line"><span>${escapar(a.q.subject)}</span><b>${a.right}/${a.tries}</b></div>
 ${barraAvance(a.right,a.tries,a.q.subject)}<small>${a.q.zone==='C'?nombreGrado(a.q.grade):etiquetaSeccion[a.q.zone]} · ${a.miss?contar(a.miss,'por repasar','por repasar'):'Sin errores pendientes'}</small></div>`).join('')+
 (!vistaActual.expand&&n.byCourse.length>5?crearBoton('Mostrar todos mis cursos',()=>{vistaActual.expand=true;actualizarVista()},'plain wide'):'')+`<p class="fine">Se cuentan todos los intentos corregidos. Las respuestas con pista también se incluyen. Esta medida solo describe tu práctica en Kantu.</p>`:crearBoton('Empezar a practicar',()=>irAInicio('practice'),'solid wide')}
 ${sesiones.length?encabezado('Pruebas recientes',crearBoton('Ver todas',()=>mostrar('history'),'plain'))+`<div class="lines">${sesiones.slice(0,3).map(filaIntento).join('')}</div>`:''}
 ${!z||z==='A'?historialEnPdf():''}
 ${encabezado('Mi espacio')}
 <div class="lines">
 ${filaConEnlace('Guardados',contar(S.marked.length,'recurso'),'bookmark',()=>mostrar('saved'))}
 ${filaConEnlace('Mis escritos',contar(listaEscritos().length,'texto')+' · Borradores y revisiones','book-copy',()=>mostrar('escritos'))}
 ${filaConEnlace('Mis apuntes',contar(Object.keys(S.notes).length,'apunte'),'notebook-pen',()=>mostrar('notes'))}
 ${!z||z==='C'?enlaceMeta(S.grade):''}
 ${enlaceRepaso(z||S.zone,(z||S.zone)==='C'?S.grade:0)}
 ${filaConEnlace('Temas estudiados',contar(completados.length,'tema'),'circle-check',()=>mostrar('completed',{filter:z}))}
 ${filaConEnlace('Historial de pruebas','Revisa resultados y soluciones','history',()=>mostrar('history'))}
 ${filaConEnlace('Ajustes','Apariencia, lectura y créditos','settings',()=>mostrar('settings'))}</div>`,cls:'article'};
}
function vistaEstudiados(){
 const elementos=S.done.map(k=>db.get(k)).filter(d=>d&&(!vistaActual.filter||d.zone===vistaActual.filter));
 return {bar:barraInterior('Temas estudiados'),body:elementos.length?zonaFiltrada(()=>paginar(elementos,filaSencilla)):sinContenido('book-open-check','Aquí verás tus temas','Al terminar de estudiar una ficha, márcala como estudiada.')};
}
function vistaApuntes(){
 const entradas=Object.entries(S.notes).filter(([id,cadena])=>db.has(id)&&cadena.trim());
 function exportarApuntes(){
   const cadena='Mis apuntes · Kantu Perú\n\n'+entradas.map(([id,n])=>db.get(id).title+'\n'+n).join('\n\n');
   if(esAndroid)window.Kantu.notes(cadena);else copiarTexto(cadena);
 }
 return {bar:barraInterior('Mis apuntes',entradas.length?botonIcono('download','Exportar apuntes',exportarApuntes):''),body:!entradas.length?sinContenido('notebook-pen','Un lugar para tus ideas','Abre Mis apuntes dentro de una ficha para escribir. Se guardarán aquí.'):`
 ${crearBoton(crearIcono('file-down',18)+'Exportar en texto',exportarApuntes,'outline wide')}
 ${campoBusqueda('Buscar en mis apuntes')}
 ${zonaFiltrada(()=>paginar(filtrarPor(entradas,vistaActual.query,a=>db.get(a[0]).title+' '+a[1]),([id,t])=>filaConEnlace(db.get(id).title,t.length>200?t.slice(0,197)+'…':t,'pencil',()=>abrirRecurso(id,{openNote:true}))))}`};
}
function vistaAjustes(){
 return {bar:barraInterior('Ajustes'),body:`
 ${encabezado('Apariencia')}
 ${selectorSegmentado([['auto','Sistema'],['dia','Clara'],['noche','Oscura']],S.theme,v=>{S.theme=v;guardarProgreso();actualizarVista()},'','Tema de color')}
 ${encabezado('Tamaño de texto')}
 ${selectorSegmentado([[1,'Normal'],[1.13,'Grande'],[1.27,'Mayor']],S.size,v=>{S.size=v;guardarProgreso();actualizarVista()},'','Tamaño de texto')}
 <p class="sample">Un tema a la vez, a tu propio ritmo. Elige el tamaño que te resulte más fácil de leer.</p>
 ${encabezado('Lectura en voz alta')}
 ${selectorRitmo()}
 ${esAndroid?crearBoton(crearIcono('volume-2',18)+'Probar la voz',()=>leerEnVozAlta('En la costa, la sierra y la selva del Perú hay muchas formas de aprender.'),'outline wide prueba-ritmo'):''}
 <p class="small">Para leer en voz alta fichas y libros, Kantu usa una voz en español que tengas instalada sin conexión en Android.</p>
 ${encabezado('Escucha y dictados en español')}
 ${selectorSegmentado([['kantu','Kantu'],['equipo','Android']],S.vozEscucha||'kantu',v=>{S.vozEscucha=v;guardarProgreso();actualizarVista()},'','Voz de los dictados en español')}
 <p class="small">${S.vozEscucha==='equipo'?'Usas la voz en español instalada en el celular. Para volver a los audios incluidos, elige Kantu.':'Las prácticas de escucha y sus dictados incluyen una voz en español. Funcionan sin descargar voces adicionales.'}</p>
 ${encabezado('Voz del curso de Inglés')}
 ${selectorSegmentado([['kantu','Kantu'],['equipo','Android']],S.vozIngles||'kantu',v=>{S.vozIngles=v;guardarProgreso();actualizarVista()},'','Voz de Inglés')}
 <p class="small">${S.vozIngles==='equipo'?'Usa una voz en inglés instalada sin conexión en el equipo. Para volver a los audios incluidos, elige Kantu.':'Las frases y el vocabulario ilustrado usan audios incluidos en la aplicación. Puedes cambiar de voz para escuchar otra pronunciación.'}</p>
 ${encabezado('Datos en este dispositivo')}
 <p class="small">Kantu conserva tu avance, tus favoritos, tus apuntes y tus escritos en el teléfono. Borrar los datos de la aplicación o desinstalarla elimina esta información. Los archivos que guardes aparte seguirán en su carpeta.</p>
 <div class="lines">${filaConEnlace('Exportar mis apuntes','Texto sin formato','notebook-pen',()=>mostrar('notes'))}
 ${filaConEnlace('Fuentes y créditos','Kantu Perú '+versionKantu,'info',()=>mostrar('about'))}</div>`,cls:'article'};
}
function vistaCreditos(){
 const n=D.books.reduce((s,x)=>s+x.pages,0);
 return {bar:barraInterior('Fuentes y créditos'),body:`
 <div class="brand"><img src="art/kantu.svg" alt=""><span>Kantu <i>Perú</i></span></div>
 <p>Edición educativa independiente, sin fines comerciales. Contenido preparado en diciembre de 2026. Las referencias externas pueden actualizarse.</p>
 ${encabezado('Cómo se prepararon los temas')}
 <p>Las fichas escolares usan como guía el Currículo Nacional y los programas de primaria y secundaria del Ministerio de Educación del Perú. El orden de estudio y las actividades son propios. Los cursos pueden variar según el contexto, la lengua y la escuela.</p>
 <p>El banco de práctica de admisión contiene ejercicios originales. Los exámenes de instituciones y sus claves se identifican por separado. Las explicaciones de Kantu son independientes. Las carreras y los ciclos son rutas de orientación. Consulta el plan de tu institución.</p>
 ${encabezado('Qué puedes usar sin conexión')}
 <p>Están en el dispositivo las fichas, las ilustraciones, el atlas, las lecturas, las videoclases visuales, los resúmenes de investigación, los simulacros y los PDF, entre ellos ${n} páginas de libros abiertos. Las publicaciones que llevan el rótulo de descarga necesitan conexión la primera vez. También se requiere internet para visitar enlaces o consultar a un asistente externo.</p>
 <p>Kantu se conecta a las instituciones que publican los PDF solo cuando pides descargarlos. En Biblioteca del Perú puedes revisar el espacio y quitar tus descargas. Tus prácticas, notas y progreso permanecen en este dispositivo. El navegador y el asistente que elijas tienen sus propias políticas.</p>
 ${encabezado('Autoría')}
 <p>Los textos de las fichas y simulacros son material de apoyo generado con asistencia de IA. Contrasta cualquier duda con las referencias y con tus docentes. La aplicación no representa al MINEDU ni a las universidades.</p>
 <p>Libros de OpenStax, Rice University. Cada ficha del libro identifica a los autores y las condiciones CC BY 4.0 o CC BY-NC-SA 4.0. Cada fotografía y lectura tiene su crédito y enlace de procedencia. Las ilustraciones principales se crearon para Kantu con IA.</p>
 <p>Íconos de Lucide. Tipos de letra Plus Jakarta Sans y DM Sans bajo SIL Open Font License. Se incluyen sus avisos en la aplicación.</p>
 <p>Los pictogramas educativos de Twemoji se reproducen en las fichas con su tamaño y disposición adaptados. © Twitter, Inc. y otros autores, licencia CC BY 4.0.</p>
 ${enlaceExterno('Twemoji · Gráficos y atribución','https://github.com/jdecked/twemoji') }
 ${enlaceExterno('Creative Commons Atribución 4.0','https://creativecommons.org/licenses/by/4.0/deed.es') }
 ${avisosBiblioteca()}
 <div class="lines">${filaConEnlace('Recursos institucionales','Consulta en línea','globe',()=>mostrar('links'))}${filaConEnlace('Libros y licencias','Textos abiertos','book-open',()=>mostrar('books'))}</div>`,cls:'article'};
}
function avisosBiblioteca(){
 return (D.licenses||[]).map(v=>`<details class="details"><summary>${escapar(v[0])}${crearIcono('chevron-down',18)}</summary><p class="fine legal">${escapar(v[1])}</p></details>`).join('');
}

