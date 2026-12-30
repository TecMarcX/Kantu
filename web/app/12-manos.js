// La feria de Kantu. Cada puesto conserva su propio turno mientras la actividad esté abierta.
function vistaFeria(){
 const modalidades=[['count','Cuenta'],['add','Suma'],['take','Resta'],['ten','A diez']];
 const productos=[
  ['naranja','<path d="M30 19Q31 4 46 5Q45 17 30 19" fill="#278658"/><path d="M32 22Q30 15 24 11" stroke="#744622" stroke-width="4" fill="none" stroke-linecap="round"/><circle cx="32" cy="37" r="22" fill="#DD631F"/><circle cx="30" cy="34" r="19" fill="#FFA633"/><path d="M16 34Q18 25 25 24" stroke="#FFE1A0" stroke-width="5" fill="none" stroke-linecap="round"/><g fill="#DB6624"><circle cx="37" cy="44" r="1.7"/><circle cx="42" cy="40" r="1.5"/><circle cx="43" cy="47" r="1.4"/></g>'],
  ['palta','<path d="M19 16C25 0 39 0 45 16C49 27 56 31 56 42C56 67 8 67 8 42C8 31 15 27 19 16Z" fill="#1C6950"/><path d="M23 17C27 6 37 6 41 17C45 28 51 32 51 41C51 60 13 60 13 41C13 32 19 28 23 17Z" fill="#BADA55"/><ellipse cx="32" cy="40" rx="15" ry="13" fill="#F0EB85"/><circle cx="32" cy="40" r="11" fill="#90451D"/><circle cx="30" cy="38" r="8" fill="#B85B2C"/><circle cx="26" cy="35" r="3" fill="#ECAB63"/>'],
  ['fresa','<path d="M9 25C11 6 53 6 55 25C57 37 40 60 32 60S7 37 9 25" fill="#C83549"/><path d="M9 25C11 10 42 7 48 21C53 33 39 55 30 55S7 36 9 25" fill="#F05556"/><g stroke="#FFF3BD" stroke-width="3" stroke-linecap="round"><path d="M18 28v2M28 25v2M39 27v2M47 29v2M24 36v2M35 35v2M41 39v2M31 46v2"/></g><path d="M31 11Q25 4 13 7L23 15L10 20Q20 24 30 18L33 25L37 17L53 20L42 12L49 6L35 9L34 3L28 2Z" fill="#217452"/>'],
  ['pera','<path d="M32 22Q29 11 37 4" stroke="#754C27" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M31 14Q25 3 12 7Q19 21 31 14" fill="#238157"/><path d="M20 24C20 11 44 11 44 24C44 30 54 34 54 44C54 66 10 66 10 44C10 34 20 30 20 24" fill="#85A72E"/><path d="M20 24C20 11 40 11 40 24C40 31 48 35 48 42C48 61 10 60 10 44C10 34 20 30 20 24" fill="#C9D948"/><path d="M19 43Q19 40 23 36" stroke="#F5F7B2" stroke-width="5" fill="none" stroke-linecap="round"/>'],
  ['manzana','<path d="M29 21Q32 12 29 6" stroke="#72422A" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M33 15Q36 1 50 5Q46 18 33 15" fill="#368158"/><path d="M32 18C52 8 62 27 54 45C46 66 37 56 32 56C25 56 16 65 9 43C3 22 16 9 32 18" fill="#BB3046"/><path d="M32 18C45 12 51 25 46 40C41 54 26 56 15 51C1 36 9 7 32 18" fill="#EE5052"/><path d="M16 33Q16 25 22 24" stroke="#FFBBAE" stroke-width="5" fill="none" stroke-linecap="round"/>']
 ];
 const mercado=vistaActual.manos||(vistaActual.manos={mode:'count',rounds:{}});
 const modalidad=mercado.mode;
 const seleccionar=(menorValor,mayorValor)=>menorValor+Math.floor(Math.random()*(mayorValor-menorValor+1));
 const subir=(n,longitud)=>Array.from({length:longitud},(_,i)=>n+i);
 const fruta=(id)=>'<svg class="feria-fruit" viewBox="0 0 64 64" aria-hidden="true" focusable="false">'+productos[id][1]+'</svg>';
 const toldo=()=>'<svg class="feria-awning" viewBox="0 0 360 32" preserveAspectRatio="none" aria-hidden="true" focusable="false">'+subir(0,10).map(i=>{
   const p=['#17796B','#FED297','#DF644D','#FFF4CF','#17796B','#FED297','#DF644D','#FFF4CF','#17796B','#FED297'][i];
   return '<path d="M'+(36*i)+' 0h36v14a18 15 0 0 1-36 0Z" fill="'+p+'"/><path d="M'+(36*i+18)+' 4l6 6-6 6-6-6Z" fill="#fff" opacity=".48"/>';
 }).join('')+'</svg>';
 function nuevaRonda(){
  const tarjetas=mezclar(subir(0,productos.length)).map((elemento,n)=>{
   // Pares de números graduados. La última tarjeta permite descubrir el valor del cero.
   const niveles=[[2,3],[4,5],[6,7],[8,10],[0,0]];
   let a=seleccionar(niveles[n][0],niveles[n][1]),b=0;
   if(modalidad==='count'&&n===0)a=seleccionar(1,3);
   if(modalidad==='add'){
    const total=n===4?seleccionar(3,10):a;
    b=n===4?0:seleccionar(1,total-1);a=total-b;
   }else if(modalidad==='take'){
    if(n===4)a=seleccionar(2,10);
    b=n===4?a:seleccionar(1,a-1);
   }else if(modalidad==='ten'){
    a=n===4?seleccionar(0,1)*10:seleccionar(8-2*n,9-2*n);b=10-a;
   }
   const respuesta=modalidad==='add'?a+b:modalidad==='take'?a-b:modalidad==='ten'?b:a;
   const otro=mezclar(subir(0,11).filter(k=>k!==respuesta&&Math.abs(k-respuesta)<=3)).slice(0,2);
   // Al contar, la fruta puede aparecer en cualquier casilla. Las operaciones se leen por filas.
   const comienzo=(modalidad==='count'?mezclar(subir(0,10)):subir(0,10)).slice(0,a).sort((x,y)=>x-y);
   return {a,b,item:elemento,start:comienzo,answer:respuesta,options:mezclar([respuesta].concat(otro)),marked:[],misses:[],result:null};
  });
  return {cards:tarjetas,index:0,hits:0,tries:0};
 }
 const ronda=mercado.rounds[modalidad]||(mercado.rounds[modalidad]=nuevaRonda());
 const tarjeta=ronda.cards[ronda.index];
 const vigente=(id)=>mercado.mode===modalidad&&mercado.rounds[modalidad]===ronda&&ronda.cards[ronda.index]===id;
 const elegirModo=llave=>{if(mercado.mode===llave)return;mercado.mode=llave;actualizarVista(0,true);};
 const pestanas=selectorSegmentado(modalidades,modalidad,elegirModo,'feria-tabs','Elige cómo jugar');
 const cabecera=cadena=>barraInterior('La feria de Kantu',esAndroid?controlLectura(cadena):'');
 const puntaje=()=>'<div class="feria-score"><span>Reto <b>'+Math.min(5,ronda.index+1)+'/5</b></span><span>Aciertos <b>'+ronda.hits+'</b></span><span>Intentos <b>'+ronda.tries+'</b></span></div>';
 function igualdad(c,mostrar){
  const v=mostrar?c.answer:'?';
  if(modalidad==='add')return c.a+' + '+c.b+' = '+v;
  if(modalidad==='take')return c.a+' − '+c.b+' = '+v;
  if(modalidad==='ten')return c.a+' + '+v+' = 10';
  return mostrar?c.a+' '+productos[c.item][0]+(c.a===1?'':'s'):'';
 }
 if(!tarjeta){
  const siguiente=modalidades[(modalidades.findIndex(m=>m[0]===modalidad)+1)%modalidades.length];
  const resumenRonda=ronda.cards.map(c=>'<li>'+fruta(c.item)+'<span>'+igualdad(c,true)+'</span><span class="'+(c.result?'good':'muted')+'">'+(c.result?'Acierto':'Con ayuda')+'</span></li>').join('');
  const resumen='Lograste '+contar(ronda.hits,'acierto')+' en '+contar(ronda.tries,'intento')+'.';
  return {bar:cabecera('¡Terminaste los cinco retos! '+resumen),cls:'article feria',
   body:pestanas+'<div class="feria-market">'+toldo()+'<div class="feria-end"><h2>¡Terminaste los 5 retos!</h2><p>'+resumen+'</p><ul>'+resumenRonda+'</ul></div></div>'+
    '<div class="button-stack">'+crearBoton('Jugar otra ronda',()=>{mercado.rounds[modalidad]=nuevaRonda();actualizarVista(0,true);},'solid wide')+
    crearBoton('Ir a «'+siguiente[1]+'»'+crearIcono('arrow-right',19),()=>elegirModo(siguiente[0]),'outline wide')+'</div>'};
 }
 const c=tarjeta,{a,b,answer:respuesta}=c,completados=c.result!==null;
 const nombreVisible=productos[c.item][0];
 const numeroFrase=n=>n+' '+nombreVisible+(n===1?'':'s');
 const enunciado=modalidad==='count'?'¿Cuántas '+nombreVisible+'s hay?':
   modalidad==='add'?'Hay '+numeroFrase(a)+'. Añade '+b+'. ¿Cuántas hay ahora?':
   modalidad==='take'?'Hay '+numeroFrase(a)+'. Quita '+b+'. ¿Cuántas quedan?':
   '¿Cuántas '+nombreVisible+'s faltan para llegar a 10?';
 function indicio(){
  if(modalidad==='count')return a?'Toca cada '+nombreVisible+' para contar.':'La bandeja está vacía.';
  if(modalidad==='add')return b?'Toca los huecos para añadir '+b+'.':'No tienes que añadir ninguna.';
  if(modalidad==='take')return 'Toca '+numeroFrase(b)+' para retirarl'+(b===1?'a':'as')+'.';
  return a===10?'La bandeja ya está llena.':'Toca los huecos para llenarlos.';
 }
 function orientacion(){
  if(modalidad==='count'){
   if(a===0)return 'Si no hay frutas, busca el número que representa una bandeja vacía.';
   return 'Toca cada fruta una sola vez. El último número que veas te dirá cuántas hay.';
  }
  if(modalidad==='ten')return 'Cada fila tiene 5 lugares. Cuenta los huecos de arriba y luego los de abajo.';
  if(modalidad==='add'){
   if(b===0)return 'Cuando añades cero, la cantidad sigue igual.';
   return 'Empieza en '+a+'. Por cada fruta que añades, avanza un número.'+(b>1?' El primer paso te lleva al '+(a+1)+'.':'');
  }
  return 'Empieza en '+a+'. Por cada fruta que quitas, retrocede un número.'+(b>1?' El primer paso te lleva al '+(a-1)+'.':'');
 }
 function explicar(){
  if(modalidad==='count'){
   if(a===0)return 'No hay ninguna '+nombreVisible+'. Cuando la bandeja está vacía escribimos 0.';
   return 'Al tocar cada fruta una sola vez cuentas '+subir(1,a).join(', ')+'. El último número dice cuántas hay.';
  }
  if(modalidad==='ten'){
   if(a===10)return 'Las dos filas ya están llenas. Faltan 0 frutas para tener 10.';
   if(a===0)return 'Hay 5 huecos arriba y 5 abajo. Debes llenar los 10.';
   return 'Había '+numeroFrase(a)+'. '+(b===1?'Solo faltaba llenar un hueco.':'Al llenar los '+b+' huecos completas las dos filas de 5.')+' Ahora hay 10.';
  }
  if(modalidad==='add'){
   if(!b)return 'Al añadir 0, la cantidad sigue igual. Aún hay '+numeroFrase(a)+'.';
   return 'Empieza en '+a+' y sigue contando '+subir(a+1,b).join(', ')+'. En total hay '+numeroFrase(respuesta)+'.';
  }
  if(!respuesta)return 'Se retiraron todas las frutas. No queda ninguna. Escribimos 0.';
  return 'Había '+a+'. Tacha '+b+' y cuenta solo las que quedan. '+(respuesta===1?'Queda una '+nombreVisible+'.':'Quedan '+numeroFrase(respuesta)+'.');
 }
 function notaBreve(){
  if(completados)return explicar();
  if(!c.misses.length)return '';
  const n=c.misses[0];
  const guia=modalidad==='count'?'Cuenta las frutas, sin contar los huecos.':modalidad==='take'?'Después de quitar '+b+', cuenta las frutas sin tachar.':
   modalidad==='add'?'Junta las que había con las nuevas.':'Cuenta solo las frutas que hacen falta para completar las dos filas.';
  return 'Busca un número '+(n>respuesta?'menor':'mayor')+' que '+n+'. '+guia;
 }
 const trabajo=modalidad==='count'||modalidad==='take'?c.start:subir(0,10).filter(i=>c.start.indexOf(i)<0);
 const destino=modalidad==='count'?a:b;
 const llenos=i=>c.start.indexOf(i)>=0;
 const puedePulsar=i=>!completados&&destino>0&&trabajo.indexOf(i)>=0;
 const alLimite=i=>c.marked.length>=destino&&c.marked.indexOf(i)<0;
 // Una tarjeta terminada siempre muestra una solución, aun si se respondió de cabeza.
 function resolverTablero(){
  const resto=trabajo.filter(i=>c.marked.indexOf(i)<0);
  c.marked=c.marked.concat(resto).slice(0,destino);
 }
 function celda(i){
  const k=c.marked.indexOf(i),guardados=k>=0;
  const presente=llenos(i)||guardados;
  const rotuloVisible='Casilla '+(i+1)+'. '+(presente?'Una '+nombreVisible:'Vacía')+(guardados?modalidad==='take'?' tachada':modalidad==='count'?' contada en el puesto '+(k+1):' añadida':'');
  const nombreAccion=guardados?'Deshacer':modalidad==='count'?'Contar':modalidad==='take'?'Quitar':'Añadir';
  const claseRecurso=guardados?(modalidad==='take'?'removed':modalidad==='count'?'numbered':'extra'):(presente?'fixed':'vacant');
  const distintivo=modalidad==='take'?'<i class="feria-strike"></i>':'<i class="feria-mark">'+(modalidad==='count'?(k+1):'+')+'</i>';
  const contenidoPrincipal=(presente?fruta(c.item):'<i class="feria-hole"></i>')+(guardados?distintivo:'');
  return {body:contenidoPrincipal,cls:'feria-cell '+claseRecurso,label:rotuloVisible+(puedePulsar(i)?'. '+nombreAccion:'')};
 }
 function tocar(i){
  if(!vigente(c)||c.result!==null||!puedePulsar(i))return;
  const ubicacion=c.marked.indexOf(i);
  let completo=false;
  if(ubicacion>=0)c.marked.splice(ubicacion,1);
  else if(c.marked.length<destino)c.marked.push(i);
  else completo=true;
  pintar(completo);
 }
 function crearCelda(i){
  const elemento=celda(i);
  const atributos='data-feria="'+i+'" aria-label="'+escapar(elemento.label)+'"';
  if(puedePulsar(i))return crearBoton(elemento.body,()=>tocar(i),elemento.cls,atributos+' aria-pressed="'+(c.marked.indexOf(i)>=0)+'"'+(alLimite(i)?' disabled':''));
  return '<span class="'+elemento.cls+'" role="img" '+atributos+'>'+elemento.body+'</span>';
 }
 function estadoLocal(completo){
  const n=c.marked.length;
  if(completo)return 'Ya está. Elige tu respuesta.';
  if(!n)return indicio();
  if(modalidad==='count')return 'Contaste '+numeroFrase(n)+'.';
  if(modalidad==='ten')return 'Añadiste '+numeroFrase(n)+'.';
  return (modalidad==='take'?'Quitaste ':'Añadiste ')+n+' de '+b+'.';
 }
 // Actualizar solo la bandeja evita saltos de pantalla y conserva el foco en cada toque.
 function pintar(completo){
  $$('.feria-cell',ui.main).forEach((el,i)=>{
   const elemento=celda(i);
   if(el.className!==elemento.cls||el.getAttribute('aria-label')!==elemento.label){
    el.className=elemento.cls;el.innerHTML=elemento.body;el.setAttribute('aria-label',elemento.label);
   }
   if(puedePulsar(i)){
    el.disabled=alLimite(i);
    el.setAttribute('aria-pressed',String(c.marked.indexOf(i)>=0));
   }
  });
  $('.feria-live',ui.main).textContent=estadoLocal(completo);
  const limpiar=$('.feria-reset',ui.main);
  if(limpiar)limpiar.disabled=!c.marked.length;
 }
 function verificar(n){
  if(!vigente(c)||c.result!==null||c.misses.indexOf(n)>=0)return;
  c.hint=false;ronda.tries++;
  if(n===respuesta){ronda.hits++;c.result=true;}
  else{c.misses.push(n);if(c.misses.length===2)c.result=false;}
  if(c.result!==null)resolverTablero();
  mercado.showResult=true;actualizarVista();
 }
 const alternativas=c.options.map(n=>{
  const pendientesRevision=c.misses.indexOf(n)>=0;
  const aciertos=completados&&n===respuesta;
  const deshabilitado=completados||pendientesRevision;
  return crearBoton('<span>'+n+'</span>'+(aciertos?crearIcono('check',20):pendientesRevision?crearIcono('x',20):''),()=>verificar(n),
   'feria-answer'+(aciertos?' right':pendientesRevision?' missed':''),'aria-label="'+(aciertos?'Respuesta correcta, ':pendientesRevision?'Revisa, ':'Responder ')+n+'"'+(deshabilitado?' disabled':''));
 }).join('');
 const figura=igualdad(c,completados);
 const tablero='<section class="feria-market" aria-labelledby="feria-question">'+toldo()+
   '<h2 id="feria-question">'+enunciado+'</h2>'+(figura?'<div class="feria-math">'+figura+'</div>':'')+
   '<div class="feria-tray" role="group" aria-label="Bandeja de dos filas con cinco casillas cada una">'+subir(0,10).map(crearCelda).join('')+'</div>'+
   (completados?'':'<div class="feria-help"><span role="status" aria-live="polite" class="feria-live">'+estadoLocal(false)+'</span>'+
    (destino?botonIcono('rotate-ccw','Empezar de nuevo con las frutas',()=>{c.marked=[];pintar(false);},'feria-reset',c.marked.length?'':'disabled'):'')+'</div>')+'</section>';
 const avisado=completados||!!c.misses.length;
 const estado=completados?c.result?'¡Lo lograste!':'Mira cómo se hace':'Prueba otra vez';
 const devolucion=avisado?'<section tabindex="-1" role="status" aria-live="polite" class="feria-feedback '+(c.result?'correct':'help')+'"><b>'+crearIcono(c.result?'circle-check':'lightbulb',20)+estado+'</b><p>'+notaBreve()+'</p></section>':'';
 const botonSiguiente=completados?crearBoton((ronda.index===4?'Ver mi ronda':'Siguiente reto')+crearIcono('arrow-right',19),()=>{
  if(!vigente(c))return;
  ronda.index++;actualizarVista(0,true);
 },'solid wide feria-next'):'';
 const indicaciones=completados?'':'<div class="feria-prompt"><b>Elige un número</b>'+
   crearBoton(crearIcono('lightbulb',18)+(c.hint?'Ocultar pista':'Pista'),()=>{
    c.hint=!c.hint;
    mercado.focusTip=true;actualizarVista();
   },'plain feria-tip','aria-expanded="'+!!c.hint+'" aria-controls="feria-hint"')+
   '</div><p id="feria-hint" role="status"'+(c.hint?'':' hidden')+'>'+orientacion()+'</p>';
 const textoVoz=enunciado+' '+(avisado?estado+'. '+notaBreve():indicio()+' Luego elige tu respuesta.')+(c.hint?' '+orientacion():'');
 return {bar:cabecera(textoVoz),cls:'article feria',
  body:pestanas+puntaje()+tablero+indicaciones+
   '<div class="feria-options" role="group" aria-label="Elige tu respuesta">'+alternativas+'</div>'+devolucion+botonSiguiente,
  after:()=>{
   if(!mercado.focusTip&&!mercado.showResult)return;
   const focoPista=mercado.focusTip;
   mercado.focusTip=false;mercado.showResult=false;
   const cuadro=$(focoPista?'.feria-tip':'.feria-feedback',ui.main);
   if(!cuadro)return;
   cuadro.focus({preventScroll:true});
   if(focoPista&&!c.hint)return;
   const ultimo=$(focoPista?'.feria-options':'.feria-next',ui.main)||cuadro;
   const borde=ui.nav.getBoundingClientRect().top;
   const limite=borde>0?borde:window.innerHeight;
   const variacion=ultimo.getBoundingClientRect().bottom-limite+12;
   if(variacion>0)window.scrollBy(0,Math.min(variacion,Math.max(0,cuadro.getBoundingClientRect().top-ui.bar.getBoundingClientRect().bottom-12)));
  }};
}
