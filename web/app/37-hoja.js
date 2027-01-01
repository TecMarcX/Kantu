// Las fórmulas del taller se interpretan localmente. Las referencias se limitan a B2:C5.
const funcionesDeHoja=['SUMA','PROMEDIO','MIN','MAX','CONTAR','MEDIANA'];
const funcionesAvanzadas=['SI','Y','O','NO','ABS','REDONDEAR','SUMA.PRODUCTO','CONTAR.SI','SUMAR.SI','PROMEDIO.SI','CONTAR.SI.CONJUNTO','SUMAR.SI.CONJUNTO','PROMEDIO.SI.CONJUNTO','MAX.SI.CONJUNTO','MIN.SI.CONJUNTO'];
const celdasDeHoja=['B2','B3','B4','B5','C2','C3','C4','C5'];

function evaluarHoja(formula,datos){
 function error(texto){throw new Error(texto);}
 if(typeof formula!=='string'||formula.length>120)error('Usa una fórmula de hasta 120 caracteres.');
 const texto=formula.trim().toUpperCase().replace(/[−–]/g,'-').replace(/×/g,'*').replace(/÷/g,'/')
   .replace(/≥/g,'>=').replace(/≤/g,'<=').replace(/≠/g,'<>').replace(/[“”«»]/g,'"');
 if(!texto.startsWith('='))error('Empieza la fórmula con el signo igual.');
 const usados=new Set(),patronRef=/^\$?[A-Z]+\$?\d+/,operadores=/^(?:>=|<=|<>|>|<|=)/;
 let posicion=1;
 function actual(){
  while(posicion<texto.length&&/\s/.test(texto[posicion]))posicion++;
  return texto[posicion]||'';
 }
 function consumir(simbolo){
  if(actual()!==simbolo)return false;
  posicion++;return true;
 }
 function extraer(patron){
  actual();
  const grupo=texto.slice(posicion).match(patron);
  if(!grupo)return '';
  posicion+=grupo[0].length;return grupo[0];
 }
 function referencia(){
  const ref=extraer(patronRef).replace(/\$/g,'');
  if(ref&&!celdasDeHoja.includes(ref))error('Elige un dato de B2 a C5. La fila 1 solo tiene títulos.');
  return ref;
 }
 function leer(ref){
  usados.add(ref);
  return datos[ref];
 }
 function rango(){
  const desde=referencia();
  if(!desde||!consumir(':'))error('Escribe un rango de la tabla, por ejemplo B2:B5.');
  const hasta=referencia();
  if(!hasta)error('Falta la última celda del rango. Un ejemplo es B2:B5.');
  const [izq,der]=[desde[0],hasta[0]].sort(),filas=[+desde[1],+hasta[1]];
  const valores=[];
  for(const letra of ['B','C']){
   if(letra<izq||letra>der)continue;
   for(let fila=Math.min(...filas);fila<=Math.max(...filas);fila++)valores.push(leer(letra+fila));
  }
  return {valores,alto:Math.abs(filas[0]-filas[1])+1};
 }
 function validarTamano(a,b){
  if(a.alto!==b.alto||a.valores.length!==b.valores.length)error('Los rangos deben tener el mismo número de filas y columnas.');
 }
 function comparar(a,op,b){
  if(op==='=')return a===b;
  if(op==='<>')return a!==b;
  if(op==='>=')return a>=b;
  if(op==='<=')return a<=b;
  return op==='>'?a>b:a<b;
 }
 function criterio(activo){
  if(!consumir('"')){
   const numero=expresion(activo);
   return dato=>dato===numero;
  }
  const op=extraer(operadores)||'=';
  let limite;
  if(consumir('"')){
   if(!consumir('&'))error('Une la condición con una celda, por ejemplo ">="&B2.');
   limite=suma(activo);
  }else{
   const numero=extraer(/^[+-]?(?:\d+(?:[.,]\d+)?|[.,]\d+)/);
   if(!numero||!consumir('"'))error('Escribe un criterio numérico entre comillas, como ">=15".');
   limite=Number(numero.replace(',','.'));
  }
  return dato=>comparar(dato,op,limite);
 }
 function separar(){
  if(!consumir(';'))error('Separa los argumentos con punto y coma.');
 }
 function terminar(){
  if(!consumir(')'))error('Cierra la función con ) o separa dos datos con punto y coma.');
 }
 function condicionada(nombre,activo){
  const contar=nombre.startsWith('CONTAR'),conjunto=nombre.endsWith('.CONJUNTO');
  const primero=rango();
  let destino=primero,posicionParaOtro=false;
  const cumple=primero.valores.map(()=>true);
  do{
   let origen=primero;
   if(conjunto&&(!contar||posicionParaOtro)){
    separar();origen=rango();validarTamano(primero,origen);
   }
   separar();
   const probar=criterio(activo);
   origen.valores.forEach((dato,i)=>{cumple[i]=cumple[i]&&probar(dato);});
   posicionParaOtro=true;
  }while(conjunto&&actual()===';');
  if(!contar&&!conjunto&&consumir(';')){
   destino=rango();validarTamano(primero,destino);
  }
  terminar();
  const valores=destino.valores.filter((_,i)=>cumple[i]);
  if(contar)return valores.length;
  if(nombre.startsWith('MAX'))return valores.length?Math.max(...valores):0;
  if(nombre.startsWith('MIN'))return valores.length?Math.min(...valores):0;
  const total=valores.reduce((a,b)=>a+b,0);
  if(nombre.startsWith('SUMAR'))return total;
  if(!valores.length&&activo)error('Ningún dato cumple la condición para calcular un promedio.');
  return valores.length?total/valores.length:0;
 }
 function funcion(nombre,activo){
  if(nombre==='SUMAPRODUCTO')nombre='SUMA.PRODUCTO';
  if(!funcionesDeHoja.includes(nombre)&&!funcionesAvanzadas.includes(nombre))error('Elige una función del teclado o consulta los ejemplos de la hoja.');
  if(!consumir('('))error('Abre un paréntesis después del nombre de la función.');
  if(nombre==='SI'){
   const prueba=expresion(activo);
   separar();
   const si=expresion(activo&&!!prueba);
   separar();
   const no=expresion(activo&&!prueba);
   terminar();
   return prueba?si:no;
  }
  if(nombre.includes('.SI'))return condicionada(nombre,activo);
  if(nombre==='SUMA.PRODUCTO'){
   const base=rango(),productos=base.valores.slice();
   while(consumir(';')){
    const otro=rango();validarTamano(base,otro);
    otro.valores.forEach((n,i)=>{productos[i]*=n;});
   }
   terminar();
   return productos.reduce((x,y)=>x+y,0);
  }
  if(['REDONDEAR','ABS','NO'].includes(nombre)){
   const valor=expresion(activo);
   let decimales=0;
   if(nombre==='REDONDEAR'&&consumir(';'))decimales=expresion(activo);
   terminar();
   if(nombre==='NO')return Number(!valor);
   if(nombre==='ABS')return Math.abs(valor);
   if(activo&&(!Number.isInteger(decimales)||Math.abs(decimales)>9))error('Usa entre −9 y 9 posiciones enteras para redondear.');
   const escala=10**decimales;
   const x=Math.abs(valor)*escala;
   return Math.sign(valor)*Math.round(x+Number.EPSILON*x)/escala;
  }
  const valores=[];
  do{
   const inicio=posicion;
   const desde=referencia();
   const esRango=desde&&actual()===':';
   posicion=inicio;
   if(esRango)valores.push(...rango().valores);
   else valores.push(expresion(activo));
  }while(consumir(';'));
  terminar();
  if(nombre==='Y')return Number(valores.every(Boolean));
  if(nombre==='O')return Number(valores.some(Boolean));
  if(nombre==='CONTAR')return valores.length;
  if(nombre==='MIN')return Math.min(...valores);
  if(nombre==='MAX')return Math.max(...valores);
  if(nombre==='MEDIANA'){
   valores.sort((a,b)=>a-b);
   const i=Math.floor(valores.length/2);
   return valores.length%2?valores[i]:(valores[i-1]+valores[i])/2;
  }
  const total=valores.reduce((v,x)=>v+x,0);
  return nombre==='PROMEDIO'?total/valores.length:total;
 }
 function factor(activo){
  if(consumir('-'))return -factor(activo);
  if(consumir('+'))return factor(activo);
  if(consumir('(')){
   const valor=expresion(activo);
   if(!consumir(')'))error('Falta cerrar un paréntesis.');
   return valor;
  }
  const ref=referencia();
  if(ref)return leer(ref);
  const nombre=extraer(/^[A-Z]+(?:\.[A-Z]+)*/);
  if(nombre)return funcion(nombre,activo);
  const valor=extraer(/^(?:\d+(?:[.,]\d+)?|[.,]\d+)/);
  if(valor)return Number(valor.replace(',','.'));
  error('Escribe una referencia, un número o una función. Prueba con B2.');
 }
 function producto(activo){
  let v=factor(activo);
  while(true){
   if(consumir('*'))v*=factor(activo);
   else if(consumir('/')){
    const divisor=factor(activo);
    if(!divisor&&activo)error('No se puede dividir entre cero. Revisa el denominador.');
    v=divisor?v/divisor:0;
   }else return v;
  }
 }
 function suma(activo){
  let v=producto(activo);
  while(true){
   if(consumir('+'))v+=producto(activo);
   else if(consumir('-'))v-=producto(activo);
   else return v;
  }
 }
 function expresion(activo){
  const v=suma(activo),op=extraer(operadores);
  return op?Number(comparar(v,op,suma(activo))):v;
 }
 const valor=expresion(true);
 if(actual()){
  if(actual()===':')error('Usa el rango dentro de una función, por ejemplo SUMA(B2:B5).');
  if(actual()===')')error('Sobra un paréntesis de cierre.');
  error('Revisa los signos desde el carácter '+(posicion+1)+'. Para multiplicar usa × o *.');
 }
 if(!Number.isFinite(valor)||Math.abs(valor)>999999999)error('El resultado excede el tamaño que admite este taller.');
 return {valor,usados};
}
function numeroHoja(n){
 const v=Math.round(n*1000)/1000;
 return (Math.abs(v-n)>1e-9?'≈ ':'')+String(v).replace('.',',').replace('-','−');
}

