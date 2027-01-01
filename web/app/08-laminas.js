// El índice conserva únicamente las caras presentes en el original publicado.
const laminasPorLeccion=new WeakMap();
const pistasLaminas=new Map(D.printed.map(f=>[f,f.keys.map(palabra=>normalizar(palabra))]));
function laminasDelTema(d){
 if(d.zone!=='C')return [];
 if(laminasPorLeccion.has(d))return laminasPorLeccion.get(d);
 const inicioTexto=normalizar(d.title);
 const fichas=D.printed.filter(t=>t.lessons.includes(d.id)||(!t.grades||t.grades.includes(d.grade))&&(t.level!=='primaria'||d.grade<=6)&&
  ((t.subjects||[]).includes(d.subject)||t.subject===d.subject||t.subject==='Ciencia y Tecnología'&&d.subject==='Personal Social'&&t.id==='bed11'||t.subject==='Personal Social'&&/Ciudadanía|Ciencias Sociales|Arte y Cultura/.test(d.subject))&&
   pistasLaminas.get(t).some(w=>inicioTexto.includes(w)));
 laminasPorLeccion.set(d,fichas);
 return fichas;
}
// Una ficha de museo puede servir a cursos distintos del de su clasificación original.
function cursosDeLaLamina(t){
 const materias=t.lessons.map(k=>db.get(k)?.subject).filter(Boolean);
 return sinRepetidos([t.subject,...(t.subjects||[]),...materias].filter(Boolean));
}
function catalogoDeLaminas(curso,grado){
 if(!curso)return D.printed;
 const vigentes=new Set();
 if(!grado)for(const lamina of D.printed)if(cursosDeLaLamina(lamina).includes(curso))vigentes.add(lamina.id);
 const inicio=grado||1,fin=grado||11;
 for(let g=inicio;g<=fin;g++){
   for(const tema of temasDelCurso('C',g,curso))for(const ficha of laminasDelTema(tema))vigentes.add(ficha.id);
 }
 return D.printed.filter(t=>vigentes.has(t.id));
}
function rutaLamina(t){return t.path?'':t.booklet||'bed/primaria.pdf'}
function tieneLamina(t){return !!t.path||esAndroid&&window.Kantu.hasPack(rutaLamina(t))}
function bloqueLaminas(d,omitir=''){
 const elementos=laminasDelTema(d).filter(t=>t.id!==omitir);
 return !elementos.length?'':`<div class="printed-related">${elementos.map(p=>filaConEnlace(p.title,p.front?(p.solapas?'Desplegable':p.tablero?'Tablero familiar':p.mapa?'Mapa desplegable':p.booklet?'Tarjeta':'Lámina escolar')+' · Frente y reverso':p.page?p.type:'Ilustración publicada · Sin conexión','images',()=>abrirRecurso(p.id))).join('')}</div>`;
}
const textosDeLaminas=new WeakMap();
function textoDeLamina(t){
 if(!textosDeLaminas.has(t)){
  const libro=t.booklet?D.shelf.find(e=>e.ref===t.booklet):null;
  const siglas=[['Ministerio del Ambiente','Minam'],['Ministerio de Justicia','Minjusdh'],['Instituto Nacional de Defensa Civil','Indeci'],['Ministerio de Educación','Minedu'],['Ministerio de Cultura','Mincul'],['Ministerio de la Mujer','Mimp'],['Ministerio de Salud','Minsa']];
  const organizacion=siglas.filter(([nombre])=>t.org.includes(nombre)).map(([,sigla])=>sigla);
  const ediciones=(t.editions||[]).map(e=>e.lang);
  textosDeLaminas.set(t,[t.title,t.type,...t.keys,t.org,...organizacion,...ediciones,...cursosDeLaLamina(t),t.intro,libro?.title].join(' '));
 }
 return textosDeLaminas.get(t);
}
function vistaLaminas(){
 const materia=vistaActual.subject||'',filtro=vistaActual.filter||'',grado=Number(vistaActual.grade||0);
 const cursos=sinRepetidos([...D.printed.flatMap(cursosDeLaLamina),materia].filter(Boolean)).sort((a,b)=>a.localeCompare(b,'es'));
 const grados=materia?Array.from({length:11},(_,i)=>i+1).filter(g=>temasDelCurso('C',g,materia).some(d=>laminasDelTema(d).length)):[];
 const datosVista=catalogoDeLaminas(materia,grado);
 const tipos=[['','Todas'],['school','Del Perú'],['pair','Dos caras'],['campo','Ambiente'],['cut','Recortables'],['origami','Origami'],['lectura','Arte y mapas'],['color','Para colorear'],['local','Sin conexión']];
 const descargados={};
 const coincideTipo=t=>{
   if(!filtro)return true;
   if(filtro==='school')return !t.path;
   if(filtro==='campo')return t.ambiente||/^(gob|amb)/.test(t.id);
   if(filtro==='lectura')return !!(t.editions||t.mapa||t.org==='Museo Larco'||t.id.startsWith('matp')||t.type.startsWith('Mapa'));
   if(filtro==='cut')return t.cut;
   if(filtro==='origami')return t.plegado;
   if(filtro==='color')return t.color;
   if(filtro==='pair')return t.front;
   const rutaArchivo=rutaLamina(t);if(!(rutaArchivo in descargados))descargados[rutaArchivo]=tieneLamina(t);
   return descargados[rutaArchivo];
 };
 return {bar:barraInterior('Láminas e ilustraciones'),body:`<p class="small muted">Publicaciones con su fuente. Cuando el material tiene dos caras, puedes abrir el frente y el reverso.</p>
  ${grupoFiltros(tipos,filtro,x=>{vistaActual.filter=x;vistaActual.take=30;actualizarVista()})}
  ${selector('Curso',[['','Todos'],...cursos.map(n=>[n,n])],materia,x=>{vistaActual.subject=x;vistaActual.grade=0;vistaActual.take=30;actualizarVista()},'printed-course')}
  ${grados.length?selector('Grado',[['0','Todos los grados'],...grados.map(g=>[g,nombreGrado(g)])],grado,x=>{vistaActual.grade=Number(x);vistaActual.take=30;actualizarVista()},'printed-grade'):''}
  ${campoBusqueda('Busca por tema, título o institución')}
  ${zonaFiltrada(()=>{
   let coincidencias=filtrarPor(datosVista.filter(coincideTipo),vistaActual.query,textoDeLamina);
   coincidencias.sort((a,b)=>!!a.path-!!b.path);
   return encabezado(contar(coincidencias.length,'publicación','publicaciones'))+paginar(coincidencias,p=>crearBoton(`${p.path?`<img src="${escapar(p.path)}" loading="lazy" class="list-thumb paper-thumb" alt="">`:`<span class="list-icon">${crearIcono(p.cut?'shapes':'book-open',24)}</span>`}<span class="grow"><b>${escapar(p.title)}</b><small>${p.front?'Perú · Frente y reverso':escapar(p.type)} · ${escapar(p.subject)}</small></span>${crearIcono('chevron-right',17,'dim')}`,()=>abrirRecurso(p.id),'list-row'));
  })}
 `};
}
// La miniatura se lee del mismo PDF que se abre en el lector de Android.
function vistaPreviaPapel(ficha,archivo,abrir){
 const paginas=ficha.front?[ficha.front,ficha.back]:ficha.hojas||ficha.sections&&ficha.sections.map((t,i)=>i+1)||[ficha.page];
 const numero=paginas.includes(vistaActual.hoja)?vistaActual.hoja:paginas[0];
 const imagen='muestra/'+archivo.slice(0,-4)+'/'+numero+'.png';
 const cambiar=n=>{vistaActual.hoja=n;actualizarVista()};
 const cara=ficha.front?(numero===ficha.front?'Frente':'Reverso'):'Página '+numero;
 const controles=ficha.front?crearBoton(crearIcono('repeat-2',18)+(numero===ficha.front?'Ver reverso':'Ver frente'),()=>cambiar(numero===ficha.front?ficha.back:ficha.front),'outline voltear-lamina'):paginas.length>1?grupoFiltros(paginas.map(n=>[n,'Pág. '+n]),numero,cambiar,'paginas-lamina'):'';
 return `<figure class="muestra-lamina preparando" aria-busy="true">
  <div class="line"><b>${escapar(cara)}</b>${controles}</div>
  <div role="status" class="preparar-hoja">${crearIcono('file-text',28)}<span>Preparando la página ${numero}…</span></div>
  ${crearBoton(`<img src="${escapar(imagen)}" width="960" alt="${escapar(ficha.title)}. ${escapar(cara)}"><span>${crearIcono('expand',16)} Ampliar en el lector</span>`,()=>abrir(numero),'ver-lamina',`aria-label="Ampliar la página ${numero} en el lector"`)}
  <p class="fine" hidden>La vista previa no está disponible. Abre la página con el lector.</p>
 </figure>`;
}
function comprobarVistaPrevia(){
 const visor=$('.muestra-lamina');
 if(!visor)return;
 const imagen=$('img',visor);
 const terminar=()=>{
  visor.classList.remove('preparando');
  visor.setAttribute('aria-busy','false');
  if(!imagen.naturalWidth){$('.ver-lamina',visor).hidden=true;$('p',visor).hidden=false}
 };
 if(imagen.complete)terminar();
 else{
  imagen.addEventListener('load',terminar,{once:true});
  imagen.addEventListener('error',terminar,{once:true});
 }
}
function vistaLamina(){
 let d=db.get(vistaActual.id);
 const rutaArchivo=rutaLamina(d),oficial=!!rutaArchivo,paquete=D.downloads[rutaArchivo]||(oficial?D.shelf.find(e=>e.ref===rutaArchivo):null),local=tieneLamina(d);
 const rotuloVisible=oficial&&(paquete.label||paquete.org),nombreVisible=oficial&&(paquete.name||paquete.title);
 const tamano=oficial?(Math.ceil(paquete.size/100000)/10).toFixed(1).replace('.',',')+' MB':'';
 const indicePdf=d.sections?d.sections.map((t,i)=>[1,t,i+1,0]):D.printed.filter(t=>rutaLamina(t)===rutaArchivo&&rutaArchivo).map(t=>[1,t.title,t.front||t.page,t.back||0]).sort((a,b)=>a[2]-b[2]);
 const fuente=oficial&&(paquete.browser||paquete.url);
 const abrirCara=n=>{
  if(!esAndroid){abrirEnlace(fuente+'#page='+n);return;}
  let abrirDocumento=()=>leerPdf(rutaArchivo,paquete.title,n,indicePdf);
  if(!tieneLamina(d)&&estadoAlmacenamiento().free&&estadoAlmacenamiento().free<paquete.size+16000000){mensajeCorto('Falta espacio disponible para guardar esta edición.');return;}
  if(!tieneLamina(d))confirmarAccion('Descargar el PDF original',nombreVisible+'. '+paquete.pages+' páginas en un archivo de '+tamano+'. Se guardará en la aplicación para uso personal. Abajo puedes consultar la fuente.','Descargar y abrir',abrirDocumento);
  else abrirDocumento();
 };
 const derechos=d.license==='Public domain'?'Dominio público':d.license;
 const ilustraciones=oficial?`${local?vistaPreviaPapel(d,rutaArchivo,abrirCara):''}${d.front?`<div class="print-pair">
 <button class="print-front" ${accion(()=>abrirCara(d.front))}>${crearIcono('image',31)}<b>Abrir frente</b><span>Página ${d.front}</span></button>
 <button class="print-back" ${accion(()=>abrirCara(d.back))}>${crearIcono('book-open-text',31)}<b>Abrir reverso</b><span>Página ${d.back}</span></button></div>`:
 d.hojas?d.hojas.map((n,i)=>crearBoton(crearIcono('file-text',20)+' '+(d.rotulos?escapar(d.rotulos[i]):'Abrir la ficha')+' · pág. '+n,()=>abrirCara(n),i?'outline wide':'solid wide')).join(''):
 d.editions?d.sections.map((t,i)=>crearBoton(crearIcono(i?'book-open':'image',20)+' '+escapar(t)+' · pág. '+(i+1),()=>abrirCara(i+1),i?'outline wide':'solid wide')).join(''):crearBoton(crearIcono('file-text',20)+' Abrir la ficha · pág. '+d.page,()=>abrirCara(d.page),'solid wide')}
 ${aviso(local?'Disponible sin conexión.'+(d.front?' Toca «Ver reverso» o «Ver frente» para voltear la imagen.':''):'Se descarga de la fuente al abrirlo por primera vez. '+rotuloVisible+' · '+paquete.pages+' páginas · '+tamano+'.',local?'circle-check':'download')}
 ${local?botonRetirar(rutaArchivo,paquete.size):''}
 ${!local&&esAndroid?crearBoton(crearIcono('file-text',18)+' Ya tengo el PDF original',()=>window.Kantu.importPDF(rutaArchivo,paquete.title,d.front||d.page,JSON.stringify(indicePdf)),'outline wide'):''}
 `:`${crearBoton(`<img class="poster-source" src="${escapar(d.path)}" alt="${escapar(d.title)}"><span>${crearIcono('expand',19)} Ver a tamaño completo</span>`,()=>esAndroid?leerPdf(d.pdf,d.title,1,[]):dialogo(d.title,`<div class="zoom-poster"><img src="${escapar(d.path)}" alt=""></div>`,'full'),'original-plate')}
 <p class="fine">${escapar(d.author)} · ${escapar(derechos)} · Wikimedia Commons</p>
 <div class="row-buttons">${crearBoton('Guardar imagen',()=>descargar(d.path,d.title),'outline wide') }
 ${crearBoton('Guardar PDF',()=>descargar(d.pdf,d.title),'outline wide')}</div>`;
 const vinculados=D.school.filter(l=>d.lessons.includes(l.id));
 return {bar:barraInterior(d.editions?d.type:oficial?d.front?d.solapas?'Desplegable':d.tablero?'Tablero familiar':d.mapa?'Mapa desplegable':d.booklet?'Tarjeta del museo':'Lámina escolar':d.color?'Ficha para colorear':d.type:'Ilustración científica',botonGuardar(d.id)),cls:'article',after:comprobarVistaPrevia,body:`
 ${crearEtiqueta(d.type,'images')}<h1 class="title">${escapar(d.title)}</h1>
 ${ilustraciones}
 ${encabezado('Guía de observación')}<p>${escapar(d.intro)}</p>
 ${bloqueEdiciones(d)}
 ${d.aclaracion?enlaceExterno(...d.aclaracion):''}
 ${d.color?aviso((d.modelo===false?'Escoge tu propia paleta. ':'Compara el modelo a color con el contorno. ')+'Para trabajar en papel, guarda el PDF y elige '+(d.hojas?'las páginas '+d.hojas[0]+' a '+d.hojas[d.hojas.length-1]:'la página '+d.page)+' al imprimir.','palette'):''}
 ${d.plegado?aviso('Utiliza una hoja de papel cuadrada y consulta las flechas del modelo a tu ritmo. El lector permite ampliar el dibujo.','file-text'):''}
 ${d.solapas?aviso('Si deseas armarlo, imprime las páginas 1 y 2 a doble cara con la misma escala. Revisa a contraluz que los contornos coincidan. Con ayuda de una persona adulta, recorta solo el borde exterior y dobla las cuatro solapas hacia el centro.','file-text'):d.cut?aviso('Guarda una copia desde el lector e imprime '+(d.hojas?'las hojas del juego por separado.':'la página indicada.')+' Si eres menor, recorta con ayuda de una persona adulta.','file-text'):''}
 ${oficial?`<p class="muted small">${escapar(nombreVisible)}. ${escapar(paquete.org)}. Consultado el ${escapar(d.consulta||'30 de diciembre de 2026')}.</p>
 <div class="lines">${enlaceExterno(d.booklet?'Conoce la colección':'Ficha de la publicación',paquete.source)}${enlaceExterno('Abrir PDF en el navegador',fuente+'#page='+(d.front||d.page))}${paquete.rights?enlaceExterno('Condiciones de uso',paquete.rights):''}</div>`:
 `<div class="lines">${enlaceExterno('Imagen original y autoría',d.source)}${d.licenseUrl?enlaceExterno('Licencia '+derechos,d.licenseUrl):''}</div>`}
 ${vinculados.length?encabezado('Temas relacionados')+`<div class="lines">${vinculados.map(o=>filaSencilla(o)).join('')}</div>`:''}
 ${bloqueApuntes(d)}`};
}

function bloqueEdiciones(d){
 if(!d.editions)return '';
 let renglones=d.editions.map(({volume:publicacion,guide:guia,lang:idioma})=>{
   const enlace=(id,t,simbolo)=>{const v=db.get(id);return filaConEnlace(t+' · '+idioma,pesoArchivo(v.size),simbolo,()=>abrirRecurso(id))};
   return (publicacion===d.editions[0].volume?'':enlace(publicacion,d.type,'images'))+(guia&&guia!==d.id?enlace(guia,'Ficha de actividades','file-text'):'')
 }).join('');
 return renglones?encabezado('Actividades de la obra')+renglones:'';
}
function desdeEdicion(d){
 let lamina=D.printed.find(t=>t.editions&&t.editions.some(o=>o.volume===d.id||o.guide===d.id));
 return lamina?filaConEnlace(lamina.title,lamina.editions.map(o=>o.lang).join(' · '),'images',()=>abrirRecurso(lamina.id)):'';
}
