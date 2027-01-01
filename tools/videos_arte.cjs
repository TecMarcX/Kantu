// Representaciones didácticas de Arte y Cultura. Los cortes del corredor están
// separados por una longitud fija en el espacio antes de proyectar sus puntos.
module.exports=function estudioDeArte({ctx,bloque,rotulo,circulo,entrada,tinta,verde,azul,rojo,ocre,violeta,blanco}){
 function trazo(x,y,m,n,c,a=2){
  ctx.strokeStyle=c;ctx.lineWidth=a;ctx.lineCap='round';ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(m,n);ctx.stroke();
 }
 function plano(c,...p){
  ctx.fillStyle=c;ctx.beginPath();ctx.moveTo(...p[0]);p.slice(1).forEach(q=>ctx.lineTo(...q));ctx.closePath();ctx.fill();
 }
 function corredor(s,paso){
  const t=entrada(s/4),x=308+(paso===4?126*t:0),y=202;
  const punta=(x0,y0,d)=>[x+(x0-x)/d,y+(y0-y)/d];
  ctx.save();ctx.beginPath();ctx.rect(54,132,573,225);ctx.clip();
  bloque(54,132,573,225,'#b3e2ef',0);
  circulo(453,172,38,'#ffe39b');
  plano('#6ab486',[54,y],[243,179],[344,197],[395,180],[627,y]);
  plano('#ffdaa4',[54,111],[x,y],[54,367]);
  plano('#bd6645',[627,107],[x,y],[627,375]);
  plano('#ffe9c9',[29,371],[x,y],[675,371]);
  for(let i=12;i>=0;i--){
   const d=1+i*.355,h=1+(i+1)*.355;
   if(i%2===0)plano('#f0ceac',punta(29,371,d),punta(675,371,d),punta(675,371,h),punta(29,371,h));
   const u=1+(i+.14)*.355,v=1+(i+.76)*.355;
   plano('#973e31',punta(74,186,u),punta(74,186,v),punta(74,343,v),punta(74,343,u));
   plano('#2b606d',punta(605,157,u),punta(605,157,v),punta(605,243,v),punta(605,243,u));
   trazo(...punta(29,371,h),...punta(675,371,h),'#ca9469',2);
  }
  for(let i=1;i<6;i++)trazo(29+646*i/6,371,x,y,'#d39c78');
  if([0,1,4].includes(paso)){
   ctx.setLineDash([9,6]);trazo(58,y,58+566*t,y,tinta,3);ctx.setLineDash([]);
  }
  if(paso>=1){
   for(let [a,b]of [[54,123],[627,110],[29,371],[675,371]])trazo(a,b,a+(x-a)*t,b+(y-b)*t,'#074e66',3);
   circulo(x,y,11*t,blanco);circulo(x,y,7*t,rojo);
  }
  if(paso===2||paso===3||paso===5){
   for(const i of [1,2,3,4]){
    const h=1+i*.355;const a=punta(29,371,h),b=punta(675,371,h);
    if(s>.36*i)trazo(...a,...b,verde,3);
    circulo(...punta(352,371,h),6*entrada(s-.36*i),rojo);
   }
   if(paso===3){
    const k=1+3*.355;
    trazo(...punta(74,186,k),...punta(74,343,k),blanco,5);
    trazo(...punta(74,186,k),...punta(74,343,k),azul,2.5);
   }
  }
  ctx.restore();
  const pares=[['Horizonte','Altura de los ojos'],['Punto de fuga','Bordes que se alejan'],['El piso','Franjas equidistantes'],['Verticales','No se inclinan'],['Otra mirada','Se mueve la fuga'],['Control final','Prolonga los bordes']];
  const [a,b]=pares[paso];
  rotulo(771,187,a,29,tinta,true,264);rotulo(771,230,b,22,verde,true,253);
  if(paso===2||paso===5){
   for(let i=0;i<5;i++)bloque(671+i*42,275,39,33,i%2?'#ffe8c8':'#ca835e',0);
   rotulo(775,331,'Vista desde arriba',19,tinta,false,245);
  }else{
   trazo(658,294,883,294,'#84ada9',2);circulo(716+(paso===4?103*t:0),294,8,rojo);
   if(paso===3)trazo(795,266,795,335,azul,4);
  }
 }
 function festival(s,paso){
  const opciones=[
   ['#fff4d9','#f59289','Flor','2,05','Contraste bajo'],
   ['#fff4d9','#112d39','Noche','13,16','Texto definido'],
   ['#fff4d9','#00745d','Hoja','5,24','Cumple la meta'],
   ['#ffc04d','#00745d','Hoja','3,52','Revisa el fondo'],
   ['#ffc04d','#112d39','Noche','8,84','También supera 7']
  ];
  const t=entrada((s-.25)/2.5);
  const dibujar=(x,k)=>{
   const [f,c,a,r]=opciones[k];
   bloque(x,135,290,222,f,15);rotulo(x+145,177,'VOCES DEL RÍO',34,c,true,253);
   rotulo(x+145,212,'Festival de cuentos',22,c,false,249);
   plano('#64ae82',[x,287],[x,251],[x+51,224],[x+144,270],[x+234,233],[x+290,267],[x+290,290]);
   bloque(x,272,290,30,'#278993',0);
   trazo(x+12,285,x+149,285,'#99e4d8',3);trazo(x+176,292,x+276,292,'#a9e2cd',2);
   rotulo(x+145,330,'Martes · Biblioteca',23,c,true,258);
  };
  const [a,b,nota]=[[0,0,'Prueba la lectura'],[0,1,'Cambia la tinta'],[1,2,'Compara dos opciones'],[2,3,'Cambia el fondo'],[3,4,'Intenta otra tinta'],[0,4,'Mira las dos versiones']][paso];
  dibujar(57,a);dibujar(613,b);
  const valor=k=>opciones[k][3]+' a 1';
  rotulo(480,158,nota,23,tinta,true,235);
  for(const [i,k]of [a,b].entries()){
   const n=Number(opciones[k][3].replace(',','.')),c=n<4.5?rojo:verde,y=209+i*92;
   rotulo(480,y,(i?'Der. · ':'Izq. · ')+valor(k),23,c,true,223);
   bloque(378,y+19,204,11,'#e0e6e9',5);
   bloque(378,y+19,204*t*n/21,11,c,5);trazo(378+204*4.5/21,y+12,378+204*4.5/21,y+36,tinta,3);
  }
  rotulo(480,261,'Meta · 4,5 a 1',19,tinta,false,218);
 }
 function publico(s,paso){
  const datos=paso===4?[['Sin interés',50.5],['Sin tiempo',24.6],['Sin dinero',9.0]]:[['2019',9.7],['2021',2],['2024',8.6]];
  const t=entrada(s/3.3),tope=paso===4?60:10;
  const mensaje=[['14 años o más','Asistió al menos','una vez en 12 meses'],['Años elegidos','Se muestran tres','años del informe'],['2021 a 2024','8,6 − 2,0','6,6 puntos más'],['2019 y 2024','9,7 − 8,6','1,1 puntos menos'],['Motivos · 2024','Tres de las razones','de quienes no fueron'],['Dos poblaciones','¿A quién incluye','cada porcentaje?']][paso];
  for(let i=0;i<3;i++){
   const [nombre,valor]=datos[i],y=166+i*67,parte=valor/tope,c=(paso===2&&i===0||paso===3&&i===1)?'#808f9c':[azul,rojo,verde][i];
   rotulo(138,y+3,nombre,23,tinta,true,158);
   bloque(229,y-11,284,29,'#edf1f2',6);bloque(229,y-11,284*parte*entrada(s/3-.21*i),29,c,6);
   rotulo(581,y+3,valor.toFixed(1).replace('.',',')+' %',26,c,true,109);
  }
  trazo(229,142,229,327,tinta,3);rotulo(229,350,'0 %',17,tinta);rotulo(514,350,tope+' %',17,tinta);
  bloque(653,147,248,188,'#e7f4f1',18);
  rotulo(777,185,mensaje[0],22,verde,true,221);
  ctx.save();ctx.globalAlpha=t;
  rotulo(777,238,mensaje[1],24,tinta,true,219);rotulo(777,279,mensaje[2],23,tinta,true,219);
  ctx.restore();
 }
 return (metodo,datos,s)=>{
  if(metodo==='pasajeFuga')corredor(s,...datos);
  else if(metodo==='tintaAfiche')festival(s,...datos);
  else if(metodo==='teatroPeru')publico(s,...datos);
  else return false;
  return true;
 };
};