function retoDeHoja(grado,numero,variacion=0){
 const azar=azarConSemilla('hoja/'+grado+'/'+numero+'/'+variacion);
 const entero=(a,b)=>a+Math.floor(azar()*(1+b-a));
 const bibli=['Préstamos de la biblioteca','Día','Libros','Revistas',['Lunes','Martes','Miércoles','Jueves']];
 const feria=['Compras para el aula','Artículo','Cantidad','S/ c/u',['Reglas','Mapas','Lápices','Plumones']];
 const huerto=['Cosecha del huerto escolar','Cultivo','Mayo (kg)','Junio (kg)',['Tomate','Zapallo','Cebolla','Lechuga']];
 const clubes=['Asistencia a los talleres','Taller','Inscritos','Asisten',['Teatro','Dibujo','Danza','Ajedrez']];
 const recorrido=[
  [bibli,'¿Cuántos libros se prestaron en los cuatro días?','SUMA(B2:B5)','Suma las cuatro cantidades de la columna Libros.','El rango B2:B5 contiene un dato por día. Se suman todos para obtener los préstamos de libros.','libros'],
  [huerto,'¿Cuántos kilos más de zapallo se cosecharon en junio que en mayo?','C3-B3','Ubica la fila de Zapallo. Al valor de junio réstale el de mayo.','La fila 3 contiene los dos registros del zapallo. Al restar mayo de junio obtienes el aumento en kilos.','kg'],
  [feria,'¿Cuántos soles se gastaron en los lápices?','B4*C4','El dato de la columna B es la cantidad de piezas y el de C es el precio por pieza.','La fila 4 corresponde a los lápices. Multiplica el número comprado por el precio de cada uno.','soles'],
  [bibli,'¿Cuál fue el promedio diario de revistas prestadas?','PROMEDIO(C2:C5)','Ubica los cuatro días de la columna Revistas. Necesitas la media aritmética.','El total de revistas de los cuatro días se divide entre cuatro. La función PROMEDIO realiza ambos pasos.','revistas por día'],
  [clubes,'¿Cuántas personas asistieron al taller con mayor asistencia?','MAX(C2:C5)','Busca el mayor dato de Asisten. El número de inscritos es otra medida.','MAX compara los cuatro datos de asistencia y devuelve el mayor. Si hay un empate, el valor es el mismo.','personas'],
  [huerto,'¿Cuál es la menor cantidad de kilos de un solo cultivo registrada en mayo?','MIN(B2:B5)','Elige el menor de los cuatro pesos de mayo.','MIN devuelve el menor registro de la columna B. La fórmula seguirá funcionando si otro cultivo pasa a tener el menor peso.','kg'],
  [bibli,'¿Cuántos préstamos hubo en total entre libros y revistas durante los cuatro días?','SUMA(B2:C5)','El rectángulo empieza en B2 y termina en C5. Debe incluir ambas columnas.','La suma del rectángulo B2:C5 toma los ocho registros exactamente una vez. También puedes sumar los dos totales de columna.','préstamos'],
  [huerto,'Calcula el rango de kilos cosechados en junio, es decir, la diferencia entre el mayor y el menor valor.','MAX(C2:C5)-MIN(C2:C5)','Usa dos funciones sobre los mismos pesos. A la cantidad mayor réstale la menor.','El rango es la distancia entre los dos extremos. MAX y MIN vuelven a buscarlos si se modifican los datos.','kg'],
  [clubes,'En Dibujo, ¿qué porcentaje de inscritos asiste? Expresa el resultado de 0 a 100.','C3/B3*100','Divide quienes asisten a Dibujo entre quienes se inscribieron en ese taller. Multiplica por cien.','La base es el total de inscritos en la fila 3. La asistencia es la parte de ese grupo que se compara con el total.','%'],
  [bibli,'¿Cuál fue la mediana de los préstamos diarios de libros?','MEDIANA(B2:B5)','Ordena mentalmente los cuatro datos. La mediana queda entre las dos posiciones del centro.','La función MEDIANA ordena las cantidades de libros y promedia las dos centrales, aunque cambie el orden de los días.','libros'],
  [feria,'¿Cuánto se pagó en total por las reglas y los mapas?','B2*C2+B3*C3','Calcula primero el importe de cada artículo. Luego junta los dos importes.','Cada cantidad se multiplica por su precio. Suma los productos de las filas 2 y 3. Sumar las cantidades y los precios por separado daría un costo distinto.','soles'],
  [huerto,'¿En qué porcentaje creció la cosecha de tomate de mayo a junio? Expresa el porcentaje, sin el símbolo %.','(C2-B2)/B2*100','Calcula el aumento entre paréntesis, divídelo por el dato inicial y multiplica por cien.','Se compara el aumento de kilos con lo que se cosechó en mayo. El denominador es B2 porque mayo es el punto de partida.','%'],
  [clubes,'Si cada persona se anotó en un solo taller, ¿cuántas se inscribieron y faltaron en total?','SUMA(B2:B5)-SUMA(C2:C5)','Encuentra primero el total de inscritos y el de asistentes.','Restar el total de asistentes del total de inscritos equivale a sumar las ausencias de cada fila.','personas'],
  [feria,'Si el presupuesto es de S/ 500, ¿cuántos soles quedan luego de comprar todos los artículos?','500-(B2*C2+B3*C3+B4*C4+B5*C5)','Agrupa los cuatro gastos antes de restarlos del presupuesto. El monto de 500 sí puede ir escrito en la fórmula.','Cada fila aporta un producto de cantidad y precio. Los cuatro importes se descuentan del presupuesto fijo.','soles']
 ];
 const avanzados=[
  [bibli,'¿Cuántos días se prestaron al menos 20 libros?','CONTAR.SI(B2:B5;">=20")','El criterio incluye los días con exactamente veinte libros.','CONTAR.SI revisa los cuatro datos de libros y suma una unidad por cada día que alcanza veinte o más.','días'],
  [feria,'¿Cuántos artículos se compraron en las filas cuyo precio unitario no supera S/ 5?','SUMAR.SI(C2:C5;"<=5";B2:B5)','Busca el precio en C y suma las cantidades de B que cumplen.','El criterio se aplica a precios. Cuando una fila cumple, su cantidad entra en el total.','unidades'],
  [bibli,'En los días con más de 15 libros prestados, ¿cuántas revistas se prestaron en total?','SUMAR.SI(B2:B5;">15";C2:C5)','Identifica los días en B y recupera los valores de la otra columna.','La condición excluye el valor quince. En las filas elegidas se suman las revistas sin sumar los libros.','revistas'],
  [feria,'¿Cuál es el gasto de los cuatro artículos juntos? Usa una sola fórmula.','SUMA.PRODUCTO(B2:B5;C2:C5)','Multiplica cada cantidad por su propio precio antes de sumar.','La función suma cuatro productos de filas correspondientes. También es válido escribir los cuatro productos y sumarlos.','soles'],
  [clubes,'¿Cuántos asistentes más necesitaría Teatro para llegar a 20? Devuelve cero si ya alcanza la meta.','MAX(0;20-C2)','Resta las asistencias actuales de la meta y evita devolver un valor negativo.','El máximo entre cero y la diferencia evita contar cantidades negativas cuando ya se alcanzó la meta.','personas'],
  [bibli,'Si el lunes hubo al menos 20 préstamos de libros, cuenta también las revistas de ese día. En caso contrario, cuenta solo los libros del lunes.','SI(B2>=20;B2+C2;B2)','Usa SI con el dato de libros de la fila 2.','SI decide entre sumar las dos celdas o devolver B2, según se alcance el mínimo de libros.','préstamos'],
  [huerto,'¿Cuántos cultivos tuvieron 20 kg o más en mayo y al menos 35 kg en junio?','CONTAR.SI.CONJUNTO(B2:B5;">=20";C2:C5;">=35")','Ambos límites deben cumplirse en la misma fila.','La función compara cada fila con las dos condiciones. Solo aumenta el conteo si se cumplen a la vez.','cultivos'],
  [clubes,'Suma las asistencias de los talleres con al menos 20 inscritos y menos de 18 asistentes.','SUMAR.SI.CONJUNTO(C2:C5;B2:B5;">=20";C2:C5;"<18")','En SUMAR.SI.CONJUNTO empieza por el rango que quieres sumar.','El primer rango aporta las asistencias. Los otros dos comprueban los límites de inscritos y asistentes de cada fila.','asistencias'],
  [huerto,'¿Cuál es la diferencia, sin signo, entre los kilos de tomate y de zapallo de junio?','ABS(C2-C3)','La distancia es positiva en cualquier orden de los dos datos.','ABS conserva la magnitud de la diferencia incluso si el segundo valor supera al primero.','kg'],
  [feria,'Aplica un descuento del 12 % al gasto de toda la compra y redondea el precio final a un decimal.','REDONDEAR(SUMA.PRODUCTO(B2:B5;C2:C5)*0,88;1)','Conserva el 88 % del gasto total. Redondea una sola vez al final.','Primero se obtiene el precio de la lista completa. El producto por 0,88 descuenta el 12 % y REDONDEAR ajusta el resultado a una cifra decimal.','soles'],
  [clubes,'Devuelve 1 si hay al menos 20 inscritos en Danza y 15 asistentes o más en ese taller. En otro caso devuelve 0.','SI(Y(B4>=20;C4>=15);1;0)','Usa Y para exigir las dos condiciones de la fila 4.','Y exige el cumplimiento simultáneo y SI convierte la decisión al código indicado.','como indicador'],
  [bibli,'Si el martes se prestaron menos de 12 libros o menos de 8 revistas, suma sus préstamos de ambos tipos. Si se cumplen los dos mínimos, devuelve cero.','SI(O(B3<12;C3<8);B3+C3;0)','Basta que uno de los dos datos quede por debajo de su mínimo.','O activa la primera rama si falta cualquiera de los mínimos. La suma se hace una sola vez, incluso si se incumplen ambos.','préstamos'],
  [huerto,'¿Cuántos cultivos superaron en junio el peso de tomate de ese mismo mes?','CONTAR.SI(C2:C5;">"&C2)','Une el signo mayor que entre comillas y la referencia C2 con &.','C2 actúa como un umbral que cambia con la tabla. La comparación estricta excluye al tomate y a cualquier empate.','cultivos'],
  [feria,'Suma las cantidades de los artículos cuyo precio por unidad coincide con el de los mapas, incluidos los mapas.','SUMAR.SI(C2:C5;C3;B2:B5)','Usa C3 como criterio de igualdad.','Cada precio se compara con el precio de los mapas. Se suman las cantidades de todas las filas con ese precio.','unidades'],
  [clubes,'¿Cuál es el promedio de asistentes de los talleres con 20 inscritos o más? Si ninguno cumple, devuelve cero.','SI(CONTAR.SI(B2:B5;">=20")=0;0;PROMEDIO.SI(B2:B5;">=20";C2:C5))','Primero revisa si hay talleres que cumplen. Promedia la columna de asistentes solo si los hay.','El primer conteo evita calcular un promedio vacío. Si hay filas elegidas, PROMEDIO.SI divide la suma de sus asistencias entre el número de talleres elegidos.','asistentes por taller'],
  [huerto,'Obtén el mayor peso de junio de los cultivos que en mayo llegaron a 15 kg o más. Escribe cero si ninguno alcanza la condición.','MAX.SI.CONJUNTO(C2:C5;B2:B5;">=15")','Empieza por los pesos que quieres comparar y después indica dónde aplicar el criterio.','Cada peso de junio participa en el máximo si el registro de mayo llega al mínimo. Si no se elige ninguna fila, la función da cero.','kg'],
  [bibli,'Halla el menor número de revistas prestadas en los días con más de 18 libros. Devuelve cero cuando ningún día cumpla.','MIN.SI.CONJUNTO(C2:C5;B2:B5;">18")','Busca el mínimo de C entre las filas seleccionadas por B.','El criterio sobre B elige los días. El mínimo se busca entre las revistas de esos días y, sin coincidencias, la función devuelve cero.','revistas'],
  [clubes,'Calcula el porcentaje global de asistencia de los cuatro talleres y redondea a dos decimales.','REDONDEAR(100*SUMA(C2:C5)/SUMA(B2:B5);2)','Suma los asistentes y divide entre todos los inscritos antes de redondear.','La base es la cantidad de personas inscritas. Al dividir los totales, cada taller tiene el peso que le toca.','%'],
  [feria,'Calcula el precio promedio por unidad comprada, redondeado a dos decimales. Cada pieza cuenta una vez.','REDONDEAR(SUMA.PRODUCTO(B2:B5;C2:C5)/SUMA(B2:B5);2)','Divide lo pagado por el total de piezas compradas.','La media ponderada utiliza la cantidad de piezas como peso. Se divide la suma de productos entre la suma de cantidades.','soles por unidad'],
  [bibli,'Suma los libros de los días con al menos 10 revistas y a lo más 25 libros.','SUMAR.SI.CONJUNTO(B2:B5;C2:C5;">=10";B2:B5;"<=25")','El primer argumento es el rango de libros. Incluye los valores de los dos límites.','Se eligen filas que cumplen ambas condiciones. En cada fila válida, el valor de B se agrega una sola vez.','libros']
 ];
 const serie=String(grado).startsWith('avanza-')?avanzados:recorrido;
 const [tabla,consigna,modelo,pista,explicacion,unidad]=serie[numero%serie.length];
 const [titulo,categoria,b,c,nombres]=tabla,datos={};
 for(let i=2;i<=5;i++){
  let x=entero(7,39),y=entero(3,23);
  if(tabla===huerto){x=entero(6,42);y=x+entero(1,18);}
  if(tabla===feria){x=entero(2,11);y=entero(2,9);}
  if(tabla===clubes){x=entero(12,34);y=entero(6,x);}
  if(numero===0&&grado==='ejemplo'&&variacion===0){
   x=[12,18,10,20][i-2];y=[7,11,6,9][i-2];
  }
  datos['B'+i]=x;datos['C'+i]=y;
 }
 return {numero,grado,titulo,categoria,b,c,nombres,datos,consigna,modelo:'='+modelo,pista,explicacion,unidad,total:serie.length};
}

