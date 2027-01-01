// Simulaciones originales para los problemas de 4.º de secundaria.
module.exports=function variosCuatro({ctx,bloque,circulo,rotulo,entrada,luz,tinta,verde,azul,rojo,ocre,violeta,blanco,recta}){
 const cielo='#dfedfc',menta='#d8f3e8',arena='#fff0c9',salmon='#ffe7df',palido='#eef2f7',morado='#f1eaff',gris='#66818d';
 function linea(x,y,z,w,c=tinta,h=4){
  ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(z,w);ctx.lineCap='round';ctx.strokeStyle=c;ctx.lineWidth=h;ctx.stroke()
 }
 function nota(x,y,w,s,c=tinta,f=palido,tam=27,h=52){
  bloque(x-w/2,y-h/2,w,h,f,12);
  rotulo(x,y,s,tam,c,true,w-16)
 }
 function paso(t,i,fn){if(t<i)return;ctx.save();ctx.globalAlpha*=entrada((t-i)/.78);fn();ctx.restore()}
 function operacionIgv(t,n){
  const datos=[['Compra','S/ 200','S/ 36','S/ 236'],['Venta','S/ 350','S/ 63','S/ 413']];
  const c=[azul,verde];
  ['Sin impuesto','18 %','Total'].forEach((v,i)=>rotulo(350+196*i,149,v,22,tinta));
  for(let j=0;j<(n===1?1:2);j++)for(let k=0;k<4;k++){
   const x=[153,350,546,742][k],y=207+j*68;
   paso(t,n>=3?.12*k:(n-1===j?1:0)*k+.14,()=>nota(x,y,179,datos[j][k],k===2?blanco:c[j],k===2?c[j]:j?menta:cielo,26,54))
  }
  paso(t,3.2,()=>nota(480,341,749,['','200 × 0,18 = 36','350 × 0,18 = 63','Impuesto del mes    S/ 63 − S/ 36 = S/ 27','Control    (350 − 200) × 0,18 = 27'][n],tinta,arena,26,48))
 }
 function margenVenta(t,n){
  const precio=n===3?100:96;
  const escala=6;
  rotulo(480,144,'Precio de venta   S/ '+precio,26,tinta);
  const x=480-precio*escala/2;
  const avance=entrada(t/2.5);
  const largo=entrada((t-1.4)/1.65)*(precio-80)*escala;
  bloque(x,183,precio*escala,62,palido,5);
  if(avance>0)bloque(x,183,480*avance,62,azul,5);
  if(largo>0)bloque(x+480,183,largo,62,verde,4);
  paso(t,.7,()=>rotulo(x+240,214,'Costo    S/ 80',27,blanco));
  paso(t,2,()=>rotulo(x+480+(precio-80)*3,214,'S/ '+(precio-80),23,blanco,true,89));
  paso(t,2.4,()=>{
   const fin=n===1?x+480:960-x;
   linea(x,253,x,267,violeta,4);linea(x,267,fin,267,violeta,4);linea(fin,267,fin,253,violeta,4);
   rotulo((x+fin)/2,286,n===1?'Base del recargo':'Base del margen',20,violeta)
  });
  paso(t,3.3,()=>nota(480,339,671,['','Recargo    16 ÷ 80 = 20 %','Margen    16 ÷ 96 ≈ 16,67 %','Margen    20 ÷ 100 = 20 %'][n],tinta,arena,26,50))
 }
 function moduloArte(t,n){
  const modulo=(x,y,r,signo=1,a=1)=>{
   ctx.save();ctx.translate(x,y);ctx.rotate(r);ctx.scale(a*signo,a);
   bloque(-55,-64,37,128,azul,6);
   bloque(-55,27,111,37,azul,6);
   circulo(36,-47,17,rojo);
   ctx.restore()
  };
  const mov=entrada((t-.6)/3.1);
  if(n===4){
   rotulo(260,152,'Un cuarto de vuelta por paso',23,tinta);
   paso(t,1.3,()=>nota(260,226,335,'4 × 90° = 360°',violeta,morado));
   paso(t,3.1,()=>nota(260,304,335,'Vuelve al inicio',verde,menta));
   for(let a=0;a<4;a++)paso(t,.9*a,()=>{
    ctx.save();ctx.translate(653,242);ctx.rotate(a*Math.PI/2);circulo(0,-78,41,cielo);modulo(0,-78,Math.PI/4,1,.42);ctx.restore()
   });
   circulo(653,242,6,ocre);return
  }
  rotulo(260,144,'Módulo inicial',24,azul);
  rotulo(700,144,n===1?'Traslación':n===2?'Giro de 90°':'Reflexión',24,verde);
  if(n===3){ctx.save();ctx.setLineDash([6,7]);linea(480,155,480,333,gris);ctx.restore()}
  modulo(260,246,0);
  if(n===1||n===3)modulo(260+440*mov,246,0,n===3?1-2*mov:1);
  else modulo(700,246,Math.PI/2*mov);
  paso(t,3.1,()=>rotulo(480,352,['','Se desplaza con la misma orientación.','El punto pasa a la esquina inferior derecha.','El punto pasa a la esquina superior izquierda.'][n],23,tinta))
 }
 function canchaPase(t,n){
  const campo='#eaf7ed';
  bloque(65,131,557,223,campo,15);bloque(553,132,69,221,menta,10);
  ctx.save();ctx.setLineDash([9,7]);[205,280].forEach(y=>linea(67,y,620,y,'#9cbfac',2));ctx.restore();
  const receptor=n===3?'B':'C';
  const opuestos=n===3?[169,317]:[169,243];
  const puestos=[[207,169],[235,243],[207,317]];
  const receptorId=n===3?1:2;
  opuestos.forEach((y,i)=>{bloque(359,y-19,38,38,rojo,8);rotulo(378,y,'D'+(i+1),18,blanco)});
  const avance=n===1?0:entrada((t-.6)/3.65);
  const movX=puestos[receptorId][0]+285*avance,movY=puestos[receptorId][1];
  if(n>1)ctx.save();
  if(n>1){
   ctx.setLineDash([8,9]);linea(puestos[receptorId][0],movY,521,movY,verde,4);ctx.restore()
  }
  puestos.forEach(([x,y],i)=>{const xx=i===receptorId?movX:x;circulo(xx,y,23,azul);rotulo(xx,y,'ABC'[i],20,blanco)});
  const saleX=n===3?230:234,saleY=n===3?195:273;
  const frac=n>1?luz((t-1.9)/2.4):0;
  const finalX=n===1?saleX:movX-26;
  const finalY=n===1?saleY:movY;
  circulo(saleX+frac*(finalX-saleX),saleY+frac*(finalY-saleY),10,ocre);
  rotulo(757,158,'Tres corredores',22,tinta,true,244);
  nota(757,210,239,'Ataque   A, B y C',azul,cielo,21,43);
  nota(757,267,239,'Defensa   D1 y D2',rojo,salmon,21,43);
  paso(t,3.7,()=>nota(757,324,239,'Libre   '+receptor,verde,menta,23,44))
 }
function tablaDinamica(t,n){
  const colores=[azul,verde],fondos=[cielo,menta];
  rotulo(245,140,'Registro de entregas',22,tinta);
  rotulo(690,140,n===1?'¿Qué se pesó?':n===4?'Suma actualizada':'Suma de masas en kg',22,tinta);
  const registro=[['Grupo','Turno','kg'],['A','Mañana','4'],['A','Tarde','3'],['B','Mañana','2'],['A','Mañana','5'],['B','Tarde','6']];
  if(n>=4)registro.push(['B','Tarde','2']);
  registro.forEach((fila,i)=>fila.forEach((v,j)=>{
   const f=i===0?palido:i===6?arena:fondos[fila[0]==='B'?1:0];
   paso(t,(i===6?.93:.12*i),()=>nota([121,248,365][j],174+29*i,[96,143,77][j],v,tinta,f,19,27))
  }));
  if(n===1){
   ['Filas    Grupo','Columnas    Turno','Valores    Suma de kg'].forEach((a,j)=>paso(t,.5+1.5*j,()=>nota(690,199+j*65,360,a,[azul,verde,violeta][j],[cielo,menta,morado][j],24,50)));
   return
  }
  const resumen=[['Grupo','Mañana','Tarde','Total'],['A','9','3','12'],['B','2',n===4?'8':'6',n===4?'10':'8'],['Total','11',n===4?'11':'9',n===4?'22':'20']];
  resumen.forEach((fila,i)=>fila.forEach((v,j)=>{
   const sigue=n===2&&i>0&&j>0&&(i!==1||j!==1);
   if(sigue)return;
   const foco=n===2&&i===1&&j===1||n===4&&j>=2&&i>=2;
   const fondo=foco?arena:i===0||i===3?palido:fondos[i-1];
   const c=i===0||i===3?tinta:colores[i-1];
   paso(t,i&&j?(n===4?2.4:1.4)+(i+j)*.26:.2,()=>nota([523,633,748,844][j],187+i*36,[94,119,100,86][j],v,c,fondo,20,33))
  }));
  paso(t,3.44,()=>nota(684,342,398,n===2?'A · Mañana   4 + 5 = 9':n===3?'12 + 8 = 11 + 9 = 20':'B · Tarde   6 + 2 = 8',violeta,morado,23,42))
 }
 function canales(t,n){
  const soloWeb=5,dos=2;
  rotulo(475,147,'Diez participantes en una encuesta escolar',24,tinta);
  for(let j=0;j<10;j++){
   const x=141+75*j;
   circulo(x,198,21,palido);rotulo(x,198,j+1,20,tinta);
   if(j<soloWeb+dos)paso(t,.17*j,()=>bloque(x-25,231,50,23,verde,5));
   if(n>1&&j>=soloWeb)paso(t,1.4+.18*(9-j),()=>bloque(x-25,266,50,23,azul,5));
   if(n>=3&&j>=soloWeb&&j<soloWeb+dos)paso(t,2.65,()=>{ctx.strokeStyle=violeta;ctx.lineWidth=4;ctx.beginPath();ctx.roundRect(x-31,225,62,71,8);ctx.stroke()})
  }
  nota(220,337,213,'Web   7 de 10',verde,menta,22,47);
  if(n>1)paso(t,1.67,()=>nota(473,337,224,'Radio   5 de 10',azul,cielo,22,47));
  if(n>=3)paso(t,3,()=>nota(731,337,218,'Ambos   2 de 10',violeta,morado,22,47))
 }
 const todas={operacionIgv,margenVenta,moduloArte,canchaPase,tablaDinamica,canales};
 return (nombre,pasos,t)=>{
  if(!Object.hasOwn(todas,nombre))return false;
  todas[nombre](t,...pasos);
  return true;
 };
}
