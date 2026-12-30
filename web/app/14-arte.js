// Taller táctil. Los motivos propuestos son ejercicios geométricos originales.
const pintarVasija=[['Marfil','#FFF9E8'],['Terracota','#CA4326'],['Maíz','#FAB722'],['Pino','#008571'],['Añil','#285182'],['Morado','#79499D'],['Carbón','#24313E']];
function tallerPatrones(){
 const libro=S.art||(S.art={}),modalidad=vistaActual.mode||'mirror',libre=modalidad==='free';
 const actualizar=m=>{Object.assign(vistaActual,{mode:m,erased:false,undo:[],review:null});actualizarVista(0)};
 const claseRecurso=selectorSegmentado([['mirror','Reflejar'],['repeat','Repetir'],['free','Crear']],modalidad,actualizar,'reader-tabs','Tipo de diseño');
 const ensayo=libro.trial||{},etapa=ensayo[modalidad]||0,ronda=etapa%4;
 const lado=8;
 const formas=[
 ['0001','0012','0121','1210','0121','0012','0001','0333'],
 ['4444','4000','4022','4002','4422','0400','0444','0000'],
 ['2000','2200','1220','1122','2113','3211','3321','3332'],
 ['0550','5005','5033','0530','0030','2333','0232','0030']
 ];
 // Las primeras cuatro columnas son el modelo. La otra mitad debe completarse.
 const plantilla=libre?null:formas[ronda].map(linea=>linea.split('').map(Number));
 const plan=Array.from({length:64},(_,i)=>{
  if(libre)return 0;
  let y=Math.floor(i/8),x=i%8;
  return plantilla[y][x<4?x:modalidad==='mirror'?7-x:x-4]
 });
 let original=plan.map((c,i)=>i%8<4?c:0);
 let celdas=libro[modalidad]||(libro[modalidad]=original.slice());
 let tono=typeof vistaActual.ink==='number'?vistaActual.ink:1;
 const deshacer=vistaActual.undo||(vistaActual.undo=[]);
 let superado=false;
 const bloqueado=i=>!libre&&i%8<4;
 const rotuloVisible=i=>'Fila '+(Math.floor(i/lado)+1)+', columna '+(i%lado+1)+', '+pintarVasija[celdas[i]][0]+(bloqueado(i)?', modelo':'');
 function pincel(i,registroLocal=true){
  if(i<0||i>=64||bloqueado(i)||celdas[i]===tono)return;
  if(registroLocal){deshacer.push(celdas.slice());if(deshacer.length>80)deshacer.shift();}
  celdas[i]=tono;
  let celda=$('#pixel'+i);
  celda.style.backgroundColor=pintarVasija[tono][1];celda.setAttribute('aria-label',rotuloVisible(i));
  if(vistaActual.review){vistaActual.review=null;$('#art-status').textContent='';$$('.pinpoint').forEach(e=>e.classList.remove('pinpoint'));}
  $('#art-undo').disabled=false;
  if(registroLocal)guardarProgreso();
 }
 function elegirTono(i){
  tono=i;vistaActual.ink=i;
  let parametros=$$('.pot-color');
  parametros.forEach((el,n)=>{el.setAttribute('aria-pressed',n===i?'true':'false');el.textContent=n===i?'✓':'';});
  $('#pot-current').textContent=pintarVasija[tono][0];
 }
 function prueba(){
  const separacion=plan.map((c,i)=>i).filter(i=>plan[i]!==celdas[i]);
  if(!separacion.length){
   libro.trial=ensayo;ensayo[modalidad]=etapa+1;delete libro[modalidad];contarActividad();guardarProgreso();
   const conservar=()=>{if(libro.free&&libro.free.some(Boolean))confirmarAccion('Reemplazar mi dibujo','Tu trabajo de Crear se sustituirá por el diseño que acabas de completar.','Reemplazar',hacerCopia);else hacerCopia()};
   const hacerCopia=()=>{libro.free=celdas.slice();guardarProgreso();actualizar('free');};
   dialogo('¡Coinciden las dos mitades!',`<div class="loom-result">${cuadricula(true)}</div>
     <p>${modalidad==='mirror'?'En el reflejo cada color quedó a la misma distancia del eje.':'Trasladaste cada casilla cuatro lugares a la derecha, sin girar el dibujo.'}</p>
     <div class="button-stack">${crearBoton('Otro diseño',()=>actualizar(modalidad),'solid wide') }
     ${crearBoton('Usar en Crear',conservar,'outline wide') }${crearBoton('Guardar imagen',guardarDibujo,'outline wide')}</div>`);
   // Al salir del cuadro, se mantiene a la vista el diseño logrado hasta tocar Otro.
   superado=true;
   vistaActual.review='Completaste el diseño. El siguiente reto está listo.';
   $('#art-status').textContent=vistaActual.review;
   $('#art-check').textContent='Otro diseño';
  }else{
   let i=separacion[0],y=Math.floor(i/lado),x=i%lado;
   let pistaActual='Observa la fila '+(y+1)+'. Mira la columna '+(modalidad==='mirror'?8-x:x-3)+' del modelo y revisa el cuadro marcado.';
   vistaActual.review=(separacion.length===1?'Falta un cambio. ':contar(separacion.length,'cuadro')+' por corregir. ')+pistaActual;
   $('#art-status').textContent=vistaActual.review;
   $('#pixel'+i).classList.add('pinpoint');
  }
  $('#art-status').scrollIntoView({block:'nearest'});
 }
 function guardarDibujo(){
  let imagen=document.createElement('canvas');imagen.width=imagen.height=1024;
  const contextoGrafico=imagen.getContext('2d');
  celdas.forEach((tono,i)=>{contextoGrafico.fillStyle=pintarVasija[tono][1];contextoGrafico.fillRect((i%8)*128,Math.floor(i/8)*128,128,128)});
  let png=imagen.toDataURL('image/png');
  if(esAndroid){window.Kantu.art(png.slice(png.indexOf(',')+1));return;}
  let a=document.createElement('a');a.href=png;a.download='Mi diseño de Kantu.png';a.click();
 }
 function cuadricula(previsualizar=false){
  const contenidoVista=celdas.map((c,i)=>{
    let estilo='style="background-color:'+pintarVasija[c][1]+'"';
    return previsualizar?`<div ${estilo}></div>`:crearBoton('',e=>{if(!superado&&(!('PointerEvent' in window)||e.detail===0))pincel(i)},'pot-pixel',`${estilo} id="pixel${i}" data-i="${i}" aria-label="${escapar(rotuloVisible(i))}" ${bloqueado(i)?'aria-disabled="true" tabindex="-1"':''}`);
  }).join('');
  return `<div class="pot-grid ${libre?'free':modalidad} ${previsualizar?'preview':''}">${contenidoVista}</div>`
 }
 function deshacerUltimo(){
  if(!deshacer.length||superado)return;
  libro[modalidad]=deshacer.pop();guardarProgreso();vistaActual.review=null;actualizarVista()
 }
 function borrarDibujo(){
  if(superado){actualizar(modalidad);return;}
  deshacer.push(celdas.slice());vistaActual.review=null;libro[modalidad]=original.slice();guardarProgreso();actualizarVista();
 }
 const descripcion=libre?'Crea tu diseño. Toca o arrastra para pintar. Usa marfil para borrar.':modalidad==='mirror'?'Completa la derecha como si la línea fuera un espejo. Cuenta desde el centro.':'Copia a la derecha las cuatro columnas de la izquierda, en el mismo orden.';
 return {bar:barraInterior('Taller de patrones',botonIcono('download','Guardar imagen',guardarDibujo)),cls:'pot-work',body:`
 ${claseRecurso}
 <p class="pot-info">${descripcion}</p>
 <div class="line"><b id="pot-current">${pintarVasija[tono][0]}</b><div class="row-buttons">
 ${crearBoton(crearIcono('undo-2',19),deshacerUltimo,'ib','id="art-undo" aria-label="Deshacer" '+(deshacer.length?'':'disabled'))}
 ${botonIcono('eraser','Borrar todo',borrarDibujo)}</div></div>
 <div class="pot-paints">${pintarVasija.map(([k,c],i)=>crearBoton(i===tono?'✓':'',()=>elegirTono(i),'pot-color',`aria-label="${k}" aria-pressed="${i===tono}" style="background-color:${c};color:${[0,2].includes(i)?'#162331':'white'}"`)).join('')}</div>
 ${cuadricula()}
 ${libre?crearBoton(crearIcono('download',18)+' Guardar mi diseño',guardarDibujo,'solid wide'):crearBoton('Comprobar',()=>superado?actualizar(modalidad):prueba(),'solid wide','id="art-check"')}
 <p class="pot-msg" id="art-status" role="status">${escapar(vistaActual.review||'')}</p>
 <p class="fine">${libre?'Tu último dibujo se conserva en este dispositivo.':'Diseños logrados en este modo · '+etapa}</p>
 <details class="details"><summary>Explora un tejido del Perú ${crearIcono('chevron-down',18)}</summary>
 <p>Estos dibujos son ejercicios de Kantu. Busca las formas que se repiten en un objeto del Museo Pachacamac.</p>
 ${filaConEnlace('Faja','Comparar dibujo y fotografía','images',()=>abrirRecurso('abc12'))}</details>`,
 after(){
  if(!window.PointerEvent)return;
  const panel=$('.pot-grid');let enCurso=null;
  function marcarEn(e){
   const r=panel.getBoundingClientRect(),x=Math.floor(lado*(e.clientX-r.left)/r.width),y=Math.floor(lado*(e.clientY-r.top)/r.height);
   if(x>=0&&x<lado&&y>=0&&y<lado)pincel(y*lado+x,false);
  }
  panel.addEventListener('pointerdown',e=>{
   if(superado||enCurso!==null||e.button>0)return;
   enCurso=e.pointerId;panel.setPointerCapture(enCurso);deshacer.push(celdas.slice());if(deshacer.length>80)deshacer.shift();
   marcarEn(e);
  });
  panel.addEventListener('pointermove',e=>{if(enCurso===e.pointerId)marcarEn(e)});
  panel.addEventListener('lostpointercapture',e=>{if(enCurso===e.pointerId){enCurso=null;guardarProgreso();}});
 }};
}