function revisarHoja(formula,reto){
 const casiIgual=(v,y)=>Math.abs(v-y)<1e-7;
 let calculo;
 try{calculo=evaluarHoja(formula,reto.datos);}catch(e){return {error:e.message};}
 if(!calculo.usados.size)return {error:'Incluye las referencias de la tabla. Toca los números para escribir el nombre de sus celdas.'};
 const modelo=evaluarHoja(reto.modelo,reto.datos);
 if(!casiIgual(calculo.valor,modelo.valor)){
  const aviso=[...calculo.usados].some(a=>!modelo.usados.has(a))?'Verifica las filas y las columnas que incluiste.':reto.pista;
  return {error:'Tu fórmula da '+numeroHoja(calculo.valor)+'. '+aviso};
 }
 const variantes=[];
 for(let i=1;i<=(String(reto.grado).startsWith('avanza-')?24:8);i++)variantes.push(retoDeHoja(reto.grado,reto.numero,i).datos);
 if(String(reto.grado).startsWith('avanza-')){
  // Casos en el límite permiten detectar el uso de > en lugar de >=.
  for(const n of [5,8,9,10,11,12,14,15,16,17,18,19,20,21,25,26,35,36]){
   const copia={...reto.datos};
   for(let j=2;j<=5;j++){
    copia['B'+j]=n+j-2;
    copia['C'+j]=j===2?n:n-j+2;
   }
   variantes.push(copia);
  }
 }
 for(const celda of modelo.usados){
  const copia={...reto.datos};
  copia[celda]=celda[0]==='B'?copia[celda]+1:Math.max(1,copia[celda]-1);
  variantes.push(copia);
 }
 for(const datos of variantes){
  let otro;
  try{otro=evaluarHoja(formula,datos).valor;}catch(e){otro=NaN;}
  if(!casiIgual(otro,evaluarHoja(reto.modelo,datos).valor))return {error:'El número coincide en esta tabla, pero la fórmula falla cuando cambian los datos. Usa referencias y operaciones que funcionen también con otros valores.'};
 }
 return {valor:calculo.valor};
}
function enlaceHoja(z,g,nivel='ejemplo'){
 return filaConEnlace('Hoja de cálculo','Prueba fórmulas, crea gráficos y resuelve retos','table-2',()=>mostrar('hoja',{zone:z,grade:g,nivel}));
}

