// El alumno puede explorar sin guardar sus datos personales en el dispositivo.
function enlaceDeDatos(zona,grado,ejemplo=''){
 return filaConEnlace('Taller de datos','Cambia valores y compara el promedio con la mediana','chart-scatter',()=>mostrar('datos',{zone:zona,grade:grado,ejemplo}));
}
const casosDeDatos=[
 {id:'viajes',nombre:'Viajes al colegio',unidad:'min',texto:'Minutos que duraron siete viajes al colegio.',datos:[12,14,15,18,18,21,42]},
 {id:'lectura',nombre:'Libros por estudiante',unidad:'libros',texto:'Libros retirados durante un mes en la biblioteca del aula.',datos:[3,2,0,1,0]},
 {id:'pasajes',nombre:'Pasajes en soles',unidad:'S/',texto:'Gasto diario en movilidad de diez estudiantes.',datos:[2,4,4,5,5,5,6,6,8,35]},
 {id:'espera',nombre:'Tiempos de atención',unidad:'min',texto:'Duración de seis atenciones. Prueba cambiar el último tiempo de 15 a 33.',objetivo:33,datos:[4,5,5,6,7,15]},
 {id:'temperatura',nombre:'Noches en la sierra',unidad:'°C',texto:'Temperaturas mínimas durante ocho noches consecutivas.',datos:[1,-3,1,0,-2,2,-1,-2]},
 {id:'entregas',nombre:'Entregas al campus',unidad:'min',texto:'Minutos de viaje de diez pedidos al campus.',datos:[24,11,28,24,42,16,19,22,43,26]}
];
function leerListaDeDatos(texto){
 const cadena=texto.trim().replace(/[−–]/g,'-');
 if(!cadena)return {error:'Escribe al menos dos números para empezar.'};
 if(/(^|;)\s*(;|$)/.test(cadena))return {error:'Falta un dato junto al punto y coma.'};
 const partes=cadena.split(/(?:\s*;\s*|\s+)/);
 if(partes.length<2||partes.length>30)return {error:'Usa de 2 a 30 números separados por espacios.'};
 const datos=[];
 for(let i=0;i<partes.length;i++){
  const pieza=partes[i];
  if(!/^[+-]?(?:\d{1,5}(?:[.,]\d{1,2})?|[.,]\d{1,2})$/.test(pieza)){
   return {error:'Revisa el dato '+(i+1)+'. Usa hasta cinco cifras enteras y dos decimales. Separa cada dato con un espacio.'};
  }
  datos.push(Number(pieza.replace(',','.')));
 }
 return {datos};
}
function numeroDeDatos(n,cifras=2){
 const signo=n<0?'−':'';
 const valor=Math.abs(n);
 const paso=10**cifras;
 const redondo=Math.round((valor+Number.EPSILON*Math.max(1,valor))*paso)/paso;
 return (redondo===0?'':signo)+String(redondo).replace('.',',');
}
function resumenDeDatos(datos){
 const orden=datos.slice().sort((a,b)=>a-b);
 const n=orden.length;
 const sumar=lista=>lista.reduce((a,b)=>a+Math.round(b*100),0)/100;
 const centro=lista=>{
  const mitad=Math.floor(lista.length/2);
  return lista.length%2?lista[mitad]:sumar([lista[mitad-1],lista[mitad]])/2;
 };
 const suma=sumar(orden),media=suma/n,mediana=centro(orden),minimo=orden[0],maximo=orden[n-1];
 const frecuencias=new Map();
 orden.forEach(x=>frecuencias.set(x,(frecuencias.get(x)||0)+1));
 const frecuencia=Math.max(...frecuencias.values());
 const modas=frecuencia===1?[]:Array.from(frecuencias.keys()).filter(x=>frecuencias.get(x)===frecuencia);
 const cuadrados=orden.reduce((r,x)=>r+(x-media)**2,0);
 const mitad=Math.floor(n/2);
 return {orden,n,suma,media,mediana,minimo,maximo,rango:sumar([maximo,-minimo]),modas,frecuencia,frecuencias,
  inferior:centro(orden.slice(0,mitad)),superior:centro(orden.slice(-mitad)),cuadrados,
  poblacional:Math.sqrt(cuadrados/n),muestral:Math.sqrt(cuadrados/(n-1))};
}
function textoDeDatos(datos){
 return datos.map(n=>numeroDeDatos(n)).join(' ');
}
function valorDeDatos(n,cifras=2){
 const valor=numeroDeDatos(n,cifras);
 if(Math.abs(Number(valor.replace('−','-').replace(',','.'))-n)<1e-10)return valor;
 return '≈ '+valor;
}
function puntosDeDatos(d,indice,datos,desde,hasta){
 const x=n=>18+284*(n-desde)/(hasta-desde);
 const posiciones=[],lista=datos.map((n,i)=>({n,i})).sort((a,b)=>a.n-b.n||a.i-b.i);
 // Se separan las marcas cercanas en altura sin desplazar su valor en el eje.
 const radio=d.n>18?4:5.5;
 const puntos=lista.map(({n,i})=>{
  let fila=0;const punto=x(n);
  while(posiciones[fila]!==undefined&&punto-posiciones[fila]<2*radio+1)fila++;
  posiciones[fila]=punto;
  return {punto,fila,n,i};
 });
 const base=Math.max(81,22+posiciones.length*(2*radio+1));
 const rotulo=(pos,valor,alinear)=>`<text x="${pos}" y="${base+22}" text-anchor="${alinear}" fill="currentColor" font-size="13" font-weight="600">${numeroDeDatos(valor)}</text>`;
 const descripcion='Orden de menor a mayor. '+d.orden.map(n=>numeroDeDatos(n)).join(', ')+'. Promedio '+valorDeDatos(d.media)+'. Mediana '+valorDeDatos(d.mediana,3)+'.';
 return `<svg role="img" aria-label="${escapar(descripcion)}" viewBox="0 0 320 ${base+29}" class="datos-puntos">
  <path d="M10 ${base}H310" stroke="var(--mid)" stroke-width="2"/>
  ${rotulo(10,desde,'start')+rotulo(310,hasta,'end')}
  <path d="M${x(d.media)} 5V${base+4}" stroke="var(--accent)" stroke-width="3"/>
  <path d="M${x(d.mediana)} 4V${base+4}" stroke="var(--datos-b)" stroke-width="3" stroke-dasharray="5 4"/>
  ${puntos.map(p=>`<circle cx="${p.punto}" cy="${base-12-p.fila*(2*radio+1)}" r="${radio}" stroke="var(--panel)" stroke-width="1" fill="${indice===p.i?'var(--datos-punto)':'var(--ink)'}"><title>${numeroDeDatos(p.n)}</title></circle>`).join('')}
 </svg>`;
}
function explicacionDeDatos(d,avanzado){
 const mitad=Math.floor(d.n/2),centrales=d.n%2?[mitad]:[mitad-1,mitad];
 const fila=(k,v)=>`<div><span>${k}</span><b>${v}</b></div>`;
 const ordenados=d.orden.map((n,i)=>`<span class="${centrales.includes(i)?'dato-central':''}">${numeroDeDatos(n)}</span>`).join('');
 const ordenada=d.orden.map(x=>numeroDeDatos(x)).join(' · ');
 const modo=d.modas.length?d.modas.map(n=>numeroDeDatos(n)).join(' · '):'Ningún dato se repite';
 return `<div class="datos-centro"><div><h2>Promedio</h2><b>${valorDeDatos(d.media)}</b><p>${numeroDeDatos(d.suma)} ÷ ${d.n}</p></div>
 <div><h2>Mediana</h2><b>${valorDeDatos(d.mediana,3)}</b><p>${d.n%2?'Posición '+(mitad+1):'Posiciones '+mitad+' y '+(mitad+1)}</p></div></div>
 <h2>De menor a mayor</h2><div class="datos-orden" aria-label="${ordenada}">${ordenados}</div>
 <p class="datos-paso">${d.n%2?'Hay un dato justo al centro. Esa es la mediana.':'Hay dos datos centrales. Súmalos y divide entre dos para hallar la mediana.'}</p>
 <div class="datos-resumen">${fila('Suma',numeroDeDatos(d.suma))}${fila('Rango',numeroDeDatos(d.rango))}${fila(d.modas.length>1?'Modas':'Moda',modo)}</div>
 <details class="details"><summary>${crearIcono('table-2',18)}Frecuencias${crearIcono('chevron-down',18)}</summary>
 <table class="datos-tabla"><thead><tr><th>Dato</th><th>Veces</th><th>Porcentaje</th><th>Acumulado</th></tr></thead><tbody>${(()=>{
 let acum=0;
 return Array.from(d.frecuencias).map(([n,f])=>{acum+=f;return `<tr><th scope="row">${numeroDeDatos(n)}</th><td>${f}</td><td>${valorDeDatos(100*f/d.n)} %</td><td>${acum}</td></tr>`}).join('');
 })()}</tbody></table><p class="fine">El acumulado cuenta los datos menores o iguales al de la fila. Los porcentajes se redondean a dos decimales.</p></details>
 ${avanzado?`<details class="details datos-dispersion"><summary>${crearIcono('sigma',18)}Cuartiles y dispersión${crearIcono('chevron-down',18)}</summary>
 <div class="datos-resumen">${fila('Primer cuartil',valorDeDatos(d.inferior,3))}${fila('Tercer cuartil',valorDeDatos(d.superior,3))}${fila('Rango intercuartílico',valorDeDatos(d.superior-d.inferior,3))}</div>
 <p>Se ordenan los datos y se separan las mitades. Si hay una única posición central, se deja fuera de las dos mitades. Cada cuartil se obtiene con la mediana de su mitad.</p>
 <p>Resta el promedio a cada dato y eleva cada diferencia al cuadrado. La suma de esos cuadrados da <b>${valorDeDatos(d.cuadrados,4)}</b>.</p>
 <div class="datos-resumen">${fila('Desv. poblacional',valorDeDatos(d.poblacional,4))}${fila('Desv. muestral',valorDeDatos(d.muestral,4))}</div>
 <p>Para describir toda la población divide esa suma entre ${d.n} y extrae la raíz cuadrada. Si es una muestra, divide entre ${d.n-1} y extrae la raíz. Se usan los valores sin redondear.</p></details>`:''}`;
}

