// Los importes son ejemplos enteros en soles. Nunca se piden datos del hogar.
function enlaceAhorro(grado){
 return filaConEnlace('La meta del club','Organiza el ahorro y resuelve retos en soles','wallet',()=>mostrar('ahorro',{grade:grado,zone:'C'}));
}
function retoAhorro(grado,paso){
 const azar=azarConSemilla('metas/'+grado+'/'+paso);
 const elegir=(menor,mayor)=>menor+Math.floor(azar()*(mayor-menor+1));
 const objetos=['libros de cuentos','pelotas de vóley','témperas y pinceles','una lupa para el aula','macetas para el patio','un estante para la biblioteca'];
 const objeto=objetos[paso%objetos.length],tipo=paso%4;
 const antes=paso===0?20:elegir(2,9)*5,semanas=paso===0?6:elegir(3,8),aporte=paso===0?8:elegir(3,grado>=5?15:9);
 const meta=antes+semanas*aporte, saldo=meta-antes, adicional=elegir(1,4);
 const soles=n=>'S/ '+n;
 const contexto=`El club quiere comprar ${objeto} por ${soles(meta)}. Ya tiene ${soles(antes)}.`;
 const casos=[
  [`Faltan ${semanas} semanas. ¿Cuántos soles debe reunir por semana en aportes iguales?`,aporte,'Calcula cuánto falta para la meta y reparte esa cantidad entre las semanas.',`Primero, ${meta} − ${antes} = ${saldo}. Luego, ${saldo} ÷ ${semanas} = ${aporte} soles por semana.`,'Soles por semana'],
  [`Si ahorra ${soles(aporte)} cada semana, ¿cuántas semanas necesita para completar la meta?`,semanas,'Resta lo que ya tiene y busca cuántas veces cabe el aporte semanal.',`Faltan ${meta} − ${antes} = ${saldo} soles. Al dividir ${saldo} entre ${aporte} resultan ${semanas} semanas.`,'Semanas'],
  [`Durante ${semanas-1} semanas sumó ${soles(aporte)} por semana. ¿Cuántos soles tiene ahora en total?`,meta-aporte,'Calcula lo que añadió en todas esas semanas y suma el dinero inicial.',`Ya había ${soles(antes)}. Se reunieron ${semanas-1} × ${aporte} = ${saldo-aporte} soles más. Ahora hay ${soles(meta-aporte)}.`,'Soles reunidos'],
  [`El precio aumenta en ${soles(adicional*semanas)}. Si quedan ${semanas} semanas, ¿cuántos soles debe reunir cada semana para llegar al nuevo precio?`,aporte+adicional,'Actualiza el precio antes de restar lo guardado. Divide lo pendiente por el plazo.',`El nuevo precio es ${soles(meta+adicional*semanas)}. Faltan ${meta+adicional*semanas} − ${antes} = ${saldo+adicional*semanas} soles. El aporte es ${saldo+adicional*semanas} ÷ ${semanas} = ${aporte+adicional}.`,'Soles por semana']
 ];
 const [pregunta,clave,pista,explicacion,unidad]=casos[tipo];
 return {contexto,pregunta,clave,pista,explicacion,unidad,paso,intentos:0,acierto:false,valor:'',aviso:''};
}
function tallerAhorro(){
 const grado=Number(vistaActual.grade)||5;
 const inicial=()=>({meta:68,antes:20,aporte:6,semanas:6});
 const vista=vistaActual.ahorro||(vistaActual.ahorro={modo:'explora',plan:inicial()});
 const {plan,modo}=vista;
 const progreso=S.ahorro||(S.ahorro={});
 const cuenta=progreso[grado]||(progreso[grado]={resueltos:0,primero:0});
 const reto=vista.reto||(vista.reto=retoAhorro(grado,cuenta.resueltos));
 const menu=selectorSegmentado([['explora','Prueba un plan'],['reto','Resuelve']],modo,nuevo=>{vista.modo=nuevo;actualizarVista(0)},'reader-tabs');
 const soles=n=>'S/ '+n;
 function ajuste(clave,etiqueta,minimo,maximo,paso,moneda=true){
  const cantidad=plan[clave];
  function pulsar(sentido){
   plan[clave]=Math.min(maximo,Math.max(minimo,cantidad+sentido*paso));
   if(clave==='meta')plan.antes=Math.min(plan.antes,plan.meta);
   actualizarVista();
   const boton=document.querySelector(`[data-ahorro="${clave}"] button:nth-of-type(${sentido<0?1:2})`);
   if(boton&&!boton.disabled)boton.focus({preventScroll:true});
  }
  return `<div class="ah-ajuste" data-ahorro="${clave}"><span>${etiqueta}</span><div>
   ${crearBoton(crearIcono('minus',18),()=>pulsar(-1),'',`aria-label="Reducir ${etiqueta.toLowerCase()} en ${paso}" ${cantidad<=minimo?'disabled':''}`)}
   <b>${moneda?soles(cantidad):cantidad}</b>
   ${crearBoton(crearIcono('plus',18),()=>pulsar(1),'',`aria-label="Aumentar ${etiqueta.toLowerCase()} en ${paso}" ${cantidad>=maximo?'disabled':''}`)}</div></div>`;
 }
 function explorar(){
  const {meta,antes,aporte,semanas}=plan;
  const total=antes+aporte*semanas,dif=total-meta,escala=Math.max(meta,total);
  const leyenda=dif===0?'¡Llegaste justo a la meta!':dif<0?`Faltan ${soles(-dif)}`:`Quedan ${soles(dif)} después de la compra`;
  const marca=n=>Math.round(n/escala*10000)/100;
  const acumulado=semana=>antes+semana*aporte;
  const columnas=Array.from({length:semanas+1},(_,semana)=>`<div class="ah-col"><span style="height:${marca(acumulado(semana))}%"><i style="height:${acumulado(semana)?100*antes/acumulado(semana):0}%"></i></span><small>${semana}</small></div>`).join('');
  return `<h1 class="title">Libros para el salón</h1><p class="ah-entradilla">El club quiere comprar libros. Cambia los montos de este ejemplo hasta reunir justo lo necesario.</p>
   <div class="ah-grafico" role="status" aria-live="polite"><div><b>${soles(total)} reunidos</b><span>Meta ${soles(meta)}</span></div>
   <div role="img" aria-label="Ahorro acumulado en soles. ${Array.from({length:semanas+1},(_,s)=>s?'Semana '+s+', '+acumulado(s):'Inicio, '+antes).join('. ')}" class="ah-barras">${columnas}<i style="bottom:${marca(meta)}%"></i></div>
   <div class="ah-clave"><span>Inicio</span><span>Aportes</span><span>Meta</span></div>
   <strong>${leyenda}</strong><p>${antes} + (${semanas} × ${aporte}) = ${total} soles</p></div>
   <div class="ah-ajustes">${ajuste('meta','Precio de los libros',20,160,4)}${ajuste('antes','Dinero inicial',0,meta,4)}${ajuste('aporte','Aporte semanal',0,30,1)}${ajuste('semanas','Semanas',1,10,1,false)}</div>
   <p class="ah-consejo">${dif<0?'Si el monto semanal resulta muy alto, prueba con un plazo mayor.':dif===0?'¡El precio y el total coinciden! Prueba a lograr la misma meta con un plazo diferente.':'Explora qué pasa si guardan el sobrante para imprevistos o reducen el aporte.'}</p>
   ${crearBoton('Volver al ejemplo',()=>{vista.plan=inicial();actualizarVista(0)},'outline wide')}`;
 }
 function resolver(){
  function comprobar(){
   if(reto.acierto)return;
   const valor=document.querySelector('#ah-respuesta').value.trim();
   reto.valor=valor;
   if(!/^\d{1,4}$/.test(valor)){reto.aviso='Escribe un número entero de hasta cuatro cifras.';actualizarVista();return}
   reto.intentos++;
   if(Number(valor)===reto.clave){
    reto.acierto=true;cuenta.resueltos++;
    if(reto.intentos===1)cuenta.primero++;
    reto.aviso='¡Así es! '+reto.explicacion;guardarProgreso();
   }else reto.aviso=reto.intentos===1?'Revisa tu plan. '+reto.pista:'Veamos el cálculo. '+reto.explicacion+' Inténtalo de nuevo.';
   actualizarVista();
  }
  return `<div class="line block-score"><span>Reto ${reto.paso+1}</span><span>${contar(cuenta.resueltos,"resuelto")} · ${cuenta.primero} al primer intento</span></div>
  <h1 class="title">Las cuentas del club</h1><section class="ah-enunciado"><p>${reto.contexto}</p><p>${reto.pregunta}</p></section>
  <label for="ah-respuesta">${reto.unidad}</label>
  <input id="ah-respuesta" type="text" maxlength="4" inputmode="numeric" autocomplete="off" placeholder="Escribe tu respuesta" value="${escapar(reto.valor)}" ${reto.acierto?'readonly':''} ${accion(e=>{reto.valor=e.target.value},'input')}>
  ${reto.aviso?`<div class="ab-note ${reto.acierto?'win':'retry'}" role="status">${escapar(reto.aviso)}</div>`:''}
  ${reto.acierto?crearBoton('Siguiente reto '+crearIcono('arrow-right',18),()=>{delete vista.reto;actualizarVista(0)},'solid wide'):crearBoton('Comprobar',comprobar,'solid wide')}`;
 }
 return {bar:barraInterior('La meta del club',controlLectura(modo==='explora'?'Cambia el monto al inicio, el aporte semanal y el plazo para alcanzar la meta de libros.':reto.contexto+' '+reto.pregunta+' '+reto.aviso)),cls:'article count-sheet ahorros',body:menu+(modo==='explora'?explorar():resolver())};
}
