// Experiencias visuales para pasar de una representación concreta a una regla.
module.exports=function modelos({ctx,recta,bloque,circulo,rotulo,entrada,tinta,verde,azul,rojo,ocre,violeta,blanco}){
 const perla='#eff6f8',ambar='#fff1cf',tiza='#b6cbd3',nube='#d9e9f9';
 const coma=(n)=>String(n).replace('.',',').replace('-','−');
 function unir(x,y,a,b,color,grosor){
  ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(a,b);
  ctx.strokeStyle=color;ctx.lineCap='round';ctx.lineWidth=grosor;ctx.stroke();
 }
 function revelar(t,accion){
  if(t<=0)return;
  ctx.save();ctx.globalAlpha=entrada(t);accion();ctx.restore();
 }
 function cotas(segundos,titulo,leyenda,valores,estados=3){
  // Barras en una sola escala. La línea gris marca la cantidad de partida.
  const filas=String(valores).split(',').map(x=>+x),pasos=String(leyenda).split('~');
  if(filas.length!==pasos.length||filas.some(v=>v<0)||filas.length>3)throw Error('Datos para barras');
  const factor=493/Math.max(...filas),linea=294+filas[0]*factor;
  rotulo(480,146,titulo,26,tinta,true,808);
  for(const [i,n]of filas.entries()){
   const y=205+i*62;
   bloque(294,y-22,493,44,perla,10);
   if(i>=+estados)continue;
   const color=[azul,verde,violeta][i];
   const avance=entrada((segundos-.12-i*.9)/1.65),a=i?filas[i-1]:0;
   rotulo(267,y,pasos[i],22,tinta,true,216,'right');
   const w=(a+(n-a)*avance)*factor;
   if(w>0)bloque(294,y-22,w,44,color,10);
   revelar(avance-.34,()=>rotulo(848,y,coma(n),25,color,true,99));
  }
  ctx.save();ctx.setLineDash([5,5]);unir(linea,175,linea,355,tinta,2);ctx.restore();
 }
 function potenciaDiez(segundos,base,desde,hasta){
  const a=Number(desde),b=Number(hasta);
  const sup=n=>[...String(n)].map(c=>c==='-'?'⁻':'⁰¹²³⁴⁵⁶⁷⁸⁹'[+c]).join('');
  const numeros=[2,1,0,-1,-2,-3,-4];
  if(!numeros.includes(a)||!numeros.includes(b))throw new Error('Exponente');
  const x=n=>480-119*n-119;
  const paso=entrada((segundos-.7)/4.2);
  const cursor=x(a)+(x(b)-x(a))*paso;
  const actual=Math.round(a+(b-a)*paso);
  const factor=n=>Math.round((+base)*10**n*1e6)/1e6;
  for(const exp of numeros){
   const elegido=actual===exp;
   bloque(x(exp)-56,187,112,106,elegido?azul:perla,14);
   rotulo(x(exp),218,'10'+sup(exp),25,elegido?blanco:tinta,true,103);
   rotulo(x(exp),262,coma(factor(exp)),23,elegido?blanco:verde,true,101);
  }
  if(a!==b&&Math.abs(cursor-x(a))>15)recta(x(a),158,cursor,158,rojo,5);
  circulo(cursor,158,7,rojo);
  rotulo(480,333,(+base===1?'':coma(base)+' × ')+'10'+sup(actual)+'  =  '+coma(factor(actual)),30,tinta,true,770);
 }
 function frecuencias(segundos,modo,ancho,desde,...valores){
  const d=+ancho,a=+desde,lista=valores.map(Number),max=Math.max(...lista);
  if(lista.length<3||lista.length>7||!max||d<=0)throw Error('Clases');
  const lado=580/lista.length,x=i=>165+lado*i,y=f=>310-133*f/max;
  for(let marca=0;marca<=max;marca++){
   const pos=y(marca);
   if(marca%Math.ceil(max/5)===0||marca===max){
    unir(x(0)-7,pos,x(lista.length)+9,pos,tiza,1.5);
    rotulo(x(0)-27,pos,marca,19,tinta);
   }
  }
  const marcas=modo==='centros'||modo==='poligono'||modo==='solo';
  const eje=modo==='solo'?'Polígono de frecuencias':marcas?'Punto medio de cada intervalo':'Frecuencia por intervalo';
  rotulo(480,141,eje,25,tinta);
  for(const [i,f]of lista.entries()){
   const p=modo==='contar'?entrada((segundos-.7*i)/1.5):1;
   const altura=(310-y(f))*p;
   if(altura>0&&modo!=='solo')bloque(x(i)+1,310-altura,lado-2,altura,marcas?nube:i===1?verde:azul,0);
   if(!marcas)revelar(p-.4,()=>rotulo(x(i+.5),y(f)-14,f,19,tinta));
   if(marcas)revelar(modo==='centros'?segundos-.53*i:1,()=>{
    unir(x(i+.5),y(f),x(i+.5),311,violeta,2);
    circulo(x(i+.5),y(f),7,rojo);
    rotulo(x(i+.5),y(f)-17,f,20,rojo);
    rotulo(x(i+.5),331,coma(a+d*(i+.5)),20,violeta);
   });
   if(i>0&&(modo==='poligono'||modo==='solo')){
    const avance=entrada((segundos-.75*(i-1))/1.5);
    unir(x(i-.5),y(lista[i-1]),x(i-.5+avance),y(lista[i-1])+(y(f)-y(lista[i-1]))*avance,rojo,5);
   }
  }
  unir(x(0),167,x(0),310,tinta,3);unir(x(0),310,x(lista.length)+3,310,tinta,3);
  for(let i=0;i<=lista.length;i++){
   unir(x(i),310,x(i),318,tinta,2);
   if(modo!=='solo')rotulo(x(i),marcas?354:339,coma(a+d*i),19,tinta);
  }
 }
 function dados(segundos,modo,objetivo=7){
  const centro=n=>86+51*n;
  const filtro=(a,b)=>modo==='suma'?a+b===+objetivo:modo==='almenos'?a===+objetivo||b===+objetivo:modo==='ninguno'?a!==+objetivo&&b!==+objetivo:modo==='par'?a===+objetivo&&b===1:true;
  let total=0;
  for(let n=1;n<=6;n++){
   rotulo(centro(n),143,n,20,azul);
   rotulo(83,143+n*34,n,20,verde);
  }
  for(let a=1;a<=6;a++)for(let b=1;b<=6;b++){
   const cumple=filtro(a,b),orden=6*(a-1)+b;
   if(cumple)total++;
   const activo=cumple&&segundos>.42+orden*.082;
   const x=centro(b),y=143+34*a;
   bloque(x-24,y-15,48,30,activo?modo==='ninguno'?violeta:verde:perla,6);
   rotulo(x,y,modo==='suma'?a+b:a+','+b,19,activo?blanco:tinta,true,43);
  }
  const titulo={suma:'Suma igual a '+objetivo,almenos:'Al menos un '+objetivo,ninguno:'Ningún '+objetivo,par:'Un par ordenado',todos:'Dos dados justos e independientes'}[modo];
  bloque(468,147,415,193,ambar,23);
  rotulo(675,186,titulo,24,tinta,true,383);
  rotulo(675,231,'6 × 6 = 36 pares',26,azul);
  revelar((segundos-3.5)/1.25,()=>rotulo(675,294,modo==='todos'?'Todos son equiprobables':total+' de 36',31,verde,true,367));
 }
 const escenas={cotas,potenciaDiez,frecuencias,dados};
 return (nombre,datos,segundos)=>{
  if(!Object.hasOwn(escenas,nombre))return false;
  escenas[nombre](segundos,...datos);return true;
 };
};
