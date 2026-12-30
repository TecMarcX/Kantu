// Montos de práctica en soles. Se calculan los precios en céntimos.
function enlaceDescuentos(grado){
 return filaConEnlace('¿Cuánto pago?','Descuentos y aumentos con una cuadrícula de 100','badge-percent',()=>mostrar('porcentajes',{grade:grado,zone:'C'}));
}
function solesDeEjemplo(centimos){
 return 'S/ '+(centimos/100).toFixed(2).replace('.',',');
}
function cienCuadrados(cuantos){
 let contenido='';
 for(let i=0;i<100;i++)contenido+=`<rect x="${(i%10)*11+1}" y="${Math.floor(i/10)*11+1}" width="9" height="9" rx="1.8" class="${i<cuantos?'marcada':'libre'}"/>`;
 return `<svg role="img" aria-label="${cuantos} casillas marcadas de 100" class="cuadricula-precio" viewBox="0 0 110 110">${contenido}</svg>`;
}
function ejemploDescuento(precio,porcentaje,rebaja){
 const inicio=precio*100;
 const cambio=precio*porcentaje;
 const pago=inicio+(rebaja?-cambio:cambio);
 return `<div class="precio-fig">${cienCuadrados(porcentaje)}
 <div class="precio-resultados"><div>Precio inicial<b>${solesDeEjemplo(inicio)}</b></div>
 <div>${rebaja?'Descuento':'Aumento'} del ${porcentaje} %<b>${rebaja?'−':'+'} ${solesDeEjemplo(cambio)}</b></div>
 <div>Ahora pagas<strong>${solesDeEjemplo(pago)}</strong></div></div></div>
 <div class="precio-cuenta"><b>${porcentaje} de 100 casillas</b>
 <p>Cada casilla vale ${solesDeEjemplo(precio)}. Si marcas ${porcentaje}, ${rebaja?'descuentas':'añades'} ${solesDeEjemplo(cambio)}.</p>
 <span>${solesDeEjemplo(inicio)} ${rebaja?'−':'+'} ${solesDeEjemplo(cambio)} = ${solesDeEjemplo(pago)}</span></div>`;
}
function casoPorcentaje(grado,indice){
 const azar=azarConSemilla('precios/'+grado+'/'+indice);
 const elegir=a=>a[Math.floor(azar()*a.length)];
 const objeto=elegir(['mochila','calculadora','casaca','lonchera','gorra','cartuchera','pelota','pizarra','témpera de gran formato','agenda']);
 const tipo=indice%5;
 const base=indice===0?80:tipo===4?elegir([40,50,60,75,80,90,100,120]):elegir([25,30,32,35,40,45,48,50,60,65,70,80,90,98,100,110,120]);
 const porcentaje=indice===0?25:tipo===4?elegir([10,20,30,40]):elegir([5,10,15,20,25,30,35,40,50]);
 const total=base*100, cambio=base*porcentaje;
 const original=solesDeEjemplo(total), descuento=solesDeEjemplo(cambio), reducido=solesDeEjemplo(total-cambio);
 const inicio=`Una ${objeto} cuesta ${original}.`,rebaja=`El precio baja un ${porcentaje} %.`;
 const calculo=`${base} × ${porcentaje} ÷ 100 = ${descuento}.`;
 const usos=[
  [`${inicio} ${rebaja} ¿Cuánto dinero te ahorras?`,cambio,'Calcula el valor de una casilla. Multiplícalo por la cantidad de casillas marcadas.',`El ahorro es el descuento. ${calculo} Al pagar quedarían ${reducido}.`,total-cambio,'Encontraste el precio que se paga. Se pide cuánto se ahorra.'],
  [`${inicio} ${rebaja} ¿Cuánto pagas con la oferta?`,total-cambio,'Halla primero la rebaja y réstala del precio original.',`La rebaja es ${descuento}. Resta ${original} − ${descuento} = ${reducido}.`,cambio,'Calculaste la rebaja. Aún falta restarla al precio original.'],
  [`${inicio} El precio sube un ${porcentaje} %. ¿Cuánto cuesta ahora?`,total+cambio,'Calcula el aumento sobre el precio inicial y suma ambas cantidades.',`El aumento es ${descuento}. El nuevo precio es ${original} + ${descuento} = ${solesDeEjemplo(total+cambio)}.`,total-cambio,'El precio aumenta. Fíjate en el signo de la operación.'],
  [`Una ${objeto} costaba ${original}. Ahora cuesta ${reducido}. ¿Qué porcentaje se descontó?`,porcentaje,'Resta para hallar la rebaja. Divide la rebaja entre el precio inicial y multiplica por cien.',`La diferencia es ${descuento}. Calcula ${descuento.slice(3)} ÷ ${base} × 100 = ${porcentaje} %.`,100-porcentaje,'Calculaste el porcentaje que todavía se paga. Revisa cuánto falta para llegar al 100 %.'],
  [`${inicio} ${rebaja} Luego sube un ${porcentaje} % sobre el precio rebajado. ¿Qué precio queda?`,Math.round((total-cambio)*(100+porcentaje)/100),'Usa el precio rebajado como base del segundo cambio.',`El precio bajó a ${reducido}. El aumento se calcula sobre ese valor y suma ${solesDeEjemplo(Math.round((total-cambio)*porcentaje/100))}. Al final queda ${solesDeEjemplo(Math.round((total-cambio)*(100+porcentaje)/100))}.`,total,'Las dos operaciones usan bases distintas. El segundo porcentaje se calcula sobre una cantidad menor.']
 ];
 const [pregunta,clave,pista,resolucion,errorFrecuente,nota]=usos[tipo];
 return {indice,porcentaje,pregunta,clave,pista,resolucion,errorFrecuente,nota,esPorcentaje:tipo===3,intentos:0,valor:'',mensaje:'',resuelto:false};
}
function tallerPorcentajes(){
 const grado=Number(vistaActual.grade)||6;
 const vista=vistaActual.porcentajes||(vistaActual.porcentajes={modo:'ver',precio:80,numero:25,rebaja:true});
 const registros=S.porcentajes||(S.porcentajes={});
 const informe=registros[grado]||(registros[grado]={resueltos:0,primero:0});
 const prueba=vista.prueba||(vista.prueba=casoPorcentaje(grado,informe.resueltos));
 const menu=selectorSegmentado([['ver','Explora'],['practica','Resuelve']],vista.modo,x=>{vista.modo=x;actualizarVista(0)},'','Tipo de actividad');
 function explorar(){
  function cambiar(precio,numero){
   vista.precio=precio;vista.numero=numero;
   $('#cambio-precio').innerHTML=ejemploDescuento(precio,numero,vista.rebaja);
   $('#precio-porcentaje').textContent=numero+' %';
   $('#precio-monto').textContent=solesDeEjemplo(precio*100);
  }
  return `<h1 class="title">Una oferta en soles</h1><p>Mueve los controles y observa cuánto vale cada casilla cuando cambia el precio.</p>
   ${selectorSegmentado([[true,'Descuento'],[false,'Aumento']],vista.rebaja,v=>{vista.rebaja=v;actualizarVista()},'','Cambiar precio')}
   <div class="precio-mandos">
    <label for="precio-base">Precio inicial <strong id="precio-monto">${solesDeEjemplo(vista.precio*100)}</strong></label>
    <input id="precio-base" type="range" min="1" max="200" step="1" value="${vista.precio}" ${accion(e=>cambiar(Number(e.target.value),vista.numero),'input')}>
    <label for="precio-parte">Porcentaje <strong id="precio-porcentaje">${vista.numero} %</strong></label>
    <input id="precio-parte" type="range" min="0" max="100" step="1" value="${vista.numero}" ${accion(e=>cambiar(vista.precio,Number(e.target.value)),'input')}>
   </div>
   <div id="cambio-precio" aria-live="polite" aria-atomic="true">${ejemploDescuento(vista.precio,vista.numero,vista.rebaja)}</div>
   ${crearBoton('Probar un reto '+crearIcono('arrow-right',19),()=>{vista.modo='practica';actualizarVista(0)},'solid wide')}
   ${db.has('p0602')?filaConEnlace('El descuento y la nueva base','Videoclase sin conexión','circle-play',()=>abrirRecurso('p0602')):''}`;
 }
 function reto(){
  function comprobar(){
   if(prueba.resuelto)return;
   const texto=$('#precio-resultado').value.trim();
   prueba.valor=texto;
   if(!/^\d{1,4}(?:[.,]\d{1,2})?$/.test(texto)){
    prueba.mensaje='Escribe solo el número. Puedes usar coma o punto y hasta dos decimales.';actualizarVista();return;
   }
   const respuesta=Number(texto.replace(',','.'));
   const valor=prueba.esPorcentaje?respuesta:Math.round(respuesta*100);
   prueba.intentos++;
   if(valor===prueba.clave){
    prueba.resuelto=true;informe.resueltos++;
    if(prueba.intentos===1)informe.primero++;
    prueba.mensaje='¡Correcto! '+prueba.resolucion;
    guardarProgreso();
   }else{
    prueba.mensaje=prueba.intentos>1?'Resuelve paso a paso. '+prueba.resolucion+' Comprueba ahora tu resultado.':valor===prueba.errorFrecuente?prueba.nota:prueba.pista;
   }
   actualizarVista();
   const retorno=$('#precio-ayuda');
   if(retorno)retorno.focus({preventScroll:false});
  }
  return `<div class="line block-score"><span>Reto ${prueba.indice+1}</span><span>${contar(informe.resueltos,'resuelto')} · ${informe.primero} al primer intento</span></div>
  <h1 class="title">Las cuentas de la feria</h1>
  <section class="ah-enunciado"><p>${prueba.pregunta}</p></section>
  <label for="precio-resultado">${prueba.esPorcentaje?'Porcentaje sin el signo %':'Monto en soles'}</label>
  <input id="precio-resultado" type="text" inputmode="decimal" autocomplete="off" maxlength="7" value="${escapar(prueba.valor)}" ${prueba.resuelto?'readonly':''} ${accion(e=>{prueba.valor=e.target.value},'input')} ${accion(e=>{if(e.key==='Enter'){e.preventDefault();comprobar()}},'keydown')}>
  ${prueba.mensaje?`<div id="precio-ayuda" role="status" tabindex="-1" class="ab-note ${prueba.resuelto?'win':'retry'}">${escapar(prueba.mensaje)}</div>`:''}
  ${prueba.resuelto?crearBoton('Siguiente reto '+crearIcono('arrow-right',18),()=>{delete vista.prueba;actualizarVista(0)},'solid wide'):crearBoton('Comprobar',comprobar,'solid wide')}
  <p class="fine">Se guarda cuántos retos resuelves en este grado y cuántos aciertas al primer intento.</p>`;
 }
 const lectura=vista.modo==='ver'?'Prueba un aumento o una rebaja. Recuerda que cien casillas representan el precio inicial.':prueba.pregunta+' '+prueba.mensaje;
 return {bar:barraInterior('¿Cuánto pago?',controlLectura(lectura)),cls:'article count-sheet porcentajes',body:menu+(vista.modo==='ver'?explorar():reto())};
}
