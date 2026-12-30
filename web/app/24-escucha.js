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
function compararDictado(modelo,intento){
 const previsto=palabrasEscrito(modelo.normalize('NFC')),escrito=palabrasEscrito(intento.normalize('NFC'));
 const n=previsto.length,m=escrito.length;
 // Una tilde omitida cuesta menos que sustituir la palabra completa.
 // Esto evita desalinear toda la frase si también falta una palabra al comienzo.
 const base=t=>t.toLowerCase().normalize('NFD').replace(/[\u0301\u0308]/g,'');
 const originales=previsto.map(base),respuestas=escrito.map(base);
 function cercanas(a,b){
  if(Math.min(a.length,b.length)<3||Math.abs(a.length-b.length)>1)return false;
  if(a.length<b.length)return cercanas(b,a);
  let p=0;
  while(p<b.length&&a[p]===b[p])p++;
  return a.slice(p+1)===b.slice(p+(a.length===b.length?1:0));
 }
 const costo=Array.from({length:n+1},(_,i)=>Array.from({length:m+1},(_,j)=>4*(i||j)));
 const coincide=(i,j)=>previsto[i-1].toLowerCase()===escrito[j-1].toLowerCase();
 for(let i=1;i<=n;i++)for(let j=1;j<=m;j++){
  const a=originales[i-1],b=respuestas[j-1],cambio=coincide(i,j)?0:a===b?1:cercanas(a,b)?2:4;
  costo[i][j]=Math.min(costo[i-1][j]+4,costo[i][j-1]+4,costo[i-1][j-1]+cambio);
 }
 let i=n,j=m;
 const cambios=[];
 while(i||j){
  if(i&&j&&coincide(i,j)){cambios.push({tipo:'ok',original:previsto[--i],respuesta:escrito[--j]});continue}
  if(j&&costo[i][j]===4+costo[i][j-1]){cambios.push({tipo:'sobra',respuesta:escrito[--j],original:''});continue}
  if(i&&costo[i][j]===4+costo[i-1][j]){cambios.push({tipo:'falta',original:previsto[--i],respuesta:''});continue}
  const original=previsto[--i],respuesta=escrito[--j];
  cambios.push({tipo:base(original)===base(respuesta)?'tilde':'cambia',original,respuesta});
 }
 cambios.reverse();
 return {cambios,aciertos:cambios.filter(c=>c.tipo==='ok').length,total:n,igual:costo[n][m]===0};
}
function enlaceDictado(d){
 const oraciones=oracionesDictado(d.audioText);
 if(!oraciones.length)return '';
 const previas=(S.dictados||{})[d.id]||[];
 return crearBoton(crearIcono('pencil-line',19)+'Practicar dictado'+(previas.length?' · '+previas.length+'/'+oraciones.length:''),()=>mostrar('dictado',{id:d.id,zone:'C',indice:Math.max(0,oraciones.findIndex((t,i)=>!previas.includes(i)))}),'outline wide dictar');
}
function tallerDictado(){
 const ficha=db.get(vistaActual.id),sesion=vistaActual,oraciones=oracionesDictado(ficha.audioText);
 const numero=sesion.indice||0,frase=oraciones[numero];
 const completados=(S.dictados||(S.dictados={}))[ficha.id]||[];
 function ir(i){
  sesion.indice=i;sesion.muestra=false;sesion.intento='';sesion.cotejo=null;
  actualizarVista(0,true);
 }
 function corregir(){
  if(!palabrasEscrito(sesion.intento||'').length){mensajeCorto('Escribe lo que escuchaste para comparar.');$('#entrada-dictado').focus();return}
  sesion.cotejo=compararDictado(frase,sesion.intento);
  if(sesion.cotejo.igual&&!completados.includes(numero)){
   completados.push(numero);S.dictados[ficha.id]=completados;guardarProgreso();
  }
  sesion.muestra=false;actualizarVista(0,true);
 }
 const cotejo=sesion.cotejo;
 const seguir=numero+1<oraciones.length?numero+1:oraciones.findIndex((t,i)=>!completados.includes(i));
 const leyenda=c=>{
  const palabras=`«${escapar(c.respuesta)}» → «${escapar(c.original)}»`;
  if(c.tipo==='sobra')return 'Añadiste «'+escapar(c.respuesta)+'».';
  if(c.tipo==='falta')return 'Faltó «'+escapar(c.original)+'».';
  if(c.tipo==='tilde')return 'Revisa la tilde o diéresis. '+palabras;
  return 'Compara las dos palabras. '+palabras;
 };
 const corregido=cotejo?`<div class="oir-cotejo" role="status">
  <h2>${cotejo.igual?'Coinciden todas las palabras':cotejo.aciertos+' de '+cotejo.total+' palabras en su lugar'}</h2>
  <p class="fine">Frase original</p><p class="oir-linea">${escapar(frase)}</p>
  <p class="fine">Tu versión</p><p class="oir-linea">${escapar(sesion.intento)}</p>
  ${cotejo.igual?'<p>Ahora compara las mayúsculas y los signos de puntuación.</p>':'<ul>'+cotejo.cambios.filter(c=>c.tipo!=='ok').map(c=>'<li>'+leyenda(c)+'</li>').join('')+'</ul>'}
 </div>
 ${crearBoton('Volver a intentarlo',()=>{sesion.cotejo=null;sesion.muestra=false;actualizarVista(0,true)},'outline wide')}
 ${seguir>=0&&seguir!==numero?crearBoton(crearIcono('arrow-right',18)+'Siguiente frase',()=>ir(seguir),'solid wide'):crearBoton('Volver a la lección',volver,'solid wide')}`:'';
 const escuchar=`<div class="oir-juego">
 ${esAndroid?selectorRitmo():''}
 <div class="oir-sonido"  aria-hidden="true">${[12,26,42,31,16,37,58,46,20,33,54,38,16,26,13].map(h=>'<i style="height:'+h+'px"></i>').join('')}</div>
 ${crearBoton(crearIcono('volume-2',19)+'Escuchar audio',()=>leerEnVozAlta(frase),'solid oral-player','aria-pressed="false"')}
 ${sesion.muestra?`<p class="oir-linea">${escapar(frase)}</p>`:''}
 ${crearBoton(sesion.muestra?'Ocultar frase y escribir':'Practicar con la vista',()=>{sesion.muestra=!sesion.muestra;actualizarVista()},'plain wide')}
 </div>
 ${sesion.muestra?'<p class="fine">Lee la frase, ocúltala e intenta escribirla de memoria.</p>':`<label for="entrada-dictado">Escribe lo que escuchaste</label>
 <textarea rows="3" id="entrada-dictado" spellcheck="false" autocorrect="off" autocomplete="off" maxlength="360" placeholder="Puedes escuchar varias veces" ${accion(e=>sesion.intento=e.target.value,'input')}>${escapar(sesion.intento||'')}</textarea>
 <p class="fine">Se revisan palabras y tildes. Las mayúsculas y los signos quedan a tu cargo. Puedes usar la vista si no tienes voz en español.</p>
 ${crearBoton('Comparar mi dictado',corregir,'solid wide')}`}`;
 return {bar:barraInterior('Dictado'),cls:'article oir-taller',body:`
 <h1 class="title">${escapar(ficha.title)}</h1>
 <div class="line"><b>Frase ${numero+1} de ${oraciones.length}</b>${crearEtiqueta(completados.length+' de '+oraciones.length,'circle-check')}</div>
 <div class="oir-numeros">${oraciones.map((t,i)=>crearBoton((completados.includes(i)?crearIcono('check',15):'')+(i+1),()=>ir(i),i===numero?'elegida':'',`aria-pressed="${i===numero}" aria-label="Frase ${i+1}${completados.includes(i)?', completada':''}"`)).join('')}</div>
 ${corregido||escuchar}
 <p class="fine">Solo guardamos qué frases completaste. Es una práctica libre, sin nota.</p>`};
}
