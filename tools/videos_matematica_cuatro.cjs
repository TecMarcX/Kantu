// Matemática de cuarto. Se construyen las figuras desde las medidas de cada problema.
module.exports=function matematicaCuatro({ctx,bloque,circulo,rotulo,entrada,luz,tinta,verde,azul,rojo,ocre,violeta,blanco}){
 const claro='#eef3f7',menta='#dbf5eb',agua='#deecff',crema='#fff0c6',plomo='#587381',malva='#eee7ff';
 function trazo(x,y,u,v,color=tinta,grosor=4){
  ctx.beginPath();ctx.lineWidth=grosor;ctx.lineCap='round';ctx.strokeStyle=color;ctx.moveTo(x,y);ctx.lineTo(u,v);ctx.stroke();
 }
 function placa(x,y,w,h,cadena,tinte=azul,fondo=agua,tam=32){
  bloque(x-w/2,y-h/2,w,h,fondo,12);rotulo(x,y,cadena,tam,tinte,true,w-16)
 }
 function paso(t,a,accion,lapso=.74){
  if(t<a)return;
  ctx.save();ctx.globalAlpha*=entrada((t-a)/lapso);accion();ctx.restore()
 }
 function raizMosaico(t,n){
  function losetas(x,y,k,color,fondo){
   for(let j=0;j<k*k;j++){
    const a=x+j%k*49,u=y+Math.floor(j/k)*49;
    const avance=entrada((t-.14*j)/.72);
    bloque(a+1,u+1,46,46,claro,6);
    if(avance>0){
     bloque(a+1,u+47-46*avance,46,46*avance,fondo,Math.min(6,20*avance));
     if(n<=2)paso(t,.16+.14*j,()=>rotulo(a+24,u+24,'2',24,color,true,34))
    }
   }
   paso(t,1.7,()=>{
    trazo(x+1,y+49*k+8,x+49*k-2,y+49*k+8,color,5);
    trazo(x+1,y+49*k+2,x+1,y+49*k+13,color,3);trazo(x+49*k-2,y+49*k+2,x+49*k-2,y+49*k+13,color,3);
    rotulo(x+49*k/2,y+49*k+32,n===1?'√'+(k*k*2):k+'√2',27,color,true,166)
   });
  }
  if(n<4){
   rotulo(180,151,'Área 18',25,verde);rotulo(376,151,'Área 8',25,azul);
   losetas(107,169,3,verde,menta);losetas(327,218,2,azul,agua);
   if(n===1){
    placa(655,179,376,50,'Cada cuadrado',tinta,claro,30);
    paso(t,.9,()=>placa(655,248,376,54,'Área = 2',azul,agua,33));
    paso(t,2.4,()=>placa(655,318,376,54,'Lado = √2',verde,menta,33));
   }else{
    const mostrar=n===2?['9 × 2 = 18','4 × 2 = 8','3 y 2 piezas por lado']:['√18 = √(9 × 2)','√8 = √(4 × 2)','3√2   y   2√2'];
    mostrar.forEach((s,i)=>paso(t,i*1.2,()=>placa(662,179+68*i,406,56,s,[verde,azul,tinta][i],[menta,agua,crema][i],33)))
   }
  }else{
   const avance=entrada((t-.5)/2.9);
   for(let i=0;i<5;i++){
    const color=i<3?verde:azul,x=157+i*130+(i<3?-57:57)*(1-avance);
    bloque(x,194,125,69,i<3?menta:agua,10);
    rotulo(x+62,228,'√2',36,color);trazo(x,277,x+125,277,color,6);
   }
   rotulo(480,153,'3√2 + 2√2',33,tinta);
   paso(t,2.65,()=>placa(480,326,530,58,'(3 + 2) × √2 = 5√2',violeta,malva,34));
  }
 }
 function horarioComun(t,n){
  const xx=h=>240+85*(h-8);
  function fin(x,y,color,incluido){
   circulo(x,y,11,color);if(!incluido)circulo(x,y,6,blanco);
  }
  function franja(y,txt,a,b,color,inicio,extremo){
   rotulo(133,y,txt,24,color,true,158);
   const f=entrada((t-inicio)/1.75);if(f<=0)return;
   trazo(xx(a),y,xx(a)+(xx(b)-xx(a))*f,y,color,8);
   fin(xx(a),y,color,true);if(f>.97)fin(xx(b),y,color,extremo);
  }
  for(let h=8;h<=15;h++){
   trazo(xx(h),n===3&&h===13?134:160,xx(h),320,n>=3&&(h===13||h===10)?'#d2c3ef':'#e2eaf1',n>=3&&(h===13||h===10)?5:2);
   rotulo(xx(h),145,h+' h',22,tinta)
  }
  if(n>=3)paso(t,.25,()=>bloque(xx(10),162,xx(13)-xx(10),154,'#efe9ffae',3));
  franja(190,'Sala',8,13,azul,0,false);
  if(n>=2)franja(247,'Equipo',10,15,verde,.36,true);
  if(n>=3)franja(301,'Coinciden',10,13,violeta,1.05,false);
  const notas=['','Desde las 8 hasta antes de las 13','El equipo admite también las 15','10 sí pertenece. 13 queda fuera.','[10, 13)     ·     13 − 10 = 3 horas'];
  paso(t,1.4,()=>placa(480,345,640,45,notas[n],n===4?violeta:tinta,n===4?malva:claro,25));
  if(n===4)paso(t,1.7,()=>{
   const a=xx(10)+85*3*luz((t-1.7)/3);
   if(a<xx(13)-10)circulo(a,301,7,ocre)
  });
 }
 function acumularLotes(t,n){
  const lotes=[3,6,12,24,48,96],x=i=>254+102*i;
  if(n===1){
   for(let i=0;i<5;i++){
    const f=entrada((t-.54*i)/1.4),cx=184+148*i,h=lotes[i]*2.92*f;
    if(h>0)bloque(cx-37,316-h,74,h,i===4?violeta:verde,Math.min(8,h/2));
    paso(t,.54*i,()=>rotulo(cx,294-h,lotes[i],31,tinta));
    rotulo(cx,343,'Día '+(i+1),24,plomo)
   }
   placa(301,160,349,46,'Se duplica cada día',azul,agua,26);return
  }
  rotulo(125,169,'S',31,verde);rotulo(125,244,'2S',31,azul);
  for(let i=0;i<6;i++){
   if(i<5)placa(x(i),169,82,52,lotes[i],verde,menta,31);
   if(i>0)paso(t,.2*i,()=>placa(x(i),244,82,52,lotes[i],azul,agua,31));
   if(i<4&&i>=0){rotulo(x(i)+51,169,'+',22,plomo);rotulo(x(i+1)+51,244,'+',22,plomo)}
   if(n>=3&&i>=1&&i<=4){
    paso(t,.39*i,()=>trazo(x(i)-25,264,x(i)+25,145,rojo,5));
   }
  }
  if(n<3)paso(t,1.34,()=>placa(480,326,623,60,'Multiplica la suma por la razón 2',tinta,claro,28));
  else paso(t,2.02,()=>placa(480,326,653,62,n===3?'2S − S = 96 − 3':'S = 93   ·   última entrega = 48',violeta,malva,34))
 }
function pendienteSierra(t,n){
  const f=entrada((t-.1)/2.15);
  const celeste='#e7f3f9';
  const x=(k)=>112+93*k,y=(k)=>306-46*k;
  ctx.beginPath();ctx.moveTo(72,288);ctx.lineTo(171,194);ctx.lineTo(206,211);ctx.lineTo(250,172);
  ctx.lineTo(342,253);ctx.lineTo(421,191);ctx.lineTo(536,283);ctx.lineTo(536,306);ctx.lineTo(72,306);ctx.closePath();ctx.fillStyle=celeste;ctx.fill();
  [0,1,2,3].forEach(i=>{
   trazo(x(0),y(i),x(4),y(i),'#c6dce7',2);
   rotulo(78,y(i),1250+10*i,18,plomo,true,57)
  });
  for(let i=0;i<=4;i++){
   trazo(x(i),y(0),x(i),y(3),'#c6dce7',2);
   rotulo(x(i),330,String(100*i),20,plomo)
  }
  rotulo(290,355,'Distancia horizontal en m',19,plomo);
  rotulo(218,139,'Altitud en m',20,plomo);
  trazo(x(0),y(3),x(4*f),y(3-2*f),azul,7);
  circulo(x(0),y(3),9,azul);circulo(x(4*f),y(3-2*f),9,azul);
  if(n>=2){
   paso(t,.53,()=>trazo(x(0),y(3),x(4),y(3),verde,4));
   paso(t,1.4,()=>trazo(x(4),y(3),x(4),y(1),rojo,5));
  }
  if(n===4){
   paso(t,1.15,()=>{trazo(x(2),y(2),x(2),y(0),violeta,4);trazo(x(0),y(2),x(2),y(2),violeta,4);circulo(x(2),y(2),10,violeta)})
  }
  const info=[[],['De 1280 m a 1260 m','400 m en horizontal','Ejes a escalas distintas'],['Avance = 400 m','Cambio = 1260 − 1280','Desnivel = −20 m'],['m = −20 / 400','m = −0,05','Pendiente = −5 %'],['A los 200 m','1280 − 0,05 × 200','Altitud = 1270 m']][n];
  info.forEach((s,i)=>paso(t,i*.88,()=>placa(708,174+i*71,366,56,s,[verde,azul,violeta][i],[menta,agua,malva][i],28)))
 }
 function centroEscala(t,n){
  const x=u=>307+25*u,y=v=>250-25*v;
  const figura=(k,c,f,rot)=>{
   const puntos=[[1,-1],[5,-1],[3,3]].map(([a,b])=>[x(k*a),y(k*b)]);
   ctx.beginPath();for(const [a,b]of puntos)ctx.lineTo(a,b);ctx.closePath();
   ctx.fillStyle=f;ctx.fill();ctx.strokeStyle=c;ctx.lineWidth=4;ctx.stroke();
   for(const [xx,yy]of puntos)circulo(xx,yy,5,c);
   if(rot)rotulo(puntos[2][0],puntos[2][1]+(k>0?-18:21),rot,21,c)
  }
  for(let i=-10;i<=13;i++)trazo(x(i),125,x(i),352,claro,2);
  for(let i=-4;i<=5;i++)trazo(52,y(i),644,y(i),claro,2);
  trazo(52,y(0),644,y(0),plomo,2);trazo(x(0),125,x(0),352,plomo,2);
  if(n!==1)for(const [u,v]of [[1,-1],[5,-1],[3,3]]){
   const k=n===4?-1:1.5;
   trazo(x(0),y(0),x(k*u),y(k*v),n===4?'#d0bae7':'#99b6e2',3)
  }
  if(n>=2){
   const f=entrada((t-.3)/3.12);
   const k=n===4?1-2*f:1+.5*f;
   if(Math.abs(k)>.01)figura(k,n===4?violeta:azul,n===4?'#d3c4f58f':'#9fc5ff80','')
  }
  figura(1,verde,'#99e3cfbd',n===1?'A':'');
  circulo(x(0),y(0),7,tinta);rotulo(x(0)-15,y(0)-16,'O',23,tinta);
  const notas=[[],['Centro O','Razón k','El punto O queda fijo'],['k = 3/2','De 4 cm a 6 cm','Mismo sentido'],['Longitud × 1,5','Área × 2,25','8 cm² pasan a 18 cm²'],['k = −1','Misma distancia','Lado opuesto']][n];
  notas.forEach((s,i)=>paso(t,i*1.1,()=>placa(780,173+i*70,254,55,s,[verde,azul,violeta][i],[menta,agua,malva][i],27)));
 }
 function cuartilesGrupo(t,n){
  const lista=[2,4,6,8,10,12,16,18];
  const x=i=>109+106*i;
  for(let i=0;i<8;i++){
   const c=i<4?azul:verde;
   paso(t,.13*i,()=>placa(x(i),169,82,54,lista[i],c,i<4?agua:menta,32));
  }
  if(n<4){
   const conectar=(i,y,s,c)=>{
    paso(t,.73+i*.19,()=>{
     const cx=x(i)+53;
     trazo(x(i),203,x(i),218,c,4);trazo(x(i),218,x(i+1),218,c,4);trazo(x(i+1),203,x(i+1),218,c,4);
     trazo(cx,218,cx,y-29,c,4);
     placa(cx,y,200,55,s,c,claro,26)
    })
   };
   if(n===1)paso(t,1.2,()=>placa(480,278,608,71,'8 observaciones de menor a mayor',tinta,claro,28));
   if(n>=2)conectar(3,267,'Q2 = 9',violeta);
   if(n===3){conectar(1,267,'Q1 = 5',azul);conectar(5,267,'Q3 = 14',verde)}
   if(n>1)paso(t,2.85,()=>rotulo(480,334,n===2?'(8 + 10) ÷ 2 = 9':'(4 + 6) ÷ 2 = 5       ·       (12 + 16) ÷ 2 = 14',27,tinta,true,824));
  }else{
   const xx=a=>118+45*(a-2);
   paso(t,.64,()=>{
    trazo(xx(2),266,xx(18),266,plomo,4);
    for(const v of [2,18])trazo(xx(v),248,xx(v),284,plomo,4);
    bloque(xx(5),234,xx(14)-xx(5),65,agua,2);
    for(const v of [5,9,14])trazo(xx(v),234,xx(v),299,v===9?violeta:azul,6);
    for(const v of [2,5,9,14,18])rotulo(xx(v),319,String(v),24,tinta);
   });
   paso(t,2.1,()=>rotulo(480,355,'Rango intercuartílico = 14 − 5 = 9',24,verde))
  }
 }
 const clases={raizMosaico,horarioComun,acumularLotes,pendienteSierra,centroEscala,cuartilesGrupo};
 return (nombre,parametros,t)=>{if(!Object.hasOwn(clases,nombre))return false;clases[nombre](t,...parametros);return true}
}
