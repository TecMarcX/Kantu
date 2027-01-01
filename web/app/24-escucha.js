// Comparación de palabras en el dispositivo. El borrador solo vive mientras se practica.
function oracionesDictado(texto){
 const candidatas=(texto||'').replace(/\s+/g,' ').match(/[^.!?…]+[.!?…]+/g)||[];
 const validas=candidatas.map(t=>t.replace(/^[^«“]*[«“]([¿¡A-ZÁÉÍÓÚÑÜ][^»”]*?)(?:[»”][^.!?…]*)?([.!?…]+)$/,'$1$2').replace(/[«»“”"]/g,'').trim().replace(/^[-—]\s*/,'')).filter(t=>{
  const n=palabrasEscrito(t).length;
  return n>=4&&n<=30&&t.length<=270&&/^[¿¡]?[A-ZÁÉÍÓÚÑÜ]/.test(t)&&/^[a-záéíóúüñ ,;:.¿?¡!…]+$/i.test(t)&&!/\b(Sr|Sra|Dr|Dra|Av|Jr|etc|Nro)\.$/.test(t)&&!/\.{2,}/.test(t);
 });
 const breves=validas.filter(t=>palabrasEscrito(t).length<=17);
 return (breves.length?breves:validas).slice(0,6);
}
function frasesDeDictado(ficha){
 if(ficha.subject!=='Inglés')return oracionesDictado(ficha.audioText);
 return (D.phrases[ficha.id]||[]).filter(t=>t.length<=270&&palabrasEscrito(t).length>0);
}
// El audio por sí solo no distingue varias grafías británicas y estadounidenses.
const grafiasIngles=new Map([
 ['colour','color'],['colours','colors'],['coloured','colored'],['favourite','favorite'],['favourites','favorites'],
 ['centre','center'],['centres','centers'],['theatre','theater'],['theatres','theaters'],
 ['metre','meter'],['metres','meters'],['kilometre','kilometer'],['kilometres','kilometers'],
 ['litre','liter'],['litres','liters'],['centimetre','centimeter'],['centimetres','centimeters'],
 ['organise','organize'],['organised','organized'],['organising','organizing'],
 ['organiser','organizer'],['organisers','organizers'],['fibre','fiber'],['fibres','fibers'],
 ['traveller','traveler'],['travellers','travelers'],
 ['recognise','recognize'],['recognised','recognized'],['programme','program'],['programmes','programs'],
 ['practise','practice'],['practises','practices'],['practised','practiced'],['practising','practicing'],
 ['travelling','traveling'],['travelled','traveled'],['neighbour','neighbor'],['neighbours','neighbors'],
 ['non-stop','nonstop'],['e-mail','email'],['e-mails','emails'],['on-line','online'],
 ['neighbourhood','neighborhood'],['catalogue','catalog'],['dialogue','dialog']
]);
const cardinalesIngles='zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split(' ');
const decenasIngles='twenty thirty forty fifty sixty seventy eighty ninety'.split(' ');
const ordinalesIngles='first second third fourth fifth sixth seventh eighth ninth tenth eleventh twelfth thirteenth fourteenth fifteenth sixteenth seventeenth eighteenth nineteenth twentieth'.split(' ');
function formaNumericaIngles(n,ordinal){
 if(ordinal){
  if(n>=1&&n<=20)return ordinalesIngles[n-1];
  if(n>20&&n<30)return 'twenty-'+ordinalesIngles[n-21];
  if(n===30)return 'thirtieth';
  if(n===31)return 'thirty-first';
 }
 if(n<20)return cardinalesIngles[n];
 return decenasIngles[Math.floor(n/10)-2]+(n%10?'-'+cardinalesIngles[n%10]:'');
}
function clavesDictado(palabras,ingles){
 return palabras.map((palabra,i)=>{
  const t=palabra.toLowerCase();
  if(!ingles)return t;
  const fecha=i>0&&/^(january|february|march|april|may|june|july|august|september|october|november|december)$/i.test(palabras[i-1]);
  const partes=/^([0-9]|[1-9][0-9])(st|nd|rd|th)?$/.exec(t);
  if(partes){
   const n=Number(partes[1]),terminacion=[11,12,13].includes(n)?'th':({1:'st',2:'nd',3:'rd'}[n%10]||'th');
   if(partes[2]&&(partes[2]!==terminacion||!fecha||n>31||n===0))return t;
   return formaNumericaIngles(n,fecha);
  }
  return grafiasIngles.get(t)||t;
 });
}
// Una cantidad puede ocupar varias palabras en el audio y una sola en el
// teclado. Se conserva la expresión original para explicar cualquier error.
const enterosIngles=new Map(Array.from({length:100},(_,n)=>[formaNumericaIngles(n,false),n]));
const decadasIngles='twenties thirties forties fifties sixties seventies eighties nineties'.split(' ');
function agruparNumerosIngles(palabras){
 const salida=[],claves=[],partes=palabras.map(t=>t.toLowerCase());
 const simples=clavesDictado(palabras,true);
 const unidad=i=>partes[i]==='a'?1:cardinalesIngles.indexOf(partes[i]);
 const cifra=i=>unidad(i)>0&&unidad(i)<10;
 for(let i=0;i<partes.length;){
  let j=i,clave=simples[i];
  const t=partes[i];
  // Los separadores de millares y las décadas se limitan a formas completas.
  if(/^[1-9]\d?,\d{3}$/.test(t))clave=t.replace(',','');
  if(/^[1-9]\d?$/.test(t)&&/^\d{3}$/.test(partes[i+1]||'')){
   clave=t+partes[++j];
  }
  if(t==='hundred'&&partes[i-1]==='the'&&/^met(?:res|ers)$/.test(partes[i+1]))clave='100';
  if(t==='nineteen'||t==='twenty'){
   const resto=enterosIngles.get(partes[i+1]),decada=decadasIngles.indexOf(partes[i+1]);
   const base=t==='nineteen'?1900:2000;
   if(resto>=10){
    clave=String(base+resto);j++;
   }else if(decada>=0){
    clave=String(base+20+10*decada)+'s';j++;
   }
  }
  const miles=t==='a'?1:enterosIngles.get(t);
  const tieneMiles=miles>0&&partes[i+1]==='thousand';
  if(tieneMiles||(cifra(i)&&partes[i+1]==='hundred')){
   let total=0;
   if(tieneMiles){
    total=1000*miles;j+=2;
   }
   if(cifra(j)&&partes[j+1]==='hundred'){
    total+=100*unidad(j);j+=2;
   }
   const siguiente=partes[j]==='and'?j+1:j;
   const resto=enterosIngles.get(partes[siguiente]);
   if(resto>0){total+=resto;j=siguiente+1}
   clave=String(total);j--;
  }
  salida.push(palabras.slice(i,j+1).join(' '));claves.push(clave);i=j+1;
 }
 return {palabras:salida,claves};
}
// Un año escrito en cifras se alinea con toda la expresión del audio.
// Conservamos los originales para que una fecha equivocada cuente como un solo error.
const cardinalesCastellano=new Map('cero uno dos tres cuatro cinco seis siete ocho nueve diez once doce trece catorce quince dieciséis diecisiete dieciocho diecinueve veinte veintiuno veintidós veintitrés veinticuatro veinticinco veintiséis veintisiete veintiocho veintinueve'.split(' ').map((t,i)=>[t,i]));
for(const [i,palabra]of 'treinta cuarenta cincuenta sesenta setenta ochenta noventa'.split(' ').entries())cardinalesCastellano.set(palabra,30+i*10);
const centenasCastellano=new Map([['ciento',100]]);
for(const [i,palabra]of 'doscientos trescientos cuatrocientos quinientos seiscientos setecientos ochocientos novecientos'.split(' ').entries()){
 centenasCastellano.set(palabra,200+i*100);
 centenasCastellano.set(palabra.slice(0,-2)+'as',200+i*100);
}
function agruparNumerosCastellano(palabras){
 const partes=clavesDictado(palabras,false),salida=[],claves=[];
 function centenas(i,compuesta=false){
  if(partes[i]==='cien')return [100,i+1];
  const c=centenasCastellano.get(partes[i])||0;
  let j=i+(c?1:0);
  const leer=(t,permitirUno)=>permitirUno&&(t==='un'||t==='una')?1:t==='veintiún'||t==='veintiuna'?21:cardinalesCastellano.get(t);
  const d=leer(partes[j],compuesta||!!c);
  if(d==null||!d&&(compuesta||c))return partes[i]==='ciento'?[0,i]:[c,j];
  j++;
  if(d>=30&&partes[j]==='y'){
   const u=leer(partes[j+1],true);
   if(u>0&&u<10)return [c+d+u,j+2];
  }
  return [c+d,j];
 }
 for(let i=0;i<partes.length;){
  let j=i+1,clave=partes[i];
  if(/^[1-9]\d{0,2}$/.test(clave)&&/^\d{3}$/.test(partes[j]))clave+=partes[j++];
  else if(!/^\d+$/.test(clave)){
   let [n,fin]=centenas(i);
   if(partes[fin]==='mil'&&(fin===i||n>1)){
    const [resto,despues]=centenas(fin+1,true);
    n=(n||1)*1000+resto;
    fin=despues;
   }
   if(fin>i){j=fin;clave=String(n)}
  }
  salida.push(palabras.slice(i,j).join(' '));claves.push(clave);i=j;
 }
 return {palabras:salida,claves};
}

function compararDictado(modelo,intento,ingles=false){
 const conCifras=!ingles&&(/[0-9]/.test(modelo)||/[0-9]/.test(intento));
 // Los teclados de Android pueden escribir apóstrofos rectos o tipográficos.
 const separar=t=>palabrasEscrito(t.normalize('NFC').replace(/[‘’ʼ＇]/gu,"'"));
 const analizar=t=>{
  const palabras=separar(conCifras?t.replace(/(^|\s)[−-](?=\d)/g,'$1menos '):t);
  if(conCifras)return agruparNumerosCastellano(palabras);
  return ingles?agruparNumerosIngles(palabras):{palabras,claves:clavesDictado(palabras,false)};
 };
 const {palabras:previsto,claves}=analizar(modelo),{palabras:escrito,claves:otras}=analizar(intento);
 const n=previsto.length,m=escrito.length;
 // Una tilde omitida cuesta menos que sustituir la palabra completa.
 // Esto evita desalinear toda la frase si también falta una palabra al comienzo.
 const base=t=>t.toLowerCase().normalize('NFD').replace(/[\u0301\u0308]/g,'');
 const originales=previsto.map(base),respuestas=escrito.map(base);
 const faltaApostrofo=(a,b)=>ingles&&a!==b&&a.replace(/'/g,'')===b.replace(/'/g,'');
 function cercanas(a,b){
  if(Math.min(a.length,b.length)<3||Math.abs(a.length-b.length)>1)return false;
  if(a.length<b.length)return cercanas(b,a);
  let p=0;
  while(p<b.length&&a[p]===b[p])p++;
  return a.slice(p+1)===b.slice(p+(a.length===b.length?1:0));
 }
 const costo=Array.from({length:n+1},(_,i)=>Array.from({length:m+1},(_,j)=>4*(i||j)));
 const coincide=(i,j)=>claves[i-1]===otras[j-1]&&(
  !conCifras||/\d/.test(previsto[i-1]+escrito[j-1])||previsto[i-1].toLowerCase()===escrito[j-1].toLowerCase());
 for(let i=1;i<=n;i++)for(let j=1;j<=m;j++){
  const a=originales[i-1],b=respuestas[j-1],cambio=coincide(i,j)?0:a===b||faltaApostrofo(a,b)?1:cercanas(a,b)?2:4;
  costo[i][j]=Math.min(costo[i-1][j]+4,costo[i][j-1]+4,costo[i-1][j-1]+cambio);
 }
 let i=n,j=m;
 const cambios=[];
 while(i||j){
  if(i&&j&&coincide(i,j)){cambios.push({tipo:'ok',original:previsto[--i],respuesta:escrito[--j]});continue}
  if(j&&costo[i][j]===4+costo[i][j-1]){cambios.push({tipo:'sobra',respuesta:escrito[--j],original:''});continue}
  if(i&&costo[i][j]===4+costo[i-1][j]){cambios.push({tipo:'falta',original:previsto[--i],respuesta:''});continue}
  const original=previsto[--i],respuesta=escrito[--j];
  cambios.push({tipo:base(original)===base(respuesta)?'tilde':faltaApostrofo(base(original),base(respuesta))?'apostrofo':'cambia',original,respuesta});
 }
 cambios.reverse();
 return {cambios,aciertos:cambios.filter(c=>c.tipo==='ok').length,total:n,igual:costo[n][m]===0};
}
function enlaceDictado(d){
 const oraciones=frasesDeDictado(d);
 if(!oraciones.length)return '';
 const previas=(S.dictados||{})[d.id]||[];
 return crearBoton(crearIcono('pencil-line',19)+'Practicar dictado'+(previas.length?' · '+previas.length+'/'+oraciones.length:''),()=>mostrar('dictado',{id:d.id,zone:'C',indice:Math.max(0,oraciones.findIndex((t,i)=>!previas.includes(i)))}),'outline wide dictar');
}
function tallerDictado(){
 const ficha=db.get(vistaActual.id),sesion=vistaActual,oraciones=frasesDeDictado(ficha);
 const ingles=ficha.subject==='Inglés',idioma=ingles?'en':'es-PE';
 const oir=()=>ingles?(vozActiva?detenerVoz():pronunciarIngles(frase)):leerEnVozAlta(frase,[ficha.dictadoLocal?.[numero]]);
 const numero=sesion.indice||0,frase=oraciones[numero];
 const completados=(S.dictados||(S.dictados={}))[ficha.id]||[];
 function ir(i){
  sesion.indice=i;sesion.muestra=false;sesion.intento='';sesion.cotejo=null;
  actualizarVista(0,true);
 }
 function corregir(){
  if(!palabrasEscrito(sesion.intento||'').length){mensajeCorto('Escribe lo que escuchaste para comparar.');$('#entrada-dictado').focus();return}
  sesion.cotejo=compararDictado(frase,sesion.intento,ingles);
  if(sesion.cotejo.igual&&!completados.includes(numero)){
   completados.push(numero);S.dictados[ficha.id]=completados;guardarProgreso();
  }
  sesion.muestra=false;actualizarVista(0,true);
 }
 const cotejo=sesion.cotejo;
 const seguir=numero+1<oraciones.length?numero+1:oraciones.findIndex((t,i)=>!completados.includes(i));
 const leyenda=c=>{
  const idiomaDeTexto=t=>`«<span lang="${idioma}">${escapar(t)}</span>»`;
  const palabras=`${idiomaDeTexto(c.respuesta)} → ${idiomaDeTexto(c.original)}`;
  if(c.tipo==='sobra')return 'Añadiste '+idiomaDeTexto(c.respuesta)+'.';
  if(c.tipo==='falta')return 'Faltó '+idiomaDeTexto(c.original)+'.';
  if(c.tipo==='apostrofo')return 'Revisa el apóstrofo. '+palabras;
  if(c.tipo==='tilde')return 'Revisa la tilde o diéresis. '+palabras;
  return (c.original.includes(' ')||c.respuesta.includes(' ')?'Revisa la cantidad. ':'Compara las dos palabras. ')+palabras;
 };
 const corregido=cotejo?`<div class="oir-cotejo" role="status">
  <h2>${cotejo.igual?'Coinciden todas las palabras':cotejo.aciertos+' de '+cotejo.total+' '+(cotejo.cambios.some(c=>c.original.includes(' '))?(cotejo.total===1?'parte':'partes'):cotejo.total===1?'palabra':'palabras')+' en su lugar'}</h2>
  ${crearBoton(crearIcono('volume-2',19)+'Escuchar audio',oir,'outline oral-player','aria-pressed="false"')}
  <p class="fine">Frase original</p><p class="oir-linea" lang="${idioma}">${escapar(frase)}</p>
  <p class="fine">Tu versión</p><p class="oir-linea" lang="${idioma}">${escapar(sesion.intento)}</p>
  ${cotejo.igual?'<p>Ahora compara las mayúsculas y los signos de puntuación.</p>':'<ul>'+cotejo.cambios.filter(c=>c.tipo!=='ok').map(c=>'<li>'+leyenda(c)+'</li>').join('')+'</ul>'}
 </div>
 ${crearBoton('Volver a intentarlo',()=>{sesion.cotejo=null;sesion.muestra=false;actualizarVista(0,true)},'outline wide')}
 ${seguir>=0&&seguir!==numero?crearBoton(crearIcono('arrow-right',18)+'Siguiente frase',()=>ir(seguir),'solid wide'):crearBoton('Volver a la lección',volver,'solid wide')}`:'';
 const escuchar=`<div class="oir-juego">
 ${esAndroid?selectorRitmo():''}
 <div class="oir-sonido"  aria-hidden="true">${[12,26,42,31,16,37,58,46,20,33,54,38,16,26,13].map(h=>'<i style="height:'+h+'px"></i>').join('')}</div>
 ${crearBoton(crearIcono('volume-2',19)+'Escuchar audio',oir,'solid oral-player','aria-pressed="false"')}
 ${sesion.muestra?`<p class="oir-linea" lang="${idioma}">${escapar(frase)}</p>`:''}
 ${crearBoton(sesion.muestra?'Ocultar frase y escribir':'Practicar con la vista',()=>{sesion.muestra=!sesion.muestra;actualizarVista()},'plain wide')}
 </div>
 ${sesion.muestra?'<p class="fine">Lee la frase, ocúltala e intenta escribirla de memoria.</p>':`<label for="entrada-dictado">Escribe lo que escuchaste</label>
 <textarea rows="3" id="entrada-dictado" lang="${idioma}" autocapitalize="off" spellcheck="false" autocorrect="off" autocomplete="off" maxlength="360" placeholder="Puedes escuchar varias veces" ${accion(e=>sesion.intento=e.target.value,'input')}>${escapar(sesion.intento||'')}</textarea>
 <p class="fine">${ingles?'Incluye los apóstrofos. Puedes escribir cantidades y años en cifras. También se aceptan fechas como July 28th y variantes como color y colour.':'Se revisan palabras y tildes. Puedes escribir años y cantidades enteras en cifras. Revisa por tu cuenta las mayúsculas y los signos.'}</p>
 ${crearBoton('Comparar mi dictado',corregir,'solid wide')}`}`;
 return {bar:barraInterior(ingles?'Dictado en inglés':'Dictado'),cls:'article oir-taller',body:`
 <h1 class="title">${escapar(ficha.title)}</h1>
 <div class="line"><b>Frase ${numero+1} de ${oraciones.length}</b>${crearEtiqueta(completados.length+' de '+oraciones.length,'circle-check')}</div>
 <div class="oir-numeros">${oraciones.map((t,i)=>crearBoton((completados.includes(i)?crearIcono('check',15):'')+(i+1),()=>ir(i),i===numero?'elegida':'',`aria-pressed="${i===numero}" aria-label="Frase ${i+1}${completados.includes(i)?', completada':''}"`)).join('')}</div>
 ${corregido||escuchar}
 <p class="fine">Solo guardamos qué frases completaste. Es una práctica libre, sin nota.</p>`};
}
