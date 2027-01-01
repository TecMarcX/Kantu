// Instituto Nacional de Salud. Tablas peruanas de composición de alimentos 2023.
// Edición digital publicada en marzo de 2025. Códigos, condiciones y unidades en las pp. 5 a 12.
const familiasINS={
 A:['Cereales y derivados','wheat'],B:['Verduras y hortalizas','carrot'],C:['Frutas y derivados','apple'],
 D:['Grasas, aceites y oleaginosas','droplet'],E:['Pescados y mariscos','fish'],F:['Carnes y derivados','beef'],
 G:['Leche y derivados','milk'],H:['Bebidas','glass-water'],J:['Huevos y derivados','egg'],
 K:['Productos azucarados','candy'],L:['Misceláneos','utensils'],Q:['Alimentos infantiles','milk'],
 T:['Leguminosas y derivados','bean'],U:['Tubérculos y raíces','sprout'],
 SE:['Entradas','salad'],SS:['Segundos','soup'],SR:['Refrescos','glass-water'],
 SB:['Bebidas de desayuno','cup-soda'],SP:['Postres','cake-slice']
};
const camposINS=[
 ['Energía','kcal'],['Energía','kJ'],['Agua','g'],['Proteínas','g'],['Grasa total','g'],
 ['Carbohidratos totales','g'],['Carbohidratos disponibles','g'],['Fibra dietaria','g'],['Cenizas','g'],
 ['Calcio','mg'],['Fósforo','mg'],['Zinc','mg'],['Hierro','mg'],['Sodio','mg'],['Potasio','mg'],
 ['β caroteno equivalente','µg'],['Vitamina A equivalente','µg'],['Tiamina','mg'],
 ['Riboflavina','mg'],['Niacina','mg'],['Vitamina C','mg'],['Ácido fólico','µg']
];
const seccionesINS=[
 ['Resumen',[3,0,12,5,4,7,9,20]],
 ['Energía y composición',[0,1,2,3,4,5,6,7,8]],
 ['Minerales',[9,10,11,12,13,14]],
 ['Vitaminas y precursores',[15,16,17,18,19,20,21]]
];
function enlaceAlimentos(zona,grado,id=''){
 return filaConEnlace('Alimentos del Perú','Compara porciones y practica con las tablas del INS','salad',()=>mostrar('alimentos',{zone:zona,grade:grado,id}));
}
let indiceINS;
function baseINS(){
 if(indiceINS)return indiceINS;
 const porClave=new Map();
 for(const [codigo,pagina,nombre,estrato,...valores] of db.get('pub_tablas25').composicion){
  const grupo=codigo.replace(/[0-9]+/g,''),clave=codigo+estrato;
  const titulo=nombre.replace(/\*+/g,'').replace(/,([^\s])/g,', $1');
  const leyenda=estrato?' · Estrato '+estrato:'';
  const buscar=normalizar([codigo,clave,titulo,leyenda,familiasINS[grupo][0]].join(' ')).replace(/-/g,' ');
  const foto=[[/^quinua\b/,'p100'],[/^arroz\b/,'p537'],[/^maiz\b/,'p090'],[/^kiwicha\b/,'p400'],
    [/^canihua\b/,'p436'],[/^frejol\b|^frijol\b/,'p405'],[/^aguaymanto\b/,'p089'],[/^olluco\b/,'p421'],
    [/^pescado anchoveta\b/,'p119'],[/^limon sutil\b/,'p449'],[/^aguaje\b/,'p122'],[/^cacao\b/,'p093'],
    [/^sacha inchi\b/,'p447'],[/^rocoto\b/,'p433'],[/^granadilla\b/,'p486']].find(([exp])=>exp.test(normalizar(titulo)));
  porClave.set(clave,{clave,codigo,pagina,grupo,titulo,estrato,leyenda,buscar,valores,marca:(nombre.match(/\*+/)||[''])[0],
   foto:!grupo.startsWith('S')&&foto?db.get(foto[1]):null});
 }
 indiceINS={porClave,filas:Array.from(porClave.values())};
 return indiceINS;
}
function paginaINS(pagina){
 abrirRecurso('pub_tablas25',{sourcePage:pagina});
}
function buscarAlimento(){
 const v=vistaActual,par=v.destino,letra='AB'[v.lado];
 const familias=[['','Todos los grupos'],...Object.entries(familiasINS).map(([id,datos])=>[id,datos[0]])];
 const imagen=d=>d.foto?`<img alt="" loading="lazy" src="${escapar(d.foto.image)}">`:crearIcono(familiasINS[d.grupo][1],22);
 const fila=d=>crearBoton(`<span class="ins-foto">${imagen(d)}</span><span class="grow"><b>${escapar(d.titulo)}</b><small>${d.codigo}${d.leyenda} · Pág. ${d.pagina}</small></span>${crearIcono(par.claves[v.lado]===d.clave?'check':'chevron-right',18)}`,()=>{
  par.claves[v.lado]=d.clave;
  volver();
 },'list-row ins-alimento');
 return {bar:barraInterior('Elegir alimento '+letra),cls:'article ins-buscar',body:
  campoBusqueda('Nombre o código del INS','query',cambiarFiltro,true)+
  selector('Grupo',familias,v.grupo||'',g=>{v.grupo=g;v.take=25;actualizarLista()},'ins-grupo')+
  zonaFiltrada(()=>{
   const terminos=normalizar(v.query).replace(/^([a-z]{1,2}) (\d+)$/,'$1$2').replace(/-/g,' ').split(' ').filter(Boolean);
   const candidatos=baseINS().filas.filter(d=>(!v.grupo||d.grupo===v.grupo)&&terminos.every(k=>d.buscar.includes(k)));
   if(terminos.length===1&&/^[a-z]{1,2}\d+$/.test(terminos[0])){
    const buscado=terminos[0].toUpperCase();
    candidatos.sort((a,b)=>Number(b.codigo===buscado)-Number(a.codigo===buscado));
   }
   return encabezado(contar(candidatos.length,'registro'))+
    (candidatos.some(d=>d.estrato)?`<p class="fine">En las preparaciones, cada letra identifica un estrato de la muestra de Lima Metropolitana y Callao.</p>`:'')+
    paginar(candidatos,fila,'lines',25);
  })};
}
function masaINS(s){
 const texto=String(s).trim();
 if(!/^(?:\d{1,4}(?:[.,]\d)?|[.,]\d)$/.test(texto))return null;
 const masa=Number(texto.replace(',','.'));
 return masa>0&&masa<=5000?masa:null;
}
function valorINS(numero){
 if(numero==null)return 'Sin dato';
 return numero.toFixed(5).replace(/\.?0+$/,'').replace('.',',');
}
function porcionINS(cifra,masa){
 if(cifra==null||masa==null)return null;
 // Centésimas de la tabla por décimas de gramo, dividido entre 100 g de referencia.
 return Math.round(cifra*100)*Math.round(masa*10)/100000;
}
function notaINS(d){
 if(d.grupo.startsWith('S')){
  return d.marca?'El asterisco identifica una preparación analizada en laboratorio.':'Esta preparación pertenece al estudio de menús de Lima Metropolitana y Callao. Cada estrato agrupa establecimientos de la muestra. Las recetas pueden variar.';
 }
 if(!d.marca)return '';
 const fuentes=['','la tabla INCAP 2012','la tabla boliviana de 2005','la tabla uruguaya','la FAO'];
 return 'El INS señala con '+d.marca+' que el dato proviene de '+fuentes[d.marca.length]+'.';
}
function pasoINS(d,campo,masa){
 const n=d.valores[campo],unidad=camposINS[campo][1],v=valorINS;
 if(n==null)return 'La tabla usa una viñeta (•) para este valor. Falta información para calcularlo.';
 return `${v(n)} ${unidad} × (${v(masa)} g ÷ 100 g) = <strong>${v(porcionINS(n,masa))} ${unidad}</strong>`;
}
function detalleINS(dos,gramos,campo){
 const [nombre,unidad]=camposINS[campo],cifras=dos.map((d,i)=>porcionINS(d.valores[campo],gramos[i]));
 const diferencia=Math.abs(cifras[0]-cifras[1]);
 const mensaje=cifras.includes(null)?'No se puede calcular la diferencia porque falta al menos un dato.':
  diferencia===0?'Las dos cantidades son iguales para estas porciones.':
  `La porción ${cifras[0]>cifras[1]?'A':'B'} tiene ${valorINS(diferencia)} ${unidad} más. La diferencia se obtiene restando el menor valor del mayor.`;
 dialogo(nombre,`<p class="ins-explica">Multiplica el valor de la tabla por la fracción de 100 g que representa la porción.</p>`+
  dos.map((d,i)=>`<section class="ins-operacion"><b>${'AB'[i]} · ${escapar(d.titulo+d.leyenda)}</b>
  <p>${pasoINS(d,campo,gramos[i])}</p>
  ${crearBoton('Ver '+d.codigo+' en la pág. '+d.pagina+crearIcono('arrow-right',16),()=>paginaINS(d.pagina),'plain')}</section>`).join('')+
  aviso(mensaje,'scale')+
  (campo===7||campo===6||campo===5?'<p class="fine">La fibra forma parte de los carbohidratos totales. Sumarlos otra vez contaría una parte dos veces.</p>':'')+
  (campo===0||campo===1?'<p class="fine">kJ y kcal expresan la misma energía en dos unidades distintas. La tabla publica cada una con su propio redondeo.</p>':'')+
  (campo===15&&dos.some(d=>d.grupo.startsWith('S'))?'<p class="fine">El cuadro de preparaciones omite la columna de β caroteno.</p>':''),'ins-calculo');
}
function compararINS(v,dos){
 const gramos=v.gramos.map(masaINS);
 if(gramos.includes(null))return aviso('Escribe entre 0,1 y 5 000 gramos por porción. Puedes usar una cifra decimal.','info','ins-error');
 const nombres=dos.map(d=>escapar((d.titulo.length>42?d.codigo:d.titulo)+d.leyenda));
 const filas=seccionesINS[v.lista][1].map(indice=>{
  const [nombre,unidad]=camposINS[indice];
  const cantidades=dos.map((d,i)=>porcionINS(d.valores[indice],gramos[i]));
  const maximo=Math.max(...cantidades);
  const linea=(n,i)=>{
   const porcentaje=maximo>0&&n?100*n/maximo:0;
   return `<span class="ins-linea ins-${i}"><span class="ins-id">${'AB'[i]}</span>
    <span class="ins-regla ${n==null?'ins-falta':''}"><i style="width:${porcentaje}%"></i></span>
    <span class="ins-valor">${n==null?'Sin dato':valorINS(n)+' '+unidad}</span></span>`;
  };
  return crearBoton(`<span class="line"><b>${nombre}</b>${crearIcono('chevron-right',16,'dim')}</span>${cantidades.map(linea).join('')}`,
   ()=>detalleINS(dos,gramos,indice),'ins-fila',`aria-label="${nombre}. ${cantidades.map((n,i)=>'AB'[i]+' '+valorINS(n)+(n==null?'':' '+unidad)).join('. ')}. Ver cálculo" data-columna="${indice}"`);
 }).join('');
 return `<div class="ins-par" aria-label="Porciones en la comparación">${dos.map((d,i)=>`<span class="ins-${i}"><b class="ins-id">${'AB'[i]}</b> ${valorINS(gramos[i])} g · ${nombres[i]}</span>`).join('')}</div>
  <div class="ins-filas">${filas}</div>`;
}
function editarPorcionesINS(v,dos){
 const poner=()=>{
  $('#ins-grafico').innerHTML=compararINS(v,dos);
  for(let i=0;i<2;i++){
   const el=$('#ins-masa'+i);
   el.setAttribute('aria-invalid',String(masaINS(v.gramos[i])==null));
  }
 };
 const tarjeta=(d,i)=>{
  const icono=familiasINS[d.grupo][1];
  const letra='AB'[i],cambio=()=>mostrar('buscarAlimento',{destino:v,lado:i,zone:v.zone});
  return `<section class="ins-tarjeta ins-${i}">
   ${crearBoton(`<span class="ins-foto">${d.foto?`<img src="${d.foto.image}" alt="">`:crearIcono(icono,27)}<span class="ins-id">${letra}</span></span>
   <strong>${escapar(d.titulo)}</strong><small>${d.codigo}${d.leyenda}</small>
   <span class="ins-editar">${crearIcono('search',15)}Cambiar</span>`,cambio,'ins-elige',`aria-label="Cambiar alimento ${letra}, ${escapar(d.titulo+d.leyenda)}"`)}
   <label for="ins-masa${i}">Porción en gramos</label>
   <div class="ins-peso"><input id="ins-masa${i}" type="text" inputmode="decimal" enterkeyhint="done" maxlength="6" autocomplete="off" value="${escapar(v.gramos[i])}" aria-label="Gramos de ${letra}" ${accion(e=>{v.gramos[i]=e.target.value;poner()},'input')}><span>g</span></div>
  </section>`;
 };
 const nota=dos.map((d,i)=>notaINS(d)?`<p><b>${'AB'[i]} ·</b> ${escapar(notaINS(d))}</p>`:'').join('');
 const fuentes=dos.map((d,i)=>filaConEnlace(`${'AB'[i]} · ${d.titulo}`,`${d.codigo}${d.leyenda} · Página ${d.pagina}`,'book-open',()=>paginaINS(d.pagina))).join('');
 const imagenes=sinRepetidos(dos.map(d=>d.foto).filter(Boolean));
 const ejemplos=[['Quinua y frejol','A53','T16'],['Dos tipos de quinua','A51','A52'],['Anchoveta y jurel','E18','E50'],['Dos aguaditos','SE1A','SE1C'],['Cañihua y kiwicha','A8','A1']];
 return `<div class="ins-tarjetas${dos.some(d=>d.titulo.length>34)?' ins-largas':''}">${dos.map(tarjeta).join('')}</div>
  <div class="ins-atajos"><span>Ambas porciones</span><div>${[50,100,150,200].map(n=>crearBoton(n+' g',()=>{v.gramos=[String(n),String(n)];actualizarVista()},'chip','aria-label="Ambas porciones de '+n+' gramos"')).join('')}</div></div>
  <div class="ins-tipo">${selector('Qué comparar',seccionesINS.map(([nombre],i)=>[String(i),nombre]),String(v.lista),n=>{v.lista=Number(n);poner()},'ins-lista')}</div>
  <p class="fine ins-toca">Cada par parte de cero y usa su propia escala. Toca una fila para ver el cálculo.</p>
  <div id="ins-grafico">${compararINS(v,dos)}</div>
  <div class="ins-notas">
  <p><b>Cómo leer la tabla.</b> Un cero puede indicar ausencia o una cantidad por debajo del límite de detección. “Sin dato” indica que el INS no publicó un valor. La cantidad calculada conserva las cifras de la operación.</p>
  ${nota}</div>
  ${encabezado('Comprueba la fuente')}<div class="lines">${fuentes}${filaConEnlace('Claves para interpretar la tabla','INS · Página 12','info',()=>paginaINS(12))}
  ${imagenes.map(f=>filaConEnlace(f.title,'Atlas escolar · Imagen de referencia','image',()=>abrirRecurso(f.id))).join('')}</div>
  ${encabezado('Otras comparaciones')}<div class="lines">${ejemplos.map(([titulo,a,b])=>filaConEnlace(titulo,'100 g de cada alimento','scale',()=>{
    v.claves=[a,b];v.gramos=['100','100'];v.lista=0;actualizarVista(0,true);
   })).join('')}</div>`;
}
function alimentosDelPeru(){
 const v=vistaActual,modo=v.modo||'explorar';
 if(!v.claves){
  const pares={u094:['A53','A54'],g10efs13:['A53','A54'],g10efs14:['T58','A53'],
   u525:['A53','A54'],u526:['A1','A10'],u527:['E18','E50'],u528:['A2','G13'],
   u529:['A53','T58'],u530:['C40','E50'],u531:['SE1A','SE1C'],u535:['C9','C40']};
  v.claves=pares[v.id]||['A53','T16'];
  v.gramos=({u526:['40','30'],u529:['150','100'],u530:['200','100'],u535:['12,5','200']})[v.id]||['100','100'];
  v.lista=({u525:1,u526:1,u530:3,u535:3})[v.id]||0;
 }
 const dos=v.claves.map(k=>baseINS().porClave.get(k));
 const contenido=modo==='explorar'?editarPorcionesINS(v,dos):retosAlimentos(v);
 const controles=selectorSegmentado([['explorar','Comparar'],['retos','Resolver retos']],modo,m=>{v.modo=m;actualizarVista(0,true)},'datos-modos','Actividad con las tablas');
 return {bar:barraInterior('Alimentos del Perú'),cls:'article ins',body:controles+contenido+
  `<footer class="ins-pie"><b>Instituto Nacional de Salud</b>
   <p>Tablas peruanas de composición de alimentos 2023. 11.ª edición digital, marzo de 2025. La base de cálculo es 100 g de parte comestible en el estado indicado.</p>
   <p>Las porciones sirven para practicar. Cada preparación puede variar y los valores no constituyen una recomendación de consumo.</p></footer>`};
}
// Cada caso conserva el código y la página originales. La secuencia propone
// otro caso del mismo tipo cuando hubo ayuda o un intento incorrecto.
const paresRetoINS=[
 ['A53','T58'],['A1','A8'],['E18','E50'],['A51','A52'],['T16','T53'],
 ['U35','U37'],['A2','A53'],['C55','C40'],['U17','U18'],['C9','C40'],
 ['F74','E18'],['B20','B3']
];
function casoINS(indice,avanzado,refuerzo=-1){
 const n=avanzado?6:4,v=valorINS;
 const tipo=refuerzo>=0?refuerzo:indice%n;
 const par=(Math.floor(indice/n)+tipo*5+(refuerzo>=0?7:0))%paresRetoINS.length;
 const [a,b]=paresRetoINS[par].map(k=>baseINS().porClave.get(k));
 const vuelta=Math.floor(indice/(n*paresRetoINS.length));
 const pesos=avanzado?[150,125,75,200,50,225,120,80]:[200,50,300,150];
 const i=(vuelta+par+tipo)%pesos.length;
 const x=pesos[i],y=pesos[(i+3)%pesos.length];
 const campo=tipo===3?9:tipo===5?12:([3,0,9,2,4,12][(par+vuelta)% (avanzado?6:3)]);
 const [nombre,unidad]=camposINS[campo];
 const u=nombre.toLowerCase(),m=a.valores[campo],k=b.valores[campo];
 const pa=porcionINS(m,x),pb=porcionINS(k,y);
 const valorA=`${v(m)} ${unidad}`,valorB=`${v(k)} ${unidad}`;
 let ambos=false,titulo,pregunta,clave,pista,razon,esperado=unidad;
 switch(tipo){
  case 0:
   titulo='De la tabla a la porción';
   pregunta=`¿Qué cantidad de ${u} corresponde a ${x} g del alimento A?`;
   pista=`Busca cuántas veces cabe la base de 100 g en ${x} g. Multiplica ese factor por ${valorA}.`;
   clave=pa;
   razon=`Para ${x} g, multiplica el dato por ${v(x/100)}. ${pasoINS(a,campo,x)}.`;
   break;
  case 1:
   titulo='Diferencia en la misma cantidad';
   ambos=true;
   pregunta=`Para 100 g de cada alimento, ¿cuánto separa los dos valores de ${u}? Resta el menor del mayor.`;
   pista='Ambas cifras están expresadas sobre la misma masa. Resta el menor valor del mayor.';
   clave=Math.abs(m-k);
   razon=`Las dos filas corresponden a 100 g. Al restar ${v(Math.max(m,k))} − ${v(Math.min(m,k))} se obtiene <strong>${v(clave)} ${unidad}</strong>.`;
   break;
  case 2:
   titulo='Dos cantidades distintas';
   ambos=true;
   pregunta=`Una muestra reúne ${x} g de A y ${y} g de B. ¿Cuánto suman los valores de ${u} de las dos porciones?`;
   pista='Multiplica cada valor por sus gramos y divide entre 100. Suma los resultados en la misma unidad.';
   clave=pa+pb;
   razon=`A aporta ${valorA} × ${v(x/100)} = ${v(pa)} ${unidad}. B aporta ${valorB} × ${v(y/100)} = ${v(pb)} ${unidad}. Al sumar se obtienen <strong>${v(clave)} ${unidad}</strong>.`;
   break;
  case 3:{
   titulo='De miligramos a gramos';
   esperado='g';
   pregunta=`Convierte a gramos la cantidad de calcio que figura para 100 g del alimento A.`;
   pista='En un gramo hay 1 000 miligramos. La cantidad expresada en gramos debe ser menor.';
   clave=m/1000;
   razon=`Divide entre 1 000 para convertir miligramos en gramos. ${valorA} ÷ 1 000 mg/g = <strong>${v(clave)} g</strong>.`;
   break;
  }
  case 4:
   titulo='Recupera la masa de la muestra';
   esperado='g';
   pregunta=`La muestra de A aporta ${v(pa)} ${unidad} de ${u}. ¿Cuántos gramos de alimento se pesaron?`;
   pista='Divide la cantidad de la muestra entre el dato de la tabla. El resultado indica cuántas veces necesitas 100 g.';
   clave=x;
   razon=`El factor es ${v(pa)} ÷ ${v(m)} = ${v(x/100)}. Aplica esa razón a la masa de referencia de 100 g. Se pesaron <strong>${x} g</strong>.`;
   break;
  case 5:
   titulo='Hierro por cada 100 gramos de mezcla';
   ambos=true;
   pregunta=`Se pesan 100 g de A y 300 g de B sin cambiar el estado de los alimentos. Si se distribuye todo de manera uniforme, ¿cuántos miligramos de hierro hay en 100 g de la mezcla?`;
   pista='Suma una vez el aporte de A y tres veces el de B. La masa final de 400 g contiene cuatro porciones iguales.';
   clave=(m+3*k)/4;
   razon=`La mezcla de 400 g contiene ${valorA} + 3 × ${valorB} = ${v(m+3*k)} mg. Cada porción de 100 g contiene la cuarta parte. El resultado es <strong>${v(clave)} mg</strong>.`;
   break;
 }
 return {tipo,filas:ambos?[a,b]:[a],campo,titulo,pregunta,pista,razon,clave:v(clave),unidad:esperado,masas:[x,y]};
}
function retosAlimentos(v){
 const avanzado=v.zone!=='C'||v.grade>=7,grupo=v.zone==='C'?'g'+v.grade:v.zone;
 if(!S.retosINS)S.retosINS={};
 const registro=S.retosINS[grupo]||(S.retosINS[grupo]={resueltos:0,directos:0,refuerzo:-1,orden:0});
 if(!v.turnoINS){
  v.turnoINS={reto:casoINS(registro.orden,avanzado,registro.refuerzo),numero:registro.resueltos,apoyo:!!registro.apoyo,
   respuesta:'',aviso:'',fallos:registro.fallos||0,refuerzo:registro.refuerzo>=0};
 }
 const turno=v.turnoINS,r=turno.reto;
 const [nombre,unidad]=camposINS[r.campo];
 function corregir(){
  if(turno.fin)return;
  const texto=turno.respuesta.trim();
  if(!texto||!mismoNumero(texto,texto)){
   turno.aviso='Escribe solo el valor. Puedes usar coma, punto decimal o una fracción.';
  }else if(mismoNumero(texto,r.clave)){
   turno.fin=true;
   turno.aviso=turno.apoyo?'Lo resolviste con apoyo.':'Acertaste al primer intento.';
   if(turno.numero===registro.resueltos){
    registro.resueltos++;
    if(!turno.apoyo)registro.directos++;
    if(!turno.refuerzo)registro.orden++;
    registro.refuerzo=turno.apoyo&&!turno.refuerzo?r.tipo:-1;
    delete registro.apoyo;delete registro.fallos;
    guardarProgreso();
   }
  }else{
   turno.fallos++;turno.apoyo=true;
   turno.aviso='Revisa la unidad y la operación. Vuelve a intentarlo.';
   registro.apoyo=true;registro.fallos=turno.fallos;guardarProgreso();
  }
  actualizarVista();
  $('#ins-respuesta').scrollIntoView({block:'nearest'});
 }
 const valores=r.filas.map((d,i)=>`<div class="ins-dato ins-${i}">
   <span class="ins-id">${'AB'[i]}</span>
   <span class="grow">${escapar(d.titulo)}<small>${d.codigo} · Pág. ${d.pagina}</small></span>
   <strong>${valorINS(d.valores[r.campo])} ${unidad}</strong></div>`).join('');
 const decir=()=>{turno.apoyo=true;registro.apoyo=true;guardarProgreso();actualizarVista()};
 const comparar=()=>{
  v.claves=r.filas.map(d=>d.clave);
  if(v.claves.length===1)v.claves.push(v.claves[0]==='A53'?'T58':'A53');
  v.gramos=['100','100'];v.lista=seccionesINS.findIndex(a=>a[1].includes(r.campo));
  v.modo='explorar';actualizarVista(0,true);
 };
 return `<section class="datos-reto ins-reto">
  <div class="line"><small>${turno.refuerzo?'Refuerzo':'Reto'} ${turno.numero+1}</small>
   ${crearEtiqueta(contar(registro.resueltos,'resuelto','resueltos'),'circle-check')}</div>
  <h1 class="title">${r.titulo}</h1>
  <div class="ins-datos"><b>${nombre} por 100 g</b>${valores}</div>
  <label for="ins-entrada">${r.pregunta}</label>
  <div class="ins-peso"><input id="ins-entrada" type="text" inputmode="decimal" enterkeyhint="done" maxlength="40" autocomplete="off"
    placeholder="Tu respuesta" value="${escapar(turno.respuesta)}" ${turno.fin?'readonly':''} ${accion(e=>{turno.respuesta=e.target.value},'input')}><span>${r.unidad}</span></div>
  <div role="status" id="ins-respuesta" class="${turno.fin?'ins-acierto':''}">${turno.aviso}</div>
  ${turno.fin?`<div class="datos-razon">${r.razon}</div>
    ${crearBoton((registro.refuerzo>=0?'Practicar con otros datos':'Siguiente reto')+crearIcono('arrow-right',17),()=>{delete v.turnoINS;actualizarVista(0,true)},'solid wide','id="ins-siguiente"')}
    ${crearBoton('Explorar estas filas',comparar,'plain wide')}`:
   `${turno.apoyo?`<p class="datos-razon">${r.pista}</p>`:''}
   <div class="row-buttons">${turno.apoyo?'':crearBoton(crearIcono('lightbulb',18)+'Pista',decir,'outline','id="ins-pista"')}
   ${crearBoton('Comprobar',corregir,'solid wide','id="ins-corregir"')}</div>
   ${turno.fallos>=2?`<details class="details"><summary>Ver el desarrollo${crearIcono('chevron-down',18)}</summary><p>${r.razon}</p></details>`:''}`}
  <p class="fine">Al primer intento y sin pista · ${registro.directos} de ${registro.resueltos}</p>
  ${r.filas.map(d=>filaConEnlace(d.titulo,'Comprobar '+d.codigo+' · Página '+d.pagina,'book-open',()=>paginaINS(d.pagina))).join('')}
 </section>`;
}