function retoDeDatos(numero,avanzado,refuerzo=-1,orden=numero){
 const tipos=avanzado?8:5;
 const tipo=refuerzo>=0&&refuerzo<tipos?refuerzo:orden%tipos;
 const paso=1+Math.floor(numero/3)%5,base=Math.max(paso,3+(numero*7)%19);
 const variante=(Math.floor(numero/3)+Math.floor(numero/11)+numero)%3;
 const serie=pesos=>pesos.map(x=>base+paso*x);
 const t=n=>numeroDeDatos(n,3);
 const casos=[
  ['Préstamos por día','libros',[[-1,0,1,2,3],[1,4,3,2,0],[5,0,1,5,4]][variante]],
  ['Duración de los viajes','minutos',[[0,2,1,8,4,3],[1,5,3,2,9,3],[6,4,1,2,8,5]][variante]],
  ['Tiempo de espera','minutos',[2,4+variante,1,1,0,3]],
  ['Visitas por turno','personas',[[1,2,3,2,5,8],[4,1,8,2,4,3],[6,3,2,0,5,6]][variante]],
  ['Ahorro por semana','soles',[1,0,4,2,3]],
  ['Duración de las entregas','minutos',[0,2,1,6+variante,3,5,9]],
  ['Clientes por día','personas',[3,1,2,4,1,2,5,2]],
  ['Puntajes de práctica','puntos',[[1,2,4,3,5],[1,4,3,6,1],[3,2,4,2,4]][variante]]
 ];
 const [titulo,unidad,pesos]=casos[tipo],datos=serie(pesos),d=resumenDeDatos(datos);
 let pregunta,pista,clave,razon;
 switch(tipo){
  case 0:
   pregunta='¿Cuál es el promedio diario de libros prestados?';
   pista='Reúne los préstamos de todos los días y reparte el total por igual.';
   clave=d.media;
   razon='Se prestaron '+d.suma+' libros en '+d.n+' días. El promedio es '+d.suma+' ÷ '+d.n+' = '+t(clave)+' libros por día.';
   break;
  case 1:
   pregunta='¿Cuál es la mediana en minutos?';
   pista='Ordena los seis tiempos. Hay dos posiciones en el centro.';
   clave=d.mediana;
   razon='Al ordenar quedan '+d.orden.join(', ')+'. Los dos valores centrales son '+d.orden[2]+' y '+d.orden[3]+'. Su promedio es '+t(clave)+' minutos.';
   break;
  case 2:
   pregunta='¿Cuántos minutos separan la espera más corta de la más larga?';
   pista='El rango es la diferencia entre el mayor dato y el menor.';
   clave=d.rango;
   razon='La espera máxima fue '+d.maximo+' y la mínima '+d.minimo+'. El rango es '+d.maximo+' − '+d.minimo+' = '+t(clave)+' minutos.';
   break;
  case 3:
   pregunta='¿Qué cantidad de visitantes se repitió más veces?';
   pista='Busca el dato más frecuente. La pregunta pide el valor, no su frecuencia.';
   clave=d.modas[0];
   razon='Sin cambiar ninguna repetición, al ordenar se obtiene '+d.orden.join(', ')+'. En dos turnos hubo '+t(clave)+' personas y los demás conteos aparecen una sola vez.';
   break;
  case 4:{
   const aumento=5*(paso+variante);
   pregunta='El último ahorro sube '+aumento+' soles. ¿En cuántos soles sube el promedio de las cinco semanas?';
   pista='Solo cambia una semana. Reparte el aumento del total entre las cinco.';
   clave=aumento/d.n;
   razon='La suma pasa de '+d.suma+' a '+(d.suma+aumento)+' soles. Al dividir entre cinco, el promedio pasa de '+t(d.media)+' a '+t(d.media+clave)+'. La diferencia es '+t(clave)+' soles.';
   break;
  }
  case 5:
   pregunta='Halla el rango intercuartílico en minutos con el método de mitades, excluyendo la posición central.';
   pista='Ordena los datos y halla la mediana de cada grupo de tres. Resta el cuartil inferior del superior.';
   clave=d.superior-d.inferior;
   razon='Al ordenar los tiempos quedan '+d.orden.join(', ')+'. Aparta el cuarto. Las medianas de los dos grupos son '+d.inferior+' y '+d.superior+'. La diferencia es '+t(clave)+' minutos.';
   break;
  case 6:{
   const corte=base+(1+variante)*paso;
   pregunta='¿Qué porcentaje de días se atendió como máximo a '+corte+' clientes? Escribe el número sin el signo de porcentaje.';
   pista='Incluye los días con exactamente '+corte+' clientes y divide el conteo entre todos los días.';
   const cantidad=datos.filter(x=>x<=corte).length;
   clave=100*cantidad/d.n;
   razon='Se incluyen '+cantidad+' de los '+d.n+' días. El cálculo es '+cantidad+' ÷ '+d.n+' × 100 = '+t(clave)+' %.';
   break;
  }
  case 7:
   pregunta='Toma estos cinco puntajes como la población completa. ¿Cuál es la varianza poblacional en puntos cuadrados?';
   pista='Resta el promedio a cada puntaje, eleva las diferencias al cuadrado y promedia los cinco cuadrados.';
   clave=d.cuadrados/d.n;
   razon='La media es '+t(d.media)+'. Los cuadrados de las diferencias son '+datos.map(x=>(x-d.media)**2).join(', ')+'. La varianza poblacional es '+t(d.cuadrados)+' ÷ 5 = '+t(clave)+'.';
   break;
 }
 return {tipo,titulo,unidad,datos,pregunta,pista,clave,razon};
}
function retosDeDatos(v,avanzado){
 const grupo=v.zone==='C'?'g'+v.grade:v.zone;
 if(!S.retosDatos)S.retosDatos={};
 const progreso=S.retosDatos[grupo]||(S.retosDatos[grupo]={resueltos:0,directos:0,refuerzo:-1,siguiente:0});
 const r=retoDeDatos(progreso.resueltos,avanzado,progreso.refuerzo,progreso.siguiente);
 const turno=v.turno||(v.turno={texto:'',ayuda:!!progreso.ayuda,fallos:progreso.fallos||0,numero:progreso.resueltos,reto:r});
 const actual=turno.reto;
 function corregir(){
  if(turno.terminado)return;
  const texto=turno.texto.trim();
  if(!texto||!mismoNumero(texto,texto)){
   turno.aviso='Escribe un número o una fracción con denominador distinto de cero.';
  }else if(mismoNumero(texto,actual.clave)){
   turno.terminado=true;
   turno.aviso=turno.ayuda||turno.fallos?'Lo resolviste con apoyo.':'Acertaste en el primer intento.';
   if(turno.numero===progreso.resueltos){
    progreso.resueltos++;
    const directo=!turno.ayuda&&!turno.fallos;
    if(directo)progreso.directos++;
    // Tras un error o ayuda se propone otro ejemplo del mismo tipo una vez.
    if(progreso.refuerzo<0)progreso.siguiente++;
    progreso.refuerzo=!directo&&progreso.refuerzo<0?actual.tipo:-1;
    delete progreso.ayuda;delete progreso.fallos;guardarProgreso();
   }
  }else{
   turno.fallos++;
   progreso.fallos=turno.fallos;
   turno.aviso=turno.fallos===1?'Revisa la operación y vuelve a intentarlo.':'Vuelve a calcular. Puedes consultar el desarrollo.';
   turno.ayuda=true;progreso.ayuda=true;guardarProgreso();
  }
  actualizarVista();
  const bloque=$('#datos-respuesta');
  if(bloque)bloque.scrollIntoView({block:'nearest'});
 }
 const cifras=actual.datos.map(n=>`<span>${numeroDeDatos(n)}</span>`).join('');
 return `<section class="datos-reto">
 <div class="line"><small>Reto ${turno.numero+1}</small>${crearEtiqueta(contar(progreso.resueltos,'resuelto','resueltos'),'circle-check')}</div>
 <h1 class="title">${actual.titulo}</h1>
 <div class="datos-orden" aria-label="Valores del problema">${cifras}</div>
 <p class="fine">Datos en ${actual.unidad}</p>
 <label for="datos-entrada">${actual.pregunta}</label>
 <input id="datos-entrada" type="text" autocomplete="off" enterkeyhint="done" maxlength="40" placeholder="Tu respuesta" value="${escapar(turno.texto)}" ${turno.terminado?'readonly':''} ${accion(e=>{turno.texto=e.target.value},'input')}>
 <div role="status" id="datos-respuesta" class="${turno.terminado?'acierto':''}">${turno.aviso||''}</div>
 ${turno.terminado?`<div class="datos-razon">${actual.razon}</div>
 ${crearBoton((progreso.refuerzo>=0?'Practicar con otros datos':'Siguiente reto')+crearIcono('arrow-right',18),()=>{delete v.turno;actualizarVista(0,true)},'solid wide','data-serie="siguiente"')}`:`
 ${turno.ayuda?`<p class="datos-razon">${actual.pista}</p>`:''}
 <div class="row-buttons">${turno.ayuda?'':crearBoton(crearIcono('lightbulb',18)+'Pista',()=>{turno.ayuda=true;progreso.ayuda=true;guardarProgreso();actualizarVista()},'outline','data-serie="pista"')}
 ${crearBoton('Comprobar',corregir,'solid wide','id="datos-corregir"')}</div>
 ${turno.fallos>=2?`<details class="details"><summary>Ver el desarrollo${crearIcono('chevron-down',18)}</summary><p>${actual.razon}</p></details>`:''}`}
 <p class="fine">Resueltos al primer intento y sin pista · ${progreso.directos} de ${progreso.resueltos}</p>
 </section>`;
}

