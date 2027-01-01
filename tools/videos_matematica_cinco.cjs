// Comprobaciones gráficas y numéricas de Matemática de 5.º de secundaria.
module.exports=function matematicaCinco({ctx,bloque,circulo,rotulo,entrada,luz,tinta,verde,azul,rojo,ocre,violeta,blanco}){
 const humo='#edf2f6',menta='#d6f4e9',cielo='#deecff',lila='#f0eaff',arena='#ffedc0',gris='#596f7b',salmon='#ffe9df';
 function trazo(x,y,u,v,color=tinta,grosor=4){
  ctx.beginPath();ctx.lineWidth=grosor;ctx.lineCap='round';ctx.strokeStyle=color;ctx.moveTo(x,y);ctx.lineTo(u,v);ctx.stroke();
 }
 function placa(x,y,w,h,cadena,tinte=azul,fondo=cielo,tam=31){
  bloque(x-w/2,y-h/2,w,h,fondo,12);rotulo(x,y,cadena,tam,tinte,true,w-16)
 }
 function paso(t,a,accion,lapso=.74){
  if(t<a)return;
  ctx.save();ctx.globalAlpha*=entrada((t-a)/lapso);accion();ctx.restore()
 }
 function fraccionIntermedia(t,n){
  const x=z=>165+(z-.4)*21000,y=262;
  const a=x(2/5),b=x(3/7),c=x(5/12);
  trazo(86,y,869,y,tinta,5);
  paso(t,.35,()=>trazo(a+10,y,b-10,y,verde,8));
  [[a,'2/5'],[b,'3/7']].forEach(([u,v])=>{
   circulo(u,y,10,verde);circulo(u,y,6,blanco);rotulo(u,306,v,29,verde)
  });
  if(n===1){
   placa(480,174,528,63,'2/5  <  p/q  <  3/7',azul,cielo,36);
   paso(t,2.3,()=>rotulo(470,346,'q debe ser un entero positivo',23,tinta))
  }else if(n===2){
   paso(t,.4,()=>placa(480,151,590,49,'(2 + 3) / (5 + 7) = 5/12',violeta,lila,28));
   const k=entrada((t-1.1)/2.42);
   circulo(c,208+54*k,9,azul);
   paso(t,2,()=>rotulo(c,219,'5/12',27,azul));
   paso(t,3.45,()=>rotulo(480,347,'Comprueba     24 < 25      y      35 < 36',26,tinta))
  }else{
   placa(480,163,632,58,'2/5  <  5/12  <  3/7',violeta,lila,30);
   circulo(c,y,9,azul);rotulo(c,222,'5/12',27,azul);
   paso(t,1.32,()=>placa(480,336,421,49,'Denominador mínimo    12',verde,menta,26))
  }
 }
 function amortizarLote(t,n){
  const capital=[2400,1800,1200,600],i=n===1?0:n===2?2:3;
  for(let j=0;j<4;j++){
   const x=134+j*106;
   const h=capital[j]/16*entrada((t-j*.34)/1.82);
   if(h>0)bloque(x-35,324-h,70,h,i===j||n===3?azul:'#a3c8ee',5);
   paso(t,1.03+j*.36,()=>rotulo(x,304-h,capital[j],24,tinta));
   rotulo(x,350,'Mes '+(j+1),21,gris)
  }
  trazo(83,325,501,325,gris,3);
  const v=[[],['Saldo inicial del mes','S/ 2400 ÷ 4 meses','Capital por mes   S/ 600'],['Mes 3    S/ 1200','2 % × S/ 1200 = S/ 24','Cuota   S/ 600 + S/ 24'],['Interés mensual en soles','48 + 36 + 24 + 12','Suma de intereses   S/ 120']][n];
  v.forEach((s,j)=>paso(t,.7+j*1.25,()=>placa(706,174+75*j,355,59,s,j===2?verde:j===1?azul:tinta,j===2?menta:j===1?cielo:humo,26)))
 }
 function rectaTangente(t,n){
  const px=x=>125+x*65,py=y=>314-y*11;
  const v=n===1?0:n===2?-2.5*entrada(t/2.5):n===3?-4:-2.5;
  const raya=(a,b,c,d,tono,k)=>trazo(px(a),py(b),px(c),py(d),tono,k);
  for(let i=0;i<=5;i++)raya(i,-3,i,16,humo,2);
  for(let u=0;u<=16;u+=2)raya(-.5,u,5.5,u,humo,2);
  raya(-.6,0,5.5,0,gris,2);raya(0,-3,0,16,gris,2);
  for(let i=1;i<=5;i++)rotulo(px(i),335,i,18,gris);
  [4,8,12,16].forEach(i=>rotulo(103,py(i),i,18,gris));
  const k=luz(t/.9)*5.41;
  function camino(f,tono){
   ctx.save();ctx.beginPath();ctx.rect(83,131,413,232);ctx.clip();ctx.beginPath();
   for(let u=-.55;u<k+.15;u+=.025){
    if(u===-.55)ctx.moveTo(px(u),py(f(u)));else ctx.lineTo(px(u),py(f(u)));
   }
   ctx.lineWidth=5;ctx.strokeStyle=tono;ctx.stroke();ctx.restore()
  }
  camino(x=>.5*x*x+2,azul);camino(x=>3*x+v,verde);
  if(n===1)paso(t,1.6,()=>[3-Math.sqrt(5),3+Math.sqrt(5)].forEach(x=>circulo(px(x),py(3*x),7,rojo)));
  if(n===2||n===4)paso(t,2.15,()=>{
   ctx.save();ctx.setLineDash([5,5]);raya(0,6.5,3,6.5,violeta,2);raya(3,0,3,6.5,violeta,2);ctx.restore();
   circulo(px(3),py(6.5),8,violeta)
  });
  placa(700,167,353,51,'y = x²/2 + 2',azul,cielo,28);
  placa(700,235,353,51,v===0?'y = 3x':'y = 3x − '+String((-v).toFixed(1)).replace('.',','),verde,menta,28);
  paso(t,2.68,()=>placa(700,317,353,62,['','Dos cruces','Un punto en común','Ningún cruce','Contacto   (3; 6,5)'][n],violeta,lila,27))
 }
 function crecerDoble(t,n){
  const fin=[0,4,5,6][n],a=2**fin,b=fin*fin;
  const escala=124/Math.max(a,b+1);
  const inicio=fin===4?2:fin===5?3:4;
  for(let k=0;k<3;k++){
   const x=131+k*157,j=inicio+k;
   const alto=entrada((t-.46*k)/1.64);
   const barra=(u,valor,color)=>{
    const h=valor*escala*alto;
    if(h>0)bloque(u-22,319-h,44,h,color,4);
    paso(t,.75+.46*k,()=>rotulo(u,302-h,valor,22,color))
   };
   barra(x-25,2**j,azul);barra(x+25,j*j,verde);
   rotulo(x,345,'n = '+j,22,tinta)
  }
  trazo(70,320,510,320,gris,3);
  placa(701,165,335,52,'Exponencial    2ⁿ',azul,cielo,27);
  placa(701,231,335,52,'Cuadrado    n²',verde,menta,27);
  paso(t,2.8,()=>placa(701,317,335,60,'n = '+fin+'       '+a+(a===b?' = ':' > ')+b,violeta,lila,27))
 }
function giroAccesible(t,n){
  const cx=266,cy=244,esc=1.27,r=75*esc;
  const anillo=(x,y,a,c)=>{
   ctx.beginPath();ctx.arc(x,y,r,-Math.PI/2,-Math.PI/2+Math.PI*2*a);ctx.strokeStyle=c;ctx.lineWidth=4;ctx.stroke()
  };
  circulo(cx,cy,r,menta);
  anillo(cx,cy,luz(t/1.77),verde);
  if(n===1){
   const v=entrada((t-.5)/1.51);
   trazo(cx-r*v,cy,cx+r*v,cy,azul,5);
   rotulo(cx,cy-30,'150 cm',25,azul);
   paso(t,1.7,()=>{trazo(cx,cy,cx+r,cy,violeta,6);rotulo(cx+40,cy+32,'75 cm',20,violeta)});
   circulo(cx,cy,6,tinta)
  }else{
   const x=cx+(n===2?45:60)*esc,y=cy-(n===2?60:50)*esc,v=entrada((t-.5)/1.31);
   const w=entrada((t-1.33)/1.45);
   if(n===3){
    ctx.save();ctx.setLineDash([7,7]);ctx.strokeStyle=gris;ctx.lineWidth=2.5;ctx.strokeRect(cx-r,cy-r,r*2,r*2);ctx.restore()
   }
   trazo(cx,cy,cx+(x-cx)*v,cy,azul,4);trazo(x,cy,x,cy+(y-cy)*w,azul,4);
   rotulo((cx+x)/2,cy+20,n===2?'45':'60',19,azul);
   rotulo(x+(n===2?23:49),(cy+y)/2,n===2?'60':'50',19,azul);
   paso(t,2.1,()=>{
    const c=n===2?verde:rojo;
    trazo(cx,cy,x,y,c,5);circulo(x,y,7,c);
    rotulo(x+(n===2?23:49),y-18,n===2?'P':'Q',22,c)
   });
   circulo(cx,cy,6,tinta);
   rotulo(cx-12,cy+16,'C',22,tinta)
  }
  const placas=[[],['Diámetro de referencia','1,50 m = 150 cm','Radio   150 ÷ 2 = 75 cm'],
  ['P   (165; 170)','45² + 60² = 5625','5625 = 75²   ·   Borde'],['Q   (180; 160)','60² + 50² = 6100','6100 > 75²   ·   Fuera']][n];
  placas.forEach((v,i)=>paso(t,i*1.47,()=>placa(651,165+78*i,418,58,v,i===2?n===3?rojo:verde:i===1?azul:tinta,i===2?n===3?salmon:menta:i===1?cielo:humo,28)));
  rotulo(cx,361,n===1?'Medidas en centímetros':'C   (120; 110)',21,tinta)
 }
 function cintaCilindro(t,n){
  const k=entrada(t/4.75);
  if(n===1){
   const cx=264,cy=315,r=77,ry=25,h=148;
   const ovalo=(y,c,fondo)=>{
    ctx.beginPath();ctx.ellipse(cx,y,r,ry,0,0,Math.PI*2);
    ctx.fillStyle=fondo;ctx.fill();ctx.strokeStyle=c;ctx.lineWidth=3;ctx.stroke()
   };
   ovalo(cy,verde,menta);
   bloque(cx-r,cy-h,2*r,h,menta,0);
   for(const s of [-1,1])trazo(cx+s*r,cy,cx+s*r,cy-h,verde,3);
   ovalo(cy-h,verde,blanco);
   let previo;
   for(let j=0;j<=160*k;j++){
    const a=Math.PI*j/80-Math.PI/2;
    const x=cx+r*Math.sin(a),y=cy+ry*Math.cos(a)-h*j/160;
    if(previo&&(j<=80||j%8<4))trazo(...previo,x,y,j<=80?azul:violeta,5);
    previo=[x,y]
   }
   if(previo)circulo(...previo,6,rojo);
   trazo(cx+112,cy,cx+112,cy-h,tinta,3);
   for(let y of [cy,cy-h])trazo(cx+104,y,cx+120,y,tinta,3);
   rotulo(cx+154,cy-h/2,'10 cm',20,tinta);
   placa(685,178,295,53,'Contorno   24 cm',verde,menta,27);
   paso(t,1.8,()=>placa(685,251,295,53,'Frente de la cinta',azul,cielo,24));
   paso(t,3.85,()=>placa(685,324,295,53,'Tramo posterior',violeta,lila,24))
  }else{
   const x=133,y=316,w=360,h=150;
   bloque(x,y-h,w,h,menta,0);
   trazo(x,y-h,x+w,y-h,verde);trazo(x,y,x+w,y,verde);
   for(let u of [x,x+w]){
    ctx.save();ctx.setLineDash([8,6]);trazo(u,y,u,y-h,violeta);ctx.restore()
   }
   rotulo(x+w/2,345,'24 cm',23,verde);rotulo(91,242,'10 cm',21,violeta);
   if(n>2){
    trazo(x,y,x+w*k,y-h*k,azul,5);
    circulo(x,y,7,rojo);circulo(x+w*k,y-h*k,7,rojo)
   }
   const elementos=n===2?['Una vuelta','Base   24 cm','Altura   10 cm']:['Longitud al cuadrado','24² + 10² = 676','√676 = 26 cm'];
   elementos.forEach((s,i)=>paso(t,1.58*i,()=>placa(709,172+i*75,318,58,s,i===2?verde:azul,i===2?menta:cielo,27)))
  }
 }
 function informeEducacion(t,n){
  const filas=[['Quintil I',15.4,15.6],['Quintil V',52,52.3]];
  const lectura=i=>i.toFixed(1).replace('.',',');
  const etiquetas=['Comentario · p. 44','Cuadro 2.9 · p. 45'];
  const colores=[azul,verde];
  const ejemplos=n===1?[0]:n===2?[1]:[0,1];
  for(let j=0;j<2;j++){
   const x=173+j*172;
   rotulo(x,353,filas[j][0],22,tinta);
   ejemplos.forEach((a,k)=>{
    const cx=x+(n===3?64*k-32:0),dato=filas[j][a+1],h=dato*2.83*entrada((t-.33*j-.55*k)/2.4);
    if(h>0)bloque(cx-23,323-h,46,h,colores[a],4);
    paso(t,1.02+.33*j+.55*k,()=>rotulo(cx,305-h,lectura(dato),23,colores[a]))
   })
  }
  trazo(82,324,432,324,gris,3);
  if(n<3){
   placa(674,160,403,54,etiquetas[n-1],colores[n-1],n===1?cielo:menta,26);
   paso(t,1.56,()=>placa(674,234,403,54,n===1?'52,0 % − 15,4 %':'52,3 % − 15,6 %',tinta,humo));
   paso(t,3,()=>placa(674,320,403,62,n===1?'36,6 puntos porcentuales':'36,7 puntos porcentuales',violeta,lila,26))
  }else{
   placa(674,160,405,54,'Texto   36,6 puntos',azul,cielo,26);
   paso(t,.76,()=>placa(674,232,405,54,'Cuadro   36,7 puntos',verde,menta,26));
   paso(t,2.84,()=>placa(674,318,405,62,'Diferencia    0,1 punto',violeta,lila,26))
  }
 }
 function tresMonedas(t,n){
  const arriba=['CCC','CCS','CSC','CSS'],abajo=['SCC','SCS','SSC','SSS'];
  [arriba,abajo].forEach((lista,j)=>lista.forEach((v,i)=>{
   const x=70+i*110,y=165+j*79;
   const uno=v[0]===v[1],dos=v[1]===v[2],resalta=n===2?uno:n===3?dos:n===4?uno&&dos:false;
   const tonos=n===2?[azul,cielo]:n===3?[verde,menta]:[violeta,lila];
   paso(t,.17*(i+j*4),()=>{
    bloque(x-4,y-26,106,58,humo,10);
    if(resalta)paso(t,1.35,()=>bloque(x-4,y-26,106,58,tonos[1],10));
    for(let k=0;k<3;k++)rotulo(x+16+33*k,y,v[k],25,resalta?tonos[0]:tinta);
    if(resalta)paso(t,1.65,()=>trazo(x+(n===3?35:4),y+20,x+(n===2?61:94),y+20,tonos[0],4))
   })
  }));
  const texto=[[],['Tres lanzamientos','2 × 2 × 2 = 8'],['Primera igual a segunda','4 de 8'],['Segunda igual a tercera','4 de 8'],['Se cumplen las dos','2 de 8']][n];
  placa(698,166,349,56,texto[0],tinta,humo,25);
  paso(t,2.1,()=>placa(698,245,349,57,texto[1],n===2?azul:n===3?verde:violeta,n===2?cielo:n===3?menta:lila,29));
  paso(t,.56,()=>rotulo(480,334,n===4?'P(ambas) = 2/8 = 1/4':'C   cara         S   sello',27,tinta))
 }
 const todas={fraccionIntermedia,amortizarLote,rectaTangente,crecerDoble,giroAccesible,cintaCilindro,informeEducacion,tresMonedas};
 return (nombre,args,t)=>{
  if(!Object.hasOwn(todas,nombre))return false;
  todas[nombre](t,...args);return true
 };
}
