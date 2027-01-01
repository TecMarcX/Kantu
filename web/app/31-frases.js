// Solo las fichas de Inglés tienen una secuencia de frases para escuchar.
function lineasParaOrdenar(id){
 return (D.phrases[id]||[]).map((texto,indice)=>{
  const palabras=texto.trim().split(/\s+/).filter(Boolean);
  return {texto,indice,palabras};
 }).filter(l=>l.palabras.length>=3&&l.palabras.length<=20&&new Set(l.palabras).size>1);
}
function accesoFrases(ficha){
 const lineas=lineasParaOrdenar(ficha.id);
 if(!lineas.length)return '';
 const avance=(S.ordenIngles||{})[ficha.id]||[];
 const hechas=lineas.filter(l=>avance.includes(l.indice)).length;
 const inicio=Math.max(0,lineas.findIndex(l=>!avance.includes(l.indice)));
 return crearBoton(crearIcono('rows-3',18)+'Ordenar frases'+(hechas?' · '+hechas+'/'+lineas.length:''),
  ()=>mostrar('ordenarFrases',{id:ficha.id,zone:'C',numero:inicio}),'outline wide inicio-frases');
}
function desordenarFrase(palabras){
 const ids=palabras.map((_,i)=>i),salida=mezclar(ids);
 if(salida.every((id,i)=>palabras[id]===palabras[i]))salida.push(salida.shift());
 return salida;
}
function tallerOrdenFrases(){
 const sesion=vistaActual,ficha=db.get(sesion.id),lineas=lineasParaOrdenar(ficha.id);
 const numero=sesion.numero||0,oracion=lineas[numero],palabras=oracion.palabras;
 const avances=S.ordenIngles||(S.ordenIngles={}),hechas=avances[ficha.id]||[];
 const logradas=lineas.filter(l=>hechas.includes(l.indice)).length;
 const inventario=sesion.piezas||(sesion.piezas=desordenarFrase(palabras));
 const intento=sesion.intento||(sesion.intento=[]);
 const completa=intento.length===palabras.length;
 const coincide=sesion.revisada&&intento.every((id,i)=>palabras[id]===palabras[i]);
 const fallo=sesion.revisada?intento.findIndex((id,i)=>palabras[id]!==palabras[i]):-1;
 const pendiente=lineas.findIndex(l=>!hechas.includes(l.indice));
 function cambiar(destino){
  Object.assign(sesion,{numero:destino,piezas:null,intento:[],revisada:false,modelo:false});
  actualizarVista(0,true);
 }
 function agregar(id){
  if(sesion.revisada||intento.includes(id))return;
  intento.push(id);actualizarVista();
 }
 function quitar(i){
  if(coincide)return;
  intento.splice(i,1);sesion.revisada=false;actualizarVista();
 }
 function revisar(){
  if(!completa)return;
  sesion.revisada=true;sesion.modelo=false;
  if(intento.every((id,i)=>palabras[id]===palabras[i])&&!hechas.includes(oracion.indice)){
   hechas.push(oracion.indice);avances[ficha.id]=hechas;
   contarActividad();guardarProgreso();
  }
  actualizarVista();
  const resumen=$('.orden-mensaje');
  if(resumen)resumen.scrollIntoView({block:'nearest'});
 }
 const pasos=lineas.map((l,i)=>crearBoton((hechas.includes(l.indice)?crearIcono('check',15):'')+String(i+1),
  ()=>{if(i!==numero)cambiar(i)},numero===i?'elegida':'',
  `aria-label="Frase ${i+1}${hechas.includes(l.indice)?', completada':''}" aria-pressed="${numero===i}"`)).join('');
 const sonido=crearBoton(crearIcono('volume-2',20)+'Escuchar la frase',()=>pronunciarIngles(oracion.texto),'solid wide oir-ingles');
 const modelo=sesion.modelo?`<p class="modelo-ingles" lang="en">${escapar(oracion.texto)}</p>`:'';
 const comprobar=crearBoton('Comprobar el orden',revisar,'solid wide comprobar-frase',completa?'':'disabled');
 const continuar=pendiente<0?crearBoton('Volver a la lección',volver,'solid wide'):
  crearBoton('Siguiente frase'+crearIcono('arrow-right',18),()=>cambiar(pendiente),'solid wide');
 const tarjetas=inventario.map(id=>{
  let usada=intento.includes(id);
  return crearBoton(escapar(palabras[id]),()=>agregar(id),'pieza-frase'+(usada?' lugar':''),
   `lang="en" data-ficha="${id}" ${usada?'disabled aria-hidden="true"':''}`);
 }).join('');
 const elegidas=intento.map((id,i)=>crearBoton(`<span lang="en">${escapar(palabras[id])}</span>`,()=>quitar(i),
  'pieza-frase elegida'+(i===fallo?' revisar':''),
  `aria-label="Quitar ${escapar(palabras[id])} en posición ${i+1}"`)).join('');
 let correccion='';
 if(coincide)correccion=`<div class="orden-mensaje correcto" role="status">
  ${crearIcono('circle-check',24)}<strong>${pendiente<0?'Completaste todas las frases':'Coincide con lo que escuchaste'}</strong>
  <p class="modelo-ingles" lang="en">${escapar(oracion.texto)}</p>
  <p>Ahora repítela en voz alta. Presta atención a las pausas y la entonación.</p></div>
  ${continuar}${crearBoton('Repetir esta frase',()=>cambiar(numero),'outline wide')}`;
 if(fallo>=0)correccion=`<div class="orden-mensaje" role="status"><strong>Revisa la posición ${fallo+1}</strong>
  <p>En este lugar escuchaste una palabra distinta de «<span lang="en">${escapar(palabras[intento[fallo]])}</span>». Se compara el orden exacto de la frase modelo.</p>
  ${crearBoton('Conservar el inicio correcto',()=>{intento.splice(fallo);sesion.revisada=false;actualizarVista()},'outline wide corregir-frase')}</div>`;
 return {bar:barraInterior('Ordenar frases'),cls:'article oir-taller orden-ingles',body:`
  <div class="line"><b>Inglés · ${escapar(nombreGrado(ficha.grade))}</b><span class="small muted">${logradas} de ${lineas.length}</span></div>
  <div class="oir-numeros" role="group" aria-label="Elige una frase">${pasos}</div>
  <section class="orden-escucha">${esAndroid?selectorRitmo():''}${sonido}
   ${!coincide?modelo+crearBoton(sesion.modelo?'Ocultar el modelo':'Ver la frase modelo',()=>{sesion.modelo=!sesion.modelo;actualizarVista()},'plain wide ver-modelo',`aria-expanded="${!!sesion.modelo}"`):''}
  </section>
  ${coincide?'':`<p class="fine">Toca las palabras en el orden que escuches. Para retirar una, tócala en tu respuesta. Si no tienes una voz instalada, mira el modelo y ocúltalo antes de empezar.</p>
  <div class="line"><b>Tu respuesta</b>
   ${crearBoton(crearIcono('rotate-ccw',17)+'Vaciar',()=>{sesion.intento=[];sesion.revisada=false;actualizarVista()},'plain vaciar-frase',intento.length?'':'disabled')}</div>
  <div class="secuencia-frase" aria-live="polite">${elegidas||'<span class="muted">Tu frase aparecerá aquí</span>'}</div>
  <div class="banco-frase" role="group" aria-label="Palabras disponibles">${tarjetas}</div>`}
  ${correccion||comprobar}
 `};
}
