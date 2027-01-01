function filaSencilla(d){
 let simbolo=({school:'school',college:'graduation-cap',bank:'target',books:'book-open',videos:'circle-play',photos:'image',majors:'route',readings:'feather',peru:'microscope',schools:'landmark',exams:'file-text',guides:'files',resources:'external-link',experiments:'flask-conical',printed:'images',shelf:'book-marked'})[d.kind]||'book';
 let subtitulo=d.kind==='school'?nombreGrado(d.grade)+' · '+d.subject:d.kind==='college'?d.subject+' · Ciclo '+d.grade:d.kind==='bank'?d.subject+' · Admisión':d.kind==='shelf'?d.org+' · '+pesoArchivo(d.size):d.kind==='exams'?d.university+' · '+d.type+' · En línea':d.kind==='videos'?d.duration+' · '+etiquetaSeccion[d.zone]:d.kind==='photos'?'Atlas · '+d.area:d.kind==='books'?d.pages+' páginas · PDF':d.kind==='peru'?d.org+' · '+d.date:d.kind==='readings'?d.author:d.kind==='guides'?d.pages+' páginas · PDF':d.kind==='resources'?d.org+' · En línea':nombresDeRecurso[d.kind];
 let principal=d.kind==='bank'?d.q:d.title;
 let imagen=d.kind==='photos'?d.image:d.kind==='videos'?d.poster:'';
 return crearBoton(`${imagen?`<img src="${escapar(imagen)}" loading="lazy" class="list-thumb" alt="">`:`<span class="list-icon">${crearIcono(simbolo,22)}</span>`}<span class="grow"><b class="${d.kind==='bank'?'question-preview':''}">${escapar(principal)}</b><small>${escapar(subtitulo)}</small></span>${crearIcono(d.kind==='resources'?'external-link':'chevron-right',18,'dim')}`,()=>abrirRecurso(d.id),'list-row');
}
function tarjetaBiblioteca(rotuloVisible,subtitulo,simbolo,numeroPagina,color,parametros={}){
 return crearBoton(`<span class="lib-ico" style="--swatch:${color}">${crearIcono(simbolo,27)}</span><b>${escapar(rotuloVisible)}</b><small>${escapar(subtitulo)}</small>`,()=>mostrar(numeroPagina,parametros),'lib-tile');
}
function vistaBiblioteca(){
 const fotos=D.photos.slice(0,8),destacados=fotos.find(a=>a.id==='p013')||fotos[0];
 return {bar:barraPrincipal('Biblioteca'),body:`
 ${crearBoton(crearIcono('search',20)+'Buscar temas, libros y preguntas',()=>mostrar('search'),'search-pseudo')}
 ${destacados?crearBoton(`<img src="${destacados.image}" alt=""><span class="over"><span>${crearIcono('images',18)} ${D.photos.length} imágenes</span><b>Atlas escolar</b></span><i>${crearIcono('chevron-right',24)}</i>`,()=>mostrar('photos'),'atlas-hero'):''}
 <div class="carry">${filaConEnlace('Láminas e ilustraciones','Ver publicaciones y materiales de dos caras','images',()=>mostrar('printed'))}</div>
 <div class="carry">${filaConEnlace('Biblioteca del Perú',contar(D.shelf.length,'documento')+' · Consultar y administrar descargas','book-marked',()=>mostrar('shelf'))}</div>
 <div class="carry">${enlaceGlosario(6)}</div>
 ${encabezado('Para estudiar sin conexión')}
 <div class="lib-tiles">
 ${tarjetaBiblioteca('Esquemas',contar(lecciones.length,'tema'),'images','schoolGallery','#237e7d',{zone:'C',grade:S.grade})}
 ${tarjetaBiblioteca('Videoclases',contar(D.videos.length,'video'),'circle-play','videos','#d34f31')}
 ${tarjetaBiblioteca('Libros',contar(D.books.length,'volumen','volúmenes'),'book-open','books','#59459a')}
 ${tarjetaBiblioteca('Cuadernos PDF',contar(D.guides.length,'cuaderno'),'file-down','guides','#28649d')}
 ${tarjetaBiblioteca('Lecturas',contar(D.readings.length,'texto'),'feather','readings','#ad4a68')}
 ${tarjetaBiblioteca('Investigaciones',contar(D.peru.length,'estudio'),'microscope','peru','#297450')}
 </div>
 ${D.experiments.length?encabezado('Aprende haciendo')+filaConEnlace('Laboratorio interactivo','Cambia valores y observa los resultados','flask-conical',()=>mostrar('labs')):''}
 <div class="lines">${enlaceAlimentos(S.zone,S.grade)}</div>
 ${encabezado('Más herramientas')}
 <div class="lines">
 ${filaConEnlace('Estudiar con IA','Prompts para copiar y adaptar','sparkles',()=>mostrar('ai'))}
 ${filaConEnlace('Todos los cursos universitarios',contar(cursosUniversidad.length,'curso'),'university',()=>mostrar('allCourses'))}
 ${filaConEnlace('Banco de admisión',contar(D.bank.length,'ejercicio resuelto','ejercicios resueltos'),'target',()=>mostrar('bank',{zone:'A'}))}
 </div>
 ${encabezado('Fuentes en línea')}
 <div class="lines">${filaConEnlace('Universidades del Perú','Pruebas, temarios, claves y recursos','file-check',()=>mostrar('exams',{zone:'A'}))}
 ${filaConEnlace('Portales educativos','Entidades y repositorios para investigar','globe',()=>mostrar('links'))}</div>
 ${filaConEnlace('Fuentes y créditos','Qué contiene esta edición','info',()=>mostrar('about'))}`};
}
function busquedaGeneral(){
 let filtro=vistaActual.filter||'';
 const clasesRecurso=[['','Todo'],['school','Colegio'],['bank','Preguntas'],['college','Cursos'],['shelf','Documentos'],['majors','Carreras'],['schools','Universidades'],['photos','Atlas'],['videos','Videos'],['books','Libros']];
 return {bar:barraInterior('Buscar'),body:`
 ${campoBusqueda('Tema, carrera, curso o institución','query',cambiarFiltro,true)}
 ${grupoFiltros(clasesRecurso,filtro,v=>{vistaActual.filter=v;vistaActual.take=36;actualizarVista()})}
 ${zonaFiltrada(()=>{
    const terminoBusqueda=normalizar(vistaActual.query||'');
    if(!terminoBusqueda&&!filtro){
       const ejemplos=['Fracciones','Machu Picchu','Cuento','Estadística','Química','UNMSM','Ingeniería'];
       return encabezado('Prueba con')+`<div class="pills">${ejemplos.map(x=>crearBoton(escapar(x),()=>{vistaActual.query=x;actualizarVista(0)},'chip')).join('')}</div>`+
         (S.seen.length?encabezado('Vistos recientemente')+'<div class="lines">'+S.seen.slice(0,6).map(id=>db.get(id)).filter(Boolean).map(filaSencilla).join('')+'</div>':'');
    }
    const claves=terminoBusqueda.split(' ').filter(Boolean),coincidencias=[];
    for(let d of db.values()){
      if(filtro&&d.kind!==filtro)continue;
      if(d.kind==='school'&&d.subject==='Inglés'&&!claves.some(k=>k==='ingles'||k==='english'))continue;
      if(d.kind==='school'&&d.subject===cursoCastellano&&!materiaActiva(d)&&!claves.includes('castellano'))continue;
      if(!d._key){
        const principal=normalizar([d.title,d.short,d.subject,d.city,d.area,d.author,d.university,d.grade&&d.zone==='C'?nombreGrado(d.grade):'',d.org].filter(Boolean).join(' '));
        const adicional=textoAdicional(d);
        d._key=[principal,adicional];
      }
      const [principal,adicional]=d._key;
      if(claves.every(k=>principal.includes(k)||adicional.includes(k)||(d.zone==='C'&&d.grade===S.grade&&(k==='mi'||k==='grado')))){
        let puntaje=(principal.startsWith(terminoBusqueda)?14:principal.includes(terminoBusqueda)?9:claves.every(k=>principal.includes(k))?6:1)+(S.zone===d.zone?1:0)+(d.zone==='C'&&d.grade===S.grade?1:0)+(d.kind==='bank'?-1:0);
        coincidencias.push({d,score:puntaje});
      }
    }
    coincidencias.sort((a,b)=>b.score-a.score);
    return encabezado(contar(coincidencias.length,'resultado'))+paginar(coincidencias,entidad=>filaSencilla(entidad.d));
 })}`};
}
function vistaGuardados(){
 const identificadores=S.marked.map(id=>db.get(id)).filter(Boolean);
 return {bar:barraInterior('Guardados',botonIcono('search','Buscar en la app',()=>mostrar('search'))),body:!identificadores.length?sinContenido('bookmark','Tus guardados estarán aquí','Toca el marcador en un tema, libro o recurso para encontrarlo fácilmente.',crearBoton('Explorar biblioteca',()=>irAInicio('library'),'solid')):`${campoBusqueda('Buscar entre mis guardados') }${zonaFiltrada(()=>paginar(filtrarPor(identificadores,vistaActual.query,d=>[d.title,d.subject,d.area,d.q].join(' ')),filaSencilla))}`};
}
function vistaDocumentoOficial(){
 const d=db.get(vistaActual.id),registro=D.shelf.find(e=>e.zone==='A'&&e.url===d.url);
 return {bar:barraInterior(d.university,botonGuardar(d.id)),body:`${crearEtiqueta(d.type,'external-link')}<h1 class="title">${escapar(d.title)}</h1><p>${escapar(d.description)}</p>
 ${registro?accesoHoja(registro,registro.pdf||esAndroid&&window.Kantu.hasPack(registro.ref))+accionDocumento(registro):''}
 ${aviso('Recurso externo de la institución. Las convocatorias cambian. Verifica la fecha y la modalidad en el documento original.','globe')}
 ${crearBoton(crearIcono('external-link',19)+'Abrir en línea',()=>abrirEnlace(d.url),registro?'outline wide':'solid wide')}
 ${crearBoton(crearIcono('copy',18)+'Copiar enlace',()=>copiarTexto(d.url),'plain wide')}
 ${bloqueApuntes(d)}`,cls:'article'};
}
function vistaExamenes(){
 const u=vistaActual.university||'',claseRecurso=vistaActual.kind||'';
 const nombres=sinRepetidos(D.exams.map(e=>e.university)).sort(porNombre);
 const coleccion=D.exams.filter(e=>(!u||e.university===u)&&(!claseRecurso||claseRecurso===e.type));
 return {bar:barraInterior('Fuentes de admisión'),body:`
 <p class="muted small">Documentos de las universidades. Puedes descargar los PDF disponibles para leerlos luego sin conexión. Las claves pueden incluir solo las respuestas.</p>
 ${selector('Institución',[['','Todas las instituciones'],...nombres.map(n=>[n,n])],u,v=>{vistaActual.university=v;vistaActual.take=30;actualizarVista(0)})}
 ${grupoFiltros([['','Todo'],['Examen','Exámenes'],['Solucionario','Claves'],['Temario','Temarios'],['Admisión','Admisión']],claseRecurso,v=>{vistaActual.kind=v;vistaActual.take=30;actualizarVista()})}
 ${campoBusqueda('Año, área o proceso')}
 ${zonaFiltrada(()=>{
 const elementos=filtrarPor(coleccion,vistaActual.query,d=>[d.name,d.university,d.description].join(' '));
 return encabezado(contar(elementos.length,'recurso'))+paginar(elementos,filaSencilla);
 })}`};
}
function vistaLibros(){
 return {bar:barraInterior('Libros de consulta'),body:`
 <p class="muted small">Textos universitarios abiertos de OpenStax, Rice University. Son referencias internacionales complementarias en español.</p>
 ${campoBusqueda('Buscar en los índices de los libros')}
 ${zonaFiltrada(()=>{
 let elementos=filtrarPor(D.books,vistaActual.query,d=>d.title+' '+d.authors+' '+d.toc.map(t=>t[1]).join(' '));
 return paginar(elementos,b=>crearBoton(`<div class="book-cover" style="--spine:${b.color}"><small>OpenStax</small><b>${escapar(b.title)}</b><span>${b.year}</span></div><div class="book-info"><b>${escapar(b.title)}</b><small>${b.pages} páginas · PDF</small></div>`,()=>abrirRecurso(b.id,{query:vistaActual.query||''}),'book-tile'),'book-grid')
 })}`};
}
function vistaLibro(){
 let b=db.get(vistaActual.id),rutaArchivo='libros/'+b.id+'.pdf';
 let previo=esAndroid?window.Kantu.position(rutaArchivo):0;
 const lectura=(numeroPagina=0)=>leerPdf(rutaArchivo,b.title,numeroPagina,b.toc);
 let comienzo=vistaActual.start||0;
 const primaria=comienzo?'Ir a la página '+comienzo:previo>1?'Seguir en la página '+previo:'Abrir libro';
 const indicePdf=b.toc.filter(t=>t[0]===1&&t[2]>=1);
 return {bar:barraInterior('Libro',botonGuardar(b.id)),cls:'article',body:`
 <div class="book-focus" style="--spine:${b.color}"><small>OpenStax · ${b.year}</small><h1>${escapar(b.title)}</h1><p>${b.pages} páginas · PDF de ${Math.round(b.size/1000000)} MB</p></div>
 <p>${escapar(b.intro)}</p>
 ${crearBoton(crearIcono('book-open',20)+escapar(primaria),()=>lectura(comienzo),'solid wide')}
 <div class="row-buttons">${crearBoton(crearIcono('download',18)+'Guardar PDF',()=>descargar(rutaArchivo,b.title),'plain wide')}${crearBoton('Desde el inicio',()=>lectura(1),'plain wide')}</div>
 ${encabezado('Índice de contenidos')}
 ${campoBusqueda('Buscar un capítulo o apartado')}
 ${zonaFiltrada(()=>{
 let renglones=vistaActual.query?filtrarPor(b.toc,vistaActual.query,a=>a[1]):indicePdf;
 return paginar(renglones,t=>filaConEnlace(t[1],'Página '+t[2],'',()=>lectura(t[2])),'lines toc-list');
 })}
 <details class="details"><summary>${crearIcono('info',20)} Autoría y licencia${crearIcono('chevron-down',18)}</summary>
 <p>${escapar(b.authors)} y colaboradores. <i>${escapar(b.original)}</i>. © ${b.year} Rice University. Acceso gratuito en openstax.org.</p>
 <p>Edición para estudio sin fines comerciales, con cubierta independiente, páginas preliminares ajustadas, atribución e índice adaptado. Se conserva la licencia ${escapar(b.license)}. Las marcas y cubiertas originales pertenecen a sus titulares.</p>
 ${enlaceExterno('Consultar la edición original',b.online)}${enlaceExterno('Licencia '+b.license,b.licenseUrl)}</details>
 ${bloqueApuntes(b)}`};
}
function vistaCuadernos(){
 const z=vistaActual.filter||'';
 return {bar:barraInterior('Cuadernos PDF'),body:`<p class="small muted">Listos para estudiar sin conexión e imprimir. También puedes abrir y guardar la ficha desde cada tema.</p>
 ${grupoFiltros([['','Todos'],...Object.entries(etiquetaSeccion)],z,v=>{vistaActual.filter=v;actualizarVista()})}
 ${campoBusqueda('Buscar un cuaderno')}
 ${zonaFiltrada(()=>paginar(filtrarPor(D.guides.filter(d=>!z||d.zone===z),vistaActual.query,d=>d.title+' '+d.intro),filaSencilla))}`};
}
function vistaCuaderno(){
 let d=db.get(vistaActual.id);
 return {bar:barraInterior('Cuaderno',botonGuardar(d.id)),cls:'article',body:`${crearEtiqueta(d.pages+' páginas','file-text')}<h1 class="title">${escapar(d.title)}</h1><p>${escapar(d.intro)}</p>${accionesPdf(d.path,d.title,0,d.toc)}
 ${encabezado('Contenido')}<div class="lines">${d.toc.map(t=>filaConEnlace(t[1],'Página '+t[2],'',()=>leerPdf(d.path,d.title,t[2],d.toc))).join('')}</div>${bloqueApuntes(d)}`};
}
function grillaRecursos(coleccion,rotuloVisible,propiedad,orden=null,crear=null){
 const filtro=vistaActual.filter||'';
 let tipos=orden||sinRepetidos(coleccion.map(d=>d[propiedad])).filter(Boolean).map(t=>[t,t]);
 return `${campoBusqueda(rotuloVisible)}
 ${grupoFiltros([['','Todo'],...tipos],filtro,v=>{vistaActual.filter=v;vistaActual.take=24;actualizarVista()})}
 ${zonaFiltrada(()=>{
 const elementos=filtrarPor(coleccion.filter(d=>!filtro||d[propiedad]===filtro),vistaActual.query,d=>[d.title,d.area,d.location,d.author,d.org,d.intro,d.keys,d.date,d.subject].join(' '));
 return encabezado(contar(elementos.length,'resultado'))+paginar(elementos,crear||filaSencilla,crear?'preview-grid':'lines',24);
 })}`;
}
function tarjetaFoto(d){
 return crearBoton(`<img loading="lazy" src="${escapar(d.image)}" alt=""><b>${escapar(d.title)}</b><small>${escapar(d.location||d.area)}</small>`,()=>abrirRecurso(d.id),'preview-card');
}
function vistaFotos(){
 return {bar:barraInterior('Atlas escolar'),body:grillaRecursos(D.photos,'Lugar, especie, personaje o planeta','area',null,tarjetaFoto)};
}
function vistaFoto(){
 const d=db.get(vistaActual.id);
 const derechos=d.license==='Public domain'?'Dominio público':d.license;
 const autor=d.attribution||d.author;
 const cadena=[d.title,d.intro,d.look,d.challenge].join('. ');
 return {bar:barraInterior('Atlas escolar',botonGuardar(d.id)),cls:'article',body:`
 <div class="line read-meta">${crearEtiqueta(d.area)}${controlLectura(cadena)}</div>
 <h1 class="title">${escapar(d.title)}</h1>
 ${d.location?`<p class="small muted">${crearIcono('map-pin',16)} ${escapar(d.location)}</p>`:''}
 ${crearBoton(`<img class="atlas-photo" src="${escapar(d.image)}" alt="${escapar(d.title)}"><span class="view-sheet">${crearIcono('expand',16)} Ampliar</span>`,()=>ampliarFoto(d),'atlas-main')}
 <p class="fine credit">${escapar(autor)} · ${escapar(derechos)} · Wikimedia Commons</p>
 <p class="lead">${escapar(d.intro)}</p>${encabezado('Observa y compara')}<p>${escapar(d.look)}</p>
 ${accesoAutor(d.title)}
 ${aviso('<b>En tu cuaderno</b><br>'+escapar(d.challenge),'notebook-pen','idea')}
 ${d.sourcePE?enlaceExterno(d.sourcePE.name,d.sourcePE.url):''}
 ${d.consulta?enlaceExterno(d.consulta.name,d.consulta.url):''}
 ${enlaceExterno('Ficha y créditos de la imagen',d.source)}
 ${d.licurl?enlaceExterno(derechos,d.licurl.replace(/^http:/,'https:')):''}
 ${parejaDeFoto(d)?filaConEnlace('Comparar dos imágenes','Ver junto a '+parejaDeFoto(d).title,'images',()=>mostrar('comparePhotos',{id:d.id,second:parejaDeFoto(d).id,zone:vistaActual.zone})):''}
 ${crearBoton(crearIcono('download',18)+'Guardar la imagen',()=>descargar(d.image,d.title),'outline wide')}
 ${bloqueIA(d,'Actúa como docente en el Perú. Sobre '+d.title+', explícame esta idea con una comparación y propón una actividad para observarla. '+d.intro+' Cita una fuente peruana que yo pueda comprobar.')}
 ${bloqueApuntes(d)}${siguienteRecurso(d,D.photos)}`};
}
function siguienteRecurso(d,arreglo){
 let i=arreglo.indexOf(d);
 return i>=0&&i<arreglo.length-1?filaConEnlace('Siguiente',arreglo[i+1].title,'arrow-right',()=>{registrarVisita(arreglo[i+1]);mostrar(vistaActual.name,{id:arreglo[i+1].id,zone:arreglo[i+1].zone||S.zone},true)}):'';
}
function grupoDeVideo(d){return d.grade&&d.zone==='C'?'g'+d.grade:d.zone}
function nivelDeVideo(d){return d.grade&&d.zone==='C'?nombreGrado(d.grade):etiquetaSeccion[d.zone]}
function vistaVideos(){
 const nivel=vistaActual.gradoVideo||'',curso=vistaActual.cursoVideo||'';
 const grados=sinRepetidos(D.videos.map(d=>d.grade&&d.zone==='C'?d.grade:0)).filter(Boolean).sort((a,b)=>a-b);
 const otros=Object.entries(etiquetaSeccion).filter(([k])=>k!=='C'&&D.videos.some(v=>v.zone===k));
 const opciones=[['','Todos los niveles'],...grados.map(g=>['g'+g,nombreGrado(g)]),...otros];
 const candidatas=D.videos.filter(d=>!nivel||grupoDeVideo(d)===nivel);
 const materias=sinRepetidos(candidatas.flatMap(d=>d.subjects||[])).sort((a,b)=>a.localeCompare(b,'es'));
 const escogerNivel=v=>{vistaActual.gradoVideo=v;vistaActual.cursoVideo='';vistaActual.take=24;actualizarVista()};
 const escogerCurso=v=>{vistaActual.cursoVideo=v;vistaActual.take=24;actualizarVista()};
 const inicio=S.zone==='C'?'g'+S.grade:S.zone;
 const nivelPersonal=opciones.find(d=>d[0]===inicio);
 const accionRapida=!nivel&&nivelPersonal?crearBoton(crearIcono('play',16)+' Ver '+escapar(nivelPersonal[1]),()=>escogerNivel(inicio),'chip'):'';
 return {bar:barraInterior('Videoclases'),body:`<p class="small muted">Clases sin conexión. Toca Voz para escuchar cada paso. La narración solo se oye dentro de Kantu.</p>
 ${campoBusqueda('Buscar un tema o curso')}
 <div class="opciones-videos">
 <div>${selector('Nivel o grado',opciones,nivel,escogerNivel,'grado-video')}</div>
 <div>${selector('Curso',[['','Todos los cursos'],...materias.map(t=>[t,t])],curso,escogerCurso,'curso-video')}</div>
 </div>
 ${accionRapida}
 ${zonaFiltrada(()=>{
 const visibles=filtrarPor(candidatas.filter(d=>!curso||d.subjects?.includes(curso)),vistaActual.query,d=>[d.title,d.intro,d.keys,d.subjects,nivelDeVideo(d)].join(' '));
 if(!visibles.length)return aviso('No hay videos con esos filtros. Prueba otro tema o cambia el curso.','search');
 return encabezado(contar(visibles.length,'videoclase'))+paginar(visibles,v=>crearBoton(`<div class="thumbnail"><img loading="lazy" src="${escapar(v.poster)}" alt=""><span>${crearIcono('play',14)}${escapar(v.duration)}</span></div><b>${escapar(v.title)}</b><small>${escapar(nivelDeVideo(v))} · ${escapar(curso||(v.subjects||[])[0]||'')}</small>`,()=>abrirRecurso(v.id),'preview-card'),'preview-grid',24);
 })}`};
}
function ejerciciosDelVideo(d){
 const unidades=(d.lessons||[]).map(id=>db.get(id)).filter(Boolean);
 if(!unidades.length)return '';
 const primera=unidades[0];
 return `<section class="ejercicios-video">
 ${encabezado('Practica lo aprendido')}
 ${primera.kind!=='bank'?crearBoton(crearIcono('target',19)+' Resolver '+contar(primera.testIds.length,'ejercicio'),()=>practicarLeccion(primera),'solid wide','data-practica-video="1"'):''}
 <div class="lines">${unidades.map(t=>filaConEnlace(t.title||t.topic,t.subject,t.kind==='bank'?'target':'book-open',()=>abrirRecurso(t.id))).join('')}</div>
 </section>`;
}
function vistaVideo(){
 const d=db.get(vistaActual.id);
 return {bar:barraInterior('Videoclase',botonGuardar(d.id)),cls:'article',body:`<h1 class="title">${escapar(d.title)}</h1>
 ${esAndroid?crearBoton(`<img src="${escapar(d.poster)}" alt=""><span>${crearIcono('play',32)}</span>`,()=>window.Kantu.play(d.path,d.title),'video-play','aria-label="Reproducir video"'):`<video width="100%" controls playsinline poster="${escapar(d.poster)}" src="${escapar(d.path)}"></video>`}
 <div class="line">${crearEtiqueta(d.duration+' · Voz opcional','volume-2') }${crearBoton(crearIcono('download',18)+'Guardar video',()=>descargar(d.path,d.title),'plain')}</div>
 <p>${escapar(d.intro)}</p>
 ${encabezado('Paso a paso',controlLectura(d.steps.join('. ')))}
 ${pasosExplicados(d.steps)}
 ${d.task?aviso('<b>Prueba tú</b><br>'+escapar(d.task),'lightbulb','idea'):''}
 ${d.answer?`<details class="details"><summary>Comprobar respuesta${crearIcono('chevron-down',18)}</summary><p>${escapar(d.answer)}</p></details>`:''}
 ${ejerciciosDelVideo(d)}
 ${mostrarFuentes(d.sources)}${bloqueApuntes(d)}${siguienteRecurso(d,D.videos.filter(x=>grupoDeVideo(x)===grupoDeVideo(d)))}`};
}
function catalogoInvestigaciones(){return {bar:barraInterior('Investiga el Perú'),body:`<p class="muted small">Fichas de análisis con preguntas, datos y enlaces a las publicaciones peruanas originales.</p>`+grillaRecursos(D.peru,'Tema o institución','org')};}
function vistaInvestigacion(){
 let d=db.get(vistaActual.id);
 return {bar:barraInterior('Investigación',botonGuardar(d.id)),cls:'article',body:`<div class="line read-meta">${crearEtiqueta(d.org,'landmark')}${controlLectura([d.title,d.intro,d.method,d.finding].join('. '))}</div>
 <h1 class="title">${escapar(d.title)}</h1><p class="fine">Publicación del ${escapar(d.date)}.</p>
 <p class="lead">${escapar(d.intro)}</p>${encabezado('Cómo leer la evidencia')}<p>${escapar(d.method)}</p>
 ${encabezado('Qué se puede concluir')}<p>${escapar(d.finding)}</p>
 ${aviso('<b>Tu investigación</b><br>'+escapar(d.challenge),'microscope','idea')}
 ${d.answer?`<details class="details"><summary>Orientación${crearIcono('chevron-down',18)}</summary><p>${escapar(d.answer)}</p></details>`:''}
 ${enlaceExterno(d.original||'Fuente original',d.url,d.org+' · '+d.date+' · En línea')}
 ${bloqueIA(d,'Ayúdame a investigar «'+d.title+'» con datos de Perú. La fuente que analizaré es '+d.org+', '+d.date+'. Propón una pregunta medible y una tabla de variables. Pregúntame por la evidencia antes de sacar conclusiones. Indica límites y no inventes datos.')}
 ${bloqueApuntes(d)}${siguienteRecurso(d,D.peru)}`};
}
function vistaEnlaces(){
 return {bar:barraInterior('Portales educativos'),body:`<p class="small muted">Se abrirán en tu navegador. Consulta las publicaciones y revisa su fecha antes de citar.</p>`+grillaRecursos(D.resources,'Nombre o entidad','zone',Object.entries(etiquetaSeccion))};
}

