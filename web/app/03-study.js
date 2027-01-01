function graficoDe(d,pequeno=false){
 let imagen=d.artInfo;
 if(imagen&&imagen.path)return `<img class="study-img" src="${escapar(imagen.path)}" alt="${escapar(imagen.alt||d.title)}" loading="lazy">`;
 let foto=(d.photo&&db.get(d.photo))||null;
 if(foto)return `<img class="study-img" src="${escapar(foto.image)}" alt="${escapar(foto.title)}" loading="lazy">`;
 return `<div class="study-icon" ${colorDelCurso(d.subject)}>${simboloCurso(d.subject,'xl',true)}${pequeno?'':`<b>${escapar(d.subject)}</b>`}</div>`;
}
function esquemaDe(d){
 if(d.diagram&&d.diagram.items)return d.diagram;
 return {title:'Ideas clave',items:d.sections.slice(0,4).map(s=>({label:s.title,detail:(s.text.match(/^.{16,230}?[.!?](?:\s|$)/)||[s.text])[0]}))};
}
function dibujarEsquema(d,compacto=false){
 const esquema=esquemaDe(d);
 return `<div class="poster ${compacto?'compact':''}" ${colorDelCurso(d.subject)}>
 <div class="poster-top"><span>${escapar(d.subject)}</span><span>${escapar(nivelDelTema(d))}</span></div>
 <h2>${escapar(d.title)}</h2><div class="poster-art">${graficoDe(d)}</div>
 <h3>${escapar(esquema.title)}</h3>
 <div class="diagram-items">${esquema.items.map((elemento,i)=>`<div><span class="num">${i+1}</span><div><b>${escapar(elemento.label)}</b><p>${escapar(elemento.detail)}</p></div></div>`).join('')}</div>
 <div class="poster-note"><b>Para recordar</b><p>${escapar(d.takeaway||d.intro)}</p></div>
 </div>`;
}
function pasosExplicados(etapas){
 return `<ol class="steps">${etapas.map((a,i)=>`<li><span class="num">${i+1}</span><p>${escapar(a)}</p></li>`).join('')}</ol>`;
}
function indicacionesTutor(d){
 if(esTextoDeAdmision(d))return `Entrena mi comprensión de textos para una prueba de admisión en Perú. La habilidad es ${d.habilidad.toLocaleLowerCase('es')}. Lee el siguiente texto de práctica. Primero pregúntame qué evidencia usaría. Espera mi respuesta antes de dar una pista. Contrasta mis inferencias con las palabras exactas del texto y luego plantea otra pregunta del mismo nivel.\n\n${d.textoBase.join('\n\n')}\n\n${d.q}\n${d.options.map((v,i)=>String.fromCharCode(65+i)+') '+v).join('\n')}`;
 return `Actúa como tutor de ${d.subject} para una prueba peruana de admisión. El tema es «${d.topic}». Propón un problema nuevo inspirado en esta pregunta y conserva su nivel de dificultad. Dame una pista por vez y espera mi razonamiento. Al final contrasta las alternativas y justifica la clave. Pregunta de referencia: ${d.q}`;
}
function bloqueIA(d,indicaciones='',abierto=false){
 const contenidoPrincipal=indicaciones||d.prompt||indicacionesTutor(d);
 const textoFrase=d.zone==='C'&&d.grade<=6?'Úsalo con una persona adulta. ':'';
 return `<details class="details ai" ${abierto?'open':''}><summary>${crearIcono('sparkles',22)} Estudiar con IA${crearIcono('chevron-down',18)}</summary>
 <p class="small">${textoFrase}Copia el prompt y pégalo en tu asistente. Evita los datos personales y verifica la respuesta con las fuentes.</p>
 <div class="prompt">${escapar(contenidoPrincipal)}</div>
 ${crearBoton(crearIcono('copy',18)+'Copiar prompt',()=>copiarTexto(contenidoPrincipal),'outline wide')}</details>`;
}
function accionesPdf(archivo,tituloVisible,numeroPagina=0,indicePdf=[]){
 return `<div class="pdf-actions">${crearBoton(crearIcono('file-text',20)+'Abrir PDF',()=>leerPdf(archivo,tituloVisible,numeroPagina,indicePdf),'solid wide')}${crearBoton(crearIcono('download',19)+'Guardar',()=>descargar(archivo,tituloVisible),'outline wide')}</div>`;
}
function controlLectura(contenidoPrincipal){
 return crearBoton(crearIcono(vozActiva?'volume-x':'volume-2',18)+(vozActiva?'Detener':'Escuchar'),()=>leerEnVozAlta(contenidoPrincipal),'plain tts',`aria-pressed="${vozActiva}"`)
}
function retoInvestigacion(d){return `<div class="investigate"><h3>${crearIcono('microscope',21)} Investiga</h3><p>${escapar(d.research)}</p></div>`;}
function textoAfinidad(d){
 return normalizar([d.title,d.subject,d.intro,d.grade,d.topic||''].join(' '));
}
function puntajeAfinidad(d,elemento){
 if(elemento.kind==='videos'&&elemento.lessons?.includes(d.id))return 1000-elemento.lessons.indexOf(d.id);
 let a=' '+textoAfinidad(d)+' ',puntaje=0;
 if(elemento.kind==='videos'&&elemento.grade&&d.zone==='C'&&(Math.abs(elemento.grade-d.grade)>1||(elemento.grade<=6)!==(d.grade<=6)))return -1;
 if(elemento.kind==='videos'&&elemento.grade<=6&&d.zone&&d.zone!=='C')return -1;
 if((elemento.subjects||[]).includes(d.subject))puntaje+=3;
 if(elemento.zone===d.zone)puntaje++;
 for(let palabra of (elemento.keys||[]))if(palabra&&(' '+a.replace(/[^a-z0-9]+/g,' ')+' ').includes(' '+normalizar(palabra).replace(/[^a-z0-9]+/g,' ').trim()+' '))puntaje+=6;
 if(d.grade&&d.zone==='C'&&elemento.grade===d.grade)puntaje+=2;
 return puntaje;
}
function temasDeLibros(d){
 const llave=normalizar(d.subject+' '+d.title);
 let porFuente=[];
 for(let x of (d.sources||[])){
  if(!x.url.includes('openstax.org/books/'))continue;
  let identificadorWeb=decodeURIComponent(x.url.split('books/')[1].split('/')[0]);
  let b=D.books.find(b=>b.cite.endsWith('/'+identificadorWeb));
  if(!b)continue;
  let n=(x.name.match(/\b(\d+\.\d+)\b/)||[])[1];let indicePdf=n&&b.toc.find(a=>a[1].trim().startsWith(n+' '));
  if(!porFuente.some(t=>t.book===b))porFuente.push({book:b,page:indicePdf?indicePdf[2]:0,heading:indicePdf?indicePdf[1]:''});
 }
 let escogido=/calc|deriv|integr|diferencial|limite/.test(llave)?['b578','b579','b580']:/fisica|estatica|mecani|fluid|termo|electr|circuit/.test(llave)?['b534','b547','b548']:/quim|atomo|molecul/.test(llave)?['b599']:/estadi|probab|inferenc|financi|econom|empresa|datos/.test(llave)?['b564','b565']:/mate|geometr|trigono|algeb|aritmet/.test(llave)?['b597']:[];
 return porFuente.concat(escogido.filter(id=>db.has(id)&&!porFuente.some(x=>x.book.id===id)).map(id=>({book:db.get(id),page:0})));
}
function listaRelacionada(d,coleccion,filtro=0){
 return coleccion.map(t=>[t,puntajeAfinidad(d,t)]).filter(v=>v[1]>filtro).sort((a,b)=>b[1]-a[1]).map(p=>p[0]);
}
function recursosDestacados(d){
 let video=listaRelacionada(d,D.videos,6)[0],foto=db.get(d.photo)||listaRelacionada(d,D.photos,4)[0],elemento=temasDeLibros(d)[0],publicacion=db.get(d.document);
 if(publicacion&&d.zone==='C'&&laminasDelTema(d).some(l=>l.booklet===publicacion.ref&&(l.page===d.docPage||(l.hojas||[]).includes(d.docPage))))publicacion=null;
 let tiras=d.zone==='C'&&d.grade>=4&&d.subject==='Matemática'&&/fraccion|denominador|numerador|partes iguales/.test(normalizar(d.title+' '+(d.unit||'')))?filaConEnlace('Tiras de fracciones','Pinta, compara y calcula','ruler',()=>mostrar('strips',{grade:d.grade,zone:'C'})):'';
 if(/^g11tra0[4-5]$/.test(d.id))tiras+=enlaceMeta(d.grade,d.subject);
 if(d.id==='g11tra01')tiras+=filaConEnlace('Directorio de universidades','Consulta convocatorias y fuentes de admisión','library',()=>mostrar('schools',{zone:'A'}));
 if(/^g11tra1[5-6]$/.test(d.id))tiras+=filaConEnlace('Carreras universitarias','Explora los cursos y sus proyectos','book-open-text',()=>mostrar('majors',{zone:'U'}));
 if(/^g11trd(09|1[0-6])$/.test(d.id)||d.zone==='U'&&d.subject==='Diseño arquitectónico'&&/planta|secci[oó]n|volumen|maqueta/i.test(d.title))tiras+=enlacePrototipo(d);
 if(d.zone==='C'&&/chasqui|programo|direccion|recorrido|algoritmo|repeticion|bucle|coordenada|plano cuadriculado/.test(normalizar(d.title))&&['Competencias transversales','Matemática','Personal Social'].includes(d.subject))tiras+=enlaceRuta(d.grade);
 if(d.zone==='C'&&d.grade>=4&&/ahorro|^g05pse|presupuesto|ingresos y gastos/.test(d.id+' '+normalizar(d.title)))tiras+=enlaceAhorro(d.grade);
 if(d.zone==='C'&&d.grade>=4&&d.subject==='Arte y Cultura'&&/afiche|cartel|tipograf|contraste|volante|anuncio|invitacion|composicion visual|diagramacion/.test(normalizar(d.title)))tiras+=enlaceAfiche(d.grade);
 if(d.zone==='C'&&d.grade>=7&&d.subject==='Educación para el Trabajo'&&/costo|venta|ingreso|margen|saldo|precio|punto de equilibrio/.test(normalizar(d.title)))tiras+=enlacePuesto(d.grade);
 if(d.zone==='C'&&d.grade>=6&&/porcentaje|por ciento|descuento|cambios sucesivos|nueva base|^g06maq4[1-6]|^g06pse(11|12|24|25)/.test(d.id+' '+normalizar(d.title)))tiras+=enlaceDescuentos(d.grade);
 if(d.zone==='U'&&d.subject==='Estadística descriptiva'||
    d.zone==='C'&&d.grade>=5&&d.subject==='Matemática'&&/media aritmetica|promedio|rango|mediana|frecuencias|medidas de tendencia|moda\b|desviacion|cuartil|dispersion de datos/.test(normalizar(d.title))){
  const ejemplo={u362:'lectura',u369:'entregas',u371:'espera',u372:'pasajes'}[d.id];
  tiras+=enlaceDeDatos(d.zone,d.grade,ejemplo);
 }
 if(d.zone==='C'&&d.grade>=7&&['Competencias transversales','Educación para el Trabajo','Matemática'].includes(d.subject)&&
    (/^g10trd(?:0[1-9]|1\d|2[0-4])$/.test(d.id)||/hoja de calculo|tabla dinamica|formula de la hoja|rango de celdas|celdas de la hoja|funcion sumar|contar\.si|sumar\.si/.test(normalizar(d.title+' '+d.unit))))
  tiras+=enlaceHoja(d.zone,d.grade,d.grade>=10?'avanza':'ejemplo');
 if((d.zone==='U'&&d.subject==='Nutrición humana')||
    (d.zone==='C'&&d.grade>=4&&['Ciencia y Tecnología','Educación Física','Matemática'].includes(d.subject)&&
      /nutrien|alimenta|energia y autonomia|porciones de|proteina|fibra diet|hierro y|comestible|lonchera|anemia|quinua/.test(normalizar(d.title+' '+d.unit))))
   tiras+=enlaceAlimentos(d.zone,d.grade,d.id);
 const familiaDeFuncion=curvaDelTema(d);
 if(familiaDeFuncion)tiras+=enlaceCurva(d.zone,d.grade,familiaDeFuncion,d.id);
 const obra=d.zone!=='A'&&d.readingId?db.get(d.readingId):null;
 const relacionados=(d.seeAlso||[]).map(id=>db.get(id)).filter(Boolean);
 if(obra){
  const lecturas=[obra,...relacionados.filter(v=>v.kind==='readings'&&v.id!==obra.id)];
  tiras=(lecturas.length>1?encabezado('Compara las lecturas'):'')+lecturas.map(v=>accesoObraDesdeTema(d,v)).join('')+tiras;
 }
 let enlaces=`${tiras}${publicacion?filaConEnlace(publicacion.title,publicacion.org+(d.docPage?' · pág. '+d.docPage:''),'book-marked',()=>abrirRecurso(publicacion.id,{sourcePage:d.docPage||0})):''}
 ${video?filaConEnlace(video.title,'Video sin conexión','circle-play',()=>abrirRecurso(video.id)):''}
 ${foto?filaConEnlace(foto.title,'Atlas escolar','image',()=>abrirRecurso(foto.id)):''}
 ${relacionados.filter(v=>!obra||v.kind!=='readings').map(v=>filaConEnlace(v.title,v.kind==='photos'?'Atlas escolar':v.org,v.kind==='photos'?'image':'book-marked',()=>abrirRecurso(v.id))).join('')}
 ${elemento&&d.zone!=='C'?filaConEnlace(elemento.heading||elemento.book.title,elemento.page?elemento.book.title+' · pág. '+elemento.page:'Libro de consulta sin conexión','book-open-text',()=>abrirRecurso(elemento.book.id,{start:elemento.page})):''}
 ${filaConEnlace('Material complementario','Ver más recursos de estudio','library',()=>mostrar('related',{id:d.id,zone:d.zone}))}`;
 return `<div class="lines related">${enlaces}</div>`;
}
function vistaRelacionados(){
 const d=db.get(vistaActual.id);
 let libros=temasDeLibros(d),videosDisponibles=listaRelacionada(d,D.videos,3).slice(0,6),imagenes=listaRelacionada(d,D.photos,3).slice(0,6),recursosPeru=listaRelacionada(d,D.peru,1).slice(0,4);

 let estructura=`<h1 class="title">${escapar(d.subject)}</h1>
 ${videosDisponibles.length?encabezado('Videoclases')+`<div class="lines">${videosDisponibles.map(t=>filaSencilla(t)).join('')}</div>`:''}
 ${imagenes.length?encabezado('En el atlas')+`<div class="lines">${imagenes.map(t=>filaSencilla(t)).join('')}</div>`:''}
 ${recursosPeru.length?encabezado('Para investigar')+`<div class="lines">${recursosPeru.map(t=>filaSencilla(t)).join('')}</div>`:''}
 ${libros.length&&(d.zone!=='C'||d.grade>=9)?encabezado('Para profundizar')+`<div class="lines">${libros.map(b=>filaConEnlace(b.heading||b.book.title,b.page?b.book.title+' · pág. '+b.page:'Libro de nivel universitario','book',()=>abrirRecurso(b.book.id,{start:b.page}))).join('')}</div>`:''}
 ${encabezado('Biblioteca')}<div class="lines">${filaConEnlace('Buscar temas afines',d.subject,'search',()=>mostrar('search',{query:d.subject}))}
 ${filaConEnlace('Recursos educativos del Perú','Enlaces a portales de consulta','external-link',()=>mostrar('links',{filter:d.zone}))}</div>
 ${mostrarFuentes(d.sources,true)}`;
 return {bar:barraInterior('Material de estudio'),body:estructura,cls:'article'};
}
// Solo se ofrecen pares elegidos para el tema y con una consigna de observación.
function comparacionDelTema(d){
 if(!d.photo||!d.seeAlso?.length)return '';
 const izquierda=db.get(d.photo);
 if(izquierda?.kind!=='photos')return '';
 const derecha=d.seeAlso.map(id=>db.get(id)).find(obra=>obra?.kind==='photos'&&obra.id!==d.photo&&fotoAfin(d.photo,obra.id));
 if(!derecha)return '';
 const miniaturas=[izquierda,derecha].map(obra=>`<span><img src="${escapar(obra.image)}" alt="${escapar(obra.title)}"></span>`).join('');
 return crearBoton(`<span class="muestras-tema">${miniaturas}</span><span class="invita-comparar">${crearIcono('images',20)}<b>Comparar las dos imágenes</b>${crearIcono('chevron-right',18)}</span>`,
   ()=>mostrar('comparePhotos',{id:izquierda.id,second:derecha.id,zone:d.zone}),'comparar-tema');
}
function ilustracionLeccion(d){
 const articulo=laminasDelTema(d).find(t=>!!t.path);
 if(articulo)return `<div class="printed-related actual-image">${crearBoton(`<img class="study-img" alt="${escapar(articulo.title)}" src="${escapar(articulo.path)}"><span class="view-sheet">${crearIcono('expand',17)} Ampliar y ver fuente</span>`,()=>abrirRecurso(articulo.id),'lesson-art actual-picture')}<p class="fine credit">${escapar(articulo.author)} · ${escapar(articulo.license==='Public domain'?'Dominio público':articulo.license)} · Wikimedia Commons</p></div>`+bloqueLaminas(d,articulo.id);
 return (d.artInfo||d.photo?crearBoton(graficoDe(d)+`<span class="view-sheet">${crearIcono('expand',16)} Ver esquema</span>`,()=>{vistaActual.tab='sheet';actualizarVista(0)},'lesson-art',colorDelCurso(d.subject)):'')+bloqueLaminas(d);
}
function vistaLeccion(){
 let d=db.get(vistaActual.id);
 const pestana=vistaActual.tab||'read',hoja=pestana==='sheet',resuelto=pestana==='solved';
 const c=temasDelCurso(d.zone,d.grade,d.subject);
 const indice=c.findIndex(t=>t.id===d.id),siguiente=c[indice+1];
 const cadena=d.title+'. '+(hoja?esquemaDe(d).items.map(x=>x.label+'. '+x.detail).join('. '):resuelto?[d.problem,...d.steps,d.answer].join(' '):d.intro+' '+d.sections.map(a=>a.title+'. '+a.text).join(' '));
 const rutaArchivo='fichas/'+d.id+'.pdf';
 const indicePdf=d.pdfInfo||[[1,'Esquema',1],[1,'Estudio',2],[1,'Resolución',3]];
 const cabecera=barraInterior(d.subject===cursoCastellano?nombreBreve(d.subject):d.subject,botonIcono('file-text','Ver ficha PDF',()=>leerPdf(rutaArchivo,d.title,hoja?1:resuelto?indicePdf[2][2]:2,indicePdf))+botonGuardar(d.id));
 const hacerPrueba=()=>practicarLeccion(d);
 const indicaciones=`<div class="lesson-cta"><div><b>Comprueba lo aprendido</b><small>${contar(d.testIds.length,'ejercicio')} con corrección</small></div>${crearBoton('Practicar',hacerPrueba,'solid')}</div>`;
 const pestanas=selectorSegmentado([['read','Estudio'],['sheet','Esquema'],['solved','Resuelto']],pestana,t=>{vistaActual.tab=t;actualizarVista(0)},'reader-tabs','Material del tema');
 let contenidoPrincipal='';
 if(!hoja){
   contenidoPrincipal=`<div class="line read-meta"><span>${escapar(nivelDelTema(d))}</span>${controlLectura(cadena)}</div>
   <h1 class="title">${escapar(d.title)}</h1>`;
   if(!resuelto){
     contenidoPrincipal+=`${d.plus?crearEtiqueta('Ampliación con acompañamiento','sparkles'):''}<p class="lead">${escapar(d.intro)}</p>
      ${reproductorOral(d)}${comparacionDelTema(d)}${ilustracionLeccion(d)}${datosEstudio(d)}${d.subject==='Inglés'?reproductorFrases(d):''}${d.sections.map(s=>`<section class="lesson-part"><h2>${escapar(s.title)}</h2><p>${escapar(s.text)}</p></section>`).join('')}
      <div class="example-link">${filaConEnlace('Ejemplo resuelto','Ver el problema y su desarrollo paso a paso','list-checks',()=>{vistaActual.tab='solved';actualizarVista(0)})}</div>
      ${retoInvestigacion(d)}
      ${enlaceEscritura(d)}`;
   }else{
     contenidoPrincipal+=`<div class="problem"><h3>Problema</h3><p>${escapar(d.problem)}</p></div>${datosEstudio(d)}
     ${encabezado('Paso a paso') }${pasosExplicados(d.steps)}
     <div class="solution"><h3>${crearIcono('circle-check',21)} Respuesta</h3><p>${escapar(d.answer)}</p></div>`;
   }
 }else{
    contenidoPrincipal=`<div class="line read-meta"><span>Esquema para imprimir</span>${controlLectura(cadena)}</div>${dibujarEsquema(d)}${bloqueLaminas(d)}`;
 }
 const competencia=d.competency?`<details class="details"><summary>${crearIcono('school',21)} Referencia curricular${crearIcono('chevron-down',18)}</summary><p>${escapar(d.competency)}.</p><p class="fine">Actividad de apoyo elaborada para ${escapar(nombreGrado(d.grade))}. La selección y el orden de estos temas son orientativos.</p></details>`:'';
 return {bar:cabecera,body:`<article class="study">${pestanas}${contenidoPrincipal}
   ${accionesPdf(rutaArchivo,d.title,hoja?1:resuelto?indicePdf[2][2]:2,indicePdf)}
   ${d.subject==='Inglés'?filaConEnlace('Vocabulario con imágenes','Escucha las palabras y ponte a prueba','languages',()=>mostrar('words',{zone:'C'})):''}
   ${d.id==='g03arv10'?filaConEnlace('Taller de patrones','Haz tu diseño de 8 por 8','palette',()=>mostrar('patterns',{zone:'C',mode:'free'})):''}
   ${d.grade===3&&d.subject==='Arte y Cultura'&&db.has('papel3')?filaConEnlace('Un valle en tu mesa','18 tarjetas recortables con retos al dorso','scissors',()=>abrirRecurso('papel3')):''}
   ${indicaciones}${bloqueIA(d)}${bloqueApuntes(d)}${competencia}${mostrarFuentes(d.sources)}
   ${practicaRelacionada(d)}${recursosDestacados(d)}
   ${botonEstudiado(d)}
   ${siguiente?filaConEnlace('Siguiente tema',siguiente.title,'arrow-right',()=>{registrarVisita(siguiente);mostrar('lesson',{id:siguiente.id,zone:siguiente.zone},true)}):crearBoton('Volver al curso',()=>abrirCurso(d.zone,d.grade,d.subject),'plain wide')}
 </article>`,cls:'article'};
}
function practicaRelacionada(d){
 if(!d.retosAdmision?.length||d.zone==='C'&&d.grade<=6||S.current)return '';
 const ids=d.retosAdmision;
 const detalle=contar(ids.length,'pregunta de admisión','preguntas de admisión')+' con solución';
 return filaConEnlace('Pon a prueba este tema',detalle,'target',()=>iniciarPrueba(ids.slice(),d.title,'A'),'','retos-admision');
}
function temasParaRepasar(q){
 if(!q.repasar?.length)return '';
 return q.repasar.map(id=>{
  const t=db.get(id);
  if(!t)return '';
  const nivel=t.kind==='school'?nombreGrado(t.grade):'Universidad';
  return filaConEnlace('Repasar · '+t.title,nivel+' · '+t.subject,'book-open',()=>abrirRecurso(id),'','tema-admision');
 }).join('');
}
function mostrarSolucion(q,verFuentes=true){
 const solucion=q.answers?q.answers[0]:q.options[q.correct];
 return `<div class="solution"><h3>${crearIcono('check-check',20)} Respuesta</h3><p>${escapar(solucion)}</p></div>
 ${q.steps&&q.steps.length?encabezado('Resolución paso a paso')+pasosExplicados(q.steps):''}
 ${q.explanation?`<p class="explanation">${escapar(q.explanation)}</p>`:''}${verTextoDeSolucion(q)}${temasParaRepasar(q)}${verFuentes?mostrarFuentes(q.sources):''}`;
}
function vistaPregunta(){
 let q=db.get(vistaActual.id);
 const alternativa=vistaActual.pick;
 const revisado=alternativa!==undefined||vistaActual.reveal;
 const dificultad=['','Básico','Intermedio','Avanzado'][q.level];
 return {bar:barraInterior('Ejercicio resuelto',botonGuardar(q.id)),body:`
 <div class="line read-meta">${crearEtiqueta(q.subject)}${crearEtiqueta(dificultad,'chart-no-axes-column','quiet')}</div>
 <h1 class="title small-title">${escapar(q.topic)}</h1>${bloqueTextoAdmision(q)}<p class="question-text">${escapar(q.q)}</p>
 ${mostrarOpciones(q,alternativa,revisado,n=>{vistaActual.pick=n;registrarRespuesta(q,n,false);guardarProgreso();actualizarVista();explicarRespuesta()})}
 ${revisado?`<div id="feedback">${alternativa!==undefined?marcaCorreccion(alternativa===q.correct):''}${mostrarSolucion(q)}</div>`:crearBoton('Ver solución',()=>{vistaActual.reveal=true;actualizarVista();explicarRespuesta()},'outline wide')}
 ${bloqueIA(q)}${bloqueApuntes(q)}
 ${crearBoton(crearIcono('target',20)+'Practicar '+escapar(q.subject),()=>configurarPrueba('A',{subject:q.subject}),'solid wide')}
 ${recursosDestacados(q)}`,cls:'article'};
}
function vistaBanco(){
 const t=vistaActual.subject||'',dificultad=vistaActual.level||0;
 const banco=D.bank.filter(q=>(!t||t===q.subject)&&(!dificultad||dificultad===q.level));
 return {bar:barraInterior(t||'Preguntas de admisión'),body:`
 ${!t||t==='Habilidad verbal'?accesoTextosAdmision():''}
 ${!t||t==='Literatura'?botonObras():''}
 ${t==='Aritmética'||t==='Razonamiento matemático'?enlaceDeDatos('A',0):''}
 ${t==='Álgebra'?enlaceCurva('A',0):''}
 ${selector('Materia',[['','Todas las materias'],...areasPractica.map(a=>[a,a])],t,v=>{vistaActual.subject=v;vistaActual.topic='';vistaActual.take=30;actualizarVista(0)})}
 ${grupoFiltros([[0,'Todos'],[1,'Básico'],[2,'Medio'],[3,'Avanzado']],dificultad,v=>{vistaActual.level=v;vistaActual.take=30;actualizarVista()})}
 ${campoBusqueda('Tema o enunciado')}
 ${zonaFiltrada(()=>{
   const renglones=filtrarPor(banco,vistaActual.query,q=>[q.topic,q.q,q.subject].join(' '));
   const grupos=agrupar(renglones,q=>q.subject+'#'+q.topic);
   let primeros=Array.from(grupos.values());
   const seleccion=t||(renglones.length&&renglones.every(q=>q.subject==='Inglés')?'Inglés':'');
   return `${encabezado(contar(primeros.length,'tema'),crearEtiqueta(contar(renglones.length,'pregunta')))}
    ${renglones.length?crearBoton(crearIcono('target',19)+'Practicar selección',()=>configurarPrueba('A',{subject:seleccion,level:dificultad,ids:renglones.map(x=>x.id)}),'solid wide practice-selection'):''}
    ${paginar(primeros,agrupacion=>{
       let q=agrupacion[0];
       return filaConEnlace(q.topic,(t?'':q.subject+' · ')+contar(agrupacion.length,'ejercicio'),categoriaDe(q.subject)[2],()=>mostrar('questions',{zone:'A',topic:q.topic,subject:q.subject,ids:agrupacion.map(k=>k.id)}));
    })}`;
 })}`};
}
function preguntasDelTema(){
 let coleccion=vistaActual.ids.map(id=>db.get(id)).filter(Boolean);
 return {bar:barraInterior(vistaActual.subject),body:`<h1 class="title">${escapar(vistaActual.topic)}</h1>
 ${bloqueTextoAdmision(coleccion[0],true,false)}
 ${crearBoton(crearIcono('target',19)+'Resolver como práctica',()=>iniciarPrueba(coleccion.map(d=>d.id),vistaActual.topic,'A','learn',0), 'solid wide')}
 ${esTextoDeAdmision(coleccion[0])?crearBoton(crearIcono('timer',18)+'Simulacro · 8 minutos',()=>iniciarPrueba(coleccion.map(d=>d.id),vistaActual.topic,'A','exam',8),'outline wide tiempo-lectura'):''}
 ${encabezado('Ejercicios')}<div class="lines">${coleccion.map((q,i)=>crearBoton(`<span class="num">${i+1}</span><span class="grow"><b class="question-preview">${escapar(q.q)}</b><small>${['','Básico','Intermedio','Avanzado'][q.level]} · Ver resolución</small></span>${crearIcono('chevron-right',18,'dim')}`,()=>abrirRecurso(q.id),'list-row')).join('')}</div>`,cls:'article'};
}


// Si la ficha tiene datos, la misma tabla se puede explorar con un lector de pantalla.
function datosEstudio(d){
 if(!d.table)return '';
 const {headers:cabeceras,rows:renglones,caption:pieTabla}=d.table;
 return `<div class="study-table" tabindex="0" role="region" aria-label="Tabla de la actividad"><table>
 <caption>${escapar(pieTabla||'Datos de la actividad')}</caption>
 <thead><tr>${cabeceras.map(s=>'<th scope="col">'+escapar(s)+'</th>').join('')}</tr></thead>
 <tbody>${renglones.map(linea=>'<tr>'+linea.map((valorActual,j)=>j?'<td>'+escapar(valorActual)+'</td>':'<th scope="row">'+escapar(valorActual)+'</th>').join('')+'</tr>').join('')}</tbody>
 </table></div>`;
}
