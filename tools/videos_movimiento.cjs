// Modelos geométricos y de cooperación para Educación Física.
module.exports=function escenas({ctx,bloque,circulo,rotulo,luz,entrada,tinta,verde,azul,rojo,ocre,violeta,blanco}){
 function linea(x,y,a,b,color=tinta,grosor=3){
  ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(a,b);ctx.strokeStyle=color;ctx.lineWidth=grosor;ctx.lineCap='round';ctx.stroke();
 }
 function arco(x,y,r,inicio,fin,color,grosor){
  ctx.beginPath();ctx.arc(x,y,r,inicio,fin);ctx.strokeStyle=color;ctx.lineWidth=grosor;ctx.stroke();
 }
 function codo(segundos,inicio,fin,etiqueta){
  const cambio=.5-.5*Math.cos(Math.PI*luz((segundos-.55)/4.18));
  const alfa=(+inicio+(fin-inicio)*cambio)*Math.PI/180;
  const u=331,v=316,r=148,x=u-r*Math.cos(alfa),y=v-r*Math.sin(alfa);
  const u0=116,angulo=Math.PI+alfa;
  bloque(552,145,336,195,'#edf3fd',19);
  rotulo(720,180,etiqueta,29,azul,true,298);
  rotulo(720,240,Math.round(alfa*180/Math.PI)+'°',55,tinta);
  rotulo(720,304,'Ángulo del modelo',24,tinta,true,300);
  ctx.save();ctx.setLineDash([6,9]);
  arco(u,v,r,Math.PI+Math.min(inicio,fin)*Math.PI/180,Math.PI+Math.max(inicio,fin)*Math.PI/180,'#aebfca',4);
  linea(x,y,x,v,'#aebfca',2);ctx.restore();
  arco(u,v,49,Math.PI,angulo,ocre,8);
  linea(u0,v,u,v,azul,19);linea(u,v,x,y,verde,19);
  for(let [a,b,color] of [[u0,v,azul],[u,v,tinta],[x,y,verde]]){
   circulo(a,b,16,color);circulo(a,b,7,blanco);
  }
  rotulo(u0,350,'Hombro',21,azul);
  rotulo(u,350,'Codo',21,tinta);
  rotulo(x,y-31,'Mano',22,verde);
 }
 function pase(segundos,fase){
  const base=326,centro=334;
  bloque(61,127,548,234,'#daeee2',15);
  ctx.save();ctx.strokeStyle=blanco;ctx.lineWidth=4;ctx.strokeRect(83,144,504,200);
  linea(centro,144,centro,344,blanco,4);arco(centro,244,59,0,Math.PI*2,blanco,4);
  const a=[141,base-35],b=[centro,185],c=[527,base-35];
  const marca=(x,y)=>{circulo(x,y,19,'#fce5de');linea(x-8,y-8,x+8,y+8,rojo,6);linea(x+8,y-8,x-8,y+8,rojo,6)};
  let doble=fase==='doble',riesgo=fase==='revisar',libre=fase==='apoyo',avance=fase==='primero'||doble||riesgo;
  const trazar=([x,y],[u,v],avance,color)=>linea(x,y,x+(u-x)*avance,y+(v-y)*avance,color,6);
  ctx.setLineDash([10,8]);
  trazar(a,c,entrada(segundos*1.2),rojo);
  if(libre||avance){
   trazar(a,b,entrada((segundos-.45)*1.55),verde);
   if(fase!=='primero')trazar(b,c,entrada((segundos-1.07)*1.5),riesgo?rojo:verde);
  }
  ctx.restore();
  for(const [[x,y],letra] of [[a,'A'],[b,'B'],[c,'C']]){
   circulo(x,y,23,letra==='B'?violeta:azul);rotulo(x,y,letra,26,blanco);
  }
  marca(centro,base-35);
  if(riesgo)marca(430.5,238);
  const progreso=luz((segundos-1.2)/1.75),regreso=doble?luz((segundos-3.35)/1.9):0;
  const ruta=regreso>0?[b,c,regreso]:[a,b,avance?progreso:0];
  const [de,aqui,av]=ruta;
  const x=de[0]+(aqui[0]-de[0])*av,y=de[1]+(aqui[1]-de[1])*av;
  circulo(x-18,y+13,12,tinta);circulo(x-18,y+13,9,ocre);
  const notas={
   directa:['Ruta directa','A → C','Paso ocupado'],
   apoyo:['Con apoyo','A → B → C','Dos opciones libres'],
   primero:['Primer pase','A → B','Revisa al recibir'],
   doble:['Dos pases','A → B → C','B vuelve a mirar'],
   revisar:['Algo cambió','B → C','Paso ocupado']
  };
  const [tema,orden,pista]=notas[fase];
  rotulo(766,179,tema,28,tinta,true,238);
  rotulo(766,239,orden,38,azul,true,247);
  rotulo(766,301,pista,23,riesgo||fase==='directa'?rojo:verde,true,248);
 }
 const lista={codo,pase};
 return (nombre,datos,segundos)=>{
  if(!Object.hasOwn(lista,nombre))return false;
  lista[nombre](segundos,...datos);
  return true;
 };
};
