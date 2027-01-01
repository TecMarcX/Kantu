// Cronologías, documentos y modelos para las videoclases de Ciencias Sociales.
module.exports=function sociales({ctx,bloque,circulo,rotulo,luz,entrada,tinta,verde,azul,rojo,ocre,violeta,blanco}){
 const cielo='#dfedff',menta='#d3f2e9',arena='#ffefc8',pizarra='#46636e';
 function unir(x,y,a,b,color,grosor=3){
  ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(a,b);ctx.lineWidth=grosor;ctx.strokeStyle=color;ctx.lineCap='round';ctx.stroke();
 }
 function entradaLenta(t){return (1-Math.cos(Math.PI*luz(t)))/2}
 function aparecer(t,accion){
  if(t<=0)return;
  ctx.save();ctx.globalAlpha=entrada(t);accion();ctx.restore();
 }
 function pieza(imagen,segundos,centroX,centroY,aumento,titulo,detalle,creditos){
  if(!imagen||!(centroX>=0&&centroX<=1&&centroY>=0&&centroY<=1&&aumento>=1&&aumento<8))throw Error('Imagen o escala no válida');
  // Se acerca el encuadre con proporciones constantes. El original permanece en el atlas.
  const ancho=418,alto=243;
  const avance=entradaLenta((segundos-.35)/4.1);
  const factor=Math.min(ancho/imagen.width,alto/imagen.height)*(1+(aumento-1)*avance);
  const a=imagen.width*factor,h=imagen.height*factor;
  const ajustar=(longitud,limite,p)=>longitud<=limite?(limite-longitud)/2:Math.max(limite-longitud,Math.min(0,limite/2-longitud*(.5+(p-.5)*avance)));
  ctx.save();ctx.beginPath();ctx.roundRect(50,124,ancho,alto,12);ctx.clip();
  bloque(50,124,ancho,alto,'#f2eee4',0);
  ctx.imageSmoothingEnabled=true;ctx.imageSmoothingQuality='high';
  ctx.drawImage(imagen,50+ajustar(a,ancho,centroX),124+ajustar(h,alto,centroY),a,h);
  ctx.restore();
  rotulo(690,162,titulo,32,verde,true,389);
  const palabra=detalle.split('~');
  for(const [i,par]of palabra.entries()){
   aparecer((segundos-.65-i*1.1)/.9,()=>{
    const y=238-(palabra.length-1)*23+i*46;
    bloque(500,y-21,392,42,i%2?menta:cielo,13);
    rotulo(696,y,par,24,tinta,true,356);
   })
  }
  rotulo(694,328,creditos,19,pizarra,false,393);
  rotulo(694,351,'Dominio público  ·  Atlas de Kantu',18,pizarra,false,396);
 }
 function fechas(segundos,inicio,fin,suceso,proceso,evento,nivel){
  if(!(inicio<suceso&&suceso<fin&&fin-inicio<=150))throw Error('Rangos de la cronología');
  const x=anio=>114+(anio-inicio)*724/(fin-inicio);
  const punto=x(suceso),n=+nivel;
  rotulo(480,137,proceso,27,azul,true,790);
  const progreso=n===1?entrada(segundos/3.2):1;
  bloque(114,190,724,25,cielo,10);
  bloque(114,190,724*progreso,25,azul,10);
  for(let ano=inicio;ano<=fin;ano++){
   const a=x(ano),alto=ano%5===0?15:7;
   if(a<=x(inicio)+724*progreso)unir(a,212,a,212+alto,azul,2);
  }
  for(const ano of [inicio,fin]){
   circulo(x(ano),203,9,tinta);
   rotulo(x(ano),251,ano,26,tinta,true,110);
  }
  if(n===1){
   aparecer((segundos-2)/1.5,()=>rotulo(480,317,fin+' − '+inicio+' = '+(fin-inicio)+' años',30,verde));
   return;
  }
  const avance=entrada(segundos/2.4),a=n===2?114+(punto-114)*avance:punto;
  unir(a,167,a,266,rojo,5);
  circulo(a,202,12,rojo);circulo(a,202,5,blanco);
  aparecer((segundos-.6)/1.2,()=>{
   bloque(a-47,259,94,40,rojo,14);rotulo(a,279,suceso,26,blanco);
   rotulo(480,337,evento,27,tinta,true,822)
  });
  if(n>=3){
   aparecer((segundos-.15)/.9,()=>rotulo((114+a)/2,173,(suceso-inicio)+' años',23,verde,true,Math.max(75,a-138)));
   aparecer((segundos-1.3)/.9,()=>rotulo((838+a)/2,173,(fin-suceso)+' años',23,violeta,true,Math.max(75,810-a)));
  }
 }
 function mercado(segundos,precio,compra,venta,nivel){
  const mayor=Math.max(compra,venta),trato=Math.min(compra,venta);
  if(mayor>60||trato<0)throw Error('Rango del modelo de feria');
  rotulo(480,146,'Precio por unidad  ·  S/ '+precio,30,tinta,true,804);
  const factor=8.5,base=281;
  for(const [i,total]of [compra,venta].entries()){
   const y=207+67*i,color=i?verde:azul;
   rotulo(160,y,i?'Se ofrecen':'Se piden',26,color,true,193);
   bloque(base,y-20,510,40,'#f1f6f5',9);
   const pr=entrada((segundos-i*.6)/1.6);
   bloque(base,y-20,pr*factor*total,40,color,9);
   for(let j=5;j<total*pr;j+=5)unir(base+factor*j,y-15,base+factor*j,y+15,'#ffffff66',1);
   rotulo(842,y,Math.round(total*pr),31,color,true,78);
  }
  if(+nivel>=2)aparecer((segundos-2.1)/1.2,()=>{
   const x=base+trato*factor;
   ctx.save();ctx.setLineDash([5,6]);unir(x,176,x,305,tinta,4);ctx.restore();
   const resultado=compra===venta?'Coinciden los planes de compra y venta':(compra>venta?'Faltan ':'Quedan ')+(mayor-trato)+' unidades al comparar los planes';
   rotulo(480,337,resultado,27,violeta,true,816);
  })
 }
 function mapa(segundos,columnas,filas,metros,etapa){
  if(!(columnas>0&&columnas<7&&filas>0&&filas<5))throw Error('Parcela de la cuadrícula');
  const lado=Math.min(61,175/filas,314/columnas);
  const x=247-columnas*lado/2,y=249-filas*lado/2;
  const nivel=+etapa;
  for(let i=0;i<columnas*filas;i++){
   const iz=x+i%columnas*lado,arr=y+Math.floor(i/columnas)*lado;
   bloque(iz+1,arr+1,lado-2,lado-2,cielo,4);
   if(nivel>1)aparecer((segundos-i*.25)/.8,()=>{
    bloque(iz+1,arr+1,lado-2,lado-2,nivel===2?azul:verde,4);
    rotulo(iz+lado/2,arr+lado/2,i+1,24,blanco,true,lado-6)
   });
  }
  rotulo(247,138,nivel>2?columnas*metros+' m':columnas+' cm',26,azul);
  ctx.save();ctx.translate(x-32,246);ctx.rotate(-Math.PI/2);rotulo(0,0,nivel>2?filas*metros+' m':filas+' cm',25,verde);ctx.restore();
  const leyendas=[['Escala del mapa','1 a '+(metros*100).toLocaleString('es-PE').replaceAll(',',' '),'1 cm representa '+metros+' m'],['Sobre el papel',columnas+' cm × '+filas+' cm',columnas*filas+' cm²'],['En el terreno',columnas*metros+' m × '+filas*metros+' m',(columnas*filas*metros**2).toLocaleString('es-PE').replaceAll(',',' ')+' m²'],['Por cada cuadrado',metros+' m × '+metros+' m',(metros**2).toLocaleString('es-PE').replaceAll(',',' ')+' m²']][nivel-1];
  for(const [i,t]of leyendas.entries())aparecer((segundos-i*.8)/1.1,()=>{
   const color=[pizarra,azul,verde][i],yy=165+i*78;
   bloque(454,yy-30,422,60,[arena,cielo,menta][i],14);rotulo(665,yy,t.replaceAll(' ',' '),i===2?32:29,color,true,390)
  });
 }
 return function dibujar(tipo,datos,tiempo,imagenes){
  if(tipo==='archivo')pieza(imagenes[datos[0]],tiempo,...datos.slice(1));
  else if(tipo==='periodo')fechas(tiempo,...datos);
  else if(tipo==='feria')mercado(tiempo,...datos);
  else if(tipo==='parcela')mapa(tiempo,...datos);
  else return false;
  return true;
 };
};
