// Tres modelos de segundo grado. Cada tramo de los arcos tiene igual longitud.
module.exports=function escenas({ctx,bloque,circulo,rotulo,luz,entrada,tinta,verde,azul,rojo,ocre,violeta,blanco}){
 function linea(x,y,u,v,c,grosor=4){
  ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(u,v);ctx.strokeStyle=c;ctx.lineWidth=grosor;ctx.lineCap='round';ctx.stroke();
 }
 function jugador(x,y,color,nombre){
  circulo(x,y,21,blanco);circulo(x,y,18,color);
  rotulo(x,y,nombre,21,blanco,true,31);
 }
 function pasos(segundos,inicio,fin){
  return +inicio+(fin-inicio)*luz((segundos-.6)/4.9);
 }
 function cruceRutas(segundos,inicio,fin,tiempoLuna){
  const t=Math.floor(pasos(segundos*1.43,inicio,fin)+.0001);
  const a=Math.min(6,t),b=Math.max(0,Math.min(6,t+3-tiempoLuna));
  const x=307,y=244;
  for (let i=-3;i<=3;i++){
   bloque(x+i*69-32,y-18,64,36,i===0?'#e8ddff':'#dfefeb',7);
   if(i)bloque(x-32,y+i*36-16,64,32,'#e4eefc',7);
  }
  const turno=Math.floor(t+.0001);
  const libre=turno===4&&+tiempoLuna===5;
  if(libre)circulo(x,y,10,verde);
  jugador(x+(a-3)*69,y,verde,'S');
  jugador(x,y+(b-3)*36,azul,'L');
  rotulo(145,185,'Sol',26,verde);
  rotulo(145,303,'Luna',26,azul);
  bloque(585,139,307,206,'#f4f7fc',20);
  rotulo(739,179,'Turno '+turno,34,tinta);
  rotulo(739,239,turno===3?'Sol en el cruce':turno===+tiempoLuna?'Luna en el cruce':'Cruce libre',27,turno===3?verde:turno===+tiempoLuna?azul:violeta,true,281);
  rotulo(739,303,+tiempoLuna===4?'Falta una pausa':libre?'Pausa acordada':'Un turno de pausa',22,+tiempoLuna===4?rojo:tinta,true,266);
 }
 function ronda(segundos,inicio,fin){
  const t=pasos(segundos,inicio,fin),a=Math.floor(t+.0001);
  const cx=301,cy=342;
  function punto(r,u){return [cx-r*Math.cos(Math.PI*u/4),cy-r*Math.sin(Math.PI*u/4)];}
  for(const [radio,color,n] of [[192,azul,8],[96,verde,4]]){
   ctx.beginPath();ctx.arc(cx,cy,radio,Math.PI,2*Math.PI);ctx.strokeStyle='#d4dfec';ctx.lineWidth=13;ctx.stroke();
   if(t>0){ctx.beginPath();ctx.arc(cx,cy,radio,Math.PI,Math.PI*(1+t/4));ctx.strokeStyle=color;ctx.lineWidth=12;ctx.stroke();}
   for(let k=0;k<=n;k++){const [x,y]=punto(radio,k*4/n);circulo(x,y,5,tinta);circulo(x,y,2,blanco);}
  }
  ctx.save();ctx.setLineDash([6,7]);linea(cx,cy,...punto(192,t),'#8396ad',3);ctx.restore();
  circulo(cx,cy,6,tinta);jugador(...punto(192,t),azul,'E');jugador(...punto(96,t),verde,'I');
  bloque(550,141,340,204,'#f4f7fc',17);
  rotulo(719,178,'Intervalos completos',23,tinta);
  for(let k=0;k<4;k++){bloque(597+63*k,207,53,12,'#dae5ee',6);if(t>k)bloque(597+63*k,207,Math.max(2,53*luz(t-k)),12,violeta,6);}
  rotulo(719,265,'Interior   '+a+' de 4',26,verde,true,281);
  rotulo(719,310,'Exterior   '+(a*2)+' de 8',26,azul,true,281);
 }
 function granos(segundos,modo){
  const av=entrada(luz((segundos-.2)/2.35));
  const filas=[['Kiwicha','A 1','236','7,32'],['Cañihua parda','A 11','171','15,00']];
  const calc=modo==='calcio',hier=modo==='hierro';
  const txt=calc?'Calcio en miligramos':hier?'Hierro en miligramos':'Por 100 g de parte comestible';
  rotulo(480,153,txt,27,tinta,true,802);
  if(calc||hier){
   const k=calc?2:3;
   for(const [i,f] of filas.entries()){
    const longitud=430*av*Number(f[k].replace(',','.'))/(calc?250:16);
    const y=225+i*70,color=i?azul:verde;
    rotulo(182,y,f[0],26,color,true,222);
    bloque(313,y-17,430,34,'#edf2f9',9);
    if(longitud>1)bloque(313,y-17,longitud,34,color,9);
    rotulo(821,y,f[k],28,tinta,true,119);
   }
   rotulo(480,348,calc?'236 − 171 = 65 mg':'15,00 − 7,32 = 7,68 mg',24,violeta);
  }else{
   const xs=[226,458,632,799];
   for(const [i,v]of ['Alimento','Código','Calcio','Hierro'].entries())rotulo(xs[i],202,v,23,tinta,true,149);
   for(const [i,f]of filas.entries()){
    const y=257+i*60;
    bloque(83,y-24,794,48,i?'#e4eefc':'#d9f1e9',10);
    f.forEach((v,j)=>rotulo(xs[j],y,j<2?v:v+' mg',25,i?azul:verde,true,j===0?237:150));
   }
   rotulo(480,356,'INS  ·  Tablas peruanas de composición de alimentos  ·  2017',18,tinta,true,760);
  }
 }
 const lista={cruceRutas,ronda,granos};
 return (nombre,datos,segundos)=>{
  if(!Object.hasOwn(lista,nombre))return false;
  lista[nombre](segundos,...datos);
  return true;
 };
};