function graficoDeHoja(reto,columna){
 const valores=reto.nombres.map((_,i)=>reto.datos[columna+(i+2)]);
 const maximo=Math.max(...valores,1);
 return `<div class="hoja-barras" role="figure" aria-label="${escapar(reto[columna.toLowerCase()])}">
  ${reto.nombres.map((nombre,i)=>`<div class="hoja-barra"><span>${escapar(nombre)}</span>
    <i aria-hidden="true"><em style="width:${100*valores[i]/maximo}%"></em></i>
    <b>${valores[i]}</b></div>`).join('')}
  <small>Desde 0 hasta ${maximo} · ${escapar(reto[columna.toLowerCase()])}</small>
 </div>`;
}

function tablaDeHoja(reto,explorar,agregar,alEditar,bloqueado){
 function celda(nombre,clave){
  const n=reto.datos[clave];
  const etiqueta=clave+' · '+nombre+' · '+(clave[0]==='B'?reto.b:reto.c);
  if(explorar)return `<input type="text" inputmode="numeric" autocomplete="off" maxlength="3" aria-label="${escapar(etiqueta)}" value="${n}" data-dato="${clave}" ${accion(e=>alEditar(e.target,clave),'input')} ${accion(e=>{if(!e.target.value)e.target.value=String(reto.datos[clave]);},'change')}>`;
  return crearBoton(String(n),()=>agregar(clave),'hoja-celda',`data-dato="${clave}" aria-label="Usar ${escapar(etiqueta)} · ${n}" ${bloqueado?'disabled':''}`);
 }
 return `<div class="hoja-marco"><table class="hoja-tabla" aria-label="${escapar(reto.titulo)}">
  <thead><tr><td></td>${['A','B','C'].map(n=>`<th scope="col">${n}</th>`).join('')}</tr></thead>
  <tbody><tr><th scope="row">1</th>${[reto.categoria,reto.b,reto.c].map(n=>`<td class="hoja-titulo">${escapar(n)}</td>`).join('')}</tr>
  ${reto.nombres.map((nombre,j)=>`<tr><th scope="row">${j+2}</th><td>${escapar(nombre)}</td>
    <td>${celda(nombre,'B'+(j+2))}</td><td>${celda(nombre,'C'+(j+2))}</td></tr>`).join('')}
  </tbody></table></div>`;
}

