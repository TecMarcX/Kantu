// El marco no altera el archivo original. La escala se limita a la vista.
const paresAtlas=[
 ['p548','p550','Compara el color del pelaje y las orejas. ¿Qué información adicional aporta la ficha para distinguir una especie doméstica de una silvestre?'],
 ['p522','p528','Busca dónde el pajonal cubre casi todo el suelo y dónde se ve la roca desnuda. ¿Qué papel podría cumplir el relieve?'],
 ['p514','p551','Las dos forman cojines. Identifica roca y agua alrededor. ¿Cómo averiguarías si requieren la misma cantidad de humedad?'],
 ['p518','p530','Sigue el contorno de una fronde de cada helecho. ¿Cómo dibujarías las divisiones más pequeñas con figuras geométricas?'],
 ['p523','p540','Elige un pétalo de forma especial en cada orquídea. ¿Cuál parece formar una bolsita y cuál presenta un borde muy ondulado?'],
 ['p524','p526','En ambas plantas hay hojas compuestas. ¿En cuál salen los folíolos de un mismo punto y en cuál se ordenan a lo largo de un eje?'],
 ['p537','p552','Observa los tallos que sostienen los granos de arroz y de trigo. Compara una panícula ramificada con una espiga.'],
 ['p553','p552','Compara las aristas de cada espiga. Revisa los lugares donde se hicieron las fotos antes de explicar las diferencias entre los campos.'],
 ['p536','p569','El culantro y el huacatay se usan en la cocina peruana. Examina dos hojas y señala una semejanza. ¿Qué característica de las hierbas no se puede fotografiar?'],
 ['p562','p541','En ambas hortalizas se comen partes de las hojas. Compara el lugar donde se concentran las partes más gruesas y las nervaduras.'],
 ['p563','p545','Observa los centros de ambas inflorescencias. ¿Cuál de las imágenes ofrece además evidencia de una visita de insectos?'],
 ['p566','p567','El color resalta en ambas plantas. ¿Dónde se observan pétalos grandes y dónde brácteas que rodean flores pequeñas?'],
 ['p067','p556','Compara el contorno del cuerpo y la forma de la cabeza. ¿Qué pistas ofrece cada fotografía sobre el medio acuático de estos mamíferos?'],
 ['p561','p570','Compara las laderas donde están los venados. Busca rasgos del pelaje y de la postura que te ayuden a distinguirlos.'],
 ['p054','p568','Examina las manchas del cuerpo de los dos felinos. ¿Cuáles forman bandas alargadas? ¿Cuáles se parecen a rosetas?'],
 ['p211','p212','¿En cuál se encuentran las evidencias bajo tierra y en cuál se presentan al público? Busca diferencias en los materiales del edificio y del terreno.'],
 ['p235','p213','Describe dos rasgos de los rostros. ¿Cómo cambia el volumen al pasar de una vasija a un muro?'],
 ['p257','p296','Observa el punto de vista de la plaza y el punto de vista del pintor. ¿Qué otros documentos consultarías sobre Cajamarca en 1533?'],
 ['p214','p008','Compara la forma de intervenir en el paisaje. ¿Qué detalles de cada conjunto se verían mejor desde lo alto?'],
 ['p210','p242','Localiza el lugar que ocupan las estructuras funerarias. ¿Cómo se relaciona con el relieve que las rodea?'],
 ['p010','p220','Busca dos formas de construir en la ladera de Písac. ¿Qué líneas siguen la pendiente? ¿Cuáles crean un nivel para caminar?'],
 ['p020','p280','Describe las piezas, los materiales visibles y las divisiones de cada objeto. ¿Qué falta saber antes de asignarles una regla para contar?'],
 ['p206','p025','¿Cómo se relacionan las construcciones de tierra con los edificios de la ciudad actual? Identifica una pista de su escala.'],
 ['p032','p080','Compara el uso del suelo en Cusco. ¿Qué productos de la zona agrícola podrían circular por la ciudad?'],
 ['p044','p047','Busca diferencias en la fibra, las orejas y la silueta. ¿Sería suficiente una foto para medir el tamaño real de cada animal?'],
 ['p052','p059','Compara el agua y la vegetación. ¿Qué evidencia extra buscarías para explicar el tipo de agua que hay en cada sitio?'],
 ['p264','p224','Observa las distancias entre los bailarines, el vestuario y el uso de la calle. ¿Qué detalle del ritmo sería imposible decidir con una foto?'],
 ['p222','p238','Fíjate en los balcones. Señala una forma que se repita y un uso distinto de la madera en cada fachada.'],
 ['p281','p252','Sigue una línea del diseño y localiza un motivo que se repita. ¿Qué tendrías que preguntar a las personas que tejieron estas piezas?'],
 ['p108','p293','¿Qué puedes averiguar sobre el escritor en un retrato y qué encuentras en la cubierta de su libro? Localiza dos pistas.'],
 ['p275','p277','Compara boca, asas y cuerpo de cada vasija. ¿Qué motivos decoran sus superficies?'],
 ['p087','p000','Observa las embarcaciones. ¿Qué tareas distintas podrían realizar y qué detalles te permiten sugerirlo?'],
 ['p237','p229','¿Qué elementos permiten hablar de diferentes etapas en la historia de la ciudad del Cusco? Separa tus observaciones de tus hipótesis.']
];
function fotoAfin(id,segundo){
 return paresAtlas.find(p=>p.slice(0,2).includes(id)&&(!segundo||p.slice(0,2).includes(segundo))&&db.has(p[0])&&db.has(p[1]));
}
function parejaDeFoto(d){
 const pareja=fotoAfin(d.id);
 return pareja?db.get(pareja[d.id===pareja[0]?1:0]):D.photos.find(x=>x.id!==d.id&&x.area===d.area);
}
function lupaDeFoto(d,id,rotuloVisible,compacto=false){
 const ajustarValor=factor=>{const cuadro=document.getElementById(id);if(cuadro&&cuadro.adjust)cuadro.adjust(factor)};
 return `<section class="atlas-view ${compacto?'small-view':''}" aria-label="${escapar(rotuloVisible)}">
 <div class="lens-window" id="${id}" tabindex="0" role="group" aria-label="Vista de ${escapar(d.title)}. Usa más y menos para ampliar, y las flechas para mover.">
 <img draggable="false" src="${escapar(d.image)}" alt="${escapar(d.title)}"></div>
 <div class="lens-toolbar">
 ${botonIcono('zoom-out','Reducir '+rotuloVisible,()=>ajustarValor(-1),'','disabled')}
 <span aria-live="polite" class="lens-scale">100 %</span>
 ${botonIcono('zoom-in','Ampliar '+rotuloVisible,()=>ajustarValor(1))}
 ${crearBoton(crearIcono('rotate-ccw',16)+'Ajustar',()=>ajustarValor(0),'reset-lens',`aria-label="Ajustar ${rotuloVisible}"`)}
 </div></section>`;
}
function activarLupa(visor){
 if(visor.adjust)return;
 const imagenElemento=$('img',visor),control=visor.nextElementSibling,[menos,mas]=$$('button',control),porcentaje=$('.lens-scale',control);
 const punteros=new Map();
 let etapa=1,dx=0,dy=0,ultimoToque=null,presionado=null,previo=null;
 const acotar=(n,limiteSuperior)=>Math.max(-limiteSuperior,Math.min(limiteSuperior,n));
 const redimensionar=()=>{
   if(!imagenElemento.naturalWidth)return;
   const w=visor.clientWidth,h=visor.clientHeight,escalaActual=Math.min(w/imagenElemento.naturalWidth,h/imagenElemento.naturalHeight);
   const anchoVista=imagenElemento.naturalWidth*escalaActual,alturaVista=imagenElemento.naturalHeight*escalaActual;
   dx=acotar(dx,Math.max(0,(anchoVista*etapa-w)/2));dy=acotar(dy,Math.max(0,(alturaVista*etapa-h)/2));
   imagenElemento.style.width=anchoVista+'px';imagenElemento.style.height=alturaVista+'px';
   imagenElemento.style.transform=`translate3d(${(w-anchoVista)/2+dx}px,${(h-alturaVista)/2+dy}px,0) scale(${etapa})`;
   menos.disabled=etapa<=1;mas.disabled=etapa>=6;
   porcentaje.textContent=Math.round(etapa*100)+' %';
   visor.classList.toggle('enlarged',etapa>1);
 };
 function centrarEn(valorActual,x=0,y=0,arrastreX=0,arrastreY=0){
   const anterior=etapa;
   etapa=Math.min(6,Math.max(1,valorActual));
   dx=x+(dx-x)*etapa/anterior+arrastreX;dy=y+(dy-y)*etapa/anterior+arrastreY;
   redimensionar();
 }
 visor.adjust=sentidoActual=>centrarEn(!sentidoActual?1:sentidoActual>0?etapa*1.6:etapa/1.6);
 visor.redraw=redimensionar;
 function obtener(){
   const puntosGuardados=Array.from(punteros.values());
   if(!puntosGuardados.length)return null;
   const [a,b]=puntosGuardados;
   return b?{x:(a.x+b.x)*.5,y:(a.y+b.y)*.5,d:Math.max(1,Math.hypot(a.x-b.x,a.y-b.y))}:{x:a.x,y:a.y,d:0};
 }
 const punto=e=>{const r=visor.getBoundingClientRect();return{x:e.clientX-r.left-r.width/2,y:e.clientY-r.top-r.height/2}};
 visor.addEventListener('pointerdown',e=>{
   if(e.pointerType==='mouse'&&e.button!==0)return;
   const a=punto(e);visor.setPointerCapture(e.pointerId);punteros.set(e.pointerId,a);
   presionado=punteros.size===1?{...a,stamp:Date.now()}:null;
   if(!presionado)ultimoToque=null;
   previo=obtener();
 });
 visor.addEventListener('pointermove',e=>{
   if(!punteros.has(e.pointerId)||!previo)return;
   const a=punto(e);punteros.set(e.pointerId,a);
   const ahora=obtener();
   const factor=ahora.d&&previo.d?ahora.d/previo.d:1;
   if(presionado&&Math.hypot(a.x-presionado.x,a.y-presionado.y)>7)presionado=null;
   centrarEn(etapa*factor,previo.x,previo.y,ahora.x-previo.x,ahora.y-previo.y);previo=ahora;
 });
 function termino(e){
   if(!punteros.has(e.pointerId))return;
   if(e.type==='pointerup'&&presionado&&Date.now()-presionado.stamp<300){
      if(ultimoToque&&Date.now()-ultimoToque.stamp<355&&Math.hypot(presionado.x-ultimoToque.x,presionado.y-ultimoToque.y)<35){
        centrarEn(etapa>1?1:2.5,presionado.x,presionado.y);ultimoToque=null
      }else ultimoToque=presionado;
   }
   punteros.delete(e.pointerId);presionado=null;previo=obtener()
 }
 for(let evento of ['pointerup','pointercancel','lostpointercapture'])visor.addEventListener(evento,termino);
 visor.addEventListener('keydown',e=>{
   const v={ArrowLeft:[44,0],ArrowRight:[-44,0],ArrowUp:[0,44],ArrowDown:[0,-44]}[e.key];
   if(v){dx+=v[0];dy+=v[1];redimensionar()}
   else if(['+','=','-','0'].includes(e.key))visor.adjust(e.key==='-'?-1:e.key==='0'?0:1);
   else return;
   e.preventDefault();
 });
 imagenElemento.addEventListener('load',redimensionar);redimensionar();
}
window.addEventListener('resize',()=>$$('.lens-window').forEach(el=>el.redraw&&el.redraw()));
function ampliarFoto(d){
 dialogo(d.title,lupaDeFoto(d,'large-atlas','imagen')+`<p class="fine">Toca dos veces o separa los dedos para ampliar. Arrastra para moverte.</p>`,'full lens-dialog');
 activarLupa($('#large-atlas'));
}
function compararFotos(){
 const fotoIzquierda=db.get(vistaActual.id),fotoDerecha=db.get(vistaActual.second)||parejaDeFoto(fotoIzquierda);
 const enunciado=(fotoAfin(fotoIzquierda.id,fotoDerecha.id)||[])[2]||'Señala un parecido y una diferencia que puedas observar. ¿Qué otra fuente te ayudaría a explicar una de esas diferencias?';
 const optar=(d,otro,atributo,indice)=>{
   const entradas=D.photos.filter(t=>t.id!==otro.id).sort((a,b)=>porNombre(a.title,b.title));
   return `<div class="atlas-compare-side"><div class="select">
   <select id="compare-${indice}" aria-label="Imagen ${indice}" ${accion(e=>{vistaActual[atributo]=e.target.value;actualizarVista()},'change')}>${entradas.map(elemento=>`<option value="${elemento.id}" ${elemento.id===d.id?'selected':''}>${escapar(elemento.title)}</option>`).join('')}</select>${crearIcono('chevron-down',18)}</div>
   ${lupaDeFoto(d,'view-'+indice,'imagen '+indice,true)}
   ${crearBoton(crearIcono('info',16)+'Ficha y créditos',()=>abrirRecurso(d.id),'atlas-credit',`aria-label="Ficha y créditos de ${escapar(d.title)}"`)}
   </div>`;
 };
 return {bar:barraInterior('Comparar imágenes',controlLectura(enunciado)),cls:'atlas-compare',hideNav:true,
   after:()=>$$('.lens-window').forEach(activarLupa),
   body:`<div class="atlas-duo">${optar(fotoIzquierda,fotoDerecha,'id','A')}${optar(fotoDerecha,fotoIzquierda,'second','B')}</div>
    ${aviso(escapar(enunciado),'eye','idea')}${bloqueApuntes(fotoIzquierda)}`};
}
