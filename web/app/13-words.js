const vocabulario=D.vocab.reduce((todos,g)=>todos.concat(g.items),[]);
const palabrasPorId=new Map(vocabulario.map(w=>[w.id,w]));
function pronunciarIngles(valorActual){
 if(esAndroid){
  aplicarRitmo();
  const nombre=(D.locuciones||{})[valorActual];
  if(S.vozIngles!=='equipo'&&typeof nombre==='string'&&typeof window.Kantu.fraseEnIngles==='function')window.Kantu.fraseEnIngles(nombre,valorActual);
  else window.Kantu.english(valorActual);
  return;
 }
 mensajeCorto('En Android puedes usar una voz en inglés instalada en tu equipo.');
}
function vistaPalabras(){
 const modalidad=vistaActual.method||'cards';
 const indiceFicha=typeof vistaActual.group==='number'?vistaActual.group:0;
 const agrupacion=D.vocab[indiceFicha]||D.vocab[0];
 let registroIntento=S.words||(S.words={});
 const elementos=indiceFicha<0?vocabulario.filter(elemento=>registroIntento[elemento.id]&&registroIntento[elemento.id].due):agrupacion.items;
 const porResolver=vocabulario.filter(elemento=>registroIntento[elemento.id]&&registroIntento[elemento.id].due).length;
 const conocidas=vocabulario.filter(elemento=>registroIntento[elemento.id]&&!registroIntento[elemento.id].due).length;
 const mazo=vistaActual.words||(vistaActual.words=mezclar(elementos).map(elemento=>elemento.id));
 const indice=vistaActual.at||0;
 const d=palabrasPorId.get(mazo[indice]);
 function comienzo(n,metodo=modalidad){
   Object.assign(vistaActual,{group:n,method:metodo,at:0,words:null,score:0,typing:'',alts:null,chosen:null,flipped:false,outcomes:[]});actualizarVista(0)
 }
 function siguiente(){
  vistaActual.at=indice+1;vistaActual.typing="";vistaActual.alts=null;vistaActual.chosen=null;vistaActual.flipped=false;actualizarVista(0)
 }
 function optar(v){
  if(vistaActual.chosen!=null)return;
  vistaActual.chosen=v;
  let correcto=v===d.id,estadisticas=registroIntento[d.id]||{tries:0,correct:0};
  estadisticas.tries++;estadisticas.correct+=correcto?1:0;estadisticas.due=!correcto;registroIntento[d.id]=estadisticas;
  vistaActual.score=(vistaActual.score||0)+(correcto?1:0);contarActividad();
  (vistaActual.outcomes||(vistaActual.outcomes=[])).push([d.id,correcto]);
  guardarProgreso();actualizarVista();let salida=$('#vocab-feedback');if(salida)salida.scrollIntoView({block:'nearest'})
 }
 const elegirGrupo=selector('Grupo de palabras',[...D.vocab.map((g,i)=>[i,g.title]),[-1,'Por repasar ('+porResolver+')']],indiceFicha,n=>comienzo(+n),'words-select');
 const metodo=selectorSegmentado([['cards','Aprender'],['seek','Reconocer'],['listen','Escuchar'],['spell','Escribir']],modalidad,t=>comienzo(indiceFicha,t),'reader-tabs word-tabs','Actividad de inglés');
 const cabecera=barraInterior('Inglés con imágenes');
 const encima=`${metodo}${elegirGrupo}`;
 const superior=`<div class="line word-data"><b>${Math.min(mazo.length,indice+1)} de ${mazo.length}</b><small>${modalidad==='cards'?conocidas+' palabras acertadas':'Aciertos · '+(vistaActual.score||0)}</small></div>`;
 const escuchar=elemento=>crearBoton(crearIcono('volume-2',19)+'Pronunciar',()=>pronunciarIngles(elemento.en),'outline wide');
 if(!elementos.length&&!mazo.length)return {bar:cabecera,body:encima+sinContenido('book-open','Sin palabras pendientes','Al equivocarte en cualquiera de los tres retos, verás la palabra aquí.',crearBoton('Volver al primer grupo',()=>comienzo(0),'solid'))};
 if(!d){
  const coleccion=(vistaActual.outcomes||[]).map(([id,correcto])=>{const palabra=palabrasPorId.get(id);return filaConEnlace(palabra.en,palabra.es,correcto?'circle-check':'rotate-ccw',()=>pronunciarIngles(palabra.en));}).join('');
  const cadena=modalidad==='cards'?'Has visto las '+mazo.length+' palabras.':(vistaActual.score||0)+' de '+mazo.length+' respuestas correctas';
  return {bar:cabecera,cls:'article',body:encima+`<h1 class="title">${cadena}</h1>
  <div class="button-stack">${crearBoton(modalidad==='cards'?'Ahora quiero practicar':'Volver a practicar',()=>comienzo(indiceFicha,modalidad==='cards'?'seek':modalidad),'solid wide')}
  ${porResolver?crearBoton('Repasar mis palabras ('+porResolver+')',()=>comienzo(-1,'seek'),'outline wide'):''}
  ${crearBoton('Grupo siguiente',()=>comienzo((indiceFicha+1)%D.vocab.length,'cards'),'plain wide')}</div>
  <div class="lines">${coleccion}</div>`};
 }
 const accionSiguiente=()=>crearBoton(indice===mazo.length-1?'Terminar':'Siguiente'+crearIcono('arrow-right',17),siguiente,'solid wide');
 let contenidoVista='';
 if(modalidad==='cards'){
  contenidoVista=`${crearBoton(`<img src="${escapar(d.image)}" alt=""><b lang="en">${escapar(d.en)}</b><span>${vistaActual.flipped?escapar(d.es):'Toca para ver la traducción'}</span>`,()=>{vistaActual.flipped=!vistaActual.flipped;actualizarVista()},'word-picture') }
  <div class="row-buttons">${escuchar(d)}${accionSiguiente()}</div>
  ${indice?crearBoton('Anterior',()=>{vistaActual.at=indice-1;vistaActual.flipped=false;actualizarVista()},'plain wide'):''}`;
 }else if(modalidad==='spell'){
   const listo=vistaActual.chosen!=null;
   const depurar=valorActual=>valorActual.replace(/[‘’]/g,"'").toLowerCase().trim().replace(/[.!?]+$/,'').replace(/[\s,]+/g,' ');
   const letras=d.en.split(' ').map(w=>w.replace(/[A-Za-z]/g,'_')).join(' ');
   function enviar(){
    if(listo)return;
    const campoTexto=$('#fill-english'),valorActual=campoTexto.value.trim();
    if(!valorActual){$('#spell-error').textContent='Escribe tu intento antes de comprobar.';campoTexto.focus();return;}
    vistaActual.typing=valorActual;optar(depurar(valorActual)===depurar(d.en)?d.id:'incorrect');
   }
   const ortografia=`<form ${accion(enviar,'submit')}>
    <label for="fill-english" class="select-label">Escribe en inglés lo que dice la tarjeta</label>
    <div class="write-row"><input id="fill-english" type="text" enterkeyhint="done" maxlength="115" lang="en" autocomplete="off" autocapitalize="none" autocorrect="off" spellcheck="false" placeholder="Tu respuesta" value="${escapar(vistaActual.typing||'')}" ${accion(e=>{vistaActual.typing=e.target.value},'input')}></div>
    <p class="fine">Las mayúsculas y el signo final son opcionales.</p>
    <div id="spell-error" role="alert"></div>
    <button type="submit" class="solid wide">Comprobar${crearIcono('check',19)}</button></form>`;
   const resultado=`<div id="vocab-feedback" role="status">
    <h3>${vistaActual.chosen===d.id?'¡Muy bien!':'Así se escribe'}</h3>
    <p class="show-en" lang="en">${escapar(d.en)}</p>
    ${vistaActual.chosen!==d.id?'<p class="fine">Escribiste «'+escapar(vistaActual.typing)+'». Esta tarjeta queda en Por repasar.</p>':''}
    ${accionSiguiente()}</div>`;
   contenidoVista=`<div class="word-picture spell-card"><img src="${escapar(d.image)}" alt=""><b>${escapar(d.es)}</b>
   ${!listo?'<span class="word-guide" aria-hidden="true">'+escapar(letras)+'</span>':''}
   ${crearBoton(crearIcono('volume-2',18)+'Escuchar en inglés',()=>pronunciarIngles(d.en),'outline')}</div>
   ${listo?resultado:ortografia}`;

 }else{
  let opcionesRespuesta=vistaActual.alts;
  if(!opcionesRespuesta){
   const banco=vocabulario.filter(n=>n.id.slice(0,5)===d.id.slice(0,5)&&n.id!==d.id);
   vistaActual.alts=opcionesRespuesta=mezclar([d,...mezclar(banco).slice(0,2)]);
  }
  const acertado=vistaActual.chosen!==null&&vistaActual.chosen!==undefined;
  const lectura=modalidad==='seek';
  contenidoVista=`<div class="small muted">${lectura?'¿Cómo se dice en inglés?':'Escucha y elige el significado en castellano.'}</div>
   <div class="word-picture question-word">${lectura||acertado?`<img src="${escapar(d.image)}" alt="${escapar(d.es)}">`:''}
    ${lectura?`<b>${escapar(d.es)}</b>`:crearBoton(crearIcono('volume-2',23)+'Escuchar palabra',()=>pronunciarIngles(d.en),'solid')}
   </div>
   <div class="answers">${opcionesRespuesta.map((o,j)=>crearBoton(`<span class="letter">${String.fromCharCode(65+j)}</span><span>${escapar(lectura?o.en:o.es)}</span>`,()=>optar(o.id),'alt '+(acertado?(o.id===d.id?'correct':o.id===vistaActual.chosen?'wrong':''):''),acertado?'disabled':'')).join('')}</div>
   ${acertado?`<div id="vocab-feedback"><p><b>${vistaActual.chosen===d.id?'¡Muy bien!':'Repasemos esta palabra.'}</b> <span lang="en">${escapar(d.en)}</span> significa «${escapar(d.es)}».</p><div class="row-buttons">${escuchar(d)}${accionSiguiente()}</div></div>`:''}
   ${!lectura?`<p class="small muted">${S.vozIngles==='equipo'?'Usas la voz en inglés del equipo.':'Escucha el audio incluido en Kantu.'} También puedes practicar con imágenes en Reconocer.</p>`:''}`;
 }
 return {bar:cabecera,body:encima+superior+contenidoVista+`<p class="fine word-credit">Ilustraciones de Twemoji, CC BY 4.0. Los resultados de vocabulario se conservan aquí.</p>`,cls:'article'};
}
function reproductorFrases(d){
 let elementos=D.phrases[d.id];
 if(!elementos||!elementos.length)return '';
 return `<section class="phrase-player"><h2>Escucha y repite</h2><div class="lines">${elementos.map(fraseNormalizada=>crearBoton(`<span class="list-icon">${crearIcono('volume-2',20)}</span><b class="grow" lang="en">${escapar(fraseNormalizada)}</b>`,()=>pronunciarIngles(fraseNormalizada),'list-row',`aria-label="Pronunciar ${escapar(fraseNormalizada)}"`)).join('')}</div><p class="fine">${S.vozIngles==='equipo'?'Usas la voz en inglés del equipo. Puedes cambiarla en Ajustes.':'Voz sintética de Kantu. Puedes repetir cada frase sin conexión.'}</p>${accesoFrases(d)}${enlaceDictado(d)}</section>`;
}
function reproductorOral(d){
 if(!d.audioText)return '';
 return `<section class="oral-box"><div class="line"><b>Practica la escucha</b>
 ${crearBoton(crearIcono('volume-2',19)+'Escuchar audio',()=>leerEnVozAlta(d.audioText,d.escuchaLocal),'outline oral-player','aria-pressed="false"')}</div>
 <details><summary>Leer la transcripción</summary><p>${escapar(d.audioText)}</p></details>
 <small>${usarPistas(d.escuchaLocal)?'Incluye una voz en español para practicar sin conexión.':'Usa la voz en español de Android o pide a alguien que lo lea en voz alta.'}</small>${enlaceDictado(d)}</section>`;
}
