const D=window.KD;
// Cada fila comparte el nombre del curso, la unidad y los formatos de evaluación.
// Se expanden en el mismo arreglo para no duplicar todo el catálogo en memoria.
function abrirIndice(datos){
 const tablas=datos.tablas;
 if(!tablas)return;
 for(const temas of [datos.school,datos.college]){
  for(let i=0;i<temas.length;i++){
   const fila=temas[i],grupo=tablas.grupos[fila[3]];
   const tema={id:fila[0],title:fila[1],grade:fila[2],subject:grupo[0],_tests:tablas.evaluaciones[fila[4]],_pack:fila[5]};
   if(grupo[1]!==null)tema.unit=grupo[1];
   if(fila.length>6)tema.plus=fila[6];
   temas[i]=tema;
  }
 }
 for(let i=0;i<datos.bank.length;i++){
  const fila=datos.bank[i];
  datos.bank[i]={id:fila[0],topic:fila[1],q:fila[2],level:fila[3],subject:tablas.asignaturas[fila[4]],_pack:fila[5]};
 }
 delete datos.tablas;
}
abrirIndice(D);

const $=(q,irAInicio=document)=>irAInicio.querySelector(q);
const $$=(q,irAInicio=document)=>Array.from(irAInicio.querySelectorAll(q));
const escapar=s=>String(s==null?'':s).replace(/[&<>"']/g,caracter=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[caracter]));
const normalizar=s=>String(s==null?'':s).normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/\s+/g,' ').trim();
const fraseNormalizada=s=>String(s==null?'':s).toLowerCase().normalize('NFC').replace(/[áàäéèëíìïóòöúùü]/g,c=>'aaaeeeiiiooouuu'['áàäéèëíìïóòöúùü'.indexOf(c)]).replace(/\s+/g,' ').trim();
const sinRepetidos=a=>[...new Set(a)];
const porNombre=(a,b)=>a.localeCompare(b,'es');
const contar=(n,singularTexto,pluralTexto)=>n+' '+(n===1?singularTexto:pluralTexto||singularTexto+'s');
const nombreGrado=g=>(g<=6?g:g-6)+'.º de '+(g<=6?'primaria':'secundaria');
const etiquetaSeccion={C:'Colegio',A:'Admisión',U:'Universidad'};
const nombresDeRecurso={school:'Tema escolar',college:'Tema universitario',bank:'Pregunta',majors:'Carrera',schools:'Universidad',books:'Libro',readings:'Lectura',photos:'Atlas',peru:'Investigación',videos:'Video',exams:'Fuente oficial',resources:'Recurso',guides:'Cuaderno',experiments:'Laboratorio',printed:'Publicación',shelf:'Documento peruano'};
const db=new Map();
const agrupar=(arreglo,llave)=>{const resultado=new Map();for(let elemento of arreglo){const k=llave(elemento);if(!resultado.has(k))resultado.set(k,[]);resultado.get(k).push(elemento);}return resultado};
const mapaDeCursos=new Map(), lecciones=[...D.school,...D.college];
const claveDeCurso=(seccion,g,materia)=>seccion+'#'+(seccion==='C'?g:0)+'#'+materia;
const diaLocal=(instante=Date.now())=>{const dia=new Date(instante);return dia.getFullYear()+'-'+('0'+(dia.getMonth()+1)).slice(-2)+'-'+('0'+dia.getDate()).slice(-2)};
const fechaCorta=t=>new Date(t).toLocaleDateString('es-PE',{day:'numeric',month:'short',year:'numeric'});
const mezclar=(elementos,aleatorio=Math.random)=>{let a=elementos.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(aleatorio()*(i+1));[a[j],a[i]]=[a[i],a[j]]}return a;};
function codigoCadena(cadenaBase){let n=7;for(let c of cadenaBase)n=(Math.imul(n,31)+c.charCodeAt(0))>>>0;return n}
function azarConSemilla(cadenaBase){let n=codigoCadena(cadenaBase);return ()=>{n=(Math.imul(n,1664525)+1013904223)>>>0;return n/4294967296;}}
function parteIndice(s){return s.replace(/\s*\n\s*/g,' ')}
// El índice inicial contiene títulos, cursos y formatos. Los textos se leen
// desde archivos privados del APK en bloques de hasta 25 temas.
const cacheDetalles=new Map(),modelos={};
let indiceTexto=null;
function abrirBloque(url){
 if(!/^packs\/[ps]\d{4,6}\.json$/.test(url))throw new Error('Falta una ruta de lectura');
 if(window.Kantu&&typeof window.Kantu.pack==='function'){
  const t=window.Kantu.pack(url);
  if(t)return JSON.parse(t);
  throw new Error('No se pudo leer '+url);
 }
 const peticion=new XMLHttpRequest();peticion.open('GET',url,false);peticion.send(null);
 if(peticion.status!==200)throw new Error('No se pudo leer '+url);
 return JSON.parse(peticion.responseText);
}
function leccionCompleta(d){
 let k=d._pack,pieza=cacheDetalles.get(k);
 if(!pieza){
  pieza=abrirBloque(D.fragments[k]);
  if(cacheDetalles.size>=20)cacheDetalles.delete(cacheDetalles.keys().next().value);
 }else cacheDetalles.delete(k);
 cacheDetalles.set(k,pieza);
 return pieza[d.kind][d.id];
}
for(let claseRecurso of Object.keys(D.detailFields)){
 const modelo={};
 for(const llave of D.detailFields[claseRecurso])Object.defineProperty(modelo,llave,{get(){return leccionCompleta(this)[llave]}});
 if(claseRecurso==='school'||claseRecurso==='college'){
   Object.defineProperty(modelo,'testIds',{get(){
     const lista=this._tests.map((_,i)=>this.id+'_'+i);
     Object.defineProperty(this,'testIds',{value:lista,enumerable:true});
     return lista;
   }});
 }
 modelos[claseRecurso]=modelo;
}
function textoAdicional(d){
 if(d.kind==='schools')return normalizar([d.description,d.short,d.city,d.province,d.region,d.type].join(' '));
 if(d.kind==='shelf')return normalizar([d.group,d.org,d.type,d.subjects].join(' '));
 if(d.kind==='school'||d.kind==='college'||d.kind==='readings'){
   if(!indiceTexto){
     indiceTexto=Object.create(null);
     for(let rutaArchivo of D.indices)Object.assign(indiceTexto,abrirBloque(rutaArchivo));
   }
   return indiceTexto[d.id]||'';
 }
 return normalizar([d.q,d.intro,d.description,d.problem,d.competency,d.keys,d.courses,d.toc?d.toc.map(t=>t[1]).join(' '):''].filter(Boolean).join(' '));
}
class PreguntaBreve{
 constructor(d,n,tipoDato){
  this.owner=d;this.no=n;this.type=tipoDato;this.id=d.id+'_'+n;
 }
 get src(){return this.no===0?this.owner.quiz:this.owner.extras[this.no-1]}
 get lesson(){return this.owner.id}
 get topic(){return this.owner.title}
 get topicKey(){return this.owner.key}
 get grade(){return this.owner.grade}
 get subject(){return this.owner.subject}
 get zone(){return this.owner.zone}
 get sources(){return this.owner.sources}
 get q(){return this.src.q}
 get options(){return this.src.options}
 get hint(){return this.src.hint}
 get correct(){return this.src.correct}
 get answers(){return this.src.answers}
 get strict(){return this.src.strict}
 get explanation(){return this.src.explanation}
 get steps(){return this.src.steps}
}

