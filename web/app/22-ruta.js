// Las flechas son instrucciones de movimiento absoluto sobre un plano de la pantalla.
const direccionesRuta=[
 {nombre:'arriba',icono:'arrow-up',x:0,y:-1},
 {nombre:'derecha',icono:'arrow-right',x:1,y:0},
 {nombre:'abajo',icono:'arrow-down',x:0,y:1},
 {nombre:'izquierda',icono:'arrow-left',x:-1,y:0}
];
function enlaceRuta(grado){
 return filaConEnlace('La ruta del chasqui','Programa un recorrido con flechas y repeticiones','route',()=>mostrar('chasqui',{grade:grado,zone:'C'}));
}
function vecinoRuta(mapa,lugar,sentidoActual){
 const paso=direccionesRuta[sentidoActual],x=lugar%mapa.ancho+paso.x,y=Math.floor(lugar/mapa.ancho)+paso.y;
 return x<0||x>=mapa.ancho||y<0||y>=mapa.alto?-1:x+y*mapa.ancho;
}
function resolverRuta(mapa,lugar,lleva){
 // Cada posición puede visitarse antes y después de recoger el mensaje.
 const pendientes=[{lugar,lleva,camino:[]}],vistos=new Set();
 for(let i=0;i<pendientes.length;i++){
  const actual=pendientes[i],clave=actual.lugar+':'+actual.lleva;
  if(vistos.has(clave))continue;
  vistos.add(clave);
  if(actual.lleva&&actual.lugar===mapa.fin)return actual.camino;
  for(let sentidoActual=0;sentidoActual<4;sentidoActual++){
   const nuevo=vecinoRuta(mapa,actual.lugar,sentidoActual);
   if(nuevo<0||mapa.bloqueos.includes(nuevo))continue;
   pendientes.push({lugar:nuevo,lleva:actual.lleva||nuevo===mapa.carta,camino:actual.camino.concat(sentidoActual)});
  }
 }
 return null;
}
function crearRuta(grado,nivel){
 const iniciales=[
  ['..#..','..#.F','..#..','I....'],
  ['..#.F','..#..','...#.','I#...'],
  ['I...#','##..#','...##','.#..F'],
  ['#..#F','..#..','I...#','..C..'],
  ['I.#.F','.#..#','..C..','##...'],
  ['...#.F','.#....','C#.#.#','.#..I.','...#..']
 ];
 const azar=azarConSemilla('chasqui/'+grado+'/'+nivel);
 function preparar(filas){
  const plano=filas.join('');
  const mapa={ancho:filas[0].length,alto:filas.length,inicio:plano.indexOf('I'),fin:plano.indexOf('F'),carta:plano.indexOf('C'),bloqueos:[]};
  for(let i=0;i<plano.length;i++)if(plano[i]==='#')mapa.bloqueos.push(i);
  const camino=resolverRuta(mapa,mapa.inicio,mapa.carta===-1);
  if(!camino||camino.length>21||camino.length<4)return null;
  return {...mapa,minimo:camino.length,nivel,programa:[],repeticion:1,registro:[],lugar:mapa.inicio,lleva:mapa.carta===-1,indice:0,
    aviso:'',estado:'edita',intentos:0,pistas:0,ejecucion:0};
 }
 if(nivel<iniciales.length){
  const mapa=preparar(iniciales[nivel]);
  if(mapa)return mapa;
 }
 for(let intento=0;intento<160;intento++){
  const ancho=grado>=5?6:5,alto=grado>=5?5:4;
  const casillas=Array.from({length:alto*ancho},()=>azar()<.24?'#':'.');
  let inicio=Math.floor(azar()*alto)*ancho,fin=(Math.floor(azar()*alto)+1)*ancho-1;
  casillas[inicio]='I';casillas[fin]='F';
  if(nivel%3||grado>=5)casillas[1+Math.floor(azar()*alto)*ancho+Math.floor(azar()*(ancho-2))]='C';
  const mapa=preparar(Array.from({length:alto},(_,i)=>casillas.slice(i*ancho,(i+1)*ancho).join('')));
  if(mapa&&mapa.minimo>=6)return mapa;
 }
 return preparar(iniciales[0]);
}
// Pictogramas propios. El personaje ocupa una sola casilla, sin depender de los emojis del teléfono.
function figuraRuta(tipo){
 const dibujo={
  roca:'<ellipse cx="28" cy="47" rx="25" ry="5" fill="#173b41" opacity=".16"/><path d="M16 14L24 8L29 11L48 43L4 43Z" fill="#477d79"/><path d="M24 8L29 11L48 43L35 43Z" fill="#285b5b"/><path d="M16 14L24 8L29 11L35 21L26 18L21 23L16 20L11 25Z" fill="#fcfffd"/><path d="M27 46L38 24L43 23L55 46Z" fill="#76a498"/><path d="M41 24L44 26L55 46L45 46Z" fill="#518576"/>',
  final:'<ellipse cx="28" cy="47" rx="23" ry="5" fill="#723914" opacity=".2"/><rect x="9" y="24" width="38" height="22" rx="3" fill="#ffc77b"/><path d="M3 25L26 7L31 7L53 25L50 29L6 29Z" fill="#e65436"/><path d="M28 7L52 25L51 28L37 28Z" fill="#b5392a"/><path d="M22 46V36C22 28 34 28 34 36V46" fill="#703e32"/><path d="M14 33H18V39H14ZM38 33H42V39H38Z" fill="#247b8e"/><path d="M14 21L28 11L41 21" fill="none" stroke="#ffcc72" stroke-width="2"/>',
  mensaje:'<circle cx="28" cy="28" r="25" fill="#ffe19b"/><rect x="8" y="14" width="40" height="28" rx="5" fill="#fff9eb" stroke="#b66b1b" stroke-width="2.5"/><path d="M11 17L28 30L45 17" stroke="#b66b1b" fill="none" stroke-width="2.8"/><circle cx="28" cy="31" r="5" fill="#e7563e"/>',
  kantu:'<ellipse cx="28" cy="50" rx="22" ry="4" fill="#005346" opacity=".19"/><g stroke="#8f512c" stroke-width="2.1" stroke-linejoin="round"><path d="M10 25Q3 -4 14 6L21 20M34 19L42 4Q53 1 46 28" fill="#fff3d5"/><path d="M17 12L11 7L14 19M39 20L45 7L44 19" fill="#ef9a79" stroke="none"/><path d="M10 25Q5 21 11 17Q12 10 18 13Q22 6 29 11Q36 7 40 14Q46 13 46 20Q53 24 47 30Q49 47 28 47Q6 47 10 25Z" fill="#fff5d8"/></g><path d="M9 19Q27 9 47 18L48 24Q28 16 9 25Z" fill="#e34932"/><path d="M14 20L19 16L23 18L28 14L33 17L37 15L42 19" fill="none" stroke="#ffc65a" stroke-width="2"/><ellipse cx="28" cy="37" rx="11" ry="7" fill="#ffd7a4"/><path d="M25 34Q28 32 31 34L28 37ZM24 38Q26 41 28 37Q30 41 32 38" fill="#493027" stroke="#493027" stroke-width="1.5" stroke-linecap="round"/><g fill="#432d2a"><ellipse cx="18" cy="29" rx="2.4" ry="3.5"/><ellipse cx="38" cy="29" rx="2.4" ry="3.5"/></g><circle cx="49" cy="22" r="5" fill="#f1b32e"/><path d="M14 44Q28 50 42 44" stroke="#147f79" stroke-width="6" fill="none" stroke-linecap="round"/>'
 }[tipo];
 return `<svg viewBox="0 0 56 56" aria-hidden="true">${dibujo}</svg>`;
}
function tallerChasqui(){
 const grado=Number(vistaActual.grade)||4;
 const avances=S.rutas||(S.rutas={}),logros=avances[grado]||(avances[grado]={nivel:0,cortas:0,solo:0});
 const mapa=vistaActual.mapa||(vistaActual.mapa=crearRuta(grado,logros.nivel));
 const activo=mapa.estado==='corre',fin=mapa.estado==='listo',finFallido=mapa.estado==='revisa';
 const pasos=mapa.programa.flatMap((b,grupo)=>Array.from({length:b.veces},()=>({dir:b.dir,grupo})));
 const coordenadas=i=>'fila '+(Math.floor(i/mapa.ancho)+1)+', columna '+(i%mapa.ancho+1);
 const objetivo=mapa.carta<0?'Lleva a Kantu hasta el tambo sin pisar los cerros.':'Recoge primero el mensaje y llega al tambo. Evita los cerros.';
 const leer=objetivo+' Kantu está en '+coordenadas(mapa.lugar)+'. El tambo está en '+coordenadas(mapa.fin)+'. '+(mapa.carta!==-1&&!mapa.lleva?'El mensaje está en '+coordenadas(mapa.carta)+'. ':'')+'Cerros en '+mapa.bloqueos.map(coordenadas).join('. ')+'. '+mapa.aviso;
 function reiniciar(){
  mapa.lugar=mapa.inicio;mapa.lleva=mapa.carta===-1;mapa.indice=0;mapa.registro=[];mapa.estado='edita';mapa.aviso='';mapa.ejecucion++;
 }
 function editar(){
  if(fin||activo)return false;
  if(finFallido||mapa.estado==='pausa')reiniciar();
  return true;
 }
 function agregar(sentidoActual){
  if(!editar())return;
  if(pasos.length+mapa.repeticion>32){mapa.aviso='Hay espacio para 32 pasos. Revisa los desvíos o deshaz una flecha.';actualizarVista();return}
  mapa.programa.push({dir:sentidoActual,veces:mapa.repeticion});
  mapa.aviso='';mapa.repeticion=1;actualizarVista();
 }
 function pista(){
  if(activo||fin)return;
  if(finFallido)reiniciar();
  const camino=resolverRuta(mapa,mapa.lugar,mapa.lleva);
  if(!camino||!camino.length)return;
  mapa.pistas++;
  let iguales=1;
  while(iguales<4&&camino[iguales]===camino[0])iguales++;
  mapa.aviso=`Desde la posición actual, prueba ${iguales} ${iguales===1?'paso':'pasos'} hacia ${direccionesRuta[camino[0]].nombre}. Usa el botón Paso para comprobar la ruta.`;
  actualizarVista();
 }
 function ejecutar(uno){
  if(fin||!pasos.length)return;
  if(activo){mapa.estado='pausa';mapa.ejecucion++;actualizarVista();return}
  if(finFallido)reiniciar();
  mapa.estado=uno?'pausa':'corre';mapa.aviso='';
  avanzar();
 }
 function avanzar(){
  const paso=pasos[mapa.indice];if(!paso)return;
  const nuevo=vecinoRuta(mapa,mapa.lugar,paso.dir);
  if(nuevo===-1||mapa.bloqueos.includes(nuevo)){
    mapa.aviso='El paso '+(mapa.indice+1)+' hacia '+direccionesRuta[paso.dir].nombre+(nuevo===-1?' sale del plano.':' tropieza con un cerro.')+' Toca el bloque marcado para cambiarlo.';
    mapa.error=paso.grupo;mapa.estado='revisa';mapa.intentos++;
  }else{
   mapa.animar=paso.dir;mapa.registro.push(mapa.lugar);mapa.lugar=nuevo;mapa.indice++;
   if(mapa.lugar===mapa.carta)mapa.lleva=true;
   if(mapa.indice===pasos.length){
    if(mapa.fin===nuevo&&mapa.lleva){
     mapa.estado='listo';
     const optimo=pasos.length===mapa.minimo;
     mapa.aviso='¡Llegaste al tambo! '+(optimo?'Usaste el mínimo de '+mapa.minimo+' pasos.':'Tu ruta tiene '+pasos.length+' pasos. La más corta usa '+mapa.minimo+'.');
     if(logros.nivel===mapa.nivel){
      logros.nivel++;if(optimo)logros.cortas++;
      if(!mapa.pistas&&!mapa.intentos)logros.solo++;
      guardarProgreso();
     }
    }else{
     mapa.estado='revisa';mapa.error=-1;mapa.intentos++;
     const pendientes=resolverRuta(mapa,nuevo,mapa.lleva);
     mapa.aviso=(mapa.fin===nuevo?'¡Falta el mensaje! ':'La ruta termina antes de la meta. ')+'Desde aquí puedes añadir '+contar(pendientes.length,'paso')+' para llegar.';
    }
   }
  }
  actualizarVista();
 }
 function cambiar(grupo){
  if(!editar())return;
  const b=mapa.programa[grupo];
  b.dir=(b.dir+1)%4;
  mapa.aviso='La flecha '+(grupo+1)+' ahora apunta hacia '+direccionesRuta[b.dir].nombre+'.';
  actualizarVista();
 }
 const casillas=Array.from({length:mapa.ancho*mapa.alto},(_,i)=>{
  let tipo=mapa.bloqueos.includes(i)?'roca':i===mapa.fin?'final':i===mapa.carta&&!mapa.lleva?'mensaje':'';
  const titulo=i===mapa.lugar?'Kantu':tipo==='final'?'Tambo':tipo==='mensaje'?'Mensaje':tipo==='roca'?'Cerro':i===mapa.inicio?'Inicio':'Libre';
  return `<div class="ch-celda ${tipo} ${mapa.registro.includes(i)?'paso':''}" role="img" aria-label="${coordenadas(i)}. ${titulo}">${tipo?figuraRuta(tipo):''}</div>`;
 }).join('');
 const programa=mapa.programa.map((b,i)=>crearBoton(crearIcono(direccionesRuta[b.dir].icono,19)+(b.veces>1?'×'+b.veces:''),()=>cambiar(i),`ch-bloque ${finFallido&&mapa.error===i?'problema':mapa.indice>0&&pasos[mapa.indice-1].grupo===i?'actual':''}`,`aria-label="Bloque ${i+1}, ${direccionesRuta[b.dir].nombre}, ${contar(b.veces,'paso')}. Toca para girar" ${activo||fin?'disabled':''}`)).join('');
 const ejes=[3,0,2,1].map(sentidoActual=>crearBoton(crearIcono(direccionesRuta[sentidoActual].icono,24),()=>agregar(sentidoActual),'',`aria-label="Añadir hacia ${direccionesRuta[sentidoActual].nombre}" ${activo?'disabled':''}`)).join('');
 const mult=crearBoton(crearIcono('repeat-2',17)+' ×'+mapa.repeticion,()=>{mapa.repeticion=mapa.repeticion%4+1;actualizarVista()},'repeticiones',`aria-label="Repetir la siguiente flecha. Ahora ${mapa.repeticion}" ${activo?'disabled':''}`);
 const icono=crearBoton(crearIcono('undo-2',19),()=>{if(editar()){mapa.programa.pop();mapa.aviso='';actualizarVista()}},'ch-accion',`aria-label="Deshacer último bloque" ${!programa||activo?'disabled':''}`);
 const vaciar=crearBoton(crearIcono('eraser',18),()=>{if(editar()){reiniciar();mapa.programa=[];mapa.repeticion=1;actualizarVista()}},'ch-accion',`aria-label="Borrar ruta" ${!programa||activo?'disabled':''}`);
 const mensajes=mapa.aviso||(activo?'En camino…':mapa.estado==='pausa'?'En pausa. Sigue paso a paso o ejecuta el resto.':'');
 return {bar:barraInterior('La ruta del chasqui',controlLectura(leer)),cls:'article chasqui',body:`
 <div class="ch-titulo"><b>Ruta ${mapa.nivel+1}</b><span>${crearIcono('footprints',17)} ${mapa.indice} de ${contar(pasos.length,'paso')}</span>${fin?'':crearBoton(crearIcono('lightbulb',17)+' Pista',pista,'ch-pista',activo?'disabled':'')}</div>
 <p class="ch-objetivo">${objetivo}</p>
 <div class="ch-cuadro"><div class="ch-tablero" style="--columnas:${mapa.ancho};--filas:${mapa.alto}">${casillas}
 <span class="ch-llama" style="left:${100*(mapa.lugar%mapa.ancho)/mapa.ancho}%;top:${100*Math.floor(mapa.lugar/mapa.ancho)/mapa.alto}%">${figuraRuta('kantu')}${mapa.lleva&&mapa.carta>=0?'<b>✓</b>':''}</span></div></div>
 <div class="ch-secuencia"><b>Tu programa</b>${fin?'<span>'+contar(mapa.programa.length,'bloque')+'</span>':icono+vaciar}</div>
 <div class="ch-programa">${programa||'<small>Elige las flechas en el orden del recorrido.</small>'}</div>
 ${!fin?`<div class="ch-flechas">${ejes}${mult}</div>`:''}
 ${mensajes?`<div class="ch-aviso ${fin?'ok':finFallido?'fallo':''}" role="status">${escapar(mensajes)}</div>`:''}
 ${fin?`<p class="ch-balance">${contar(logros.nivel,'ruta')} · ${logros.cortas} con el mínimo de pasos · ${logros.solo} al primer intento sin pistas</p>
 ${crearBoton('Siguiente ruta '+crearIcono('arrow-right',18),()=>{delete vistaActual.mapa;actualizarVista(0)},'solid wide')}`:
 `<div class="ch-mandos">${crearBoton(crearIcono('step-forward',17)+' Paso',()=>ejecutar(true),'outline',!programa||activo?'disabled':'')}
 ${crearBoton(crearIcono(activo?'pause':'play',17)+(activo?' Pausar':mapa.estado==='pausa'?' Continuar':' Ejecutar'),()=>ejecutar(false),'solid',programa?'':'disabled')}</div>`}
 <details class="details ch-ayuda"><summary>${crearIcono('route',19)} Cómo programar la ruta ${crearIcono('chevron-down',17)}</summary>
 <p>Un chasqui llevaba mensajes a través de los caminos andinos. En este juego, Kantu va hasta un tambo, una parada del recorrido.</p>
 <p>Cada flecha mueve a Kantu una casilla. Toca ×1 para repetir la siguiente flecha dos, tres o cuatro veces. Luego elige la dirección.</p>
 <p>Toca una flecha de tu programa para girarla. Usa Deshacer para quitar el último bloque. Al cambiar el programa, el recorrido empieza otra vez.</p>
 <p>El botón Paso ejecuta un movimiento. Ejecutar recorre toda la secuencia. Para ganar, termina en el tambo con el mensaje.</p></details>`,
 after(){
  const personaje=document.querySelector('.ch-llama');
  if(Number.isInteger(mapa.animar)&&personaje){
   const direccion=direccionesRuta[mapa.animar];delete mapa.animar;
   if(personaje.animate&&!matchMedia('(prefers-reduced-motion: reduce)').matches){
    const origen='translate('+(-direccion.x*100)+'%,'+(-direccion.y*100)+'%)';
    const medio='translate('+(-direccion.x*50)+'%,'+(-direccion.y*50-9)+'%)';
    personaje.animate([{transform:origen},{transform:medio},{transform:'translate(0,0)'}],{duration:306,easing:'ease-in-out'});
   }
  }
  if(activo){
   const turno=++mapa.ejecucion;
   setTimeout(()=>{if(vistaActual.name==='chasqui'&&vistaActual.mapa===mapa&&turno===mapa.ejecucion&&mapa.estado==='corre')avanzar()},460);
  }
 }};
}
