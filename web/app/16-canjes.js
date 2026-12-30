// El tablero mantiene el valor de cada grupo durante los canjes.
function tallerCanjes(){
 const g=Number(vistaActual.grade)||3,posiciones=g<=2?2:g===3?3:4;
 const estadoLocal=vistaActual.groups||(vistaActual.groups={mode:'make',game:{}}),modalidad=estadoLocal.mode;
 const titulos=['Unidades','Decenas','Centenas','Millares'].slice(0,posiciones).reverse();
 const nombres=['unidades','decenas','centenas','millares'].slice(0,posiciones).reverse(),abreviatura=['U','D','C','UM'].slice(0,posiciones).reverse();
 const singular=['unidad','decena','centena','unidad de millar'].slice(0,posiciones).reverse();
 const potencia=titulos.map((_,i)=>10**(posiciones-1-i));
 const total=cifras=>cifras.reduce((v,n,j)=>v+n*potencia[j],0);
 const ubicacion=n=>potencia.map(w=>Math.floor(n/w)%10);
 const partes=d=>d.map((n,i)=>n+' '+abreviatura[i]).join(' + ');
 const elegirMuestra=()=>{
   let valorNumerico,dividir=0,tomar=0;
   const posicion=(S.manip||{})[posiciones+modalidad]||0;
   const bases={
    make:[[36,80,42,97],[237,405,760,918],[3075,5602,4813,7060]],
    swap:[[52,30,76,95],[345,702,880,614],[4312,2040,7265,3500]],
    take:[[42,80,37,61],[500,425,732,604],[2000,3426,4700,5240]]};
   const restar=[[16,23,19,24],[236,183,358,327],[1136,1789,2365,3679]];
   valorNumerico=bases[modalidad][posiciones-2][posicion%4];
   if(modalidad==='take')tomar=restar[posiciones-2][posicion%4];
   if(posicion>=4){
    valorNumerico=potencia[0]+Math.floor(Math.random()*9*potencia[0]);
    if(modalidad==='take'){
     valorNumerico=valorNumerico-valorNumerico%10+Math.floor(Math.random()*6);
     tomar=Math.floor(Math.random()*Math.floor(valorNumerico/10))*10+6+Math.floor(Math.random()*4);
    }
   }
   const esperadoRespuesta=ubicacion(valorNumerico-tomar),semilla=ubicacion(valorNumerico);
   if(modalidad==='make')semilla.fill(0);
   if(modalidad==='swap'){
    dividir=mezclar(semilla.map((n,i)=>n>0&&i<posiciones-1?i:-1).filter(x=>x>=0))[0];
    esperadoRespuesta[dividir]--;esperadoRespuesta[dividir+1]+=10;
   }
   return {number:valorNumerico,take:tomar,split:dividir,seed:semilla,expected:esperadoRespuesta,initial:posicion,now:semilla.slice(),why:'',tip:'',history:[],ok:false,checks:0};
 };
 const m=estadoLocal.game[modalidad]||(estadoLocal.game[modalidad]=elegirMuestra());
 const estado=S.manip||(S.manip={});
 const equivalentes=(a,b)=>a.every((n,i)=>n===b[i]);
 const descripcion=modalidad==='make'?'Forma el número '+m.number:modalidad==='take'?m.number+' − '+m.take+' = ?':'Representa '+m.number+' de otra manera';
 const instruccion=modalidad==='make'?'Toca + o − para cambiar la cantidad en cada columna.':modalidad==='swap'?'Cambia una '+singular[m.split]+' por diez '+nombres[m.split+1]+'. El valor total debe mantenerse.':'Haz los canjes que necesites y retira '+partes(ubicacion(m.take))+' usando −. Deja menos de 10 en cada columna.';
 const devolucion=(mensajeBreve,claseRecurso='')=>{m.why=mensajeBreve;m.kind=claseRecurso};
 function aplicar(d,razon){
   if(m.ok||d.some(n=>n<0||n>19))return;
   m.history.push(m.now.slice());if(m.history.length>120)m.history.shift();
   m.now=d;devolucion(razon||'');actualizarVista();
 }
 function ajustar(j,por){
   let d=m.now.slice();
   if(por<0&&!d[j]){devolucion(modalidad==='take'&&j?'Aún no tienes '+nombres[j]+'. Usa un canje para poder quitar.':'La columna ya está vacía.');actualizarVista();return;}
   if(d[j]+por>19){devolucion('Agrupa diez '+nombres[j]+' antes de añadir más.');actualizarVista();return;}
   d[j]+=por;
   if(modalidad==='make'){
    for(let i=j;i>0&&d[i]>9;i--){d[i]-=10;d[i-1]++}
    if(d[0]>=10){devolucion('El número ya necesita otra columna. Prueba con una cifra menor.');actualizarVista();return;}
   }
   aplicar(d,modalidad==='make'&&d[j]<m.now[j]&&por>0?'Diez '+nombres[j]+' se convirtieron en una '+singular[j-1]+'.':'');
 }
 function canjear(i,sentidoActual){
   const d=m.now.slice();d[i]-=sentidoActual;d[i+1]+=10*sentidoActual;
   if(total(d)!==total(m.now))return;
   aplicar(d,'El total sigue siendo '+total(d)+'. '+(sentidoActual>0?'Cambiaste una '+singular[i]+' por diez '+nombres[i+1]:'Formaste una '+singular[i]+' con diez '+nombres[i+1])+'.');
 }
 function verificar(){
   m.checks++;
   if(equivalentes(m.expected,m.now)){
    m.ok=true;estado[posiciones+modalidad]=m.initial+1;
    const explicacionPaso=modalidad==='take'?m.number+' − '+m.take+' = '+total(m.now)+'. Al sumar '+total(m.now)+' y '+m.take+' recuperas '+m.number+'.':partes(m.now)+' = '+total(m.now)+'.';
    devolucion('¡Correcto! '+explicacionPaso,'win');guardarProgreso();
   }else{
    const vigente=total(m.now);
    let mensajeBreve='Vuelve a mirar las '+nombres[m.now.findIndex((n,i)=>m.expected[i]!==n)]+'.';
    if(modalidad==='swap')mensajeBreve='El valor se conserva. Revisa en qué columna debes desarmar un grupo.';
    if(modalidad==='take'){
     const retirados=m.number-vigente;
     mensajeBreve=retirados===m.take?'El total ya es correcto. Agrupa de diez en diez para completar el canje.':retirados>m.take?'Quitaste '+retirados+'. Deshaz un paso o vuelve a empezar.':'Ya quitaste '+retirados+'. La meta es retirar '+m.take+'.';
    }
    devolucion(mensajeBreve,'retry');
   }
   actualizarVista();
 }
 const medidores=`<div class="line block-score"><span>Reto ${m.initial+1}</span><span>${m.initial} resueltos</span></div>`;
 const paneles=m.now.map((n,i)=>{
   const puntos=Array.from({length:n},()=>'<i></i>').join('');
   return `<div class="abacus-col tone-${i}" data-val="${n}">
   <b>${titulos[i]}</b><span class="ab-n">${n}</span>
   <div class="ab-beads" aria-hidden="true">${puntos}</div>
   <small>${n} × ${potencia[i]}</small>
   <div class="ab-actions">${[1,-1].filter(sentidoActual=>modalidad==='make'||modalidad==='take'&&sentidoActual===-1).map(sentidoActual=>botonIcono(sentidoActual>0?'plus':'minus',(sentidoActual>0?'Añadir ':'Retirar ')+singular[i],()=>ajustar(i,sentidoActual),'ab-change',m.ok?'disabled':'')).join('')}</div></div>`;
 }).join('');
 const barra=modalidad==='make'?'':`<div class="change-list">${nombres.slice(0,-1).map((nombreVisible,i)=>{
  let a=abreviatura[i],b=abreviatura[i+1];
  return `<div class="change-row">${crearBoton('1 '+a+' → 10 '+b,()=>canjear(i,1),'outline',`aria-label="Cambiar una ${singular[i]} por diez ${nombres[i+1]}" ${m.ok||!m.now[i]||m.now[i+1]>9?'disabled':''}`)}
  ${crearBoton('10 '+b+' → 1 '+a,()=>canjear(i,-1),'outline',`aria-label="Agrupar diez ${nombres[i+1]} en una ${singular[i]}" ${m.ok||m.now[i+1]<10||m.now[i]>=19?'disabled':''}`)}</div>`
 }).join('')}</div>`;
 const controles=`<div class="block-done">${m.ok?crearBoton('Siguiente reto'+crearIcono('arrow-right',20),()=>{estadoLocal.game[modalidad]=elegirMuestra();actualizarVista(0,true);},'solid wide'):botonIcono('undo-2','Deshacer un movimiento',()=>{m.now=m.history.pop();devolucion('');actualizarVista()},'ab-reset',m.history.length?'':'disabled')+botonIcono('rotate-ccw','Reiniciar el reto',()=>{m.history=[];m.now=m.seed.slice();devolucion('');actualizarVista()},'ab-reset')+crearBoton('Comprobar',verificar,'solid wide')}</div>`;
 const pestanas=selectorSegmentado([['make','Construye'],['swap','Canjea'],['take','Resta']],modalidad,llave=>{estadoLocal.mode=llave;actualizarVista(0)},'reader-tabs','Actividad de valor posicional');
 const pistas=modalidad==='make'?'El primer dígito a la derecha cuenta unidades. Hacia la izquierda cada lugar vale diez veces más.':modalidad==='swap'?'Un canje modifica dos columnas. La de mayor valor pierde una ficha y la siguiente gana diez.':'Empieza por las unidades. Si no alcanzan, convierte una decena en diez unidades. Si no hay decenas, primero busca una centena para cambiar. Puedes deshacer tu último movimiento.';
 return {bar:barraInterior('Tablero de canjes',controlLectura(descripcion+'. '+instruccion)),cls:'article count-sheet',body:pestanas+medidores+`<h1 class="title">${descripcion}</h1>
  <p class="ab-brief">${instruccion}</p>
  <div class="abacus-grid" style="grid-template-columns:repeat(${posiciones},minmax(0,1fr))">${paneles}</div>
  <div class="ab-total"><span>${partes(m.now)}</span><b>${total(m.now)}</b></div>
  ${barra}<div class="ab-note ${m.kind||''}" role="status">${escapar(m.why)}</div>${controles}
  <details class="details"><summary>${crearIcono('lightbulb',19)}Una pista${crearIcono('chevron-down',18)}</summary><p>${pistas}</p><p>U = unidades, D = decenas, C = centenas, UM = unidades de millar.</p></details>`};
}