function tallerHoja(){
 const v=vistaActual,grado=v.zone==='U'?'universidad':String(v.grade);
 if(!S.hojas)S.hojas={};
 const estado=v.hoja||(v.hoja={modo:v.nivel||'ejemplo',columna:'B'});
 const grupo=estado.modo==='avanza'?'avanza-'+grado:grado;
 const informe=S.hojas[grupo]||(S.hojas[grupo]={resueltas:0,directas:0});
 const explorar=estado.modo==='ejemplo';
 if(!estado.ejemplo)estado.ejemplo={reto:retoDeHoja('ejemplo',0),formula:'=SUMA(B2:B5)'};
 if(!explorar&&!estado[estado.modo])estado[estado.modo]={reto:retoDeHoja(grupo,informe.resueltas),formula:'=',intentos:informe.intentos||0,pista:!!informe.pista,permitirSolucion:informe.intentos>1};
 const hoja=estado[estado.modo],r=hoja.reto;
 const campo=()=>$('#hoja-formula');
 function ocultarAviso(){
  const a=$('#hoja-aviso');
  if(a&&!hoja.resuelta){a.hidden=true;a.textContent='';hoja.aviso='';}
 }
 function refrescar(){
  const n=$('#hoja-valor');
  const formula=campo().value;
  let lectura;
  try{lectura=evaluarHoja(formula,r.datos);}catch(e){
   n.textContent='—';
   n.title=e.message;
   if(explorar)$('#hoja-nota').textContent=e.message;
  }
  if(lectura){
   n.textContent=numeroHoja(lectura.valor);
   n.title=String(lectura.valor);
   if(explorar)$('#hoja-nota').textContent=lectura.usados.size?'Se resaltan las celdas usadas en la fórmula. Cambia un dato para recalcular.':'Usa una referencia para incluir un dato de la tabla.';
  }
  for(const celda of $$('[data-dato]'))celda.classList.toggle('referencia',!!lectura&&lectura.usados.has(celda.dataset.dato));
 }
 function alEditar(entrada,clave){
  const texto=entrada.value;
  if(!/^\d{0,3}$/.test(texto)){
   entrada.value=String(r.datos[clave]);
   mensajeCorto('Escribe una cantidad entera de 0 a 999.');
   return;
  }
  entrada.value=texto;
  r.datos[clave]=Number(texto);
  $('#hoja-grafico').innerHTML=graficoDeHoja(r,estado.columna);
  refrescar();
 }
 function poner(texto,borrar=false){
  if(hoja.resuelta)return;
  const c=campo(),desde=c.selectionStart??c.value.length,hasta=c.selectionEnd??desde;
  const ini=borrar&&hasta===desde?Math.max(0,desde-1):desde;
  const formula=c.value.slice(0,ini)+texto+c.value.slice(hasta);
  if(formula.length>120){mensajeCorto('La fórmula admite hasta 120 caracteres.');return;}
  c.value=hoja.formula=formula;
  c.setSelectionRange(ini+texto.length,ini+texto.length);
  c.scrollLeft=c.scrollWidth;
  ocultarAviso();refrescar();
 }
 function probar(){
  if(hoja.resuelta)return;
  const evaluada=revisarHoja(hoja.formula,r);
  hoja.intentos++;
  if(evaluada.error){
   hoja.aviso=evaluada.error;
   if(hoja.intentos>1)hoja.permitirSolucion=true;
   informe.intentos=hoja.intentos;guardarProgreso();
  }else{
   hoja.resuelta=true;
   informe.resueltas++;
   if(hoja.intentos===1&&!hoja.pista)informe.directas++;
   delete informe.intentos;delete informe.pista;
   hoja.aviso='¡Funciona! '+numeroHoja(evaluada.valor)+' '+r.unidad+'. '+r.explicacion;
   guardarProgreso();
  }
  actualizarVista();
  const a=$('#hoja-aviso');a.focus({preventScroll:true});a.scrollIntoView({block:'center'});
 }
 const barra=selectorSegmentado([['ejemplo','Explora'],['retos','Resuelve'],['avanza','Avanza']],estado.modo,d=>{estado.modo=d;actualizarVista(0)},'','Modo de la hoja');
 const entrada=`<div class="hoja-cuenta">
   <div class="hoja-formula">
    <label for="hoja-formula" aria-label="Escribe una fórmula">ƒx</label>
    <input id="hoja-formula" type="text" maxlength="120" value="${escapar(hoja.formula)}" spellcheck="false" autocapitalize="characters" autocomplete="off" autocorrect="off"
    ${hoja.resuelta?'readonly':''}
    ${accion(e=>{hoja.formula=e.target.value;ocultarAviso();refrescar();},'input')}
    ${accion(e=>{if(e.key==='Enter'){e.preventDefault();e.target.blur();if(!explorar)probar();}},'keydown')}>
    ${hoja.resuelta?'':botonIcono('delete','Borrar un carácter',()=>poner('',true),'','data-tecla="borrar"')}
   </div>
   <div class="hoja-salida">Resultado <output for="hoja-formula" id="hoja-valor" aria-live="polite"></output></div></div>`;
 const teclado=hoja.resuelta?'':`<div class="hoja-teclas" aria-label="Funciones y operaciones">
  <div>${funcionesDeHoja.map(n=>crearBoton(n,()=>poner(n+'('),'',`data-tecla="${n}"`)).join('')}</div>
  <div>${['+', '−','×','÷',':','(',')',';','='].map(n=>crearBoton(n,()=>poner(n),'',`data-tecla="${n}"`)).join('')}</div></div>`;
 const ampliar=hoja.resuelta?'':`<details class="hoja-combina details" ${estado.modo==='avanza'?'open':''}>
  <summary>${crearIcono('square-function',18)}Más funciones${crearIcono('chevron-down',17)}</summary>
  <div class="hoja-condicion">${funcionesAvanzadas.map(n=>crearBoton(n,()=>poner(n+'('),'',`data-tecla="${n}"`)).join('')}</div>
  <div class="hoja-signos">${['>','<','≥','≤','≠','"', '&',','].map(n=>crearBoton(escapar(n),()=>poner(n),'',`aria-label="Insertar ${escapar(n)}"`)).join('')}</div>
 </details>`;
 const ejemplo=`<p class="hoja-texto">Edita las cantidades de la tabla y observa cómo cambian el resultado y las barras. Usa números enteros de 0 a 999.</p>`;
 const reto=`<div class="hoja-pregunta"><div>Reto ${1+r.numero%r.total} de ${r.total} · Serie ${1+Math.floor(r.numero/r.total)}</div><p>${escapar(r.consigna)}</p></div>`;
 const mensaje=hoja.aviso?`<div class="hoja-aviso ${hoja.resuelta?'acierto':'revisa'}" id="hoja-aviso" role="status" tabindex="-1">${escapar(hoja.aviso)}</div>`:'';
 const guia=`<details class="details hoja-guia"><summary>${crearIcono('circle-help',20)}Cómo escribir una fórmula${crearIcono('chevron-down',18)}</summary>
 <p>Comienza con <b>=</b>. El nombre de cada celda combina su columna y su fila. <b>B2</b> es el primer número de la columna B. Para usar un bloque, escribe las referencias de las esquinas separadas por dos puntos.</p>
 <ul><li><code>=B2+C2</code> suma dos celdas.</li><li><code>=SUMA(B2:B4)</code> suma desde B2 hasta B4.</li>
 <li><code>=PROMEDIO(B2;C3)</code> calcula la media de dos celdas. El punto y coma separa los datos y la coma permite escribir decimales.</li>
 <li><code>=MIN(C2:C4)</code> devuelve el menor dato. MAX devuelve el mayor y CONTAR indica cuántos números hay.</li>
 <li><code>=MEDIANA(B2:C4)</code> ordena los seis números y promedia los dos centrales.</li></ul>
 <p><b>Combina funciones</b></p>
 <ul>
 <li><code>=SI(B2&gt;10;B2+C2;0)</code> suma las dos celdas si B2 supera diez. Cuando la condición falla, devuelve cero.</li>
 <li><code>=CONTAR.SI(B2:B5;"&gt;=15")</code> cuenta las filas con 15 o más en B. Usa comillas para los criterios con signos.</li>
 <li><code>=SUMAR.SI(B2:B5;"&gt;12";C2:C5)</code> suma los datos de C donde B es mayor que doce. Usa PROMEDIO.SI para obtener su media.</li>
 <li><code>=SUMAR.SI.CONJUNTO(C2:C5;B2:B5;"&gt;10";C2:C5;"&lt;9")</code> suma C si B supera diez y C es menor que nueve. El rango de resultados va primero. Con la misma estructura puedes usar PROMEDIO, MAX o MIN seguidos de .SI.CONJUNTO.</li>
 <li><code>=CONTAR.SI.CONJUNTO(B2:B5;"&gt;10";C2:C5;"&lt;9")</code> cuenta filas que cumplen ambos criterios. Para comparar con una celda, prueba <code>"&gt;"&amp;B2</code>.</li>
 <li><code>=SUMA.PRODUCTO(B2:B5;C2:C5)</code> multiplica cada valor de B por el de C de la misma fila y suma los cuatro resultados.</li>
 <li><code>=Y(B2&gt;9;C2&lt;8)</code> devuelve 1 si ambas condiciones se cumplen y 0 si alguna falla. Con O basta una condición verdadera. NO invierte la respuesta.</li>
 <li><code>=REDONDEAR(ABS(B2-C2)/3;1)</code> toma la diferencia sin signo, la divide entre tres y la redondea a un decimal.</li>
 </ul>
 <p>Usa el teclado del celular para escribir números y letras. También puedes usar * y / para multiplicar y dividir. Si aparece ≈, el resultado se muestra redondeado a tres decimales.</p></details>`;
 const botones=hoja.resuelta?crearBoton('Siguiente reto '+crearIcono('arrow-right',18),()=>{delete estado[estado.modo];actualizarVista(0)},'solid wide','data-hoja="otra"'):
 `<div class="hoja-botones">${crearBoton(crearIcono('lightbulb',17)+' Pista',()=>{hoja.pista=true;informe.pista=true;guardarProgreso();actualizarVista();$('#hoja-pista').scrollIntoView({block:'nearest'});},'plain','data-hoja="pista"')}
 ${crearBoton('Comprobar',probar,'solid','data-hoja="probar"')}</div>`;
 const resolver=`${mensaje}
 ${hoja.pista&&!hoja.resuelta?`<p class="hoja-pista" id="hoja-pista">${escapar(r.pista)}</p>`:''}
 ${hoja.permitirSolucion||hoja.resuelta?`<details class="details hoja-guia"><summary>${crearIcono('square-function',19)}Ver una fórmula posible${crearIcono('chevron-down',18)}</summary>
 <p><code>${escapar(r.modelo)}</code></p><p>${escapar(r.explicacion)}</p></details>`:''}
 ${botones}
 <p class="fine">Fórmulas resueltas en este nivel · ${informe.resueltas}. Al primer intento sin pista · ${informe.directas}. La comprobación también usa otros valores de la tabla.</p>`;
 const grafico=`<p class="fine" id="hoja-nota"></p>
 <div class="hoja-figura"><h2>Compara las cantidades</h2>
 ${selectorSegmentado([['B',r.b],['C',r.c]],estado.columna,d=>{estado.columna=d;actualizarVista()},'','Datos para el gráfico')}
 <div id="hoja-grafico">${graficoDeHoja(r,estado.columna)}</div></div>
 ${crearBoton(crearIcono('rotate-ccw',17)+' Recuperar el ejemplo',()=>{delete estado.ejemplo;estado.columna='B';actualizarVista(0)},'plain wide','data-hoja="reiniciar"')}`;
 const cuerpo=`${barra}<h1 class="title">${escapar(r.titulo)}</h1>
 ${explorar?ejemplo:reto}
 ${tablaDeHoja(r,explorar,poner,alEditar,hoja.resuelta)}
 ${!explorar&&!hoja.resuelta?'<p class="hoja-ayuda">Toca un número para incluir su celda en la fórmula.</p>':''}
 ${entrada}${teclado}${ampliar}${explorar?grafico:resolver}${guia}
 <p class="fine">Datos de práctica. Las cantidades del ejemplo se reinician al salir del taller.</p>`;
 return {bar:barraInterior('Hoja de cálculo',controlLectura(r.titulo+'. '+(explorar?'Prueba tus fórmulas con la tabla.':r.consigna+' '+(hoja.aviso||'')))),body:cuerpo,cls:'article taller-hoja',after:()=>{
  const c=campo();c.setSelectionRange(c.value.length,c.value.length);
  refrescar();
 }};
}
