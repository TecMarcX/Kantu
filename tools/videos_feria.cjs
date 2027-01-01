// Actividades peruanas de emprendimiento de segundo. Los números de consumo se
// transcriben de la p. 1 del reporte de Ceplan del primer semestre de 2024.
module.exports=function feriaEscolar({ctx,bloque,rotulo,circulo,recta,entrada,tinta,verde,azul,rojo,ocre,violeta,blanco}){
 function postal(x,y,venta){
  ctx.save();ctx.translate(x,y);
  bloque(-32,-20,64,40,venta?'#134d48':'#bdd1ea',6);
  bloque(-29,-17,58,34,venta?'#e0fff2':'#f5fbff',4);
  if(venta){
   ctx.beginPath();ctx.moveTo(-16,0);ctx.lineTo(-5,10);ctx.lineTo(15,-10);
   ctx.lineWidth=6;ctx.strokeStyle=verde;ctx.lineCap='round';ctx.lineJoin='round';ctx.stroke();
  }else{
   circulo(13,-7,6,ocre);ctx.fillStyle=azul;
   ctx.beginPath();ctx.moveTo(-26,14);ctx.lineTo(-10,-11);ctx.lineTo(5,7);ctx.lineTo(12,1);ctx.lineTo(26,14);ctx.fill();
  }
  ctx.restore();
 }
 function postales(s,a,b,p){
  const v=a+Math.round((b-a)*entrada((s-.4)/4.1)),costo=32,ingreso=v*p,d=ingreso-costo;
  for(let i=0;i<20;i++){
   const x=91+(i%5)*75,y=173+Math.floor(i/5)*48;
   const t=entrada((s-i*.075)*2);
   if(!t&&p===0)continue;
   ctx.save();if(p===0){ctx.globalAlpha=t;ctx.translate(0,18*(1-t))}postal(x,y,i<v);ctx.restore();
  }
  rotulo(241,349,p? v+' vendidas · '+(20-v)+' en mesa':'20 postales',23,tinta,true,375);
  if(p===0){
   bloque(467,143,424,201,'#f4f5fc',18);
   rotulo(679,179,'Insumos de todo el lote',26,tinta,true,380);
   rotulo(679,223,'20 × S/ 1 = S/ 20',32,azul,true,382);
   if(s>1.8)rotulo(679,264,'Alquiler de S/ 12',26,tinta,true,385);
   if(s>2.9){bloque(509,290,340,42,verde,11);rotulo(679,312,'Total de S/ 32',26,blanco,true,315)}
   return;
  }
  const variable=60,x=472,largo=405;
  for(const [i,[nombre,monto,tono]]of [['Gasto del lote',costo,violeta],['Cobros a S/ '+p,ingreso,verde]].entries()){
    const y=150+i*77;
    rotulo(x,y,nombre,24,tinta,true,274,'left');rotulo(x+largo,y,'S/ '+monto,25,tono,true,120,'right');
    bloque(x,y+19,largo,24,'#eaf0f5',6);
    if(monto>0)bloque(x,y+19,largo*monto/variable,24,tono,6);
  }
  bloque(x,292,largo,53,d<0?'#ffe8d7':'#d9f5e5',14);
  rotulo(x+largo/2,318,(d===0?'Costo cubierto':(d<0?'Faltan S/ ':'A favor S/ ')+Math.abs(d)),27,d<0?'#883b24':verde,true,largo-22);
 }
 function energia(s,fase){
  const tabla=[['Mes','Punta','Fuera de punta','Importe'],['Abril','899','4593','S/ 3336,69'],['Mayo','714','3664','S/ 2762,85'],['Junio','','','']];
  const x=[55,166,304,504],an=[105,132,194,170],marcado=fase==='suma'?1:fase==='mayo'?2:fase==='falta'?3:0;
  const marca=entrada((s-.5)/1.9);
  for(let i=0;i<4;i++){
   for(let j=0;j<4;j++){
    const y=148+i*49;
    const activa=i===marcado&&i>0&&j>=1&&(j<=2||i===3);
    const celda=activa?'#fff0c6':!i?tinta:j===3?'#ede7ff':'#eaf4fc';
    bloque(x[j],y,an[j],45,celda,7);
    if(activa){ctx.save();ctx.strokeStyle='#be7200';ctx.lineWidth=3;ctx.strokeRect(x[j]+1,y+1,(an[j]-2)*marca,43);ctx.restore()}
    rotulo(x[j]+an[j]/2,y+23,tabla[i][j],i?24:21,!i?blanco:j===3?violeta:tinta,true,an[j]-8);
   }
  }
  const foco= fase==='unidad'?['Energía','en kWh','Pago en soles']:fase==='suma'?['Abril','899 + 4593','5492 kWh']:fase==='mayo'?['Mayo','714 + 3664','4378 kWh']:fase==='falta'?['Junio','Casillas','sin cifra']:fase==='diferencia'?['Abril − mayo','5492 − 4378','1114 kWh']:['Nueva fila','Enero','872 + 4564'];
  bloque(692,148,209,192,'#dff2ed',18);
  for(let j=0;j<3;j++)if(j===0||s>.9*j)rotulo(796,188+54*j,foco[j],j===2?30:24,j===2?verde:tinta,true,190);
  if(fase==='unidad'){
   ctx.save();ctx.strokeStyle=azul;ctx.lineWidth=3;
   ctx.strokeRect(164,144,337*marca,197);ctx.restore();
  }
 }
 function puesto(s,fase){
  const segunda=['ajuste','prueba','contraste','criterio','nuevo'].includes(fase);
  const tx=64;
  bloque(tx,142,411,206,'#ecf3f5',16);
  const altura=fase==='ajuste'?entrada((s-.27)/2.3):segunda?1:0;
  const pos=163+23*altura;
  bloque(tx+20,pos,370,102,tinta,13);
  rotulo(tx+205,pos+32,'Canje de separadores',29,blanco,true,338);
  if(segunda&&altura>.5){
   rotulo(tx+147,pos+73,'Entrega tu ficha',24,'#ffdb7d',true,222);
   recta(tx+274,pos+73,tx+349,pos+73,ocre,6);
  }else{
   circulo(tx+203,pos+74,16,ocre);
   recta(tx+196,pos+74,tx+211,pos+74,tinta,3);
  }
  rotulo(tx+205,318,segunda?'Letrero con texto y flecha':'Letrero inicial',21,tinta,true,375);
  const textos={
   inicio:['Objetivo','Saber dónde canjear','sin pedir ayuda'],
   observar:['Primera prueba','3 de 8 lo ubican','5 piden ayuda'],
   ajuste:['Una nueva versión','Se conserva el título','Se aclara el paso'],
   prueba:['Segunda prueba','6 de 8 lo ubican','2 piden ayuda'],
   contraste:['La misma tarea','Antes · 3 de 8','Después · 6 de 8'],
   criterio:['Antes de decidir','Misma distancia','Grupos comparables'],
   nuevo:['Otra prueba','¿A dónde ir?','¿Qué entregar?']
  }[fase];
  rotulo(690,166,textos[0],25,azul,true,380);
  for(let i=0;i<2;i++){
   const y=211+79*i;
   rotulo(690,y,textos[i+1],28,tinta,true,384);
   if(['observar','prueba','contraste'].includes(fase)){
    const cantidad=({observar:[3,5],prueba:[6,2],contraste:[3,6]})[fase][i];
    for(let j=0;j<8;j++){
     const encendido=j<cantidad&&s>.28*(j+2)+.55*i;
     const color=encendido?(i===0||fase==='contraste'?verde:'#b95332'):'#e4ebef';
     circulo(546+j*41,y+33,13,color);
     if(encendido)circulo(546+j*41,y+33,4,blanco);
    }
   }else{
    bloque(570,y+28,240*entrada((s-i*.7)/2.7),6,i?verde:ocre,3);
   }
  }
 }
 return (nombre,datos,segundos)=>{
  if(nombre==='postales')postales(segundos,...datos);
  else if(nombre==='consumoCeplan')energia(segundos,...datos);
  else if(nombre==='letrero')puesto(segundos,...datos);
  else return false;
  return true;
 };
};
