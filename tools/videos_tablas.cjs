// Reconstruye la selección y el resultado de una fórmula al corregir una celda.
module.exports=function tablas({ctx,bloque,rotulo,luz,entrada,tinta,verde,azul,rojo,ocre,violeta,blanco}){
 function hoja(segundos,fase){
  const activo=fase==='cambio'&&segundos>=2.2;
  const c=activo?11:8,total=12+c+9;
  const datos=[['','A','B'],['1','Día','Libros'],['2','Lunes',12],['3','Martes',c],['4','Miércoles',9],['5','Total',fase==='datos'?'':total]];
  const x=[77,141,334],ancho=[62,191,127];
  for(const [i,fila] of datos.entries()){
   for(const [j,v] of fila.entries()){
    const y=128+i*39,marca=i===3&&j===2&&activo,seleccion=i>=2&&i<=4&&j===2;
    const aparece=fase!=='datos'||segundos>.35*(i+j);
    const resultado=i===5&&j===2&&fase!=='datos'&&fase!=='rango';
    const fondo=i*j===0?tinta:(marca?'#fbe6ac':(resultado?'#d8efdf':seleccion&&fase!=='datos'?'#e3eefa':'#f2f5f7'));
    bloque(x[j],y,ancho[j],37,fondo,4);
    if((aparece||!seleccion)&&!(fase==='rango'&&i===5&&j===2))rotulo(x[j]+ancho[j]/2,y+19,v,23,i*j===0?blanco:resultado?verde:tinta,true,ancho[j]-6);
   }
  }
  if(fase!=='datos'){
   ctx.strokeStyle=azul;ctx.lineWidth=3;
   ctx.strokeRect(x[2]-1,205,129,117*(fase==='rango'?entrada((segundos-.25)/2.4):1));
  }
  let resumen={
   datos:['Datos del registro','B2, B3 y B4','Un valor por día'],
   rango:['Intervalo','B2:B4','Incluye los tres días'],
   formula:['Fórmula en B5','=SUMA(B2:B4)','12 + 8 + 9 = 29'],
   cambio:activo?['Se corrige B3','8 → 11','Ahora son 32 libros']:['Revisamos B3','8 libros','El total era 29'],
   verificar:['Control manual','12 + 8 + 9','Resultado de 29']
  }[fase];
  bloque(497,148,389,194,'#f2f5f7',21);
  for(const [j,frase]of resumen.entries())rotulo(692,190+56*j,frase,[26,38,25][j],[tinta,azul,verde][j],true,356);
 }
 return (nombre,datos,segundos)=>{
  if(nombre!=='hoja')return false;
  hoja(segundos,...datos);return true;
 };
};
