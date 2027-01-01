// Lectura y revisión de frases. El fragmento entre asteriscos es el foco de cada paso.
module.exports=function lectura({ctx,rotulo,bloque,entrada,tinta,verde,azul,violeta}){
 const paleta=[verde,azul,violeta];
 function anchoFrase(s,peso,tam){
  ctx.font=tam+'px '+(peso?'KantuHeading':'KantuBody')+', "DejaVu Sans"';
  return ctx.measureText(s).width;
 }
 function resaltar(segundos,cy,cadena,color,ancho,tam){
  let partes=String(cadena).split('*');
  if(partes.length%2===0)throw new Error('Marca sin cerrar en '+cadena);
  const medir=t=>partes.map((v,j)=>anchoFrase(v,j%2,t));
  let longitudes=medir(tam);
  const suma=()=>longitudes.reduce((a,b)=>a+b,0);
  while(suma()>ancho&&tam>18)longitudes=medir(--tam);
  if(suma()>ancho)throw new Error('Frase demasiado larga '+cadena);
  let x=480-suma()/2;
  for(const [j,frag]of partes.entries()){
   const foco=j%2,w=longitudes[j];
   if(foco){
    const t=entrada((segundos-.23*j)/1.16);
    if(t>0)bloque(x,cy+tam*.76,w*t,5,color,2);
   }
   if(w>0)rotulo(x,cy,frag,tam,foco?color:tinta,!!foco,w+.5,'left');
   x+=w;
  }
 }
 function cotejo(segundos,idea,uno,dos,rotulo1='Primer caso',rotulo2='Segundo caso'){
  rotulo(480,144,idea,24,tinta,true,843);
  for(const [i,frase]of [uno,dos].entries()){
   const v=entrada((segundos-.26-1.66*i)/1.2);
   if(v<=0)continue;
   const y=214+103*i;
   ctx.save();ctx.globalAlpha=v;ctx.translate(0,12-12*v);
   bloque(68,y-47,824,94,i?'#eaf0fd':'#e4f6ef',16);
   rotulo(480,y-26,[rotulo1,rotulo2][i],18,paleta[i],true,780);
   resaltar(segundos-i*1.66-.8,y+9,frase,paleta[i],780,28);
   ctx.restore();
  }
 }
 function textoMarcado(segundos,rotuloSuperior,frase,nota){
  bloque(68,139,824,205,'#f0f5f7',23);
  rotulo(480,175,rotuloSuperior,25,azul,true,777);
  resaltar(segundos-.6,232,frase,violeta,790,37);
  const v=entrada((segundos-2.7)/1.7);
  ctx.save();ctx.globalAlpha=v;
  rotulo(480,305+10*(1-v),nota,24,verde,true,778);ctx.restore();
 }
 const metodos={cotejo,textoMarcado};
 return (nombre,datos,segundos)=>{
  if(!Object.hasOwn(metodos,nombre))return false;
  metodos[nombre](segundos,...datos);return true;
 };
};
