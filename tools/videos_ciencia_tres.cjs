// Modelos de aula, magnitudes y mediciones para Ciencia y Tecnología.
module.exports=function cienciaTres({ctx,recta,bloque,circulo,rotulo,luz,entrada,tinta,verde,azul,rojo,ocre,violeta,blanco}){
 const hielo='#e7f1ff',hoja='#dbf5ec',gris='#537484',fondo='#edf4f4';
 function linea(x,y,x2,y2,c,a=4){
  ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(x2,y2);ctx.lineWidth=a;
  ctx.lineCap='round';ctx.strokeStyle=c;ctx.stroke();
 }
 function poligono(p,c){
  ctx.beginPath();p.forEach(([x,y],j)=>j?ctx.lineTo(x,y):ctx.moveTo(x,y));
  ctx.closePath();ctx.fillStyle=c;ctx.fill();
 }
 function medida(x,y,fin,dato,c=azul){
  linea(x,y,fin,y,c,3);
  for(const v of [x,fin])linea(v,y-7,v,y+7,c,3);
  rotulo((x+fin)/2,y+25,dato,23,c,true,Math.abs(fin-x)+10);
 }
 function placa(t,x,y,w,nota,c=verde){
  ctx.save();ctx.globalAlpha=entrada(t);
  bloque(x-w/2,y-24,w,48,c,13);
  rotulo(x,y,nota,25,blanco,true,w-22);
  ctx.restore();
 }
 function balanzaEscolar(t,izquierda,brazo1,derecha,brazo2,nota,inicio=0){
  const x=370,y=181,k=20;
  // En la barra horizontal el giro se decide por la diferencia de momentos.
  // La oscilación amortiguada solo ilustra hacia qué lado se inclina la balanza.
  const a=+izquierda,b=+derecha,v=+brazo1,w=+brazo2;
  const transicion=+inicio?entrada((t-.3)/2.1):1;
  const actual=+inicio+(w-inicio)*transicion;
  const cambio=b*actual-a*v,plazo=Math.max(0,t-.55);
  const giro=Math.max(-.15,Math.min(.15,cambio*.00155))*(1-Math.cos(4*plazo)*Math.exp(-plazo*1.6));
  const punto=(d)=>[x+d*k*Math.cos(giro),y+d*k*Math.sin(giro)];
  poligono([[x,y],[x-41,332],[x+41,332]],hielo);
  linea(x-69,334,x+69,334,tinta,9);
  linea(...punto(-13.3),...punto(13.3),tinta,8);
  for(let n=-13;n<=13;n++){
   const [u,vv]=punto(n);linea(u,vv,u,vv+(n%4?6:12),gris,2);
  }
  circulo(x,y,12,violeta);circulo(x,y,4,blanco);
  for(const [d,m,c] of [[-v,a,azul],[actual,b,verde]]){
   const [xx,yy]=punto(d);
   linea(xx,yy,xx-50,yy+91,c,3);linea(xx,yy,xx+50,yy+91,c,3);
   circulo(xx,yy,6,c);
   const h=m*1.34;
   bloque(xx-33,yy+90-h,66,h,c,6);
   linea(xx-55,yy+91,xx+55,yy+91,c,7);
   rotulo(xx,yy+117,m+' g',23,c,true,117);
   rotulo(xx,yy-26,Math.round(Math.abs(d)*10)/10===Math.abs(d)?String(Math.abs(d)).replace('.',',')+' cm':Math.abs(d).toFixed(1).replace('.',',')+' cm',23,c,true,112);
  }
  bloque(691,144,205,191,fondo,20);
  rotulo(794,171,'Masa × brazo',22,tinta,true,185);
  rotulo(794,211,a+' × '+v+' = '+a*v,23,azul,true,184);
  rotulo(794,246,b+' × '+actual.toLocaleString('es-PE',{maximumFractionDigits:1}).replace('.',',')+(Number.isInteger(b*actual)?' = ':' ≈ ')+Math.round(b*actual),23,verde,true,184);
  placa(t-2.45,794,300,184,nota,Math.abs(cambio)<.001?verde:violeta);
 }
 function sombraAlero(t,antes,despues,subida,base,leyenda){
  const profundidad=Number(antes)+(Number(despues)-Number(antes))*entrada((t-.45)/2.6);
  const razon=Number(subida)/Number(base),unidad=17,alto=razon*profundidad;
  const x=548,y=173,fin=x-profundidad*unidad;
  bloque(x,y-26,31,206,tinta,4);
  bloque(x-4,y,39,175,'#fff0c2',3);
  bloque(x-4,y,39,Math.max(.2,alto*unidad),hoja,3);
  if(profundidad>0)poligono([[fin,y],[x,y],[x,y+alto*unidad]],'#d1eee6');
  ctx.save();ctx.beginPath();ctx.rect(57,122,491,239);ctx.clip();
  for(let i=0;i<5;i++){
   const yf=y+alto*unidad+i*42;
   const xf=x-(yf-119)/razon;
   const distancia=Math.hypot(x-xf,yf-119);
   const avance=(.25*t+.61+i*.1)%1;
   linea(xf,119,x,yf,i?'#f8cd70':'#ce5136',i?3:4);
   const u=xf+(x-xf)*avance,v=119+(yf-119)*avance;
   if(distancia>50)recta(u-20/Math.hypot(1,razon),v-20*razon/Math.hypot(1,razon),u,v,i?ocre:rojo,3);
  }
  ctx.restore();
  if(profundidad>0){
   linea(fin,y,x+30,y,azul,8);circulo(fin,y,6,azul);
   rotulo((fin+x)/2,y-24,profundidad.toFixed(1).replace(',','.').replace('.0','').replace('.',',')+' cm',23,azul,true,140);
   linea(x+43,y,x+43,y+alto*unidad,verde,4);
   linea(x+36,y,x+50,y,verde,3);linea(x+36,y+alto*unidad,x+50,y+alto*unidad,verde,3);
  }
  bloque(624,144,266,202,fondo,18);
  rotulo(757,177,'Descenso / avance',21,tinta,true,236);
  rotulo(757,209,subida+' / '+base,28,rojo,true,232);
  rotulo(757,249,'Sombra vertical',21,tinta,true,231);
  rotulo(757,282,alto.toFixed(1).replace('.0','').replace('.',',')+' cm',32,verde,true,220);
  rotulo(757,321,leyenda,21,gris,true,233);
 }
 function caudalCentro(t,paso){
  const modo=+paso,bases=[7.38,8.90,7.92],nombres=['Histórico','Nov. 2025','Nov. 2026'];
  const colores=[azul,violeta,verde];
  rotulo(480,144,'Río Chancay-Huaral   ·   Estación Santo Domingo   ·   m³/s',24,tinta,true,828);
  for(let i=0;i<3;i++){
   const y=193+i*51,w=bases[i]*59,a=entrada((t-i*.4)/1.35);
   rotulo(202,y,nombres[i],22,tinta,true,136,'right');
   bloque(222,y-18,545,36,fondo,8);
   if(a>0)bloque(222,y-18,w*a,36,colores[i],8);
   rotulo(820,y,bases[i].toFixed(2).replace('.',','),24,colores[i],true,94);
  }
  if(modo===1||modo===2){
   const valor=modo===1?1:0;
   ctx.save();ctx.setLineDash([4,5]);
   linea(222+59*bases[valor],168,222+59*bases[valor],319,tinta,2);ctx.restore();
  }
  placa(t-1.9,480,344,modo===0?674:740,[
    'Tres referencias para noviembre',
    '(7,92 − 8,90) ÷ 8,90 × 100 ≈ −11,0 %',
    '(7,92 − 7,38) ÷ 7,38 × 100 ≈ +7,3 %',
    'Baja interanual y aumento frente al histórico'
   ][modo],modo===1?violeta:verde);
 }
 function llegadas(t,modelo,paso){
  const vals=modelo==='A'?[-6,-1,1,6]:[-2,-1,2,3];
  const n=+paso,correctos=vals.filter(v=>Math.abs(v)<=3).length;
  const x=v=>480+55*v;
  rotulo(480,149,'Modelo '+modelo+'   ·   Posiciones finales en centímetros',24,tinta,true,835);
  bloque(x(-3)-2,177,334,110,hoja,13);
  linea(87,248,872,248,tinta,4);
  for(let i=-6;i<=6;i++){
   const p=x(i);
   linea(p,241,p,255,tinta,3);
   rotulo(p,276,String(i).replace('-','−'),22,tinta);
  }
  for(let i=0;i<4;i++){
   const v=vals[i],p=x(v),caida=luz((t-.22-i*.56)/.72),c=Math.abs(v)<=3?verde:rojo;
   if(!caida)continue;
   const alto=228-69*(1-caida**2);
   circulo(p,alto,15,c);circulo(p-4,alto-5,4,blanco);
   if(caida>=.96)rotulo(p,190,(v>0?'+':'−')+Math.abs(v),23,c);
  }
  const etiquetas=['Zona válida de −3 a +3 cm',correctos+' de 4 llegadas válidas',modelo==='A'?'(−6 − 1 + 1 + 6) ÷ 4 = 0 cm':'(−2 − 1 + 2 + 3) ÷ 4 = 0,5 cm',modelo==='A'?'Distancia máxima al centro de 6 cm':'Distancia máxima al centro de 3 cm'];
  placa(t-2.65,480,332,591,etiquetas[n],n===1&&correctos<4?violeta:verde);
 }
 const escenas={balanzaEscolar,sombraAlero,caudalCentro,llegadas};
 return function animarCienciaTres(nombre,datos,segundos){
  if(!Object.hasOwn(escenas,nombre))return false;
  escenas[nombre](segundos,...datos);
  return true;
 };
};
