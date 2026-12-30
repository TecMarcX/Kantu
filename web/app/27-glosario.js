// Glosario escolar. Cada término tiene definición, un ejemplo y un reto breve.
// Los dos formatos se registran por separado y se practican sin enviar datos.
const terminosEscolares=new Map(D.glosario.map(t=>[t.clave,t]));
const gruposDeTerminos=sinRepetidos(D.glosario.map(t=>t.tema)).sort(porNombre);
function enlaceGlosario(grado,tema=''){
 return filaConEnlace('Glosario escolar',tema||'Busca, escucha y completa oraciones','whole-word',()=>mostrar('glosario',{zone:'C',grade:Math.min(6,grado||6),tema}));
}
function palabraAprendida(t){
 const v=(S.glosario||{})[t.clave];
 return !!v&&v.marcar===true&&v.escribir===true;
}
function glosarioPorCurso(materia,g){
 let tema={'Matemática':'Matemática','Personal Social':'Perú y ciudadanía','Arte y Cultura':'Arte y movimiento','Educación Física':'Arte y movimiento','Competencias transversales':'Tecnología y estudio'}[materia];
 return materia==='Inglés'?'':enlaceGlosario(g,tema||'');
}
function empezarPalabras(entradas,tipo,reemplazar=false,soloEstas=false){
 if(!entradas.length){mensajeCorto('Elige un grupo que tenga palabras.');return}
 const guardado=S.glosario||{};
 const prioridad=t=>{
  const dato=(guardado[t.clave]||{})[tipo];
  return dato===false?0:dato===true?2:1;
 };
 const lote=mezclar(entradas).sort((a,b)=>prioridad(a)-prioridad(b)).slice(0,soloEstas?entradas.length:8);
 mostrar('practicarPalabras',{zone:'C',tipo,lote,entradas,indice:0,registros:[]},reemplazar);
}
function listaGlosario(){
 const v=vistaActual,g=v.grade||6,tema=v.tema||'';
 const temas=gruposDeTerminos.filter(t=>D.glosario.some(e=>e.grado<=g&&e.tema===t));
 const seleccion=D.glosario.filter(t=>t.grado<=g&&(!tema||tema===t.tema));
 const dominadas=seleccion.filter(palabraAprendida).length;
 const cambiar=()=>{v.take=24;v.query='';actualizarVista(0)};
 const practicar=tipo=>empezarPalabras(seleccion,tipo);
 function fila(t){
  return crearBoton(`<span class="grow"><b>${escapar(t.palabra)}</b><small>${escapar(t.tema)}</small></span>
  ${palabraAprendida(t)?crearIcono('book-open-check',22,'dim'):''}${crearIcono('chevron-right',18,'dim')}`,
   ()=>mostrar('termino',{zone:'C',id:t.clave}),'list-row palabra-glosario','data-termino="'+t.clave+'"');
 }
 return {bar:barraInterior('Glosario escolar'),cls:'glosario',body:`
  <div class="glosario-elegir">
  ${selector('Vocabulario hasta',[1,2,3,4,5,6].map(n=>[n,nombreGrado(n)]),g,n=>{v.grade=Number(n);cambiar()},'glosario-grado')}
  ${selector('Grupo',[['','Todos los grupos'],...temas.map(t=>[t,t])],tema,t=>{v.tema=t;cambiar()},'glosario-tema')}
  </div>
  <div class="glosario-practicar">
    <div class="line"><b>Practica en dos pasos</b><strong>${dominadas}/${seleccion.length}</strong></div>
    ${barraAvance(dominadas,seleccion.length,'Palabras acertadas en ambas modalidades')}
    <p>Primero reconoce la palabra. Después escríbela sin opciones. Cada ronda tiene hasta ocho ejemplos del grupo.</p>
    <div class="glosario-modos">${crearBoton(crearIcono('circle-check-big',18)+'Marcar',()=>practicar('marcar'),'outline')}
      ${crearBoton(crearIcono('pencil-line',18)+'Escribir',()=>practicar('escribir'),'solid')}</div>
  </div>
  ${campoBusqueda('Buscar en este grupo')}
  ${zonaFiltrada(()=>{
    const filtradas=filtrarPor(seleccion,v.query,t=>t.palabra+' '+t.definicion+' '+t.ejemplo);
    return encabezado(contar(filtradas.length,'palabra'))+paginar(filtradas,fila,'lines',24);
  })}`};
}
function oracionGlosario(t,resuelto=true){
 const trozos=t.ejemplo.split('_');
 return escapar(trozos[0])+'<strong>'+(resuelto?escapar(t.palabra):'____')+'</strong>'+escapar(trozos[1]);
}
function detalleTermino(){
 const t=terminosEscolares.get(vistaActual.id);
 if(!t)return listaGlosario();
 const f=db.get(t.imagen);
 const historial=(S.glosario||{})[t.clave]||{};
 const estado=modo=>historial[modo]===true?'Acertada':historial[modo]===false?'Vuelve a intentarlo':'Sin practicar';
 const texto=t.palabra+'. '+t.definicion+' '+t.ejemplo.replace('_',t.palabra);
 return {bar:barraInterior('Glosario',controlLectura(texto)),cls:'article glosario',body:`
  ${crearEtiqueta(escapar(t.tema),'book-text')}
  <h1 class="title">${escapar(t.palabra)}</h1>
  <p class="lead">${escapar(t.definicion)}</p>
  ${f?crearBoton(`<img src="${escapar(f.image)}" alt="${escapar(f.title)}"><span>${crearIcono('images',19)} Ver en el atlas · ${escapar(f.title)}</span>`,()=>abrirRecurso(f.id),'glosario-foto'):''}
  ${encabezado('En una oración')}
  <div class="glosario-ejemplo">${oracionGlosario(t)}</div>
  ${encabezado('Prueba esta palabra')}
  <div class="lines">
   ${filaConEnlace('Marcar una opción',estado('marcar'),'circle-check-big',()=>empezarPalabras([t],'marcar'))}
   ${filaConEnlace('Completar la oración',estado('escribir'),'pencil-line',()=>empezarPalabras([t],'escribir'))}
   ${filaConEnlace('Buscar en Kantu','Temas, fichas y lecturas','search',()=>mostrar('search',{query:t.palabra,zone:'C'}))}
  </div><p class="fine">Definición escolar de Kantu. Una misma palabra puede tener otros sentidos según el contexto.</p>`};
}
function retoGlosario(){
 const v=vistaActual,t=v.lote[v.indice],escribir=v.tipo==='escribir';
 if(!t){
   const faltan=v.registros.filter(r=>!r.acierto),total=v.registros.length;
   return {bar:barraInterior('Resultado de la ronda'),cls:'article glosario',body:`
    <section class="glosario-practicar"><h2>${total-faltan.length} de ${total} aciertos</h2>
    ${barraAvance(total-faltan.length,total,'Aciertos en la ronda')}
    <p>${faltan.length?'Revisa tus respuestas y repite las palabras que faltan.':'Terminaste esta ronda. Prueba la otra forma de responder.'}</p>
    ${faltan.length?crearBoton('Volver a intentar ('+faltan.length+')',()=>empezarPalabras(faltan.map(r=>r.t),v.tipo,true,true),'solid wide'):crearBoton(escribir?'Marcar las mismas palabras':'Escribir las mismas palabras',()=>empezarPalabras(v.lote,escribir?'marcar':'escribir',true,true),'solid wide')}
    </section>
    ${crearBoton('Otra ronda',()=>empezarPalabras(v.entradas,v.tipo,true),'outline wide')}
    ${encabezado('Tus palabras')}
    <div class="lines">${v.registros.map(r=>filaConEnlace(r.t.palabra,r.acierto?'Respuesta correcta':'Tu respuesta fue «'+r.intento+'»',r.acierto?'circle-check-big':'rotate-ccw',()=>mostrar('termino',{id:r.t.clave,zone:'C'}))).join('')}</div>
    ${crearBoton((historialVistas[historialVistas.length-1]||{}).name==='termino'?'Volver a la palabra':'Volver al glosario',()=>volver(),'plain wide')}`};
 }
 if(!escribir&&!v.opciones){
   const distractores=mezclar(D.glosario.filter(k=>k.tema===t.tema&&k.clave!==t.clave&&k.grado<=t.grado)).slice(0,3);
   v.opciones=mezclar([t,...distractores]).map(e=>e.palabra);
 }
 const respuesta=v.registros[v.indice],resuelto=!!respuesta;
 const corregir=valor=>{
   if(resuelto||v.registros.length>v.indice)return;
   const intento=String(valor).normalize('NFC').trim().replace(/\s+/g,' ');
   if(!intento){mensajeCorto('Escribe una palabra antes de comprobar.');$('#palabra-respuesta')?.focus();return}
   const acierto=intento.toLowerCase()===t.palabra.toLowerCase();
   v.registros.push({t,acierto,intento});
   const estado=S.glosario||(S.glosario={});
   (estado[t.clave]||(estado[t.clave]={}))[v.tipo]=acierto;
   guardarProgreso();actualizarVista(0,true);
 };
 const avanzar=()=>{v.indice++;v.opciones=null;actualizarVista(0,true)};
 const modelo=t.palabra.split(' ').map(p=>p[0]+'·'.repeat(p.length-1)).join(' ');
 const guiada=resuelto&&!respuesta.acierto&&fraseNormalizada(respuesta.intento)===fraseNormalizada(t.palabra);
 return {bar:barraInterior(escribir?'Completar palabras':'Marcar palabras'),cls:'article glosario reto-palabra',body:`
  <div class="line"><b>${v.indice+1} de ${v.lote.length}</b><small>${escapar(t.tema)}</small></div>
  ${barraAvance(v.registros.length,v.lote.length,'Palabras respondidas')}
  <h2>${escribir?'Completa la oración':'¿A qué palabra corresponde?'}</h2>
  <p class="lead">${escapar(t.definicion)}</p>
  <div class="glosario-ejemplo">${oracionGlosario(t,resuelto)}</div>
  ${resuelto?`<div role="status" class="glosario-feedback ${respuesta.acierto?'bien':''}">
    <h3>${respuesta.acierto?'¡Correcto!':guiada?'Revisa la tilde o la diéresis':'La palabra es «'+escapar(t.palabra)+'»'}</h3>
    ${respuesta.acierto?'':`<p>Escribiste o elegiste «${escapar(respuesta.intento)}».</p>`}
    <p><b>${escapar(t.palabra)}</b> · ${escapar(t.definicion)}</p>
    ${controlLectura(t.ejemplo.replace('_',t.palabra))}
  </div>
  ${crearBoton(v.indice+1===v.lote.length?'Ver resultado':'Siguiente palabra',avanzar,'solid wide')}`:
  escribir?`<label for="palabra-respuesta" class="select-label">Palabra del glosario · ${escapar(modelo)}</label>
    <input id="palabra-respuesta" type="text" maxlength="65" autocomplete="off" autocorrect="off" spellcheck="false" enterkeyhint="done" placeholder="Escribe con tildes">
    ${crearBoton('Comprobar',()=>corregir($('#palabra-respuesta').value),'solid wide')}`:
  `<div class="glosario-opciones">${v.opciones.map(op=>crearBoton(escapar(op),()=>corregir(op),'outline wide')).join('')}</div>`}`,
  after:()=>{const e=$('#palabra-respuesta');if(e)e.addEventListener('keydown',evento=>{if(evento.key==='Enter'){evento.preventDefault();corregir(e.value)}})}
 };
}
