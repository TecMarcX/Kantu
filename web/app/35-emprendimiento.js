// Presupuesto de caja de un solo lote ficticio. Los cálculos usan céntimos enteros.
const lotesDeEjemplo=[
 {nombre:'Postales',lugar:'Ayacucho',fijo:1200,variable:100,precio:300,produccion:20,ventas:14},
 {nombre:'Macetas',lugar:'Iquitos',fijo:2400,variable:350,precio:750,produccion:18,ventas:10},
 {nombre:'Bolsas',lugar:'Piura',fijo:1800,variable:500,precio:800,produccion:16,ventas:12}
];
function enlacePuesto(grado){
 return filaConEnlace('Mi puesto en la feria','Simula un lote y calcula cuántas ventas cubren los costos','calculator',()=>mostrar('puesto',{zone:'C',grade:grado}));
}
function calcularLote({fijo,variable,precio,produccion,ventas}){
 if(![fijo,variable,precio,produccion,ventas].every(Number.isSafeInteger)||fijo<0||variable<0||precio<=0||produccion<1||ventas<0||ventas>produccion)throw new RangeError('Revisa cantidades y precios del lote');
 const insumos=produccion*variable,costo=fijo+insumos,ingreso=ventas*precio,saldo=ingreso-costo;
 const minimo=Math.ceil(costo/precio);
 return {insumos,costo,ingreso,saldo,minimo,quedan:produccion-ventas,pendientes:Math.max(0,minimo-ventas),posible:minimo<=produccion,precioMinimo:Math.ceil(costo/produccion)};
}
function dibujoDePuesto(producto){
 const detalle=[
  '<g transform="rotate(-12 58 49)"><rect x="24" y="19" width="68" height="52" rx="4" fill="#fff8e7" stroke="#26475a" stroke-width="2.7"/><path d="M31 26h54v38H31z" fill="#b8e2ef"/><circle cx="68" cy="37" r="7" fill="#ffae45"/><path d="m31 56 16-22 18 21 9-10 11 9v10H31Z" fill="#5079a2"/><path d="M31 57q19-21 54 3v4H31z" fill="#118772"/></g><g transform="rotate(9 78 50)"><rect x="46" y="42" width="56" height="35" rx="3" fill="#fff8e7" stroke="#26475a" stroke-width="2.5"/><path d="M75 47v25m5-15h15m-15 6h13" stroke="#ce8c58" stroke-width="2.5"/><path d="m52 67 9-14 9 14" fill="#d86e4b"/></g>',
  '<path d="M58 54Q55 22 71 9M57 39 37 22M58 46l25-13" fill="none" stroke="#214b44" stroke-width="3.5" stroke-linecap="round"/><path d="M52 35Q27 38 27 15 47 12 52 35M63 21Q68 1 86 6 86 26 63 21M66 42Q75 18 100 28 91 48 66 42" fill="#127f5c" stroke="#23544b" stroke-width="2.1"/><path d="M36 51h47l-7 29H43z" fill="#e38a52" stroke="#693f38" stroke-width="2.4"/><rect x="31" y="47" width="57" height="10" rx="3" fill="#fbac6f" stroke="#693f38" stroke-width="2.4"/><path d="m41 65 9 7 9-7 9 7 10-7" fill="none" stroke="#fff6d0" stroke-width="4"/>',
  '<path d="M44 37V25q0-16 16-16t16 16v12" stroke="#275365" stroke-width="6" fill="none"/><path d="M30 31h60l6 48H24Z" fill="#ffda85" stroke="#275365" stroke-width="2.6" stroke-linejoin="round"/><path d="m60 38 18 17-18 17-18-17Z" fill="#d86446"/><path d="m60 46 10 9-10 9-10-9Z" fill="#fff3cb"/><path d="M27 58h17m32 0h17M27 52h17m32 0h17" stroke="#147365" stroke-width="3"/>'
 ][producto];
 return `<svg class="merc-dibujo" viewBox="0 0 120 92" aria-hidden="true"><ellipse cx="60" cy="81" rx="43" ry="5" fill="#0d3438" opacity=".22"/>${detalle}</svg>`;
}
function solesFeria(monto){
 return (monto<0?'−':'')+solesDeEjemplo(Math.abs(monto));
}
function estadoDelPuesto(lote,producto){
 const r=calcularLote(lote);
 const estado=r.saldo<0?'Por recuperar':r.saldo>0?'Saldo a favor':'Costos cubiertos';
 let nota;
 if(!r.posible)nota=`Faltarían ${solesFeria(r.costo-lote.produccion*lote.precio)} incluso vendiendo todo. Para cubrir el lote completo, cobra al menos ${solesFeria(r.precioMinimo)} por unidad si vendes todas.`;
 else if(r.pendientes)nota=`Vende ${r.pendientes===1?'una unidad':r.pendientes+' unidades'} más para cubrir lo gastado en el lote.`;
 else if(r.minimo===0)nota='El costo es cero en este ejemplo. Todo lo que cobras aumenta el saldo.';
 else nota=`Con ${contar(r.minimo,'venta')} cubres el gasto del lote. ${r.quedan===0?'Ya vendiste todo.':r.quedan===1?'Queda una unidad.':'Quedan '+r.quedan+' unidades.'}`;
 return `<div class="merc-tarjeta" data-saldo="${Math.sign(r.saldo)}">
   <div class="merc-alto"><div><span>${lote.nombre} · ${lote.lugar}</span><h1>${estado}</h1><strong id="merc-diferencia">${solesFeria(Math.abs(r.saldo))}</strong></div>${dibujoDePuesto(producto)}</div>
   <div class="merc-totales"><span>Ingresos<b>${solesFeria(r.ingreso)}</b></span><span>Gasto del lote<b>${solesFeria(r.costo)}</b></span></div>
  </div>
  <div class="merc-meta">
   <div class="merc-fila"><span>${lote.ventas} de ${lote.produccion} vendidas</span><b>${r.posible?'Meta de ventas · '+r.minimo:'La venta total no alcanza'}</b></div>
   <div class="merc-barra" role="img" aria-label="${lote.ventas} vendidas de ${lote.produccion}. Se requieren ${r.minimo} ventas para cubrir el gasto.">
     <i style="width:${100*lote.ventas/lote.produccion}%"></i>${r.posible?`<u style="left:${100*r.minimo/lote.produccion}%"></u>`:''}
   </div><p>${nota}</p>
  </div>`;
}
function explicacionDeLote(lote){
 const r=calcularLote(lote);
 return `<ol class="merc-cuenta">
  <li><b>Prepara todo el lote</b> Multiplica el costo variable por cada unidad producida, incluso si luego queda sin vender.
   <strong>${solesFeria(lote.variable)} × ${lote.produccion} = ${solesFeria(r.insumos)}</strong></li>
  <li><b>Suma el costo fijo</b> Por ejemplo, el alquiler del puesto cuesta lo mismo aunque prepares menos unidades.
   <strong>${solesFeria(lote.fijo)} + ${solesFeria(r.insumos)} = ${solesFeria(r.costo)}</strong></li>
  <li><b>Cuenta lo cobrado</b> Multiplica el precio por las ventas efectivas y resta el gasto del lote.
   <strong>${solesFeria(lote.precio)} × ${lote.ventas} = ${solesFeria(r.ingreso)}</strong>
   <strong>${solesFeria(r.ingreso)} − ${solesFeria(r.costo)} = ${solesFeria(r.saldo)}</strong></li>
  <li><b>¿Cuántas unidades cubren el gasto?</b> Con el lote ya producido, divide el gasto total entre el precio de venta. Redondea hacia arriba si hay una fracción.
   <strong>${solesFeria(r.costo)} ÷ ${solesFeria(lote.precio)} → ${contar(r.minimo,'unidad','unidades')}</strong>
   ${r.posible?'Puedes alcanzar esa cantidad con este lote.':'El lote tiene menos unidades. Revisa el costo o el precio.'}</li>
 </ol>
 <p class="fine">En esta simulación todo se paga y se cobra al contado. Medimos el saldo de caja de esa jornada. Lo que queda en inventario puede venderse otro día.</p>`;
}
function compararPuestos(anterior,lote){
 if(!anterior)return '';
 const a=calcularLote(anterior),b=calcularLote(lote);
 const filas=[['Producción',anterior.produccion,lote.produccion],['Ventas',anterior.ventas,lote.ventas],['Precio',solesFeria(anterior.precio),solesFeria(lote.precio)],['Costo fijo',solesFeria(anterior.fijo),solesFeria(lote.fijo)],['Costo unitario variable',solesFeria(anterior.variable),solesFeria(lote.variable)],['Gasto',solesFeria(a.costo),solesFeria(b.costo)],['Ingresos',solesFeria(a.ingreso),solesFeria(b.ingreso)],['Saldo',solesFeria(a.saldo),solesFeria(b.saldo)]];
 const delta=b.saldo-a.saldo;
 return `<table class="merc-tabla"><caption>Compara dos planes de ${lote.nombre.toLowerCase()}</caption><thead><tr><th scope="col">Dato</th><th scope="col">Guardado</th><th scope="col">Actual</th></tr></thead><tbody>${filas.map(([n,x,y])=>`<tr><th scope="row">${n}</th><td>${x}</td><td>${y}</td></tr>`).join('')}</tbody></table>
  <p class="merc-observacion">${delta===0?'El saldo es el mismo en ambos planes. Cambia un dato para probar otra posibilidad.':`El saldo de caja ${delta>0?'mejora':'baja'} en ${solesFeria(Math.abs(delta))} con el plan actual.`}</p>`;
}
function casoDePuesto(grado,indice){
 const azar=azarConSemilla('mi-feria/'+grado+'/'+indice);
 const elegir=(a,b)=>a+Math.floor(azar()*(b-a+1));
 const tipo=indice%6,producto=indice===0?0:elegir(0,2);
 const lote={...lotesDeEjemplo[producto]};
 if(indice){
  lote.produccion=elegir(11,26);
  lote.ventas=elegir(4,lote.produccion-1);
  lote.fijo=elegir(4,28)*100;
  lote.variable=elegir(2,12)*25*(producto+1);
  lote.precio=lote.variable+elegir(2,12)*50;
  if(tipo===3)lote.precio=Math.max(lote.precio,calcularLote(lote).precioMinimo);
  if(tipo===5){lote.fijo=Math.max(700,lote.fijo);lote.precio=lote.variable+25;}
 }
 const r=calcularLote(lote),dinero=solesFeria;
 const gasto=`${lote.produccion} × ${dinero(lote.variable)} + ${dinero(lote.fijo)} = ${dinero(r.costo)}.`;
 const ingreso=`${lote.ventas} × ${dinero(lote.precio)} = ${dinero(r.ingreso)}.`;
 const tope=lote.precio*lote.produccion;
 const casos=[
  ['¿Cuánto se pagó en total por preparar el lote y alquilar el puesto?',r.costo,'Cuenta todas las unidades que se hicieron y suma el alquiler una sola vez.',`El insumo del lote cuesta ${dinero(r.insumos)}. Con el alquiler resulta ${gasto}`,lote.ventas*lote.variable+lote.fijo,'Has contado solo lo que se vendió. También se pagaron los insumos de las unidades que quedan.'],
  ['¿Cuánto se cobró por las ventas de hoy?',r.ingreso,'Usa la cantidad vendida y el precio por unidad.',`Cada cliente paga el precio de venta por unidad. El total cobrado es ${ingreso} Quedan ${contar(r.quedan,'unidad','unidades')} en el puesto.`,tope,'Esa cantidad se cobraría vendiendo todo el lote. Fíjate en las ventas de hoy.'],
  ['¿Cuánto costaron los insumos de las unidades que quedan sin vender?',r.quedan*lote.variable,'Cuenta las unidades restantes y usa el costo variable de cada una.',`Quedan ${lote.produccion} − ${lote.ventas} = ${r.quedan}. Sus insumos costaron ${r.quedan} × ${dinero(lote.variable)} = ${dinero(r.quedan*lote.variable)}.`,r.quedan*lote.precio,'Usaste el precio al público. Busca el costo del insumo por unidad.'],
  ['Desde el inicio, ¿cuántas unidades como mínimo se deben vender para cubrir el gasto de todo el lote?',r.minimo,'Divide el gasto del lote entre el precio. Se venden unidades enteras.',`Gasto total de caja. ${gasto} Con ${r.minimo-1} ventas cobras ${dinero((r.minimo-1)*lote.precio)} y falta dinero. Con ${r.minimo} cobras ${dinero(r.minimo*lote.precio)} y cubres el gasto.`,r.minimo-1,'Prueba multiplicar tu propuesta por el precio. ¿Alcanza para cubrir el último céntimo?'],
  ['Si pudieras fijar otro precio, ¿cuál sería el menor precio por unidad en soles que cubriría el gasto al vender todo? Usa hasta dos decimales.',r.precioMinimo,'Divide el gasto entre lo producido. Si queda una fracción de céntimo, sube al siguiente céntimo.',`Primero halla el gasto. ${gasto} Reparte el gasto entre ${lote.produccion}. Con ${dinero(r.precioMinimo-1)} por unidad, solo reunirías ${dinero((r.precioMinimo-1)*lote.produccion)}. Con ${dinero(r.precioMinimo)} reunirías ${dinero(r.precioMinimo*lote.produccion)}.`,r.precioMinimo-1,'Comprueba si con ese precio y el lote completo alcanzas a cubrir lo gastado.'],
  ['Si se vendiera todo al precio indicado, ¿cuánto dinero faltaría para cubrir el gasto?',r.costo-tope,'Resta del gasto del lote el mayor ingreso posible con este precio.',`Gasto del lote. ${gasto} Al vender todo se cobran ${lote.produccion} × ${dinero(lote.precio)} = ${dinero(tope)}. Faltan ${dinero(r.costo)} − ${dinero(tope)} = ${dinero(r.costo-tope)}.`,r.costo-r.ingreso,'Encontraste cuánto falta ahora. Imagina que se venden también las unidades restantes.']
 ];
 const [pregunta,clave,pista,solucion,confusion,ayuda]=casos[tipo];
 return {lote,indice,producto,pregunta,clave,pista,solucion,confusion,ayuda,entero:tipo===3,valor:'',intentos:0,resuelto:false,mensaje:''};
}
function tallerPuesto(){
 const grado=Number(vistaActual.grade)||8;
 const vista=vistaActual.puesto||(vistaActual.puesto={modo:'ver',producto:0,lotes:lotesDeEjemplo.map(x=>({...x})),planes:[]});
 const registros=S.puestos||(S.puestos={});
 const informe=registros[grado]||(registros[grado]={resueltos:0,primero:0});
 const prueba=vista.prueba||(vista.prueba=casoDePuesto(grado,informe.resueltos));
 const cambiarModo=x=>{vista.modo=x;actualizarVista(0)};
 const menu=selectorSegmentado([['ver','Simula'],['practica','Resuelve']],vista.modo,cambiarModo,'','Tipo de actividad');
 function explorar(){
  const i=vista.producto,lote=vista.lotes[i];
  const anterior=vista.planes[i];
  const controles=[['ventas','Unidades vendidas',0,lote.produccion,1],['produccion','Unidades producidas',1,50,1],['precio','Precio por unidad',50,1500,50],['variable','Insumos por unidad',0,1000,25],['fijo','Alquiler del puesto',0,6000,100]];
  const valor=id=>id==='ventas'||id==='produccion'?String(lote[id]):solesFeria(lote[id]);
  function actualizar(id,n){
   lote[id]=n;
   if(id==='produccion'){
    lote.ventas=Math.min(lote.ventas,n);
    const ventas=$('#merc-ventas');
    ventas.max=n;ventas.value=lote.ventas;
    ventas.setAttribute('aria-valuetext',valor('ventas'));
    $('#merc-n-ventas').textContent=valor('ventas');
   }
   $('#merc-n-'+id).textContent=valor(id);
   $('#merc-'+id).setAttribute('aria-valuetext',valor(id));
   $('#merc-est').innerHTML=estadoDelPuesto(lote,i);
   $('#merc-compara').innerHTML=compararPuestos(anterior,lote);
   $('#merc-explica').innerHTML=explicacionDeLote(lote);
  }
  const campos=controles.map(([id,nombre,min,max,paso])=>`<label for="merc-${id}" class="merc-fila">${nombre}<b id="merc-n-${id}">${valor(id)}</b></label>
   <input id="merc-${id}" type="range" min="${min}" max="${max}" step="${paso}" value="${lote[id]}" aria-valuetext="${valor(id)}" ${accion(e=>actualizar(id,Number(e.target.value)),'input')}>`).join('');
  return `${selectorSegmentado(lotesDeEjemplo.map((l,k)=>[k,l.nombre]),i,x=>{vista.producto=x;actualizarVista(0)},'merc-prod','Producto')}
   <div id="merc-est" aria-live="polite" aria-atomic="true">${estadoDelPuesto(lote,i)}</div>
   <div class="merc-mandos">${campos}</div>
   <div class="merc-acciones">
    ${crearBoton(anterior?'Reemplazar plan':'Guardar plan',()=>{vista.planes[i]={...lote};actualizarVista();mensajeCorto('Plan listo. Cambia los valores para comparar.')},'solid')}
    ${crearBoton('Reiniciar',()=>{vista.lotes[i]={...lotesDeEjemplo[i]};delete vista.planes[i];actualizarVista(0)},'ghost')}
   </div>
   <p class="fine">Precios de ejemplo. Guarda un plan para compararlo mientras mantengas abierto este taller.</p>
   <div id="merc-compara">${compararPuestos(anterior,lote)}</div>
   <details class="details"><summary>${crearIcono('calculator',21)} ¿Cómo se calcula?${crearIcono('chevron-down',19)}</summary><div id="merc-explica">${explicacionDeLote(lote)}</div></details>
   ${crearBoton('Probar un reto '+crearIcono('arrow-right',19),()=>cambiarModo('practica'),'solid wide')}`;
 }
 function practica(){
  const {lote,entero}=prueba;
  function comprobar(){
   if(prueba.resuelto||informe.resueltos!==prueba.indice)return;
   const t=$('#merc-respuesta').value.trim();
   prueba.valor=t;
   if(!(entero?/^\d{1,3}$/:/^\d{1,4}(?:[,.]\d{1,2})?$/).test(t)){
    prueba.mensaje=entero?'Escribe solo la cantidad en unidades enteras.':'Escribe el monto sin el símbolo de soles. Puedes usar coma o punto y hasta dos decimales.';
   }else{
    const n=entero?Number(t):Math.round(Number(t.replace(',','.'))*100);
    prueba.intentos++;
    if(n===prueba.clave){
     prueba.resuelto=true;informe.resueltos++;
     if(prueba.intentos===1)informe.primero++;
     prueba.mensaje='¡Correcto! '+prueba.solucion;
     guardarProgreso();
    }else prueba.mensaje=prueba.intentos>1?'Paso a paso. '+prueba.solucion+' Escribe el resultado para comprobarlo.':n===prueba.confusion?prueba.ayuda:prueba.pista;
   }
   actualizarVista();
   const retorno=$('#merc-ayuda');
   if(retorno)retorno.focus();
  }
  return `<div class="line block-score"><span>Reto ${prueba.indice+1}</span><span>${contar(informe.resueltos,'resuelto')} · ${informe.primero} al primer intento</span></div>
  <div class="merc-tarjeta">
   <div class="merc-alto"><div><span>Feria de ${lote.lugar}</span><h1>${lote.nombre}</h1></div>${dibujoDePuesto(prueba.producto)}</div>
   <dl class="merc-datos">${[['Alquiler del puesto',solesFeria(lote.fijo)],['Insumos por unidad',solesFeria(lote.variable)],['Precio por unidad',solesFeria(lote.precio)],['Unidades producidas',lote.produccion],['Unidades vendidas',lote.ventas]].map(([k,v])=>`<div class="merc-fila"><dt>${k}</dt><dd>${v}</dd></div>`).join('')}</dl>
  </div>
  <p class="merc-pregunta">${prueba.pregunta}</p>
  <label for="merc-respuesta">${entero?'Unidades enteras':'Monto en soles'}</label>
  <input type="text" id="merc-respuesta" inputmode="${entero?'numeric':'decimal'}" autocomplete="off" maxlength="7" value="${escapar(prueba.valor)}" ${prueba.resuelto?'readonly':''} ${accion(e=>{prueba.valor=e.target.value},'input')} ${accion(e=>{if(e.key==='Enter'){e.preventDefault();comprobar()}},'keydown')}>
  ${prueba.mensaje?`<div id="merc-ayuda" role="status" tabindex="-1" class="ab-note ${prueba.resuelto?'win':'retry'}">${escapar(prueba.mensaje)}</div>`:''}
  ${prueba.resuelto?crearBoton('Siguiente reto '+crearIcono('arrow-right',18),()=>{delete vista.prueba;actualizarVista(0)},'solid wide'):crearBoton('Comprobar',comprobar,'solid wide')}
  <p class="fine">Cantidades de práctica. Solo se consideran alquiler e insumos. Las compras y ventas son al contado. Tu avance se guarda por grado en este equipo.</p>`;
 }
 const l=prueba.lote;
 const lectura=vista.modo==='ver'?'Ajusta las ventas, la producción y los montos para saber cuántas ventas cubren tus gastos. Guarda tu primer plan y compara.':`Feria de ${l.lugar}. ${l.nombre}. Alquiler del puesto, ${solesFeria(l.fijo)}. Insumos por unidad, ${solesFeria(l.variable)}. Precio por unidad, ${solesFeria(l.precio)}. ${l.produccion} unidades producidas, ${l.ventas} vendidas. ${prueba.pregunta} ${prueba.mensaje}`;
 return {bar:barraInterior('Mi puesto en la feria',controlLectura(lectura)),cls:'article count-sheet merc',body:menu+(vista.modo==='ver'?explorar():practica())};
}
