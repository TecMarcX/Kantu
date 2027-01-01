// Las figuras se dibujan en coordenadas del video para poder leerlas en el celular.
module.exports=function recursosSecundaria({ctx,recta:flecha,bloque,circulo,rotulo,luz,entrada,tinta,verde,azul,rojo,ocre,violeta,blanco}){
 const claro='#e9f3f2',crema='#ffedc8',cielo='#e8effe',rosado='#fce4dd',gris='#637586';
 function linea(x,y,a,b,color=tinta,grosor=3){
  ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(a,b);ctx.strokeStyle=color;ctx.lineWidth=grosor;ctx.lineCap='round';ctx.stroke();
 }
 function aparecer(t,hacer){
  if(t<=0)return;
  ctx.save();ctx.globalAlpha=luz(t);hacer();ctx.restore();
 }
 function signo(n){return String(n).replace('-','−').replace('.',',')}
 function alternar(n){return n<0?signo(n):'+'+signo(n)}
 function variacion(segundos,inicial,final,unidad='',modo='cambio'){
  let a=Number(inicial),z=Number(final);
  if(![a,z].every(x=>Number.isInteger(x)&&Math.abs(x)<=7))throw new Error('Valor fuera de la recta');
  const x=v=>480+v*53;
  const pos=a+(z-a)*entrada((segundos-.7)/3.35);
  const color=z<a?rojo:azul;
  const cambio=z-a,indicacion=modo==='distancia'?'Distancia':(modo==='estado'?'Valor':'Cambio');
  flecha(70,253,892,253,tinta,3);
  for(let valor=-7;valor<=7;valor++){
   const i=x(valor),resalta=[a,z].includes(valor);
   const longitud=valor===0?22:resalta?17:11;
   linea(i,253-longitud,i,253+longitud,tinta,resalta?4:2);
   if(valor===0)circulo(i,302,21,claro);
   rotulo(i,303,signo(valor),23,resalta?tinta:gris,true,48);
  }
  if(a!==z){
   linea(x(a),227,x(a),190,gris,2);
   if(Math.abs(pos-a)>.19)flecha(x(a),190,x(pos),190,color,6);
   linea(x(pos),190,x(pos),233,color,2);
   circulo(x(a),253,10,tinta);
   circulo(x(pos),253,12,color);circulo(x(pos),253,5,blanco);
  }else circulo(x(a),253,12,color);
  const valor=modo==='distancia'?Math.abs(cambio):modo==='estado'?signo(z):alternar(cambio);
  aparecer(entrada((segundos-2.8)*1.7),()=>rotulo(480,148,indicacion+'  '+valor+' '+unidad,28,color,true,740));
  const pie=modo==='distancia'?'Separación de los puntos':modo==='estado'?'Referencia 0  ·  '+unidad:
   signo(a)+'  '+(cambio<0?'−':'+')+'  '+Math.abs(cambio)+'  =  '+signo(z);
  aparecer(entrada(segundos-3.8),()=>rotulo(480,347,pie,25,tinta,true,750));
 }
 function balanza(segundos,incognitas,sueltas,derecha,retirar=0){
  const n=+incognitas,u=+sueltas,r=+derecha,quitar=+retirar;
  if(!n||Math.max(n+u,r)>15||quitar>Math.min(u,r))throw new Error('Revisión de balanza');
  const baja=entrada((segundos-1.2)/2);
  const expresion=(a,b)=>a+(b?' + '+b:'')+' = ';
  const simbolo=n===1?'x':n+'x';
  const ecuacion=expresion(simbolo,u)+r;
  rotulo(480,145,ecuacion,30,tinta);
  linea(266,285,694,285,tinta,8);
  linea(480,285,436,339,verde,10);linea(480,285,524,339,verde,10);linea(413,340,547,340,verde,10);
  circulo(480,284,13,azul);circulo(480,284,5,blanco);
  for(const [lado,centro,cantidad] of [[0,266,n+u],[1,694,r]]){
   bloque(centro-151,276,302,15,tinta,8);
   const cada=Math.min(46,278/Math.ceil(cantidad/2)), columnas=Math.min(cantidad,Math.ceil(cantidad/2),8);
   for(let j=0;j<cantidad;j++){
    const columna=j%columnas,fila=Math.floor(j/columnas),filas=Math.ceil(cantidad/columnas);
    const totalFila=fila===filas-1&&cantidad%columnas?cantidad%columnas:columnas;
    const salir=j>=cantidad-quitar, v=lado===0&&j<n;
    const x=centro+(columna-(totalFila-1)/2)*cada;
    const y=252-fila*46-(salir?baja*27:0);
    if(salir&&baja>=.999)continue;
    const base=salir?1-baja:1;
    aparecer(base,()=>{
     const w=Math.min(39,cada-4);
     bloque(x-w/2,y-20,w,40,salir&&segundos>.7?rojo:v?azul:crema,9);
     rotulo(x,y+1,v?'x':'1',24,v||salir&&segundos>.7?blanco:tinta,true,w-3);
    })
   }
  }
  if(quitar){
   aparecer(entrada(segundos-.3)*(1-entrada(segundos-3)),()=>[266,694].forEach(x=>rotulo(x,332,'− '+quitar,29,rojo)));
   aparecer(entrada(segundos-3.2),()=>rotulo(480,200,expresion(simbolo,u-quitar)+(r-quitar),27,verde,true,160));
  }
 }
 function pares(segundos,multiplicador,inicio,hasta,unidadX='x',unidadY='y',trazar='puntos'){
  const m=+multiplicador,b=+inicio,n=+hasta;
  if(!(n>=1&&n<=6&&Math.min(b,m*n+b)>=0))throw new Error('Revisión de ejes de gráfica');
  const max=Math.max(m*n+b,b,1),x=k=>191+k*(325/n),y=v=>320-(152*v/max);
  flecha(187,320,561,320,tinta,3);flecha(191,322,191,133,tinta,3);
  rotulo(111,156,unidadY,21,gris,true,105);
  rotulo(576,347,unidadX,22,gris,true,122);
  for(let j=0;j<=n;j++){
    const px=x(j),v=m*j+b,py=y(v);
    const activo=entrada((segundos-.38-j*.47)*2);
    linea(px,320,px,326,tinta,2);
    rotulo(px,348,j,21,tinta,true,48);
    if(!activo)continue;
    aparecer(activo,()=>{
     ctx.save();ctx.setLineDash([4,6]);linea(px,py,px,320,gris,1.5);linea(191,py,px,py,gris,1.5);ctx.restore();
     if(j>0||b>0)rotulo(158,py,signo(v),19,azul,true,52);
     if(trazar==='linea'&&j)linea(x(j-1),y(v-m),px,py,azul,4);
     circulo(px,py,9,verde);circulo(px,py,3.5,blanco);
    });
  }
  bloque(652,137,210,218,claro,19);
  const alto=171/(n+1);
  rotulo(707,161,unidadX,20,verde,true,95);rotulo(806,161,unidadY,20,verde,true,95);
  for(let j=0;j<=n;j++)aparecer(entrada((segundos-.38-j*.47)*2),()=>{
    const base=177+alto*(j+.5);
    rotulo(707,base,j,Math.min(25,alto-2),tinta,true,84);rotulo(806,base,signo(m*j+b),Math.min(25,alto-2),azul,true,84);
  });
 }
 function sectores(segundos,n1,n2,n3,etiqueta1,etiqueta2,etiqueta3,ver=3){
  const items=[+n1,+n2,+n3],txt=[etiqueta1,etiqueta2,etiqueta3],colores=[azul,verde,violeta];
  const total=items.reduce((a,b)=>a+b),inicio=-Math.PI/2,x=251,y=248,r=110;
  let ang=inicio;
  circulo(x,y,r,claro);
  for(let j=0;j<3;j++){
   const t=items[j],tramo=2*Math.PI*t/total;
   const a=entrada((segundos-j*.62)/1.65),visible=j<+ver;
   if(visible&&a>.001){
    ctx.beginPath();ctx.moveTo(x,y);ctx.arc(x,y,r,ang,ang+tramo*a);ctx.closePath();ctx.fillStyle=colores[j];ctx.fill();ctx.strokeStyle=blanco;ctx.lineWidth=4;ctx.stroke();
    const punto=ang+tramo*.5;
    aparecer(entrada((a-.85)*7),()=>rotulo(x+70*Math.cos(punto),y+70*Math.sin(punto),signo(360*t/total)+'°',21,blanco,true,72));
   }
   const base=203+45*j;
   circulo(456,base,9,colores[j]);rotulo(566,base,txt[j],24,tinta,true,168);
   rotulo(715,base,t,24,tinta,true,68);
   if(visible)aparecer(a,()=>rotulo(820,base,signo(Math.round(10000*t/total)/100)+' %',24,colores[j],true,109));
   ang+=tramo;
  }
  rotulo(566,153,'Elección',21,gris);rotulo(715,153,'Votos',21,gris);rotulo(820,153,'Parte',21,gris);
  linea(434,318,880,318,gris,1.5);rotulo(563,344,'Total',23,tinta);rotulo(715,344,total,23);rotulo(820,344,'100 %',23);
 }
 function espejo(segundos,eje,cantidad=3){
  const ref=+eje,px=a=>332+a*46,py=b=>300-b*38;
  const origen=[[-3,1],[-1,1],[-2,4]],simetrico=origen.map(([x,y])=>[2*ref-x,y]);
  if(ref!==0&&ref!==1)throw new Error('Revisa el eje de reflexión');
  for(let j=-5;j<=6;j++){
    linea(px(j),py(4.25),px(j),py(-.25),claro,2);
    rotulo(px(j),py(-.69),signo(j),19,gris);
  }
  for(let i=0;i<=4;i++){
   linea(px(-5),py(i),px(6),py(i),i?claro:gris,i?2:3);
   if(i>0)rotulo(px(-5.48),py(i),i,19,gris);
  }
  if(ref)linea(px(0),py(4.25),px(0),py(-.25),gris,2);
  linea(px(ref),py(4.32),px(ref),py(-.26),rojo,5);
  const triangulo=(pts,relleno,borde)=>{
   ctx.beginPath();for(const [x,y]of pts)ctx.lineTo(px(x),py(y));ctx.closePath();ctx.fillStyle=relleno;ctx.fill();ctx.lineWidth=3;ctx.strokeStyle=borde;ctx.stroke();
  };
  triangulo(origen,cielo,azul);
  if(+cantidad===3)aparecer(entrada((segundos-3.66)*1.2),()=>triangulo(simetrico,'#b7e7db',verde));
  const letras=['A','B','C'];
  const puntos=(i,color,x,y,nombre)=>{
   circulo(px(x),py(y),6,color);
   rotulo(px(x),py(y)+(i===2?-17:20),nombre,19,color);
  };
  for(const [i,[x,y]]of origen.entries()){
   const [otro]=simetrico[i],activa=+cantidad>i,prog=activa?entrada((segundos-i*.88)/2):0;
   if(activa){
    ctx.save();ctx.setLineDash([6,4]);linea(px(x),py(y),px(x+prog*(otro-x)),py(y),ocre,3);ctx.restore();
    if(i===0||i===1)circulo(px(x+prog*(otro-x)),py(y),5,verde);
    aparecer(entrada((prog-.94)*27),()=>puntos(i,verde,otro,y,letras[i]+'′'));
   }
   puntos(i,azul,x,y,letras[i]);
  }
  rotulo(762,162,'Eje  x = '+ref,27,rojo,true,224);
  for(let i=0;i<3;i++){
   let x=origen[i][0],y=origen[i][1],fin=simetrico[i][0];
   rotulo(698,219+i*52,letras[i]+' ('+signo(x)+', '+y+')',22,azul,true,107);
   if(+cantidad>i)aparecer(entrada((segundos-i*.88-1.27)*2.1),()=>rotulo(830,219+i*52,letras[i]+'′ ('+fin+', '+y+')',22,verde,true,109));
  }
 }
 function promedio(segundos,estado,...datos){
  const v=datos.map(Number),cantidad=v.length,suma=v.reduce((a,b)=>a+b,0),media=suma/cantidad;
  const escala=169/Math.max(...v),ancho=487/cantidad;
  const orden=v.slice().sort((a,b)=>a-b),mediana=orden.length%2?orden[Math.floor(cantidad/2)]:(orden[cantidad/2-1]+orden[cantidad/2])/2;
  const p=entrada((segundos-.6)/3);
  const tipo=estado==='repartir'?'Media':estado==='centro'?'Mediana':'Total';
  const alt=estado==='repartir'?media:mediana;
  const valores=estado==='centro'?orden:v;
  for(const [i,q] of valores.entries()){
   const x=103+ancho*(i+.5),y=321-escala*(estado==='repartir'?q*(1-p)+media*p:q*entrada((segundos-.15*i)*1.7));
   const centro=estado==='centro'&&Math.abs(i-(cantidad-1)/2)<=.51;
   bloque(x-ancho*.31,y,ancho*.62,Math.max(321-y,.01),centro?verde:azul,7);
   rotulo(x,346,signo(estado==='repartir'?Math.round((q*(1-p)+media*p)*10)/10:q),23,centro?verde:tinta,true,ancho-6);
  }
  linea(99,321,597,321,gris,2);
  if(estado!=='inicio')aparecer(p,()=>{
   ctx.save();ctx.setLineDash([7,6]);linea(79,321-alt*escala,608,321-alt*escala,rojo,3);ctx.restore();
  });
  bloque(636,151,232,189,claro,18);
  rotulo(752,186,tipo,27,verde);
  aparecer(p,()=>rotulo(752,236,signo(Math.round((estado==='inicio'?suma:alt)*100)/100),44,tinta,true,182));
  rotulo(752,303,cantidad+' datos',24,gris);
 }

 function probeta(segundos,partida,volumen,masa,modo='volumen'){
  const a=+partida,v=+volumen,peso=+masa,unidad=2.5;
  const base=351,origen=base-a*unidad,fraccion=.5;
  const alto=v*unidad/fraccion,bajo=origen-14+entrada((segundos-.42)/3.5)*(base-origen+7);
  const aumento=Math.min(v*unidad,Math.max(0,(bajo-origen)*fraccion/(1-fraccion)));
  const superficie=origen-aumento,fin=a+v;
  if(fin>80||bajo-alto>base||alto>fin*unidad-6)throw new Error('Revisar volumen desplazado');
  bloque(181,superficie,185,base-superficie,'#b5e1f9',1);
  for(let n=0;n<=80;n+=5){
   const y=base-unidad*n;
   linea(185,y,n%10?202:216,y,azul,2);
   if(n%10===0)rotulo(143,y,n,19,gris,true,43);
  }
  if(v>0){
   // El ancho horizontal constante permite calcular la parte sumergida de la pieza curvada.
   const borde=f=>230+14*Math.sin(f*6.1+.31)+5*Math.sin(f*15.7);
   ctx.save();ctx.beginPath();
   for(let i=0;i<=100;i++){const f=i/100;ctx.lineTo(borde(f),bajo-alto+f*alto)}
   for(let i=100;i>=0;i--){const f=i/100;ctx.lineTo(borde(f)+92.5,bajo-alto+f*alto)}
   ctx.closePath();ctx.clip();bloque(180,bajo-alto,189,alto,ocre,0);
   if(bajo>superficie)bloque(180,superficie,189,bajo-superficie,'#c88829',0);
   ctx.restore();
  }
  linea(181,superficie,367,superficie,azul,3);
  linea(180,131,180,base,tinta,4);linea(180,base,369,base,tinta,4);linea(369,131,369,base,tinta,4);
  rotulo(107,132,'mL',20,azul);
  if(v&&segundos>2.2){
   ctx.save();ctx.setLineDash([5,6]);linea(180,origen,429,origen,rojo,2);ctx.restore();
   if(aumento>20)flecha(405,origen,405,superficie,rojo,4);
  }
  const nota=modo==='masa'?'Masa de la pieza':modo==='densidad'?'Densidad de la pieza':v?'Volumen desplazado':'Primera lectura';
  const operacion=modo==='masa'?signo(peso)+' g':modo==='densidad'?peso+' g ÷ '+v+' mL':v?fin+' − '+a+' = '+v+' mL':a+' mL';
  bloque(496,156,363,178,claro,18);
  rotulo(677,193,nota,26,tinta,true,333);
  aparecer(entrada(segundos-(v?2.15:.8)),()=>{
   rotulo(677,247,operacion,33,azul,true,329);
   rotulo(677,295,modo==='densidad'?signo(peso/v)+' g/mL':v?'Lectura final de '+fin+' mL':'Nivel sin objeto',24,verde,true,332);
  });
 }
 function onda(segundos,longitud,periodo,modo='espacio'){
  const avance=modo==='espacio'?0:segundos/Number(periodo),ancho=+longitud*84,centro=246,origen=230;
  const perfil=x=>centro-55*Math.cos(2*Math.PI*((x-origen)/ancho-avance));
  function trazo(){
   ctx.beginPath();ctx.lineWidth=5;ctx.strokeStyle=azul;
   for(let x=87;x<=874;x+=2)ctx.lineTo(x,perfil(x));
   ctx.stroke();
  }
  linea(85,centro,876,centro,gris,2);
  if(modo==='espacio'){
   trazo();
   for(const x of [origen,origen+ancho]){circulo(x,perfil(x),8,rojo);linea(x,147,x,177,rojo,2)}
   const extremo=origen+ancho*entrada(segundos/2.4);
   if(extremo>origen+16)flecha(origen,150,extremo,150,rojo,4);
   for(let j=-1;j<=7;j++){
    let x=origen+j*84;linea(x,311,x,322,gris,2);rotulo(x,345,j,19,tinta);
   }
   rotulo(852,345,'m',20,gris);
   aparecer(entrada(segundos-1.3),()=>rotulo(782,149,signo(+longitud)+' m',26,rojo,true,118));
  }else{
   const x=origen+2*84;
   ctx.save();ctx.setLineDash([7,7]);linea(x,176,x,314,verde,3);ctx.restore();
   trazo();circulo(x,perfil(x),12,rojo);circulo(x,perfil(x),5,blanco);
   rotulo(480,148,'Período de '+signo(+periodo)+' s',26,verde,true,570);
   const valor=modo==='rapidez'?'Rapidez  '+signo(+longitud/+periodo)+' m/s':'Frecuencia  '+signo(1/+periodo)+' Hz';
   aparecer(entrada(segundos-.63),()=>rotulo(479,349,valor,24,azul,true,585));
  }
 }
 function recorrido(segundos,fin=8){
  const limite=+fin;
  const plano=t=>t<3?t*20:t<5?60:(8-t)*20;
  const x=t=>160+t*57,y=m=>326-2.5*m;
  const t=limite*luz((segundos-.2)/4.9);
  for(let j=0;j<=60;j+=20){
   linea(x(0),y(j),x(8),y(j),claro,3);rotulo(122,y(j),j,20,gris);
  }
  flecha(159,326,653,326,gris,3);flecha(159,326,159,136,gris,3);
  rotulo(96,146,'m',20,tinta,true,55);
  for(let j=0;j<=8;j++){linea(x(j),326,x(j),332,tinta,1.5);rotulo(x(j),351,j,20,gris)}
  rotulo(678,350,'min',19,gris,true,50);
  for(const [a,b,c]of [[0,3,verde],[3,5,azul],[5,8,rojo]]){
   const h=Math.min(b,t);
   if(t<a)continue;
   linea(x(a),y(plano(a)),x(h),y(plano(h)),c,6);
   circulo(x(a),y(plano(a)),6,c);
  }
  circulo(x(t),y(plano(t)),10,tinta);circulo(x(t),y(plano(t)),5,blanco);
  const col=t<3?verde:t<5?azul:rojo;
  bloque(691,153,190,162,claro,17);
  rotulo(786,187,t>=8?'Regresó':t<3?'Avanza':t<5?'Espera':'Vuelve',25,col,true,172);
  rotulo(786,234,signo(Math.round(t*10)/10)+' min',24,tinta,true,155);
  rotulo(786,278,signo(Math.round(plano(t)))+' m',27,tinta,true,155);
 }
 function cadena(segundos,paso,...cajas){
  const n=cajas.length;
  if(n<2||n>4)throw new Error('Se esperan de dos a cuatro grupos');
  const ancho=810/n,x=k=>480+(k-(n-1)/2)*ancho;
  const altura=112;
  for(let j=0;j<n;j++){
   let fr=entrada((segundos-.74*j)*1.4),c=[verde,azul,violeta,rojo][j],s=[claro,cielo,'#ede8ff',rosado][j];
   const [titulo,valor,unidad]=String(cajas[j]).split('~');
   if(j&&fr>0)flecha(x(j-1)+ancho/2-32,247,x(j-1)+ancho/2-32+62*fr,247,tinta,4);
   aparecer(fr,()=>{
    bloque(x(j)-ancho/2+34,247-altura*.78,ancho-68,altura*1.56,s,20);
    rotulo(x(j),206,titulo,25,tinta,true,ancho-78);
    if(valor)rotulo(x(j),253,valor,37,c,true,ancho-85);
    if(unidad)rotulo(x(j),300,unidad,21,c,true,ancho-81);
    if(+paso===j+1)bloque(x(j)-ancho*.25,334,ancho*.5,6,c,3);
   });
  }
 }

 const funciones={variacion,balanza,pares,sectores,espejo,promedio,probeta,onda,recorrido,cadena};
 return (nombre,valores,segundos)=>{
  if(!Object.hasOwn(funciones,nombre))return false;
  funciones[nombre](segundos,...valores);
  return true;
 };
};