// Conservamos en el historial los identificadores de siempre. Al entrar a un
// grado solo se preparan las preguntas que se llegan a consultar.
const preguntasPreparadas=new Map();
const preguntas={
 get(id){
   if(typeof id!=='string')return;
   const previa=preguntasPreparadas.get(id);
   if(previa)return previa;
   const directa=db.get(id);
   if(directa&&directa.kind==='bank')return directa;
   const marca=id.lastIndexOf('_');
   if(marca<1)return;
   const ficha=db.get(id.slice(0,marca));
   if(!ficha||!ficha._tests)return;
   const posicion=Number(id.slice(marca+1));
   if(!Number.isInteger(posicion)||posicion<0||posicion>=ficha._tests.length||ficha.testIds[posicion]!==id)return;
   const ejercicio=new PreguntaBreve(ficha,posicion,ficha._tests[posicion]);
   preguntasPreparadas.set(id,ejercicio);
   return ejercicio;
 },
 has(id){return this.get(id)!==undefined},
 *values(){
   for(const ficha of lecciones)for(const clave of ficha.testIds)yield this.get(clave);
   yield* D.bank;
 }
};

function iniciarCatalogo(){
 for(let claseRecurso of Object.keys(nombresDeRecurso)){
   for(const [i,d] of D[claseRecurso].entries()){
     d.kind=claseRecurso;
     if(modelos[claseRecurso])Object.setPrototypeOf(d,modelos[claseRecurso]);
     if(!d.id)d.id=claseRecurso.slice(0,4)+'_'+codigoCadena((d.url||'')+(d.name||d.title||i)).toString(36);
     if(!d.title)d.title=d.name||d.topic||d.q;
     d.zone=({school:'C',college:'U',bank:'A',majors:'U',schools:'A',books:'U',exams:'A'})[claseRecurso]||d.zone||'';
     if(db.has(d.id))console.error('ID duplicado',d.id);
     db.set(d.id,d);
     if(claseRecurso==='bank'){
       d.type='choice';d.topicKey=claveDeCurso('A',0,d.subject);
     }
     if(claseRecurso==='school'||claseRecurso==='college'){
       d.key=claveDeCurso(d.zone,d.grade,d.subject);
       if(!mapaDeCursos.has(d.key))mapaDeCursos.set(d.key,[]);
       mapaDeCursos.get(d.key).push(d);
     }
   }
 }
}
iniciarCatalogo();
const ui={bar:$('#bar'),main:$('#main'),nav:$('#nav'),dialog:$('#dialog'),notice:$('#notice')};
const CLAVE_APLICACION='kantu.v1';
const valoresIniciales={zone:'C',grade:1,primary:1,secondary:7,theme:'auto',size:1,marked:[],done:[],seen:[],attempts:[],logs:{},notes:{},days:{},current:null,major:'',univ:'unmsm',daily:{},lastPage:null,video:{},reading:{},mathSeed:1};
function cargarPreferencias(){
 try{return Object.assign({},valoresIniciales,JSON.parse(localStorage.getItem(CLAVE_APLICACION)||'{}'));}catch(e){return Object.assign({},valoresIniciales);}
}
const S=cargarPreferencias();
let vistaActual={name:'home'},historialVistas=[],acciones=[],esperaAviso,dialogoVisible=false,focoAnterior=null,limitarFoco,vozActiva=false,relojPrueba,cerrando=false;
let esAndroid=!!window.Kantu,tecladoAbierto=false;
function guardarProgreso(){
 try{localStorage.setItem(CLAVE_APLICACION,JSON.stringify(S));}
 catch(e){mensajeCorto('Memoria de la app llena. Exporta tus apuntes y libera espacio.');}
}
const crearIcono=(llave,tamanoIcono=22,adicional='')=>`<svg aria-hidden="true" width="${tamanoIcono}" height="${tamanoIcono}" class="icon ${adicional}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.95" stroke-linecap="round" stroke-linejoin="round">${svgIcons[llave]||svgIcons['book-open']}</svg>`;
function accion(funcion,evento='click'){if(!funcion)return '';let n=acciones.push(funcion)-1;return `data-k-${evento}="${n}"`;}
function crearBoton(cadena,funcion,clasesCSS='',atributos=''){return `<button type="button" class="${clasesCSS}" ${accion(funcion)} ${atributos}>${cadena}</button>`;}
function botonIcono(k,tituloVisible,funcion,clasesCSS='',atributos=''){return crearBoton(crearIcono(k),funcion,'ib '+clasesCSS,`aria-label="${escapar(tituloVisible)}" title="${escapar(tituloVisible)}" ${atributos}`);}
function crearEtiqueta(mensaje,simbolo='',clasesCSS=''){return `<span class="tag ${clasesCSS}">${simbolo?crearIcono(simbolo,15):''}${escapar(mensaje)}</span>`;}
function encabezado(nombreVisible,accion=''){return `<div class="line section-heading"><h2>${escapar(nombreVisible)}</h2>${accion}</div>`;}
function aviso(cadena,simboloFila='info',clasesCSS=''){return `<aside class="note ${clasesCSS}">${crearIcono(simboloFila,20)}<div>${cadena}</div></aside>`;}
function sinContenido(simboloFila,tituloVisible,detalle='',contenidoPrincipal=''){return `<div class="empty"><span class="empty-icon">${crearIcono(simboloFila,34)}</span><h3>${escapar(tituloVisible)}</h3>${detalle?`<p>${escapar(detalle)}</p>`:''}${contenidoPrincipal}</div>`;}
function barraAvance(valorActual,limiteSuperior,rotuloVisible='Avance'){
 let porcentaje=limiteSuperior?Math.round(valorActual/limiteSuperior*100):0;
 return `<div class="track" role="progressbar" aria-label="${escapar(rotuloVisible)}" aria-valuemin="0" aria-valuemax="100" aria-valuenow="${porcentaje}"><i style="width:${porcentaje}%"></i></div>`;
}
function mensajeCorto(cadena){
 ui.notice.textContent=cadena;ui.notice.classList.add('live');clearTimeout(esperaAviso);
 esperaAviso=setTimeout(()=>ui.notice.classList.remove('live'),2700);
}
function cerrarDialogo(restaurar=true){
 if(dialogoVisible&&$('.pb-explain',ui.dialog))detenerVoz();
 if(!dialogoVisible)return;
 document.body.classList.remove('dialog-open');$('#app').removeAttribute('aria-hidden');
 ui.dialog.innerHTML='';dialogoVisible=false;
 if(restaurar&&focoAnterior&&focoAnterior.isConnected)focoAnterior.focus({preventScroll:true});
}
function dialogo(tituloVisible,contenidoPrincipal,clasesCSS=''){
 if(!dialogoVisible)focoAnterior=document.activeElement;
 dialogoVisible=true;
 ui.dialog.innerHTML=`<div class="shade" ${accion(()=>cerrarDialogo())}></div><section class="sheet ${clasesCSS}" role="dialog" aria-modal="true" aria-labelledby="sheet-title"><div class="line sheet-head"><h2 id="sheet-title">${escapar(tituloVisible)}</h2>${botonIcono('x','Cerrar',()=>cerrarDialogo())}</div><div class="sheet-body">${contenidoPrincipal}</div></section>`;
 document.body.classList.add('dialog-open');$('#app').setAttribute('aria-hidden','true');
 let elementoFoco=$('[autofocus]',ui.dialog)||$('button',ui.dialog);if(elementoFoco)elementoFoco.focus({preventScroll:true});
}
function confirmarAccion(tituloVisible,cadena,confirmacion,alAceptar){
 dialogo(tituloVisible,`<p>${escapar(cadena)}</p><div class="row-buttons">${crearBoton('Cancelar',()=>cerrarDialogo(),'outline wide')}${crearBoton(escapar(confirmacion),()=>{cerrarDialogo();alAceptar()},'solid wide')}</div>`)
}
function aplicarTema(){
 let oscuro=S.theme==='noche'||(S.theme==='auto'&&matchMedia('(prefers-color-scheme: dark)').matches);
 document.documentElement.dataset.theme=oscuro?'dark':'light';
 document.documentElement.dataset.zoom=S.size>1.2?'xl':S.size>1?'lg':'md';
 document.documentElement.style.fontSize=16*S.size+'px';
 document.body.dataset.zone=vistaActual.zone||S.zone;
 if(esAndroid)window.Kantu.night(oscuro);
}
function mostrar(numeroPagina,argumentos={},reemplazar=false){
 if(!reemplazar){vistaActual.scroll=window.scrollY;historialVistas.push(vistaActual);if(historialVistas.length>36)historialVistas.shift();}
 vistaActual=Object.assign({name:numeroPagina},argumentos);
 actualizarVista(0,true);
}
function irAInicio(numeroPagina='home'){
 historialVistas=[];vistaActual={name:numeroPagina};actualizarVista(0,true);
}
function volver(){
 if(dialogoVisible){cerrarDialogo();return true;}
 if(vistaActual.name==='test'){salirDePrueba();return true;}
 if(historialVistas.length){
    vistaActual=historialVistas.pop();actualizarVista(vistaActual.scroll||0,true);return true;
 }
 if(vistaActual.name!=='home'){irAInicio();return true;}
 return false;
}
window.backKantu=volver;
function detenerVoz(){if(vozActiva&&esAndroid)window.Kantu.stop();vozActiva=false;}
function aplicarRitmo(){
 if(esAndroid&&typeof window.Kantu.ritmo==='function')window.Kantu.ritmo(S.ritmoLectura||100);
}
function selectorRitmo(){
 return selectorSegmentado([[75,'Pausada'],[100,'Normal'],[125,'Rápida']],S.ritmoLectura||100,v=>{
  S.ritmoLectura=v;guardarProgreso();actualizarVista();
 },'ritmo-lectura','Velocidad de la voz');
}
function usarPistas(pistas){
 return esAndroid&&S.vozEscucha!=='equipo'&&Array.isArray(pistas)&&pistas.length>0&&pistas.length<=30&&
    typeof window.Kantu.vozCastellana==='function'&&pistas.every(v=>typeof v==='string'&&/^[0-9a-f]{20}$/.test(v));
}
function leerEnVozAlta(cadena,pistas){
 if(vozActiva){detenerVoz();return;}
 if(esAndroid){
  aplicarRitmo();
  if(usarPistas(pistas))window.Kantu.vozCastellana(pistas.join(','),cadena);
  else window.Kantu.read(cadena);
  return;
 }
 mensajeCorto('La lectura en voz alta está disponible en Android.');
}
window.onVoice=(enCurso)=>{
 vozActiva=enCurso;
 $$('.oral-player').forEach(el=>{el.innerHTML=crearIcono(enCurso?'volume-x':'volume-2',19)+(enCurso?'Detener':'Escuchar audio');el.setAttribute('aria-pressed',String(enCurso));});
 $$('.tts').forEach(el=>{el.innerHTML=crearIcono(enCurso?'volume-x':'volume-2',19)+(enCurso?'Detener':'Escuchar');el.setAttribute('aria-pressed',String(enCurso));});
};
window.wakeKantu=()=>{
 revisarReloj();
 if(['book','singlePrint','printed','shelf','volume','official','becas'].includes(vistaActual.name))actualizarVista();
 if($('video'))$('video').pause();
};
async function copiarTexto(cadena){
 try{
 if(esAndroid)window.Kantu.copy(cadena);
 else if(navigator.clipboard)await navigator.clipboard.writeText(cadena);
 else{let area=document.createElement('textarea');area.value=cadena;document.body.appendChild(area);area.select();document.execCommand('copy');area.remove();}
 mensajeCorto('Copiado al portapapeles');
 }catch(e){mensajeCorto('Selecciona el texto y elige Copiar.');}
}
function abrirEnlace(url){
 if(!/^https?:\/\//i.test(url)){mensajeCorto('Enlace no disponible.');return;}
 if(esAndroid)window.Kantu.open(url.replace(/^http:/,'https:'));
 else window.open(url,'_blank','noopener,noreferrer');
}
function leerPdf(rutaArchivo,tituloVisible,numeroPagina=0,indicePdf=[]){
 if(esAndroid)window.Kantu.pdf(rutaArchivo,tituloVisible,numeroPagina,JSON.stringify(indicePdf));
 else window.open(rutaArchivo+(numeroPagina?'#page='+numeroPagina:''),'_blank','noopener');
}
function descargar(rutaArchivo,tituloVisible){
 if(esAndroid){window.Kantu.saveFile(rutaArchivo,tituloVisible);return;}
 let enlace=document.createElement('a');enlace.href=rutaArchivo;enlace.download=tituloVisible+'.'+rutaArchivo.split('.').pop();enlace.click();
}
function filaConEnlace(rotuloVisible,subtitulo,simbolo,funcion,adicional='',clasesCSS=''){
 return crearBoton(`${simbolo?`<span class="list-icon">${crearIcono(simbolo,22)}</span>`:''}<span class="grow"><b>${escapar(rotuloVisible)}</b>${subtitulo?`<small>${escapar(subtitulo)}</small>`:''}</span>${adicional||crearIcono('chevron-right',19,'dim')}`,funcion,'list-row '+clasesCSS)
}
function enlaceExterno(rotuloVisible,url,subtitulo=''){
 const host=(url||'').replace(/^https?:\/\/(www\.)?/,'').split('/')[0];
 return filaConEnlace(rotuloVisible,subtitulo||host,'link-2',()=>abrirEnlace(url),crearIcono('external-link',18,'dim'),'external');
}
function mostrarFuentes(datosVista,siempre=false){
 const elementos=(datosVista||[]).filter(s=>s&&s.url);
 if(!elementos.length)return '';
 const coleccion=`<div class="lines">${elementos.map(filaFuente).join('')}</div>`;
 return siempre?encabezado('Fuentes en línea')+coleccion:`<details class="details"><summary>${crearIcono('globe',21)} Fuentes en línea (${elementos.length})${crearIcono('chevron-down',19)}</summary>${coleccion}</details>`;
}
function selectorSegmentado(opciones,valorActual,funcion,clasesCSS='',aria='Seleccionar'){
 return `<div role="group" aria-label="${escapar(aria)}" class="seg ${clasesCSS}">${opciones.map(([dato,mensaje])=>crearBoton(escapar(mensaje),()=>funcion(dato),dato===valorActual?'picked':'',`aria-pressed="${dato===valorActual}"`)).join('')}</div>`;
}
function grupoFiltros(opciones,valorActual,funcion,clasesCSS=''){
 return `<div class="pills ${clasesCSS}">${opciones.map(([dato,mensaje])=>crearBoton(escapar(mensaje),()=>funcion(dato),'chip '+(dato===valorActual?'chosen':''),`aria-pressed="${dato===valorActual}"`)).join('')}</div>`;
}
function selector(rotuloVisible,opciones,valorActual,funcion,id='choice'){
 return `<label class="select-label" for="${id}">${escapar(rotuloVisible)}</label><div class="select"><select id="${id}" ${accion(e=>funcion(e.target.value),'change')}>${opciones.map(([dato,mensaje])=>`<option value="${escapar(dato)}" ${String(valorActual)===String(dato)?'selected':''}>${escapar(mensaje)}</option>`).join('')}</select>${crearIcono('chevron-down',18)}</div>`;
}
function campoBusqueda(rotuloVisible,propiedad='query',alCambiar=cambiarFiltro,enfocar=false){
 const dato=vistaActual[propiedad]||'';
 const asignar=(v,el)=>{vistaActual[propiedad]=v;vistaActual.take=36;let limpiar=$('.clear-search',el.parentNode);limpiar.hidden=!v;alCambiar(v)};
 return `<div class="search-field">${crearIcono('search',21)}<input class="search-input" type="search" value="${escapar(dato)}" placeholder="${escapar(rotuloVisible)}" aria-label="${escapar(rotuloVisible)}" autocomplete="off" enterkeyhint="search" maxlength="130" ${enfocar?'autofocus':''} ${accion(e=>asignar(e.target.value,e.target),'input')}>${botonIcono('x','Borrar búsqueda',(_,el)=>{const f=$('input',el.parentNode);f.value='';f.focus();asignar('',f)},'clear-search',dato?'':'hidden')}</div>`;
}
function filtrarPor(elementos,cadena,campos){
 const claves=normalizar(cadena).split(' ').filter(Boolean);if(!claves.length)return elementos;
 return elementos.filter(elemento=>{let v=normalizar(campos(elemento));return claves.every(k=>v.includes(k));});
}
function actualizarLista(){let x=$('#filter-results');if(!x||!vistaActual.makeList)return;const y=window.scrollY;x.innerHTML=vistaActual.makeList();window.scrollTo(0,y);}
function cambiarFiltro(){actualizarLista()}
function zonaFiltrada(crear){vistaActual.makeList=crear;return `<div id="filter-results">${crear()}</div>`}
function paginar(arreglo,crear,contenedor='lines',limite=36){
 if(!arreglo.length)return sinContenido('search','Sin coincidencias','Prueba otra palabra o cambia el filtro.');
 let termino=vistaActual.take||limite;
 return `<div class="${contenedor}">${arreglo.slice(0,termino).map(crear).join('')}</div>`+(arreglo.length>termino?crearBoton('Ver más ('+(arreglo.length-termino)+')',()=>{vistaActual.take=termino+limite;actualizarLista()},'outline wide more'):'');
}
function barraInterior(tituloVisible,controles='',retroceder=volver){
 return `<div class="top inner">${botonIcono('arrow-left','Volver',retroceder)}<h1>${escapar(tituloVisible)}</h1><div class="top-actions">${controles}</div></div>`;
}
function barraPrincipal(tituloVisible,botonesCabecera=''){
 return `<div class="top inner">${tituloVisible?`<h1>${escapar(tituloVisible)}</h1>`:`<div class="brand"><img src="art/kantu.svg" alt=""><span>Kantu <i>Perú</i></span></div>`}<div class="top-actions">${botonesCabecera||botonIcono('search','Buscar en la app',()=>mostrar('search'))+botonIcono('bookmark','Mis guardados',()=>mostrar('saved'))}</div></div>`;
}
function barraNavegacion(){
 const navegacion=[['home','house','Inicio'],['library','library-big','Biblioteca'],['practice','target','Práctica'],['progress','chart-no-axes-column','Mi avance']];
 const llave=historialVistas.length?historialVistas[0].name:vistaActual.name;
 return `<div class="nav-wrap">${navegacion.map(([id,simboloFila,tituloVisible])=>crearBoton(`<span>${crearIcono(simboloFila,23)}</span>${tituloVisible}`,()=>irAInicio(id),'nav-item '+(id===llave?'active':''),id===llave?'aria-current="page"':'')).join('')}</div>`;
}
function pestanasSeccion(){
 return selectorSegmentado([['C','Colegio'],['A','Admisión'],['U','Universidad']],S.zone,z=>{
    if(S.zone!==z){S.zone=z;guardarProgreso();actualizarVista(0)}
 },'zones','Nivel de estudio');
}
function cambiarGuardado(id){
 const indice=S.marked.indexOf(id);
 if(indice!==-1)S.marked.splice(indice,1);else S.marked.unshift(id);
 guardarProgreso();
 if(vistaActual.name==='saved')actualizarVista();
 else $$('[data-favorite]').forEach(el=>{if(el.dataset.favorite===id){
   el.innerHTML=crearIcono(indice===-1?'bookmark-check':'bookmark');el.setAttribute('aria-pressed',String(indice===-1));
   el.setAttribute('aria-label',indice===-1?'Quitar de guardados':'Guardar');el.classList.toggle('favorited',indice===-1);
 }});
 mensajeCorto(indice===-1?'Guardado para repasar':'Se quitó de guardados');
}
function botonGuardar(id){
 let elegido=S.marked.includes(id);
 return botonIcono(elegido?'bookmark-check':'bookmark',elegido?'Quitar de guardados':'Guardar',()=>cambiarGuardado(id),elegido?'favorited':'',`data-favorite="${escapar(id)}" aria-pressed="${elegido}"`)
}
function registrarVisita(d){
 S.seen=[d.id,...S.seen.filter(id=>id!==d.id)].slice(0,80);guardarProgreso();
}
function abrirRecurso(id,otro={}){
 const d=db.get(id);if(!d){mensajeCorto('El recurso no está disponible en esta edición.');return;}
 let nombreVisible=({school:'lesson',college:'lesson',bank:'question',majors:'major',schools:'school',books:'book',readings:'reading',photos:'photo',peru:'research',videos:'video',exams:'official',guides:'guide',experiments:'lab',printed:'singlePrint',shelf:'volume'})[d.kind];
 if(d.kind==='resources'){abrirEnlace(d.url);return;}
 if(!nombreVisible)return;
 registrarVisita(d);mostrar(nombreVisible,{id,zone:d.zone||S.zone,...otro});
}
function contarActividad(n=1){
 let k=diaLocal();S.days[k]=(S.days[k]||0)+n;
}
function alternarEstudiado(d){
 let i=S.done.indexOf(d.id);
 if(i>=0){S.done.splice(i,1);mensajeCorto('Tema pendiente de repaso');}
 else{S.done.unshift(d.id);contarActividad();mensajeCorto('Tema completado');}
 guardarProgreso();actualizarVista();
}
function botonEstudiado(d){
 const ok=S.done.includes(d.id);
 return crearBoton(crearIcono(ok?'circle-check-big':'circle-dashed',20)+(ok?'Tema completado':'Marcar como estudiado'),()=>alternarEstudiado(d),ok?'outline wide':'solid wide',`aria-pressed="${ok}"`);
}
function bloqueApuntes(d){
 return `<details class="details notes"><summary>${crearIcono('notebook-pen',21)} Mis apuntes${S.notes[d.id]?' (1)':''}${crearIcono('chevron-down',18)}</summary><label for="notetext">Apunta aquí una idea o duda.</label><textarea id="notetext" rows="5" maxlength="3000" placeholder="Se guarda en este dispositivo" ${accion(e=>{const v=e.target.value.slice(0,3000);if(v.trim())S.notes[d.id]=v;else delete S.notes[d.id];guardarProgreso()},'input')}>${escapar(S.notes[d.id]||'')}</textarea><p class="fine">Guardado automático en este dispositivo.</p></details>`;
}
function registrarEventos(){
 for(const evento of ['click','input','change','submit','keydown']){
  document.addEventListener(evento,e=>{
   if(evento==='submit')e.preventDefault();
   const el=e.target.closest('[data-k-'+evento+']');if(!el||el.disabled)return;
   const posicion=Number(el.getAttribute('data-k-'+evento));if(acciones[posicion])acciones[posicion](e,el);
  });
 }
 document.addEventListener('keydown',e=>{
   if(e.key==='Escape'){e.preventDefault();volver();}
   if(e.key==='Tab'){tecladoAbierto=true;document.body.classList.add('keyboard');
     if(dialogoVisible){
       const elementos=$$('button:not([disabled]),input,textarea,select,[tabindex="0"]',ui.dialog).filter(n=>n.offsetWidth>0);
       if(!elementos.length)return;
       if(e.shiftKey&&document.activeElement===elementos[0]){e.preventDefault();elementos[elementos.length-1].focus();}
       else if(!e.shiftKey&&document.activeElement===elementos[elementos.length-1]){e.preventDefault();elementos[0].focus();}
     }
   }
 });
 document.addEventListener('pointerdown',()=>{tecladoAbierto=false;document.body.classList.remove('keyboard');});
 document.addEventListener('visibilitychange',()=>{if(document.visibilityState==='visible')revisarReloj()});
 let m=matchMedia('(prefers-color-scheme:dark)');if(m.addListener)m.addListener(()=>aplicarTema());
}
function actualizarVista(y=window.scrollY,moverFoco=false){
 if(relojPrueba){clearInterval(relojPrueba);relojPrueba=null;}
 detenerVoz();cerrarDialogo(false);acciones=[];aplicarTema();
 const numeroPagina=paginas[vistaActual.name];
 if(!numeroPagina){console.error('Vista desconocida',vistaActual.name);return;}
 const panelVista=numeroPagina();
 ui.bar.innerHTML=panelVista.bar;ui.nav.hidden=!!panelVista.hideNav;
 ui.nav.innerHTML=panelVista.hideNav?'':barraNavegacion();
 document.body.classList.toggle('testing',!!panelVista.hideNav);
 document.body.dataset.page=vistaActual.name;
 ui.main.innerHTML=`<div class="inner body-content ${panelVista.cls||''}">${panelVista.body}</div>`;
 let focoInicial=$('[autofocus]',ui.main);
 if(focoInicial&&moverFoco)focoInicial.focus({preventScroll:true});
 else if(moverFoco)ui.main.focus({preventScroll:true});
 window.scrollTo(0,y);
 if(panelVista.after)panelVista.after();
 if(vistaActual.openNote&&$('.notes')){vistaActual.openNote=false;$('.notes').open=true;$('.notes').scrollIntoView({block:'center'});}
}
function nivelDelTema(d){return d.zone==='C'?nombreGrado(d.grade):d.zone==='U'?'Ciclo sugerido '+d.grade:'Admisión';}
function tiempoLectura(d){return Math.max(2,Math.round((d.sections||[]).map(a=>a.text).join(' ').split(/\s+/g).length/130+2));}

