// Obras peruanas completas, con el tamaño y la procedencia antes de descargar.
function estadoAlmacenamiento(){
 let estadoLocal={downloads:{},apk:0,used:0,free:0};
 if(esAndroid&&window.Kantu.storage)try{Object.assign(estadoLocal,JSON.parse(window.Kantu.storage()))}catch(e){}
 return estadoLocal;
}
const pesoArchivo=n=>n>=1000000000?(Math.ceil(n/10000000)/100).toFixed(2).replace('.',',')+' GB':n>=1000000?(Math.ceil(n/100000)/10).toFixed(1).replace('.',',')+' MB':Math.ceil(n/1000)+' KB';
function correspondeAlCurso(d,g,subtitulo){
 return (!d.grades||!d.grades.length||d.grades.includes(g))&&((d.subjects||[]).includes(subtitulo)||d.group==='Currículo y orientación'&&d.id==='pub_minp'+(g<7?1:7));
}
function estantePeru(){
 const estado=estadoAlmacenamiento(),seccion=vistaActual.filter||'',grupoElegido=vistaActual.group||'',subtitulo=vistaActual.subject||'',g=vistaActual.grade;
 const grupos=sinRepetidos(D.shelf.filter(d=>!seccion||seccion==='local'||seccion==='saved'||d.zone===seccion).map(d=>d.group));
 const elegido=d=>(!subtitulo||correspondeAlCurso(d,g,subtitulo))&&(!grupoElegido||grupoElegido===d.group||!grupos.includes(grupoElegido));
 const coleccion=D.shelf.filter(d=>elegido(d)&&(!seccion||seccion===d.zone||seccion==='local'&&(d.pdf||estado.downloads[d.ref])||seccion==='saved'&&estado.downloads[d.ref]));
 const disponibles=Object.keys(estado.downloads);
 const adicional=Object.entries(D.downloads).filter(([rutaArchivo])=>estado.downloads[rutaArchivo]);
 const grande=seccion==='saved';
 const modificar=x=>{vistaActual.filter=x;vistaActual.group='';vistaActual.subject='';vistaActual.take=30;actualizarVista(0)};
 const instalados=D.shelf.filter(d=>d.pdf).length;
 const informacion=estado.apk?`<div class="shelf-storage"><div class="line"><b>En tu dispositivo</b>${crearEtiqueta(pesoArchivo(estado.apk+estado.used),'smartphone')}</div>
 <div class="shelf-track" role="img" aria-label="Tamaño de la aplicación y de los PDF descargados"><span style="width:${Math.round(100*estado.apk/Math.max(estado.apk+estado.used,1))}%"></span></div>
 <div class="line fine"><span>Aplicación · ${pesoArchivo(estado.apk)}</span><span>Descargas · ${pesoArchivo(estado.used)}</span></div></div>`:'';
 return {bar:barraInterior('Biblioteca del Perú'),cls:'article peru-shelf',body:`
 ${informacion}
 <p class="small muted">${subtitulo?escapar(subtitulo)+' · '+nombreGrado(g):'Consulta las ediciones completas por institución. Los PDF que descargues se guardan en Kantu hasta que los quites.'}</p>
 ${grupoFiltros([['','Todo'],['C','Colegio'],['A','Admisión'],['U','Universidad'],['local','Sin conexión'],['saved','Descargas ('+disponibles.length+')']],seccion,modificar)}
 ${!grande?selector('Colección',[['','Todas las colecciones'],...grupos.map(v=>[v,v])],grupoElegido,k=>{vistaActual.group=k;vistaActual.take=30;actualizarVista()},'shelf-sub'):''}
 ${campoBusqueda('Documento o institución')}
 ${grande&&adicional.length?encabezado('Láminas descargadas')+adicional.map(([rutaArchivo,t])=>filaConEnlace(t.title,pesoArchivo(t.size),'images',()=>abrirRecurso(D.printed.find(o=>rutaLamina(o)===rutaArchivo).id))).join(''):''}
 ${zonaFiltrada(()=>{
  const arreglo=filtrarPor(coleccion,vistaActual.query,d=>[d.title,d.org,d.group,(d.subjects||[]).join(' ')].join(' '));
  return encabezado(contar(arreglo.length,'documento'))+(arreglo.length?paginar(arreglo,d=>{
   let listo=!!d.pdf||!!estado.downloads[d.ref];
   return crearBoton(`<span class="list-icon ${listo?'ready':''}">${crearIcono(listo?'circle-check':'file-text',22)}</span><span class="grow"><b>${escapar(d.title)}</b><small>${escapar(d.org)} · ${contar(d.pages,'pág.','págs.')}</small><small class="file-size">${listo?d.pdf?'Incluido':'Descargado':'Descargar'} · ${pesoArchivo(d.size)}</small></span>${crearIcono('chevron-right',17,'dim')}`,()=>abrirRecurso(d.id),'list-row')
  }):sinContenido('file-text',grande?'Sin otras descargas':'Sin coincidencias',grande?'Al guardar un PDF desde su fuente podrás administrarlo aquí.':'Prueba con otra institución o colección.'))
 })}`}
}
function botonRetirar(rutaArchivo,tamano){
 return crearBoton('Quitar descarga · '+pesoArchivo(tamano),()=>confirmarAccion('Quitar el PDF de Kantu','Se liberarán '+pesoArchivo(tamano)+'. Tus notas y las copias que exportaste se conservan.','Quitar',()=>{
   if(window.Kantu.removePack(rutaArchivo)){actualizarVista(0);mensajeCorto('Descarga eliminada.');}
   else mensajeCorto('No se pudo quitar. Vuelve a intentarlo.');
 }),'plain wide')
}
function accionDocumento(d,comienzo=0){
 let estado=estadoAlmacenamiento(),local=d.pdf||estado.downloads[d.ref];
 let rutaArchivo=d.pdf||d.ref;
 const ir=numeroPagina=>leerPdf(rutaArchivo,d.title,numeroPagina,d.toc||[]);
 const abrirArchivo=()=>{
   if(local){ir(comienzo);return;}
   if(!esAndroid){abrirEnlace(d.url+(comienzo?'#page='+comienzo:''));return;}
   if(estado.free&&estado.free<d.size+16000000){mensajeCorto('Falta espacio disponible para guardar esta edición.');return;}
   confirmarAccion('Descargar PDF',d.org+' · '+d.pages+' páginas · '+pesoArchivo(d.size)+'. Se guardará en Kantu para uso personal. Puedes quitarlo en Descargas.','Descargar y abrir',()=>ir(comienzo||1));
 };
 return `<div class="shelf-action">
 ${crearBoton(crearIcono(local?'book-open':'download',19)+(local?'Abrir PDF':'Descargar PDF')+' · '+pesoArchivo(d.size),abrirArchivo,'solid wide')}
 ${!local&&esAndroid?crearBoton('Ya tengo el PDF original',()=>window.Kantu.importPDF(d.ref,d.title,comienzo||1,JSON.stringify(d.toc||[])),'outline wide'):''}
 ${!d.pdf&&local?botonRetirar(d.ref,d.size):''}</div>`;
}
function vistaPublicacion(){
 const d=db.get(vistaActual.id),institucion=d.org;
 const local=d.pdf||esAndroid&&window.Kantu.hasPack(d.ref);
 const url=d.source!==d.url?d.source:'';
 return {bar:barraInterior('Biblioteca del Perú',botonGuardar(d.id)),cls:'article',body:`
 ${crearEtiqueta(d.group,'book-open')}<h1 class="title">${escapar(d.title)}</h1><p class="muted small">${escapar(institucion)}${d.date?' · '+escapar(d.date):''} · ${d.pages} págs.</p>
 ${vistaActual.sourcePage?crearEtiqueta('Página citada '+vistaActual.sourcePage,'bookmark'):''}
 ${d.id==='pub_tablas25'?enlaceAlimentos(S.zone,S.grade):''}
 ${accesoHoja(d,local)}
 ${accionDocumento(d,vistaActual.sourcePage||0)}
 ${aviso(local?d.pdf?'Este PDF está incluido en la aplicación.':'Descargado. Puedes leerlo sin conexión.':'Se requiere conexión para obtener el archivo desde la institución que lo publicó.',local?'circle-check':'globe')}
 ${encabezado(d.zone==='A'?'Sobre la publicación':'Para estudiar')}<p>${escapar(d.intro)}</p>
 ${d.zone==='A'&&!d.org.includes('Pronabec')?'<p class="fine">Comprueba la convocatoria y la modalidad en el portal de tu universidad. Las claves originales pueden incluir solo las respuestas.</p>':''}
 ${local&&d.toc&&d.toc.length>1?`<details class="details"><summary>Ir a una sección ${crearIcono('chevron-down',16)}</summary><div class="lines">${d.toc.map(t=>filaConEnlace(t[1],'Pág. '+t[2],'bookmark',()=>leerPdf(d.pdf||d.ref,d.title,t[2],d.toc))).join('')}</div></details>`:''}
 ${desdeEdicion(d)}
 ${encabezado('Procedencia')}<div class="lines">${url?enlaceExterno('Ficha de la institución',url):''}${enlaceExterno('PDF original en línea',d.url)}</div>
 ${d.licenseUrl?enlaceExterno('Condiciones de la licencia',d.licenseUrl):''}
 ${d.permission?`<p class="fine">${escapar(d.permission)}</p>`:''}
 ${bloqueApuntes(d)}`};
}

// Una referencia a una página concreta conserva su ubicación tanto en línea como al guardarla.
const pdfEnEstante=new Map(D.shelf.map(d=>[d.url,d]));
function filaFuente(x){
 const [url,huella]=x.url.split('#'),publicacion=pdfEnEstante.get(url);
 if(!publicacion)return enlaceExterno(x.name,x.url);
 let coincide=(huella||'').match(/^page=(\d+)/);
 const comienzo=coincide&&+coincide[1]>0&&+coincide[1]<=publicacion.pages?+coincide[1]:0;
 const subtitulo=(publicacion.pdf?'PDF sin conexión':'PDF en la biblioteca')+(comienzo?' · pág. '+comienzo:'')+' · '+pesoArchivo(publicacion.size);
 return filaConEnlace(x.name,subtitulo,'book-marked',()=>abrirRecurso(publicacion.id,{sourcePage:comienzo}),null,'catalogued-cite');
}
