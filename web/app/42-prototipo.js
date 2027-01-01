// Taller local de modelado. Una bandeja abierta tiene dos paredes por eje horizontal y un fondo.
function enlacePrototipo(d){
 const sensor=/^g11trd1[3-5]$/.test(d.id);
 return filaConEnlace('Taller de prototipos',sensor?'Prueba el sensor y corrige el programa':'Modela una bandeja y mide su capacidad',
   'drafting-compass',()=>mostrar('prototipo',{zone:d.zone,grade:d.grade,modo:sensor?'sensor':'modelo'}));
}
function medidasPrototipo(b){
 const largo=b.largo-2*b.espesor, ancho=b.ancho-2*b.espesor, alto=b.alto-b.espesor;
 return {largo,ancho,alto,volumen:largo*ancho*alto,limite:largo*10};
}
function planoBandeja(b){
 const {largo:l,ancho:a,alto:h,espesor:t,vista}=b;
 // La planta y el frente comparten las mismas dimensiones con la vista axonométrica.
 const k=vista==='modelo'?9.2:10.1;
 const proyectar=(x,y,z)=>{
   x-=l/2;y-=a/2;z-=h/2;
   if(vista==='planta')return [170+k*x,94+k*y];
   if(vista==='frente')return [170+k*x,94-k*z];
   return [170+k*(x-.84*y),94+k*(.36*x+.45*y-z)];
 };
 const puntos=(x0,y0,x1,y1,z)=>[[x0,y0,z],[x1,y0,z],[x1,y1,z],[x0,y1,z]];
 const ruta=pts=>pts.map(v=>proyectar(...v).map(x=>x.toFixed(2)).join(',')).join(' ');
 const cara=(p,color)=>`<polygon points="${ruta(p)}" fill="${color}" stroke="#18534f" stroke-linejoin="round" stroke-width="1.3"/>`;
 const lado=(arriba,abajo,i)=>[arriba[i],arriba[(i+1)%4],abajo[(i+1)%4],abajo[i]];
 const base=puntos(0,0,l,a,0),borde=puntos(0,0,l,a,h);
 const hueco=puntos(t,t,l-t,a-t,h),fondo=puntos(t,t,l-t,a-t,t);
 const corte='M'+ruta(hueco)+'Z';
 let dibujo='';
 if(vista==='frente'){
   dibujo=cara(lado(borde,base,2),'#61bcad');
   const linea=[[t,a,h],[t,a,t],[l-t,a,t],[l-t,a,h]];
   dibujo+=`<polyline points="${ruta(linea)}" fill="none" stroke="#123f46" stroke-width="1.6" stroke-dasharray="4 3"/>`;
 }else{
   if(vista==='modelo')dibujo+=cara(lado(borde,base,1),'#51ad9c')+cara(lado(borde,base,2),'#88d3c6');
   dibujo+=`<clipPath id="interior-bandeja"><path d="${corte}"/></clipPath><g clip-path="url(#interior-bandeja)">`+
     cara(fondo,'#ffe4ac')+(vista==='modelo'?cara(lado(hueco,fondo,0),'#217f78')+cara(lado(hueco,fondo,3),'#39988c'):'')+'</g>'+
     `<path d="M${ruta(borde)}Z ${corte}" fill-rule="evenodd" fill="#cbefe2" stroke="#18534f" stroke-width="1.4" stroke-linejoin="round"/>`;
 }
 const rotulo=vista==='modelo'?`Largo ${l} · Ancho ${a} · Alto ${h} cm`:vista==='frente'?`Largo ${l} cm · Alto ${h} cm`:`Largo ${l} cm · Ancho ${a} cm`;
 return `<svg viewBox="0 0 340 218" role="img" aria-label="Vista ${vista} de la bandeja abierta. ${rotulo}. Espesor ${t} cm">
  <defs><pattern id="malla-bandeja" width="10.1" height="10.1" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r=".85" fill="#c6dcd8"/></pattern></defs>
  <rect width="340" height="188" fill="url(#malla-bandeja)"/>${dibujo}
  <text x="170" y="207" text-anchor="middle" font-family="DM,sans-serif" font-weight="700" font-size="14" fill="#17433e">${rotulo}</text></svg>`;
}
function datosSensor(limite,regla){
 // Se introduce un separador a la vez. El ancho y el alto siempre caben en el modelo.
 return [limite-1,limite,limite+1,null].map(medida=>{
  const resultado=medida===null?'Revisar':(regla.incluir?medida<=regla.tope:medida<regla.tope)?'Bandeja':'Otra caja';
  const esperado=medida===null?'Revisar':medida<=limite?'Bandeja':'Otra caja';
  return {medida,resultado,esperado};
 });
}
function tallerPrototipo(){
 const v=vistaActual;
 const obj=v.bandeja||(v.bandeja={largo:12,ancho:8,alto:5,espesor:1,vista:'modelo'});
 const m=medidasPrototipo(obj);
 const regla=v.regla||(v.regla={incluir:false,tope:100,pasos:0});
 const cambiar=(fn,enfoque)=>{
  fn();
  actualizarVista();
  if(enfoque){
   const destino=document.getElementById(enfoque);
   if(destino&&!destino.disabled)destino.focus({preventScroll:true});
  }
 };
 const ajustar=(nombre,id,unidad,valor,min,max,paso,actualizar)=>{
  const boton=(incremento,signo)=>{
    const nuevo=valor+incremento,uid='pr-'+id+(incremento>0?'-mas':'-menos');
    return crearBoton(signo,()=>cambiar(()=>{actualizar(nuevo);regla.pasos=0},uid),'pr-ajuste',
      `id="${uid}" aria-label="${incremento>0?'Aumentar':'Reducir'} ${nombre.toLowerCase()}" ${nuevo<min||nuevo>max?'disabled':''}`);
  };
  return `<div class="pr-medida"><b>${nombre}</b><div>${boton(-paso,'−')}<output>${valor} ${unidad}</output>${boton(paso,'+')}</div></div>`;
 };
 const modos=selectorSegmentado([['modelo','Bandeja 3D'],['sensor','Clasificador']],v.modo,
   modo=>{v.modo=modo;actualizarVista(0,true)},'','Etapa del prototipo');
 let cuerpo='';
 if(v.modo==='modelo'){
  const vistas=selectorSegmentado([['modelo','3D'],['planta','Planta'],['frente','Frente']],obj.vista,
    vista=>cambiar(()=>{obj.vista=vista}),'pr-vistas','Vista del modelo');
  const medidas=[['Largo','largo',8,17],['Ancho','ancho',6,12],['Alto','alto',3,8],['Espesor','espesor',1,2]]
   .map(([n,id,min,max])=>ajustar(n,id,'cm',obj[id],min,max,1,z=>{obj[id]=z})).join('');
  const diferencia=m.volumen-(v.referencia?.volumen||0);
  const comparar=v.referencia?`<p class="pr-compara">Modelo anterior de ${v.referencia.volumen} cm³. ${diferencia===0?'La capacidad es igual.':`Ahora caben ${Math.abs(diferencia)} cm³ ${diferencia>0?'más':'menos'}.`}</p>`:'';
  cuerpo=`<h1 class="title">Una bandeja para la biblioteca</h1>
  <p>Cambia las medidas exteriores y el espesor uniforme de las paredes y el fondo. La bandeja está abierta.</p>
  <div class="pr-figura">${planoBandeja(obj)}</div>${vistas}
  ${obj.vista==='frente'?'<p class="fine">La línea discontinua indica el espacio interior oculto.</p>':''}
  <div class="pr-medidas">${medidas}</div>
  <div class="pr-resultado" aria-live="polite"><strong>${m.volumen} cm³ de capacidad</strong>
  <div>Interior de ${m.largo} × ${m.ancho} × ${m.alto} cm</div>${comparar}</div>
  <details class="pr-cuenta"><summary>Ver el cálculo</summary>
   <p>Largo interior = ${obj.largo} − 2 × ${obj.espesor} = ${m.largo} cm<br>Ancho interior = ${obj.ancho} − 2 × ${obj.espesor} = ${m.ancho} cm<br>Alto interior = ${obj.alto} − ${obj.espesor} = ${m.alto} cm</p>
   <p>Capacidad = ${m.largo} × ${m.ancho} × ${m.alto} = ${m.volumen} cm³. Resta dos paredes en cada dirección horizontal y solo el fondo en la vertical.</p></details>
  <div class="pr-pareja">${crearBoton('Comparar cambios',()=>cambiar(()=>{v.referencia=m}),'outline','id="pr-guardar"')}
  ${crearBoton('Probar el sensor',()=>{v.modo='sensor';actualizarVista(0,true)},'solid')}</div>
  <p class="fine">Para comparar, toma como referencia la capacidad actual y luego cambia una medida.</p>`;
 }else{
  const serie=datosSensor(m.limite,regla);
  const casos=serie.slice(0,regla.pasos);
  const errores=casos.filter(d=>d.resultado!==d.esperado).length;
  const estado=regla.pasos===0?'Ensaya el límite, un valor menor, uno mayor y la ausencia de lectura.':
   errores?`Revisa ${errores===1?'la fila marcada':'las filas marcadas'}. Comprueba el límite y si aceptas la igualdad.`:
   regla.pasos===serie.length?'Las cuatro decisiones coinciden con el criterio de la bandeja.':'Las decisiones probadas coinciden. Continúa con la siguiente lectura.';
  cuerpo=`<h1 class="title">Clasifica separadores</h1>
  <p>El sensor virtual mide el largo de un separador por turno. Debe ir a la bandeja si cabe a lo largo, incluso si encaja justo. Los demás van a otra caja.</p>
  <div class="pr-resultado"><strong>Largo útil de ${m.largo} cm</strong>${m.largo} cm × 10 = ${m.limite} mm</div>
  <h2>Programa la regla</h2><p>Si falta la medida, detén la clasificación y pide revisión. Si hay una lectura, compara el largo con el límite.</p>
  ${ajustar('Límite','tope','mm',regla.tope,30,160,10,x=>{regla.tope=x})}
  ${selectorSegmentado([['menor','Menor'],['hasta','Menor o igual']],regla.incluir?'hasta':'menor',tipo=>cambiar(()=>{regla.incluir=tipo==='hasta';regla.pasos=0}),'','Enviar a la bandeja si el largo es')}
  <p class="pr-regla">Si el largo es ${regla.incluir?'≤':'&lt;'} ${regla.tope} mm → Bandeja</p>
  <div class="pr-pareja">${crearBoton('Paso a paso',()=>cambiar(()=>{regla.pasos++},'pr-paso'),'outline',`id="pr-paso" ${regla.pasos>=serie.length?'disabled':''}`)}
  ${crearBoton('Probar todo',()=>cambiar(()=>{regla.pasos=serie.length},'pr-prueba'),'solid','id="pr-prueba"')}</div>
  <div class="pr-pruebas" aria-live="polite"><table><caption>Prueba del prototipo</caption>
  <thead><tr><th>Lectura</th><th>Destino</th><th>Esperado</th></tr></thead>
  <tbody>${serie.map(({medida,resultado,esperado},i)=>`<tr class="${i<regla.pasos&&resultado!==esperado?'pr-error':''}"><th scope="row">${medida===null?'Sin dato':medida+' mm'}</th>
  <td>${i<regla.pasos?resultado:'—'}</td><td>${i<regla.pasos?esperado:'—'}</td></tr>`).join('')}</tbody></table>
  <p>${estado}</p></div><p class="fine">Simulación con piezas de 10 mm de ancho y 5 mm de alto, alineadas con el lado largo. Cada ensayo comienza con la bandeja vacía.</p>`;
 }
 cuerpo+=crearBoton(crearIcono('rotate-ccw',17)+'Restablecer taller',()=>{delete v.bandeja;delete v.regla;delete v.referencia;actualizarVista(0,true)},'plain wide','id="pr-reinicio"');
 return {bar:barraInterior('Taller de prototipos'),body:modos+cuerpo,cls:'article pr-taller'};
}
