// Movimiento con variables y escalas explícitas en las videoclases de ciencias.
module.exports=function experimentos({ctx,recta,bloque,circulo,rotulo,luz,tinta,azul,verde,rojo,ocre,violeta,blanco}){
 const cielo='#e8f2ff',menta='#ddf3ec',gris='#64808e';
 const tiempo=(t,duracion=4.45)=>luz((t-.75)/duracion);
 const numero=(x,k=2)=>String(Number(x.toFixed(k))).replace('.',',');
 function linea(x,y,a,b,c=tinta,g=3){
  ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(a,b);ctx.strokeStyle=c;ctx.lineWidth=g;ctx.lineCap='round';ctx.stroke();
 }
 function placa(x,y,w,nombre,dato,color=azul,fondo=cielo){
  bloque(x-w/2,y,w,90,fondo,17);
  rotulo(x,y+25,nombre,22,color,true,w-22);
  rotulo(x,y+61,dato,30,tinta,true,w-20);
 }
 function rodar(segundos,giros,avance,modo='giros'){
  giros=Number(giros);avance=Number(avance);
  if(!(giros>0&&giros<=3&&avance>0))throw new Error('Giros o distancia sin definir');
  // La distancia en píxeles es r por el ángulo recorrido en radianes.
  const r=Math.min(68,681/(2*Math.PI*giros)),tramo=2*Math.PI*r;
  const vueltas=giros*tiempo(segundos),a=vueltas*2*Math.PI;
  const x0=480-giros*tramo/2,x=x0+r*a,y=301-r;
  linea(x0-68,301,960-x0+68,301,gris,3);
  if(vueltas>0)linea(x0,301,x,301,verde,9);
  for(let i=0;i<=Math.floor(giros);i++){
   const xx=x0+tramo*i;
   linea(xx,302,xx,320,tinta,3);
   rotulo(xx,344,modo==='contactos'?'Contacto '+(i+1):numero(i*avance)+' cm',22,tinta,true,153);
  }
  if(giros%1){
   linea(960-x0,302,960-x0,320,tinta,3);
   rotulo(960-x0,344,numero(giros*avance)+' cm',22,verde,true,106);
  }
  circulo(x,y,r,azul);circulo(x,y,r-5,cielo);
  for(let i=0;i<8;i++){
   const alfa=a+Math.PI*i/4;
   linea(x,y,x-(r-4)*Math.sin(alfa),y+(r-4)*Math.cos(alfa),i===0?rojo:gris,i===0?5:1.7);
  }
  circulo(x,y,6,tinta);
  circulo(x-r*Math.sin(a),y+r*Math.cos(a),8,rojo);
  const lectura=modo==='contactos'?'Giros completos   '+Math.floor(vueltas)+' de '+giros:'Avance   '+numero(avance*vueltas,1)+' cm';
  rotulo(480,r<54?164:138,'Una vuelta   '+numero(avance)+' cm     ·     '+lectura,24,verde,true,736);
 }
 function vaiven(segundos,cruces){
  const pasos=Number(cruces),avance=pasos*tiempo(segundos),ciclos=avance/2;
  const x=259,y=150,r=171,angulo=.375*Math.sin(ciclos*Math.PI*2),fin=x+r*Math.sin(angulo),alto=y+r*Math.cos(angulo);
  linea(152,145,364,145,tinta,7);
  ctx.save();ctx.setLineDash([6,7]);linea(x,y,x,y+r+28,gris,2);ctx.restore();
  ctx.beginPath();ctx.arc(x,y,r,Math.PI/2-.38,Math.PI/2+.38);ctx.strokeStyle='#bcd6ee';ctx.lineWidth=5;ctx.stroke();
  linea(x,y,fin,alto,tinta,4);circulo(x,y,7,tinta);
  circulo(fin,alto,19,verde);circulo(fin-6,alto-6,5,menta);
  const signo=Math.cos(ciclos*2*Math.PI),sentido=Math.sign(signo);
  if(Math.abs(signo)>.15)recta(fin+sentido*27,alto,fin+sentido*(43+39*Math.abs(signo)),alto,rojo,5);
  bloque(442,137,438,220,cielo,17);
  rotulo(661,167,'Pasos por el centro',26,tinta,true,378);
  for(let i=0;i<=Math.min(Math.floor(avance),4);i++){
   const xx=496+i*82,k=i%2===0?1:-1;
   recta(xx-21*k,214,xx+21*k,214,k>0?verde:violeta,5);
   rotulo(xx,257,numero(.8*i)+' s',23,tinta,true,79);
  }
  rotulo(661,319,'Ciclos completos   '+Math.floor(ciclos),27,verde,true,384);
 }
 function aguacero(segundos,intensidad,baseA,baseB){
  const t=tiempo(segundos,4.05),h=Number(intensidad);
  for(const [i,n] of [Number(baseA),Number(baseB)].entries()){
   const x=255+i*444,w=n*77;
   if(w>367||h>10||w<=0)throw new Error('Revisar la escala de la lluvia');
   const y=291-10*h*t;
   bloque(x-w/2,y,w,291-y+1,'#a1d3fe',0);
   for(let j=0;j<4*n;j++){
    const f=(segundos*1.6+(j*17%31)/31)%1;
    const xx=x-w/2+(j+.5)*w/(4*n),yy=137+(y-155)*f;
    if(t<1&&segundos>=.4)linea(xx,yy,xx,yy+12,azul,3);
   }
   linea(x-w/2,184,x-w/2,291);linea(x-w/2,291,x+w/2,291);linea(x+w/2,291,x+w/2,184);
   if(t>0)linea(x-w/2+2,y,x+w/2-2,y,azul,4);
   rotulo(x,324,n+' m²',24,tinta);
   rotulo(x,356,numero(n*h*t,1)+(numero(n*h*t,1)==='1'?' litro':' litros'),23,azul);
   if(t===1)rotulo(x,h<5?251:291-h*5,numero(h*t,1)+' mm',25,tinta,true,w-7);
  }
 }
 function lluviaAcumulada(segundos,fase){
  const t=tiempo(segundos,4.6),etapa=Number(fase);
  const inst=etapa===1?30*t:etapa===2?30+60*t:90;
  const x=v=>132+v*4.47,y=v=>327-v*10.9,valor=v=>v<=30?v/5:6+(v-30)*.15;
  for(const cantidad of [0,6,15]){
   linea(125,y(cantidad),555,y(cantidad),'#c7dbdf',2);
   rotulo(88,y(cantidad),cantidad,22,gris);
  }
  recta(132,327,132,132,tinta,3);recta(132,327,583,327,tinta,3);
  rotulo(81,135,'mm',21,tinta);
  for(const [minutos,reloj] of [[0,'9 h'],[30,'9 h 30'],[90,'10 h 30']]){
   linea(x(minutos),326,x(minutos),334,tinta,2);rotulo(x(minutos),354,reloj,22,tinta);
  }
  const xx=Math.min(30,inst);
  linea(x(0),y(0),x(xx),y(valor(xx)),azul,6);
  if(inst>30)linea(x(30),y(6),x(inst),y(valor(inst)),verde,6);
  for(const m of [0,30,90])if(m<=inst)circulo(x(m),y(valor(m)),7,tinta);
  circulo(x(inst),y(valor(inst)),10,rojo);
  placa(742,137,277,'Acumulado',numero(valor(inst),1)+' mm');
  const msg=['','6 mm en 30 min','9 mm en 60 min','15 mm en 90 min'][etapa];
  if(etapa===3||t===1)placa(742,253,277,etapa===3?'En total':'En este tramo',msg,verde,menta);
 }
 function eco(segundos,lado){
  const proporcion=tiempo(segundos,4.6),x=364,izq=127,der=838;
  const transcurrido=proporcion*(lado==='izquierda'?.2:.4);
  for(const borde of [izq,der]){
   bloque(borde-10,150,20,172,gris,4);
   for(let i=0;i<6;i++)linea(borde-5,164+26*i,borde+5,155+26*i,blanco,2);
  }
  linea(x,168,x,317,tinta,3);circulo(x,240,17,tinta);circulo(x,240,7,ocre);
  const tramo=(fin,limite,c)=>{
   const p=luz(transcurrido/limite)*2,ir=Math.min(1,p),retornar=Math.max(0,p-1),d=fin-x;
   const a=x+d*ir,b=fin-d*retornar;
   if(Math.abs(a-x)>22)recta(x,209,a,209,c,5);
   if(Math.abs(b-fin)>22)recta(fin,271,b,271,c,5);
   circulo(p<=1?a:b,p<=1?209:271,10,c);
   rotulo((x+fin)/2,174,transcurrido>=limite?numero(limite)+' s en total':'Ida y vuelta',22,c,true,Math.abs(d)-26);
   if(transcurrido>=limite)rotulo((x+fin)/2,306,limite===.2?'34 m':'68 m',25,c,true,Math.abs(d)-14);
  };
  if(lado!=='derecha')tramo(izq,.2,azul);
  if(lado!=='izquierda')tramo(der,.4,verde);
  rotulo(480,348,'Reloj simulado   '+numero(transcurrido,2)+' s',25,tinta);
 }
 function redLocal(segundos,fase){
  const tramos=[['Mañana',6,4,10],['Tarde',14,6,10],['Noche',0,8,18]];
  const eje=318,esp=6.3,aparece=tiempo(segundos,2.4);
  rotulo(117,147,'MWh',22,tinta);
  for(const [i,nombre,c]of [[0,'Solar',ocre],[1,'Viento',verde],[2,'Demanda',violeta]]){
   bloque(222+197*i,136,24,20,c,5);rotulo(319+197*i,146,nombre,21,tinta);
  }
  for(const [i,[etapa,sol,viento,demanda]]of tramos.entries()){
   const x=219+i*253;
   const foco=i===fase-1||fase===0;
   ctx.save();ctx.globalAlpha=foco?1:.34;
   const res=esp*aparece;
   if(sol)bloque(x-74,eje-sol*res,64,sol*res,ocre,1);
   bloque(x-74,eje-(sol+viento)*res,64,viento*res,verde,2);
   bloque(x+10,eje-demanda*res,64,demanda*res,violeta,2);
   if(aparece===1){
    rotulo(x-42,eje-(sol+viento)*res-14,sol+viento,21,tinta);
    rotulo(x+42,eje-demanda*res-14,demanda,21,tinta);
   }
   linea(x-87,eje,x+87,eje,tinta,2);rotulo(x,346,etapa,22,tinta);ctx.restore();
  }
 }
 const escenas={eco,redLocal,rodar,vaiven,aguacero,lluviaAcumulada};
 return function(nom,args,t){
  if(!Object.hasOwn(escenas,nom))return false;
  escenas[nom](t,...args);
  return true;
 }
}
