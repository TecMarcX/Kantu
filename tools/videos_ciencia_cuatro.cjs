// Indagación, energía y tecnología. Magnitudes y datos de práctica en las escenas.
module.exports=function cienciaCuatro({ctx,bloque,circulo,rotulo,entrada,luz,tinta,verde,azul,rojo,ocre,violeta,blanco,recta}){
 const cielo='#dfedfc',menta='#d8f3e8',arena='#fff0c9',salmon='#ffe7df',palido='#eef2f7',morado='#f1eaff',gris='#66818d';
 function linea(x,y,z,w,c=tinta,h=4){
  ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(z,w);ctx.lineCap='round';ctx.strokeStyle=c;ctx.lineWidth=h;ctx.stroke();
 }
 function nota(x,y,w,s,c=tinta,f=palido,tam=28,h=53){
  bloque(x-w/2,y-h/2,w,h,f,13);
  rotulo(x,y,s,tam,c,true,w-16)
 }
 function paso(t,i,fn){if(t<i)return;ctx.save();ctx.globalAlpha*=entrada((t-i)/.78);fn();ctx.restore()}
 function vasosPrueba(t,n){
  const vol=n===3?[29,30,31]:[40,30,20],cupo=50;
  for(let i=0;i<3;i++){
   const x=167+157*i,a=Math.min(1,luz(t/3.75));
   const nivel=vol[i]*a;
   rotulo(x,143,['Salida A','Salida B','Salida C'][i],21,tinta);
   bloque(x-37,166,74,11,gris,3);bloque(x-7,170,14,13,gris,3);
   if(a<1){
    const avance=(t*vol[i]*.086)%1;
    circulo(x,189+avance*avance*(127-nivel*2.4),5,azul)
   }
   const base=326,y=base-nivel*2.4;
   bloque(x-49,204,98,122,palido,5);
   if(nivel>.05)bloque(x-49,y,98,base-y,cielo,2);
   if(n>=2)bloque(x-48,base-35*2.4,97,24,'#4fb87a68',1);
   for(let j=0;j<=cupo;j+=5){
    linea(x-49,base-j*2.4,x-(j%10?43:35),base-j*2.4,gris,1.5);
    if(j%10===0)rotulo(x-62,base-j*2.4,j,14,gris,true,26)
   }
   linea(x-49,201,x-49,326,gris,3);linea(x+49,201,x+49,326,gris,3);linea(x-49,326,x+49,326,gris,3);
   linea(x-47,y,x+47,y,azul,3);
   rotulo(x,349,Math.round(nivel)+' mL',23,azul,true,116)
  }
  const datos=[[],['Medición en 1 min','Total = 90 mL','Media = 30 mL'],['Meta de cada salida','De 25 a 35 mL','Solo B cumple'],['Nueva distribución','Media = 30 mL','Cumplen A, B y C']][n];
  datos.forEach((s,i)=>paso(t,i===0?.2:n===2?i*2:3.1+.54*i,()=>nota(735,172+i*74,318,s,i===2&&n===2?rojo:i===2?verde:tinta,i===2&&n===2?salmon:i===2?menta:palido,28,60)));
 }
 function doblarPapel(t,n){
  const mostrar=(cx,plegar,color,etiqueta,maximo)=>{
   rotulo(cx,144,etiqueta,26,color);
   const sag=entrada((t-.8)/2.85)*maximo*2.5;
   for(const x of [cx-147,cx+101])bloque(x,242,46,64,gris,5);
   linea(cx-160,238,cx+160,238,'#d1dce2',4);
   const curva=desfase=>{
    ctx.beginPath();ctx.strokeStyle=color;ctx.lineWidth=plegar?4:7;
    ctx.moveTo(cx-130,238-desfase);ctx.quadraticCurveTo(cx,238+2*sag-desfase,cx+130,238-desfase);ctx.stroke()
   };
   curva(0);if(plegar){curva(7);curva(14)}
   const yy=238+sag-(plegar?14:0)-44;
   bloque(cx-41,yy,82,43,'#f1b245',6);
   rotulo(cx,yy+21,'Carga',20,tinta,true,78);
   if(n>=2){
    paso(t,1.3,()=>{
     const x=cx+68;
     linea(cx,238+sag,x,238+sag,gris,2);
     linea(x,238,x,238+sag,rojo,3);
     linea(x-10,238,x+10,238,rojo,3);
     linea(x-10,238+sag,x+10,238+sag,rojo,3)
    });
    paso(t,3.55,()=>nota(cx,340,347,plegar?'6, 4 y 5 mm':'13, 15 y 14 mm',color,plegar?menta:cielo,24,43))
   }else{
    paso(t,1.45,()=>{
     if(!plegar)linea(cx-67,334,cx+67,334,color,6);
     else for(let j=0;j<8;j++)linea(cx-68+17*j,j%2?350:321,cx-68+17*(j+1),j%2?321:350,color,5)
    })
   }
  };
  if(n<3){mostrar(278,false,azul,'Papel plano',14);mostrar(682,true,verde,'Papel plegado',5)}
  else{
   const datos=[[13,15,14],[6,4,5]];
   for(let i=0;i<2;i++){
    rotulo(164,175+76*i,i?'Plegado':'Plano',26,tinta,true,149);
    for(let k=0;k<3;k++){
     const f=entrada((t-k*.4)/1.5);
     bloque(273+k*132,148+i*76,114,54,palido,8);
     if(f>0)bloque(273+k*132,148+i*76,114*f,54,i?menta:cielo,8);
     paso(t,k*.4,()=>rotulo(330+k*132,175+i*76,datos[i][k],31,i?verde:azul))
    }
    paso(t,1.7+i*.55,()=>nota(781,175+i*76,193,i?'Media 5 mm':'Media 14 mm',i?verde:azul,i?menta:cielo,24));
   }
   paso(t,3,()=>nota(480,330,539,'14 mm − 5 mm = 9 mm',violeta,morado,31,56));
  }
 }
 function calorCiclo(t,n){
  const y=247;
  bloque(81,193,151,108,salmon,17);rotulo(156,220,'Calor',25,rojo);rotulo(156,256,'1500 J',31,rojo);
  bloque(303,186,184,122,palido,19);rotulo(395,286,'Máquina',22,tinta);
  recta(237,y,295,y,rojo,6);
  const giro=t*1.7;
  circulo(395,231,32,gris);circulo(395,231,24,blanco);
  for(let i=0;i<4;i++)linea(395,231,395+26*Math.cos(giro+i*Math.PI/2),231+26*Math.sin(giro+i*Math.PI/2),gris,5);
  circulo(395,231,7,ocre);
  circulo(243+44*((t*.77)%1),y,6,ocre);
  paso(t,.75,()=>{
   recta(497,226,612,173,verde,6);nota(747,173,242,n===1?'Trabajo útil':'Trabajo 450 J',verde,menta,27,62);
   recta(497,266,612,317,azul,6);nota(747,317,242,'Calor 1050 J',azul,cielo,27,62);
  });
  if(n>=2)paso(t,1.5,()=>nota(704,246,360,n===2?'1500 − 1050 = 450':'450 / 1500 = 30 %',violeta,morado,28));
  if(n===3)paso(t,2.5,()=>{
   bloque(83,337,377,21,cielo,8);bloque(83,337,377*.3*entrada((t-2.4)/1.6),21,verde,8);
   rotulo(270,150,'100 % de la energía que ingresa',24,tinta,true,391)
  });
 }
function tablaKiwicha(t,n){
  const cantidad=n===1?100:n===2?50:25;
  const razon=n===1?1:1-(1-cantidad/100)*entrada((t-.5)/2.4);
  rotulo(273,150,'Kiwicha  ·  INS, fila A1',24,tinta);
  for(let i=0;i<4;i++){
   const cx=123+i*98,alto=138;
   bloque(cx-41,187,85,alto,claro(),12);
   for(let k=0;k<50;k++){
    if(k>=(razon*200-i*50))break;
    const x=cx-29+(k%5)*14+(k%2?2:-1);
    const y=315-Math.floor(k/5)*13;
    circulo(x,y,5.7,['#c48732','#d6a14f','#ae6329','#e8bc6a'][k%4]);
   }
  }
  function claro(){return '#f2eee6'}
  rotulo(273,351,'Porción representada por bloques',19,gris);
  nota(675,158,382,'Porción de '+cantidad+' g',tinta,palido,27,45);
  const factor=n===1?'1':n===2?'0,5':'0,25';
  const carbo=n===1?'69,1':n===2?'34,55':'17,275';
  const prot=n===1?'12,8':n===2?'6,4':'3,2';
  paso(t,1.15,()=>nota(675,211,382,'Factor = '+factor,azul,cielo,26,43));
  paso(t,2.72,()=>nota(675,268,382,carbo+' g de carbohidratos',verde,menta,26,54));
  paso(t,3.6,()=>nota(675,332,382,prot+' g de proteínas',violeta,morado,26,54))
 }
 function rioRimac(t,n){
  const y=334;
  rotulo(254,145,'Turbiedad media  ·  UNT',22,tinta,true,363);
  for(let i=0;i<2;i++){
   const x=171+i*166,alto=3.75*[19.1,36.6][i]*entrada((t-i*.42)/1.85);
   trazoBase();
   function trazoBase(){
    if(alto>0)bloque(x-46,y-alto,92,alto,i?azul:verde,Math.min(10,alto/2));
    paso(t,i*.42,()=>rotulo(x,y-alto-19,i?'36,6':'19,1',26,tinta,true,152));
    rotulo(x,354,'Set. '+(2025+i),20,gris,true,144);
   }
  }
  linea(95,y,422,y,tinta,3);
  const pasos=[[],['INEI  ·  Cuadro 14','Setiembre de cada año','Promedio frente a promedio'],['Cambio = 36,6 − 19,1','Diferencia = 17,5 UNT','Base = 19,1 UNT'],['17,5 ÷ 19,1 × 100','Con cifras visibles ≈ 91,6 %','Publicado = 91,7 %'],['Ejemplo hipotético','19,1 × 1,917 = 36,6147','A un decimal da 36,6']][n];
  pasos.forEach((s,i)=>paso(t,i*.99,()=>nota(656,173+i*70,428,s,[azul,verde,violeta][i],[cielo,menta,morado][i],28,55)))
 }
 function colectorSol(t,n){
  const solX=159,solY=171;
  for(let i=0;i<12;i++){
   const a=i*Math.PI/6+t*.075;
   linea(solX+34*Math.cos(a),solY+34*Math.sin(a),solX+45*Math.cos(a),solY+45*Math.sin(a),ocre,5)
  }
  circulo(solX,solY,27,ocre);
  for(let i=0;i<4;i++){
   const x=211+47*i,y=218+22*i;
   linea(x-48,y-63,x,y,'#fbd572',3);
   const f=(t*.55+i*.15)%1;
   circulo(x-48+48*f,y-63+63*f,4,'#ce7a10')
  }
  linea(205,222,395,311,tinta,16);
  linea(208,215,396,303,azul,7);
  linea(221,236,221,332,tinta,4);linea(363,306,363,332,tinta,4);linea(196,333,389,333,tinta,4);
  rotulo(292,354,'Superficie 2 m²',21,tinta,true,300);
  const textos=[[],['Radiación 500 W/m²','Área 2 m²','Potencia recibida 1000 W'],['30 min = 1800 s','1000 J/s × 1800 s','Entrada = 1800 kJ'],['20 kg de agua  ·  ΔT = 15 K','20 × 4,2 × 15','Aumento útil = 1260 kJ'],['1260 ÷ 1800 = 0,70','Rendimiento = 70 %','Otros destinos = 540 kJ']][n];
  textos.forEach((s,i)=>paso(t,i*1.11,()=>nota(671,170+70*i,429,s,[tinta,azul,verde][i],[arena,cielo,menta][i],29,58)));
  if(n===4)paso(t,2.91,()=>{
   bloque(468,351,402,14,ocre,6);bloque(468,351,402*.7*entrada((t-2.8)/1.3),14,verde,6)
  });
 }
 const todas={vasosPrueba,doblarPapel,calorCiclo,tablaKiwicha,rioRimac,colectorSol};
 return (nombre,pasos,t)=>{
  if(!Object.hasOwn(todas,nombre))return false;
  todas[nombre](t,...pasos);
  return true;
 };
}
