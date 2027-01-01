// Graficador local. Las fórmulas se construyen solo con los parámetros de la actividad.
const familiasCurva={
 recta:{rotulo:'Recta',nombre:'Función afín',a:1,k:1,h:0,x:2,b:2},
 parabola:{rotulo:'Parábola',nombre:'Función cuadrática',a:1,h:1,k:-2,x:2,b:2},
 potencia:{rotulo:'Exponencial',nombre:'Función exponencial',a:1,h:0,k:-1,x:2,b:2},
 reciproca:{rotulo:'Hipérbola',nombre:'Función recíproca trasladada',a:3,h:0,k:0,x:2,b:2}
};
function curvaInicial(familia){
 const {a,h,k,x,b}=familiasCurva[familia];return {familia,a,h,k,x,b};
}
function enlaceCurva(zona,grado,familia='',id=''){
 return filaConEnlace('Graficador de funciones',casosDeCurva[id]?'Abrir la gráfica del caso resuelto':'Cambia la fórmula, explora puntos y compara curvas','chart-line',
  ()=>mostrar('graficador',{zone:zona,grade:grado,id,familia:familia||(zona==='C'&&grado<9?'recta':'parabola')}));
}
function curvaDelTema(d){
 if(d.zone==='C'&&(d.grade<7||d.subject!=='Matemática'))return '';
 if(d.zone==='U'&&!['Matemática básica','Cálculo I','Cálculo II'].includes(d.subject))return '';
 if(d.zone==='A')return '';
 if(casosDeCurva[d.id])return casosDeCurva[d.id][0].familia;
 const n=Number(d.id.slice(-2));
 if(/^g0[78]mar(3[3-9]|40)$/.test(d.id)||/^g09mar1[5-7]$/.test(d.id))return 'recta';
 if(/^g09mar3[124]$/.test(d.id))return 'reciproca';
 if(/^g10mar(4[0-8]|5[0-9]|60)$/.test(d.id))return 'parabola';
 if(d.id.startsWith('g11mar')&&n>=25){
  if(n>=49&&n<=68||n>=71)return 'potencia';
  if(n<=28||n>=30&&n<=47||n===69)return 'parabola';
 }
 const texto=normalizar(d.title+' '+(d.unit||''));
 if(/exponencial|exponente variable/.test(texto))return 'potencia';
 if(/parabola|funcion cuadratica|vertice de (la|una) curva|modelo cuadratico/.test(texto))return 'parabola';
 if(/proporcion(alidad)? inversa|hiperbola|funcion reciproca/.test(texto))return 'reciproca';
 if(/funcion afin|funcion lineal|pendiente de (una|la) recta|relacion lineal|ecuacion de (una|la) recta/.test(texto))return 'recta';
 return '';
}
function valorCurva(f,x){
 const t=x-f.h;
 if(f.familia==='recta')return f.a*x+f.k;
 if(f.familia==='parabola')return f.a*t*t+f.k;
 if(f.familia==='potencia')return f.a*(f.b**t)+f.k;
 return t===0?null:f.a/t+f.k;
}
function cifraCurva(n){
 if(n===null)return 'Sin valor';
 if(n!==0&&Math.abs(n)<.0001)return n<0?'entre −0,0001 y 0':'entre 0 y 0,0001';
 return valorDeDatos(n,4);
}
function expresionCurva(f,letra='f',incognita=''){
 const signo=z=>z===0?'':(z<0?' − ':' + ')+numeroDeDatos(Math.abs(z),2);
 const t=f.h?'(x'+signo(-f.h)+')':'x';
 const coef=incognita==='a'?'a':f.a===1?'':f.a===-1?'−':numeroDeDatos(f.a);
 const fin=incognita==='k'?' + k':signo(f.k);
 let exp;
 if(f.familia==='recta')exp=f.a===0&&incognita!=='a'?numeroDeDatos(f.k):coef+'x'+fin;
 if(f.familia==='parabola')exp=coef+t+'²'+fin;
 if(f.familia==='potencia'){
  const base=incognita==='b'?'b':f.b<1?'(0,5)':numeroDeDatos(f.b);
  exp=coef+(coef&&coef!=='−'?' · ':'')+base+'<sup>'+t+'</sup>'+fin;
 }
 if(f.familia==='reciproca')exp=(incognita==='a'?'a':numeroDeDatos(f.a))+' / '+t+fin;
 return letra+'(x) = '+exp;
}
function propiedadesCurva(f){
 const c=cifraCurva,{a,h,k,b}=f;
 if(f.familia==='recta'){
  const variacion=a===0?'La recta es horizontal. El valor se mantiene en '+c(k)+'.':'Por cada unidad que x avanza, la altura '+(a>0?'sube ':'baja ')+c(Math.abs(a))+(Math.abs(a)===1?' unidad.':' unidades.');
  const raiz=a?'Corta el eje horizontal en x '+(c(-k/a).startsWith('≈')?'':'= ')+c(-k/a)+'.':k?'No corta el eje horizontal.':'Coincide con el eje horizontal.';
  return [variacion,'En x = 0 la altura es '+c(k)+'. '+raiz,'Prueba a dejar la pendiente en 0 y mueve el corte vertical.'];
 }
 if(f.familia==='parabola'){
  const s=-k/a;
  const raices=s<0?'No hay cortes con el eje horizontal.':s===0?'Toca el eje horizontal en el vértice.':
   'En el eje horizontal las raíces son '+c(h-Math.sqrt(s))+' y '+c(h+Math.sqrt(s))+'.';
  return ['Vértice en ('+c(h)+'; '+c(k)+'). La altura '+(a>0?'mínima':'máxima')+' es '+c(k)+'.',
   'El eje de simetría es x = '+c(h)+'. '+raices,'Compara dos puntos a la misma distancia del eje de simetría. ¿Qué se conserva?'];
 }
 if(f.familia==='potencia'){
  return ['Al aumentar x en 1, la diferencia con la altura '+c(k)+' se multiplica por '+c(b)+'.',
   'La curva '+((b>1)===(a>0)?'crece':'decrece')+'. Su asíntota horizontal es y = '+c(k)+'. Puede acercarse a esa altura sin alcanzarla.',
   'Fija la curva, elige otra base y busca el punto que comparten.'];
 }
 return ['En x = '+c(h)+' el denominador se anula. Esa entrada queda fuera del dominio.',
  'Las asíntotas son las rectas x = '+c(h)+' e y = '+c(k)+'. Para cada punto de la curva, el producto (x − h) · (y − k) vale '+c(a)+'.',
  'Prueba una entrada a cada lado del valor excluido. ¿Qué cambia si inviertes el signo del numerador?'];
}
// El plano tiene catorce divisiones horizontales. Una segunda gráfica
// usa la misma escala y una línea discontinua para distinguirla sin color.
function planoCurva(f,paso=1,copia=null,objetivos=[],verPunto=true){
 const px=x=>168+x*24,py=y=>116-24*y/paso;
 const etiqueta=(x,y,t,ancla='middle')=>`<text x="${x}" y="${y}" text-anchor="${ancla}">${t}</text>`;
 let cuadricula='',numeros='',trazos='';
 for(let i=-6;i<=6;i++){
  if(i)cuadricula+='M'+px(i)+' 0V232';
  if(i%2===0&&i)numeros+=etiqueta(px(i),132,numeroDeDatos(i));
 }
 for(let j=-4;j<=4;j++){
  if(j)cuadricula+='M0 '+py(j*paso)+'H336';
  if(j%2===0&&j)numeros+=etiqueta(161,py(j*paso)+4,numeroDeDatos(j*paso),'end');
 }
 const recortar=n=>Math.max(-60,Math.min(292,n)).toFixed(2);
 function lineaDeCurva(curva,clase){
  let ruta='',continuo=false;
  for(let i=-210;i<=210;i++){
   const x=i/30,y=valorCurva(curva,x);
   if(y===null||!Number.isFinite(y)){continuo=false;continue}
   ruta+=(continuo?'L':'M')+px(x).toFixed(1)+' '+recortar(py(y));continuo=true;
  }
  return `<path class="fn-trazo ${clase}" d="${ruta}"/>`;
 }
 if(copia)trazos+=lineaDeCurva(copia,'fn-referencia');
 if(f.familia==='reciproca'||f.familia==='potencia'){
  trazos+=`<path class="fn-asintota" d="M0 ${py(f.k)}H336${f.familia==='reciproca'?'M'+px(f.h)+' 0V232':''}"/>`;
 }
 trazos+=lineaDeCurva(f,'fn-principal');
 const y=valorCurva(f,f.x),cx=px(f.x),cy=y===null?null:py(y);
 if(verPunto){
  trazos+=`<path class="fn-guia" d="M${cx} 0V232"/>`;
  if(y!==null){
   if(cy>225||cy<7){
    const signo=cy<7?1:-1,base=cy<7?3:229;
    trazos+=`<path class="fn-fuera" d="M${cx-6} ${base+10*signo}l6 ${-10*signo} 6 ${10*signo}Z"/>`;
   }else{
    trazos+=`<circle class="fn-bola" cx="${cx}" cy="${cy}" r="5.9"/>`;
   }
  }
 }
 for(const [x,y] of objetivos){
  trazos+=`<path class="fn-objetivo" d="M${px(x)} ${py(y)-7}l7 7 -7 7 -7 -7Z"/>`;
 }
 const detalle=verPunto?'Para x igual a '+cifraCurva(f.x)+', '+(y===null?'la función no está definida.':'la altura es '+cifraCurva(y)+'.'):
  'Puntos a alcanzar '+objetivos.map(([a,b])=>'('+cifraCurva(a)+'; '+cifraCurva(b)+')').join(' y ')+'.';
 return `<svg viewBox="0 0 336 232" role="img" aria-label="${detalle} Una división vertical equivale a ${paso}." xmlns="http://www.w3.org/2000/svg">
  <path class="fn-red" d="${cuadricula}"/><path class="fn-eje" d="M0 116H334m-6 -4l6 4 -6 4M168 232V2m-4 7l4 -7 4 7"/>
  ${trazos}<g class="fn-rotulos">${numeros}${etiqueta(160,131,'0','end')}${etiqueta(326,106,'x')}${etiqueta(182,15,'y')}</g></svg>`;
}
const valoresCurva={
 x:Array.from({length:49},(_,i)=>-6+i/4),
 a:[-3,-2,-1,-.5,.5,1,2,3],
 pendiente:[-3,-2,-1,-.5,0,.5,1,2,3],
 b:[.5,2,3],h:[-3,-2,-1,0,1,2,3],k:[-4,-3,-2,-1,0,1,2,3,4]
};
function opcionesCurva(f){
 const lista=f.familia==='recta'?[['a','Pendiente','pendiente'],['k','Corte con y']]:
  [['a',f.familia==='reciproca'?'Numerador':f.familia==='parabola'?'Abertura':'Factor'],
   ...(f.familia==='potencia'?[['b','Base']]:[]),['h','Traslado en x'],['k','Traslado en y']];
 return lista.map(([campo,texto,grupo=campo])=>{
  let valores=valoresCurva[grupo];
  if(f.original&&!valores.includes(f.original[campo])){
   valores=[...valores,f.original[campo]].sort((a,b)=>a-b);
  }
  return {campo,texto,valores};
 });
}
function controlCurva(f,esquema,cambia){
 const {campo,texto,valores}=esquema,id='fn-'+campo;
 const indice=valores.indexOf(f[campo]);
 function fijar(i){
  const p=Math.max(0,Math.min(valores.length-1,i));
  f[campo]=valores[p];
  const barra=$('#'+id),padre=barra.parentElement;
  barra.value=p;barra.setAttribute('aria-valuetext',cifraCurva(f[campo]));
  $('#'+id+'-valor').textContent=cifraCurva(f[campo]);
  padre.querySelector('button:first-child').disabled=p===0;
  padre.querySelector('button:last-child').disabled=p===valores.length-1;
  cambia();
 }
 const marca=cifraCurva(f[campo]);
 return `<div class="fn-control">
   <label for="${id}">${texto} <b>${campo}</b> <output id="${id}-valor">${marca}</output></label>
   <div class="fn-mandos">
    ${botonIcono('minus','Disminuir '+campo,()=>fijar(valores.indexOf(f[campo])-1),'',indice===0?'disabled':'')}
    <input id="${id}" type="range" min="0" max="${valores.length-1}" step="1" value="${indice}"
     aria-label="${texto} ${campo}" aria-valuetext="${marca}" ${accion(e=>fijar(Number(e.target.value)),'input')}>
    ${botonIcono('plus','Aumentar '+campo,()=>fijar(valores.indexOf(f[campo])+1),'',indice===valores.length-1?'disabled':'')}
   </div></div>`;
}
function tablaCurva(f,copia){
 const desde=f.x-Math.max(4-Math.floor(6-f.x),Math.min(2,Math.floor(f.x+6)));
 let filas='';
 for(let i=0;i<5;i++){
  const x=desde+i,y=valorCurva(f,x);
  filas+=`<tr class="${f.x===x?'fn-elegido':''}"><th scope="row">${cifraCurva(x)}</th><td>${cifraCurva(y)}</td>
   ${copia?'<td>'+cifraCurva(valorCurva(copia,x))+'</td>':''}</tr>`;
 }
 return `<table><caption>Valores cercanos a x = ${cifraCurva(f.x)}</caption>
 <thead><tr><th scope="col">x</th><th scope="col">f(x)</th>${copia?'<th scope="col">g(x)</th>':''}</tr></thead><tbody>${filas}</tbody></table>`;
}
function cabeceraCurva(f,copia){
 return `<div class="fn-formula"><i aria-hidden="true"></i>${expresionCurva(f)}</div>
 ${copia?`<div class="fn-formula fn-copia"><i aria-hidden="true"></i>${expresionCurva(copia,'g')}</div>`:''}`;
}
function datosCurva(f,copia,paso){
 const y=valorCurva(f,f.x),lejos=y!==null&&Math.abs(y)>4.54*paso;
 const alt=lejos?'El punto queda fuera de escala.':y===null?'No se puede dividir entre cero.':'';
 return `<div class="fn-coordenadas"><span>x <b>${cifraCurva(f.x)}</b></span><span>f(x) <b>${cifraCurva(y)}</b></span>
 ${copia?`<span>g(x) <b>${cifraCurva(valorCurva(copia,f.x))}</b></span>`:''}</div>
 ${alt?`<div class="fn-avisito">${alt}</div>`:''}`;
}
function fichaCurva(f){
 const [uno,dos,idea]=propiedadesCurva(f);
 return `<h2>${familiasCurva[f.familia].nombre}</h2><p>${uno}</p><p>${dos}</p>
 <div class="fn-sugerencia">${crearIcono('lightbulb',17)}<span>${idea}</span></div>`;
}
function explorarCurva(v){
 const f=v.funcion,copia=v.fija,paso=v.paso;
 const escala=[1,2,4,8,16,32,64,128,256,512,1024,2048,4096,8192,16384,32768,65536,131072,262144,524288,1048576,2097152];
 function repintar(){
  $('#fn-dibujo').innerHTML=planoCurva(f,v.paso,copia);
  $('#fn-leyenda').innerHTML=cabeceraCurva(f,copia);
  $('#fn-punto').innerHTML=datosCurva(f,copia,v.paso);
  $('#fn-tabla').innerHTML=tablaCurva(f,copia);
  $('#fn-explica').innerHTML=fichaCurva(f);
  $('#fn-escalay').textContent='Cada cuadro en y vale '+numeroDeDatos(v.paso);
  $('#fn-acerca').disabled=v.paso===1;
  $('#fn-aleja').disabled=v.paso===escala[escala.length-1];
 }
 function ajustar(mas){
  v.paso=escala[Math.max(0,Math.min(escala.length-1,escala.indexOf(v.paso)+mas))];repintar();
 }
 function cambiar(familia){
  if(v.familia!==familia)delete v.turno;
  delete v.detalle;
  v.familia=familia;v.funcion=curvaInicial(familia);v.paso=1;
  actualizarVista(0,true);
 }
 const familias=Object.entries(familiasCurva).map(([k,info])=>[k,info.rotulo]);
 const variar=opcionesCurva(f).map(o=>controlCurva(f,o,repintar)).join('');
 const fijar=()=>{v.fija=copia?null:{...f};actualizarVista()};
 return `<div class="fn-familias">${selector('Tipo de función',familias,v.familia,cambiar,'fn-familia')}
   ${crearBoton(crearIcono(copia?'x':'chart-line',16)+(copia?'Quitar fija':'Fijar curva'),fijar,'outline','id="fn-fijar" aria-pressed="'+!!copia+'"')}</div>
  ${v.detalle?'<div class="fn-contexto"><b>Parte del caso resuelto</b> '+v.detalle+'</div>':''}
  <section class="fn-panel">
   <div id="fn-leyenda">${cabeceraCurva(f,copia)}</div>
   <div class="fn-plano" id="fn-dibujo" ${accion((e,nodo)=>{
    const r=nodo.getBoundingClientRect();
    const x=(e.clientX-r.left)/r.width*14-7;
    const pos=Math.max(0,Math.min(48,Math.round((x+6)*4)));
    const barra=$('#fn-x');
    barra.value=pos;barra.dispatchEvent(new Event('input',{bubbles:true}));
   })}>${planoCurva(f,paso,copia)}</div>
   <div id="fn-punto" aria-live="polite">${datosCurva(f,copia,paso)}</div>
  </section>
  <div class="fn-escala"><small id="fn-escalay">Cada cuadro en y vale ${numeroDeDatos(paso)}</small>
   ${botonIcono('zoom-out','Alejar el eje vertical',()=>ajustar(1),'','id="fn-aleja"'+(paso===escala[escala.length-1]?' disabled':''))}
   ${botonIcono('zoom-in','Acercar el eje vertical',()=>ajustar(-1),'','id="fn-acerca"'+(paso===1?' disabled':''))}</div>
  ${controlCurva(f,{campo:'x',texto:'Punto en',valores:valoresCurva.x},repintar)}
  <div class="fn-parametros">${variar}</div>
  <div class="fn-indica">${copia?'La curva discontinua g se queda fija. Cambia un parámetro de f y observa qué se mueve.':'Toca un lugar de la gráfica para elegir x. Fija una curva para compararla con otra.'}</div>
  <div id="fn-explica">${fichaCurva(f)}</div>
  <div id="fn-tabla">${tablaCurva(f,copia)}</div>
  ${crearBoton(crearIcono('rotate-ccw',17)+(casosDeCurva[v.id]?'Volver al caso resuelto':'Restablecer gráfica'),()=>{
    if(casosDeCurva[v.id]){
     if(v.familia!==casosDeCurva[v.id][0].familia)delete v.turno;
     recuperarCasoCurva(v);actualizarVista(0,true);
    }else{v.fija=null;cambiar(v.familia)}
   },'plain wide','id="fn-inicio"')}`;
}
// Cada familia alterna dos cambios de parámetro con una lectura numérica.
// Si hubo apoyo, reaparece una variante del mismo tipo antes de avanzar.
function casoCurva(familia,numero,tipoFijo=-1){
 const tipo=tipoFijo<0?numero%3:tipoFijo;
 const variacion=Math.floor(numero/3);
 const s=[-3,2,1,-2,3,-1],a=s[variacion%6];
 const h=[-1,1,2,-2,0][Math.floor(variacion/6)%5];
 const k=[1,-1,2,-2,0][(variacion+Math.floor(variacion/6))%5];
 const b=[2,.5,3][Math.floor(variacion/2)%3];
 const f={...curvaInicial(familia),a,h:familia==='recta'?0:h,k,b};
 const c=cifraCurva,t=f.h,sub=variacion%2===0?1:-1;
 let campo=tipo===0?'a':'k',x=t+sub;
 let titulo,pista,razon,pregunta,metas=[];
 if(familia==='potencia')x=t+1;
 if(familia==='reciproca')x=t+sub*2;
 if(tipo===0){
  if(familia==='recta'){
   titulo='Encuentra la pendiente';
   pista='Resta el corte vertical a la altura del rombo. Divide esa diferencia entre la entrada x.';
   razon=`Al pasar de x = 0 a x = ${c(x)}, la altura cambia de ${c(k)} a ${c(valorCurva(f,x))}. La variación es ${c(a*x)}. Divídela entre ${c(x)} para obtener la pendiente ${c(a)}.`;
  }else if(familia==='parabola'){
   titulo='Ajusta la abertura';
   pista='El rombo está a una unidad horizontal del vértice. La diferencia de las alturas da el coeficiente a.';
   razon=`El vértice es (${c(h)}; ${c(k)}). A una unidad de su eje, el cuadrado del desplazamiento es 1. La altura del rombo es ${c(valorCurva(f,x))}. Al restar la altura del vértice obtienes a = ${c(a)}.`;
  }else if(familia==='potencia'){
   titulo='Averigua la base';
   campo='b';f.a=variacion%4<2?1:-1;
   pista='En ese punto el exponente es 1. Resta el traslado vertical a la altura y divide entre el factor que acompaña a la potencia.';
   razon=`El exponente vale 1. La altura objetivo menos el traslado vertical da ${c(f.a*b)}. Divide ese resultado entre ${c(f.a)}. La base es ${c(b)}.`;
  }else{
   titulo='Recupera el numerador';
   pista='Resta el traslado vertical a la altura, luego multiplica por el denominador.';
   razon=`La altura del rombo es ${c(valorCurva(f,x))}. Al restarle el traslado de ${c(k)} queda ${c(a/(x-h))}. En ese punto el denominador es ${c(x-h)}. El producto de ambos valores da ${c(a)}.`;
  }
 }else if(tipo===1){
  if(familia==='parabola'){
   campo='h';x=h;titulo='Desplaza el vértice';
   pista='En el vértice, la expresión al cuadrado debe valer cero. Prueba con la coordenada horizontal del rombo.';
   razon=`La altura del rombo ya coincide con la del vértice, que es ${c(k)}. Para anular el cuadrado se necesita x = h. La coordenada horizontal fija h = ${c(h)}.`;
  }else{
   titulo='Ubica el traslado vertical';
   if(familia==='potencia')x=h;
   if(familia==='reciproca')x=h+sub;
   const base=valorCurva({...f,k:0},x);
   pista='Calcula la altura en la entrada indicada dejando k en cero. Compara con la altura objetivo.';
   const guia=familia==='potencia'?'Como el exponente es cero, la potencia vale 1.':familia==='reciproca'?'Primero resuelve la división.':'Multiplica la pendiente por la entrada.';
   razon=`${guia} Sin el traslado, la altura sería ${c(base)}. Para llegar a ${c(valorCurva(f,x))} hay que sumar ${c(k)}. Entonces k = ${c(k)}.`;
  }
 }else{
  titulo='Predice la altura';
  campo='x';
  f.x=x=t+(familia==='potencia'?2:2*sub);
  const y=valorCurva(f,x);
  const parcial=y-k;
  pregunta=`Si x = ${c(x)}, ¿cuánto vale f(x)?`;
  if(familia==='recta'){
   pista='Primero multiplica la entrada por la pendiente. Agrega el valor del corte con el eje vertical.';
   razon=`La pendiente ${c(a)} por la entrada ${c(x)} da ${c(parcial)}. Al sumar ${c(k)} obtienes ${c(y)}.`;
  }else if(familia==='parabola'){
   pista='Empieza con el cuadrado de la diferencia. Multiplica por a y luego suma k.';
   razon=`La diferencia con la coordenada horizontal del vértice es ${c(x-h)}. Su cuadrado vale 4. Al multiplicar por ${c(a)} queda ${c(parcial)}. Suma ${c(k)} para llegar a ${c(y)}.`;
  }else if(familia==='potencia'){
   pista='Calcula primero el exponente. Eleva solo la base, multiplica por el factor de la izquierda y suma el traslado.';
   razon=`El exponente vale 2. La base ${c(b)} al cuadrado da ${c(b*b)}. Multiplica por ${c(a)} y obtienes ${c(parcial)}. Al sumar ${c(k)} llegas a ${c(y)}.`;
  }else{
   pista='Calcula el denominador al sustituir x. Divide el numerador y suma el traslado vertical.';
   razon=`El denominador toma el valor ${c(x-h)}. Al dividir ${c(a)} entre ${c(x-h)} obtienes ${c(parcial)}. Suma ${c(k)} y queda ${c(y)}.`;
  }
 }
 f.x=x;
 const y=valorCurva(f,x);
 if(tipo!==2){
  metas=[[x,y]];
  pregunta=`Mueve ${campo} hasta que la curva pase por el punto (${c(x)}; ${c(y)}) marcado con un rombo.`;
 }
 const clave=tipo===2?y:f[campo],inicial={...f};
 const esquema=opcionesCurva(f).find(o=>o.campo===campo);
 if(esquema){
  const lista=esquema.valores;
  inicial[campo]=lista[(lista.indexOf(clave)+1+variacion%(lista.length-1))%lista.length];
 }
 const paso=[1,2,4,8,16].find(p=>Math.abs(y)<=p*4);
 return {titulo,pregunta,pista,razon,metas,paso,campo,clave,tipo,f,inicial,esquema};
}
function retosDeCurva(v){
 const grupo=(v.zone==='C'?'g'+v.grade:v.zone)+'_'+v.familia;
 if(!S.retosCurva)S.retosCurva={};
 const registro=S.retosCurva[grupo]||(S.retosCurva[grupo]={resueltos:0,directos:0,orden:0,refuerzo:-1});
 if(!v.turno){
  const refuerzo=registro.refuerzo>=0;
  const caso=casoCurva(v.familia,registro.orden+(refuerzo?21:0),registro.refuerzo);
  v.turno={numero:registro.resueltos,caso,ensayo:{...caso.inicial},texto:'',fallos:registro.fallos||0,ayuda:!!registro.ayuda,refuerzo,aviso:''};
 }
 const turno=v.turno,{caso:r,ensayo:f}=turno;
 const lectura=r.tipo===2;
 function actualizar(evento){
  turno.aviso='';$('#fn-aviso').textContent='';
  if(lectura){turno.texto=evento.target.value;return}
  $('#fn-trazo').innerHTML=planoCurva(f,r.paso,null,r.metas,false);
  $('#fn-expresion').innerHTML=cabeceraCurva(f,null);
 }
 function ayuda(){
  registro.ayuda=turno.ayuda=true;guardarProgreso();actualizarVista();
 }
 function comprobar(){
  if(turno.fin||turno.numero!==registro.resueltos)return;
  const respuesta=lectura?turno.texto.trim():String(f[r.campo]);
  if(!respuesta){$('#fn-aviso').textContent='Escribe una respuesta antes de comprobar.';return}
  if(mismoNumero(respuesta,r.clave)){
   turno.fin=true;turno.aviso=turno.ayuda?'Lo resolviste con apoyo.':'Acertaste al primer intento.';
   registro.resueltos++;
   if(!turno.ayuda)registro.directos++;
   if(!turno.refuerzo)registro.orden++;
   registro.refuerzo=turno.ayuda&&!turno.refuerzo?r.tipo:-1;
   delete registro.fallos;delete registro.ayuda;
  }else{
   turno.fallos++;registro.fallos=turno.fallos;
   registro.ayuda=turno.ayuda=true;
   const valor=valorCurva(f,r.f.x);
   turno.aviso=lectura?'Revisa el orden de las operaciones e inténtalo de nuevo.':
     'En esa entrada obtienes '+cifraCurva(valor)+'. El rombo está más '+(valor<r.metas[0][1]?'arriba.':'abajo.');
  }
  guardarProgreso();actualizarVista();
  $('#fn-aviso').scrollIntoView({block:'nearest'});
 }
 const correcto=turno.fin;
 const elemento=lectura?`<input id="fn-entrada" type="text" maxlength="48" enterkeyhint="done"
   autocomplete="off" autocorrect="off" spellcheck="false" placeholder="Tu respuesta" aria-label="Valor de la función"
   ${accion(actualizar,'input')} ${accion(e=>{if(e.key==='Enter'){e.preventDefault();comprobar()}},'keydown')}
   value="${escapar(turno.texto)}">`:controlCurva(f,r.esquema,actualizar);
 return `<section class="fn-reto">
  <div class="line"><small>${turno.refuerzo?'Refuerzo':'Reto'} ${turno.numero+1}</small>
   ${crearEtiqueta(contar(registro.resueltos,'resuelto','resueltos'),'circle-check')}</div>
  <h2>${r.titulo}</h2>
  <p>${r.pregunta}</p>
  <div class="fn-panel">
   <div id="fn-expresion">${cabeceraCurva(f,null)}</div>
   <div id="fn-trazo" class="fn-plano">${planoCurva(f,r.paso,null,r.metas,correcto&&lectura)}</div>
   <div class="fn-leyenda">Cada cuadro horizontal vale 1. Cada cuadro vertical vale ${r.paso}.</div>
  </div>
  ${correcto?'':elemento}
  <div id="fn-aviso" role="status" class="${correcto?'fn-ok':''}">${turno.aviso}</div>
  ${correcto?`<div class="fn-explicacion">${r.razon}</div>
    ${crearBoton((registro.refuerzo>=0?'Probar con otros datos':'Siguiente reto')+crearIcono('arrow-right',17),()=>{delete v.turno;actualizarVista(0,true)},'solid wide','id="fn-siguiente"')}
    ${crearBoton('Explorar esta función',()=>{delete v.detalle;v.funcion={...r.f};v.fija=null;v.modo='explorar';v.paso=r.paso;actualizarVista(0,true)},'plain wide','id="fn-ver"')}`:
   `${turno.ayuda?`<div class="fn-explicacion">${r.pista}</div>`:''}
    <div class="row-buttons">${turno.ayuda?'':crearBoton(crearIcono('lightbulb',17)+'Pista',ayuda,'outline','id="fn-pista"')}
    ${crearBoton('Comprobar',comprobar,'solid wide','id="fn-comprobar"')}</div>
    ${turno.fallos>=2?`<details class="details"><summary>Ver el desarrollo${crearIcono('chevron-down',18)}</summary><p>${r.razon}</p></details>`:''}`}
   <p class="fine">Sin ayuda al primer intento · ${registro.directos} de ${registro.resueltos} en esta familia.</p>
 </section>`;
}
function tallerCurvas(){
 const v=vistaActual;
 if(!familiasCurva[v.familia])v.familia='recta';
 if(!v.modo)v.modo='explorar';
 if(!v.funcion||v.familia!==v.funcion.familia){
  if(!v.funcion&&casosDeCurva[v.id])recuperarCasoCurva(v);
  else{v.funcion=curvaInicial(v.familia);v.paso=1;delete v.detalle}
 }
 const menu=selectorSegmentado([['explorar','Explorar'],['retos','Resolver retos']],v.modo,m=>{v.modo=m;actualizarVista(0,true)},'datos-modos','Actividad con funciones');
 const filtro=selector('Familia de retos',Object.entries(familiasCurva).map(([k,info])=>[k,info.rotulo]),v.familia,
  familia=>{v.familia=familia;delete v.turno;actualizarVista(0,true)},'fn-familia');
 const cuerpo=v.modo==='explorar'?explorarCurva(v):'<div class="fn-tipo">'+filtro+'</div>'+retosDeCurva(v);
 return {bar:barraInterior('Graficador de funciones'),body:menu+cuerpo,cls:'article fn'};
}
// Puntos de partida que reproducen los casos resueltos. El plano muestra
// la función completa. Para interpretar los modelos se respeta el dominio de la ficha.
const casosDeCurva=(()=>{
 const r=(a,k=0)=>({familia:'recta',a,h:0,k,b:2});
 const p=(a,h=0,k=0)=>({familia:'parabola',a,h,k,b:2});
 const e=(a,b=2,h=0,k=0)=>({familia:'potencia',a,h,k,b});
 const i=a=>({familia:'reciproca',a,h:0,k:0,b:2});
 return {
  g07mar34:[r(3),2,2,'Comprueba también el punto con x = −2.'],
  g07mar35:[r(4),2,8,'Compara las alturas de x = 2 y x = 6 con las del caso.'],
  g07mar36:[r(2),2,4,'Compara las dos tablas para x entero entre 0 y 4.',p(1)],
  g07mar38:[r(2.5),4,4,'El peso del camote se mide en kg y el costo en soles. Solo se compra una cantidad no negativa.'],
  g07mar39:[r(-2),3,4,'La altura expresa el cambio de temperatura, en grados, durante las primeras cinco horas.'],
  g07mar41:[i(24),3,4,'Elige entre 1, 2, 3, 4 y 6 grupos. Los repartos exactos requieren cantidades enteras.'],
  g08mar33:[r(1.5,4),5,4,'Consulta el volumen en litros a los 5 minutos de riego en Moquegua.'],
  g08mar34:[r(-2.5,15),6,4,'Solo tiene sentido el tramo desde el inicio hasta que se vacía el recipiente.'],
  g08mar36:[r(1.5,2),4,4,'Observa la separación entre los dos registros de avance del taller.',r(1.5,5)],
  g08mar42:[i(12),2.5,2,'Compara las alturas del panel para bases de 2 m, 2,5 m y 3 m.'],
  g08mar43:[i(12),3,2,'Prueba con equipos completos. La altura indica el tiempo de trabajo en horas.'],
  g08mar46:[i(12),2,2,'Revisa en la tabla qué alturas corresponden a 2, 3 y 4.'],
  g09mar45:[p(1),1.5,1,'Revisa el punto de abscisa 1,5 entre las dos observaciones.'],
  g09mar46:[p(-2,0,4),0,1,'Busca otra entrada que iguale la altura que toma la curva en el origen.'],
  g09mar47:[p(3),2,4,'Compara el ancho de las dos curvas a la altura 12.',p(1)],
  g09mar48:[p(1,0,3),0,2,'Observa qué pasa con los cortes al desplazar el perfil de la ficha.',p(1,0,-1)],
  g09mar49:[p(2,0,-8),2,2,'Localiza los dos ceros y el cruce con el eje vertical.'],
  g09mar50:[p(-2,0,5),2,2,'Comprueba los registros del diseño para x = 0 y x = 2.'],
  g09mar51:[p(2,0,1),3,16,'Prueba la regla que explica la tabla y consulta la predicción en x = 5.'],
  g09mar52:[p(-1,0,9),2,4,'Limitamos el arco a la parte del perfil con altura no negativa.'],
  g09mar53:[p(2,0,3),3,16,'Aquí solo cuentan las entradas enteras de 1 a 5.'],
  g09mar54:[p(1,0,1),2,4,'Compara los perfiles entre −3 y 3. Busca ambos cruces.',p(-1,0,9)],
  g10mar50:[p(.5,3,-2),3,2,'Lee los cortes y el vértice con la fórmula expresada como cuadrado más una constante.'],
  g10mar51:[p(1,2,-1),2,4,'Primero usa todos los valores. Luego limita tu comparación a x ≥ 0.',p(1,-2,-1)],
  g10mar52:[p(1,2),1,2,'Contrasta la posición y la altura de cada mínimo.',p(2,1,2)],
  g10mar53:[p(1,5,2),5,2,'Una vez ubicado el vértice, revisa si pertenece al tramo de fabricación.'],
  g10mar54:[p(-.5,4,8),4,2,'En el arco de Trujillo las abscisas van de 0 a 8 m. Revisa las alturas en 2, 4 y 6.'],
  g10mar57:[p(.5,2,3),4,4,'Usa los registros con entradas 0, 2, 4 y 6 para comprobar la regla.'],
  g10mar58:[p(-1,3,9),3,4,'Compara las dos propuestas de la maqueta de Pucallpa para 0 ≤ x ≤ 6.',p(-.5,3,4.5)],
  g10mar59:[p(1,2,3),1,2,'Busca las dos coincidencias en el tramo de 0 a 5.',r(1,3)],
  g11mar31:[p(-.5,2,8),4,2,'Revisa la altura a 4 cm y localiza los dos cortes con la base.'],
  g11mar32:[p(-.5,5,20),5,8,'Revisa las lecturas de x = 1 y x = 3. Usa la simetría para deducir la de x = 9.'],
  g11mar37:[p(-1,0,4),2,1,'Este es el arco inicial para −2 ≤ x ≤ 2. Compara su ancho con el que se pide en la ficha.'],
  g11mar38:[p(2),1,2,'Observa las distancias de ambos perfiles a la recta horizontal y = 2.',p(1,0,1)],
  g11mar40:[p(.5,1,2),3,4,'Los vértices son simétricos respecto de x = 3.',p(.5,5,2)],
  g11mar41:[p(.25,0,8),2,4,'Compara f(x/2) con f(x)/4. ¿Varía la diferencia de alturas?',p(.25,0,2)],
  g11mar44:[p(.5,0,2),3,4,'Verifica el punto de tangencia de la recta del caso resuelto.',r(3,-2.5)],
  g11mar49:[e(18),2,32,'Estudia el catálogo por rondas enteras y compara las rondas 2 y 5.'],
  g11mar52:[e(40),1,32,'Distingue los valores en horas enteras de los puntos intermedios de la curva.'],
  g11mar55:[e(1,2,2,-4),4,2,'Busca los cortes de la curva trasladada. La discontinua conserva la función inicial.',e(1)],
  g11mar57:[e(10,4),2,64,'Contrasta el efecto de duplicar el tiempo y el de duplicar la salida del modelo.',e(20)],
  g11mar58:[e(2,2,0,3),3,8,'Comprueba las alturas para x = 0, 2 y 3. La línea horizontal marca la asíntota.'],
  g11mar60:[e(-80,.5,0,100),4,32,'Observa el acercamiento a 100 en los primeros segundos enteros. Continúa el cálculo en la ficha.'],
  g11mar66:[e(16,4),3,512,'Compara solo ciclos enteros y pasa del tercero al cuarto. Aleja el eje vertical si hace falta.',e(128)],
  g11mar72:[e(1),4,8,'Compara la etapa 4 con la 5. En esta situación solo cuentan valores enteros de x.',p(1)]
 };
})();
function recuperarCasoCurva(v){
 const [inicio,x,paso,detalle,fija]=casosDeCurva[v.id];
 v.familia=inicio.familia;
 v.funcion={...inicio,x,original:inicio};v.paso=paso;v.detalle=detalle;
 v.fija=fija?{...fija,x}:null;
}