function tallerDeDatos(){
 const v=vistaActual,avanzado=v.zone!=='C'||v.grade>=7;
 const disponibles=casosDeDatos.filter(d=>avanzado||d.id!=='temperatura');
 const ejemplo=disponibles.find(d=>v.ejemplo===d.id)||disponibles[0];
 if(v.lista===undefined)v.lista=textoDeDatos(ejemplo.datos);
 const modo=v.modo||'ver';
 const selectorModo=selectorSegmentado([['ver','Explorar'],['reto','Resolver retos']],modo,m=>{v.modo=m;actualizarVista(0,true)},'datos-modos','Modo del taller');
 const bar=barraInterior('Taller de datos');
 if(modo==='reto')return {bar,cls:'article taller-datos',body:selectorModo+retosDeDatos(v,avanzado),after(){
  $('#datos-entrada').addEventListener('keydown',e=>{if(e.key==='Enter'){e.preventDefault();$('#datos-corregir')?.click()}});
 }};
 const cambiar=id=>{
  v.ejemplo=id;delete v.personal;delete v.lista;delete v.posicion;delete v.base;actualizarVista();
 };
 const campo=()=>$('#datos-lista');
 function editar(origen){
  if(origen==='texto')v.personal=true;
  $('#datos-descripcion').textContent=v.personal?'Estás explorando tu propia lista. Puedes restablecer el ejemplo al final.':ejemplo.texto+' Son datos simulados.';
  const lectura=leerListaDeDatos(v.lista);
  const aviso=$('#datos-aviso'),muestra=$('#datos-muestra');
  muestra.hidden=!!lectura.error;aviso.hidden=!lectura.error;
  aviso.textContent=lectura.error||'';
  campo().setAttribute('aria-invalid',lectura.error?'true':'false');
  if(lectura.error)return;
  const datos=lectura.datos,d=resumenDeDatos(datos);
  const eleccion=$('#datos-indice'),deslizar=$('#datos-deslizar');
  if(origen==='texto'||!v.base){v.base=datos.slice();v.posicion=datos.length-1}
  if(origen!=='deslizar'){
   const base=resumenDeDatos(v.base.concat(datos));
   const margen=Math.max(3,Math.ceil(base.rango*.3));
   const paso=v.base.concat(datos).every(n=>Number.isInteger(n))?1:.01;
   deslizar.step=String(paso);
   deslizar.min=String(Math.max(-99999.99,Math.floor(base.minimo-margen)));
   const extremo=!v.personal&&ejemplo.objetivo!=null?Math.max(ejemplo.objetivo,base.maximo):base.maximo;
   deslizar.max=String(Math.min(99999.99,Math.ceil(extremo+margen)));
   if(paso===1&&Number(deslizar.min)%1)deslizar.min='-99999';
   if(paso===1&&Number(deslizar.max)%1)deslizar.max='99999';
   deslizar.value=String(datos[v.posicion]);
   eleccion.innerHTML=datos.map((_,i)=>`<option value="${i}">Dato ${i+1}</option>`).join('');
   eleccion.value=String(v.posicion);
  }
  const valor=numeroDeDatos(datos[v.posicion]);
  $('#datos-valor').textContent=valor;
  deslizar.setAttribute('aria-valuetext',valor);
  const inicial=resumenDeDatos(v.base);
  const variacion=d.media-inicial.media,mediana=d.mediana-inicial.mediana;
  const efecto=(nombre,n)=>nombre+(Math.abs(n)<1e-10?' se mantiene':(n>0?' sube ':' baja ')+valorDeDatos(Math.abs(n),4));
  $('#datos-cambio').textContent=Math.abs(variacion)+Math.abs(mediana)>1e-10?
   efecto('El promedio',variacion)+'. '+efecto('La mediana',mediana)+'.':
   datos.every((n,i)=>n===v.base[i])?'Mueve el control para ver cuánto cambia cada medida.':'El promedio y la mediana se mantienen.';
  $('#datos-figura').innerHTML=puntosDeDatos(d,v.posicion,datos,Number(deslizar.min),Number(deslizar.max));
  $('#datos-promedio').textContent=valorDeDatos(d.media);
  $('#datos-mediana').textContent=valorDeDatos(d.mediana,3);
  const bloque=$('#datos-resumen'),abiertos=Array.from(bloque.querySelectorAll('details')).map(x=>x.open);
  bloque.innerHTML=explicacionDeDatos(d,avanzado);
  bloque.querySelectorAll('details').forEach((n,i)=>{n.open=!!abiertos[i]});
 }
 function mover(campoDeslizador){
  const actual=leerListaDeDatos(v.lista).datos;
  if(!actual)return;
  actual[v.posicion]=Number(campoDeslizador.value);
  v.lista=textoDeDatos(actual);campo().value=v.lista;editar('deslizar');
 }
 const resaltar=()=>{campo().focus();campo().select()};
 const body=`${selectorModo}
 <div class="datos-titulo"><h1 class="title">¿Qué cambia al mover un dato?</h1>
 ${selector('Ejemplo',disponibles.map(d=>[d.id,d.nombre]),ejemplo.id,cambiar,'datos-ejemplo')}
 <p id="datos-descripcion"></p></div>
 <div class="line datos-edicion"><label for="datos-lista">Lista de datos</label>
 ${crearBoton('Usar mis datos',resaltar,'plain','id="datos-propios"')}</div>
 <textarea id="datos-lista" spellcheck="false" rows="2" maxlength="350" aria-describedby="datos-indica datos-aviso" ${accion(e=>{v.lista=e.target.value;editar('texto')},'input')}>${escapar(v.lista)}</textarea>
 <p id="datos-indica" class="fine">Separa con espacios. Usa coma o punto decimal. Hasta 30 datos.</p>
 <p id="datos-aviso" class="datos-error" role="alert" hidden></p>
 <div id="datos-muestra">
 <section class="datos-grafico">
 <div class="datos-elige"><select id="datos-indice" aria-label="Elegir un dato" ${accion(e=>{v.posicion=Number(e.target.value);editar('cambio')},'change')}></select>
 <input id="datos-deslizar" type="range" aria-label="Cambiar el dato elegido" ${accion(e=>mover(e.target),'input')}>
 <output id="datos-valor" for="datos-deslizar"></output></div>
 <div id="datos-figura"></div>
 <div class="datos-leyenda"><span>Promedio <b id="datos-promedio"></b></span><span>Mediana <b id="datos-mediana"></b></span></div>
 <p id="datos-cambio" aria-live="polite"></p></section>
 <div id="datos-resumen"></div></div>
 <div class="datos-pie">${crearBoton(crearIcono('rotate-ccw',17)+'Restablecer ejemplo',()=>cambiar(ejemplo.id),'outline wide','id="datos-reiniciar"')}
 <p class="fine">La lista se usa en esta pantalla. Solo se guarda tu avance en los retos.</p></div>`;
 return {bar,cls:'article taller-datos',body,after(){editar('abrir')}};
}
