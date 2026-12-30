"""Aptitud lógico-matemática. Las resoluciones se construyen con los mismos datos del problema."""
from bank import add,num,fmt,Fr
from math import comb,lcm,ceil,floor

def n(*a,**kw):num('M',*a,**kw)
def q(*a,**kw):add('M',*a,**kw)
def series(nums):return ', '.join(map(str,nums))
people=['Nora','Javier','Inti','Camila','Thiago']
places=['Piura','Huamanga','Tacna','Juliaca','Moyobamba']

for i,(event,front,back) in enumerate([
 ('una final de ajedrez',13,18),('una carrera escolar',24,11),('un concurso de oratoria',9,21),
 ('una olimpiada matemática',32,19),('una clasificación de natación',17,16)]):
    person=people[i]
    total=front+back-1
    n(1,'Posición en una fila',f'En {event} de {places[i]}, {person} está en el puesto {front} desde el inicio y en el puesto {back} desde el final. No hay empates. ¿Cuántos participantes hay?',
      total,[front+back,total-1,total+2,front+back+2,max(front,back)],
      [f'Al contar desde el inicio, {front-1} participantes aparecen antes de {person}.',
       f'Al contar desde el final, {back-1} aparecen después.',
       f'Suma ambos grupos y a la persona que los separa. En total hay {front-1} + 1 + {back-1} = {total}.'],
      'Sumar directamente los dos puestos cuenta dos veces a quien ocupa la posición de referencia.')

for i,(resource,cost,a,b) in enumerate([
 ('un cable',7,6,12),('una cinta de tela',4,8,15),('una cuerda',5,9,18),
 ('una varilla de madera',3,10,21),('una tira de cartón',2,13,22)]):
    ans=(b-1)*cost
    n(1,'Cortes e intervalos',f'Dividir {resource} en {a} piezas cuesta S/ {(a-1)*cost}. Cada corte separa una pieza en dos y tiene el mismo precio. ¿Cuánto costará obtener {b} piezas a partir de otra unidad entera?',
      ans,[b*cost,(b-2)*cost,ans+2*cost,(b-a)*cost,b*cost+2*cost],
      [f'La unidad inicial ya cuenta como una pieza. Para llegar a {a} piezas se hicieron {a-1} cortes.',
       f'Cada corte costó {(a-1)*cost} ÷ {a-1} = {cost} soles.',
       f'Para {b} piezas hacen falta {b-1} cortes. El gasto es {b-1} × {cost} = {ans} soles.'],
      'La cantidad proporcional al precio es el número de cortes. Si se pudieran apilar o doblar los materiales, la regla podría cambiar.',prefix='S/ ')

for i,(event,interval,first,last) in enumerate([
 ('una campana da',4,5,9),('un reloj emite',3,6,12),('una alarma sonora emite',6,8,15),
 ('un metrónomo marca',2,11,31),('un tambor marca',5,7,18)]):
    ans=interval*(last-1)
    n(1,'Cronometría',f'En un ensayo, {event} {first} pulsos uniformemente espaciados. Entre el primer pulso y el último pasan {(first-1)*interval} segundos. ¿Cuánto transcurre del primero al último de {last} pulsos al mismo ritmo?',
      ans,[last*interval,ans-interval,ans+2*interval,(last-first)*interval,(last+2)*interval],
      [f'Entre {first} pulsos hay {first-1} intervalos.',
       f'Un intervalo dura {(first-1)*interval}/{first-1} = {interval} s.',
       f'Del pulso 1 al {last} hay {last-1} intervalos, que duran {last-1} × {interval} = {ans} s.'],
      'El cronómetro empieza al oír el primer pulso. No se añade un periodo antes de ese instante.',suffix=' s')

for i,(relation,age,mult,past) in enumerate([
 ('la madre',16,3,4),('el padre',20,2,3),('la tía',14,4,5),('el abuelo',21,4,7),('la abuela',18,5,6)]):
    # Evitar cronologías familiares inverosímiles en los ejemplos.
    now=mult*(age-past)+past
    assert now-age>=16
    n(2,'Edades relativas',f'Hace {past} años, {relation} de {people[i]} tenía {mult} veces la edad de {people[i]}. Hoy suman {now+age} años. ¿Qué edad tiene {people[i]} ahora?',
      age,[age-past,age+past,age-1,age+1,now],
      [f'Retrocede {past} años para ambos. La suma se reduce en {2*past} y queda {now+age-2*past}.',
       f'Llama x a la edad de {people[i]} en ese momento. La otra edad era {mult}x. Así, {1+mult}x = {now+age-2*past} y x = {age-past}.',
       f'Vuelve al presente. La edad solicitada es {age-past} + {past} = {age}.'],
      f'Comprueba con la otra edad, {now} años. Hace {past} años las edades eran {age-past} y {now-past}, en la proporción pedida.',suffix=' años')

for i,(small,large,lo,hi,small_n,big_n) in enumerate([
 ('bicicletas','triciclos',2,3,17,13),('motos','autos',2,4,23,31),('triciclos','autos',3,4,19,24),
 ('bicicletas','cuatrimotos',2,4,28,15),('mototaxis','camionetas',3,4,32,18)]):
    total=small_n+big_n
    wheels=lo*small_n+hi*big_n
    n(2,'Método de la falsa suposición',f'En un estacionamiento de {places[i]} hay {total} vehículos entre {small} de {lo} ruedas y {large} de {hi} ruedas. En total se cuentan {wheels} ruedas, sin incluir repuestos. ¿Cuántos vehículos de {hi} ruedas hay?',
      big_n,[small_n,big_n+1,big_n-1,big_n+3,big_n-3],
      [f'Si los {total} vehículos tuvieran {lo} ruedas, se contarían {total*lo}.',
       f'Faltan {wheels} − {total*lo} = {wheels-total*lo} ruedas. Cambiar un vehículo del primer tipo por uno del segundo agrega {hi-lo}.',
       f'Se necesitan {wheels-total*lo} ÷ {hi-lo} = {big_n} cambios. Esa es la cantidad buscada.'],
      f'Comprobación con los dos tipos de vehículo. Hay {small_n} × {lo} + {big_n} × {hi} = {wheels} ruedas.','p9_1')

for i,(goal,total,win,pen,miss,right) in enumerate([
 ('olimpiada de física',30,4,1,5,18),('prueba de aptitud',50,3,1,6,34),
 ('competencia de geografía',40,5,2,4,25),('prueba de lenguaje',60,8,2,10,38),
 ('práctica de ingreso',80,5,1,8,53)]):
    solved=total-miss
    score=win*right-pen*(solved-right)
    n(2,'Puntaje y penalización',f'Una {goal} de {total} preguntas otorga {win} puntos por acierto y resta {pen} por error. Las preguntas en blanco valen cero. {people[i]} dejó {miss} en blanco y obtuvo {score} puntos. ¿Cuántas acertó?',
      right,[solved-right,right+pen,right-1,right+miss,solved],
      [f'Hay {total} − {miss} = {solved} preguntas respondidas. Si x son aciertos, {solved} − x son errores.',
       f'El puntaje cumple {win}x − {pen}({solved} − x) = {score}. Al distribuir, {win+pen}x − {pen*solved} = {score}.',
       f'Despeja x = ({score} + {pen*solved})/{win+pen} = {right}.'],
      f'Se obtuvieron {win*right} puntos por respuestas correctas y se perdieron {pen*(solved-right)} por errores. El balance da {score} puntos.','p9_1')

for i,(item,fu,base,extra,high) in enumerate([
 ('folletos',120,10,3,40),('botellas',210,12,4,45),('cuadernos',150,8,5,30),
 ('entradas',90,25,6,25),('polos',180,14,3,70)]):
    expense=fu*base+high*extra
    assert 0<high<fu
    n(2,'Compras a dos precios',f'Una asociación compró {fu} {item} por S/ {expense}. Había dos precios unitarios, S/ {base} y S/ {base+extra}. ¿Cuántas unidades compró al precio más bajo?',
      fu-high,[high,fu-high+extra,fu-high-2,fu-high+5,fu-high-5],
      [f'Si todas las unidades costaran S/ {base+extra}, se gastarían S/ {fu*(base+extra)}.',
       f'La compra real ahorró S/ {fu*(base+extra)-expense}. Cada unidad barata ahorra S/ {extra}.',
       f'Divide el ahorro total entre el ahorro individual. Hay {fu*(base+extra)-expense}/{extra} = {fu-high} unidades económicas.'],
      f'Las {fu-high} unidades económicas cuestan S/ {(fu-high)*base}. Las otras {high} cuestan S/ {high*(base+extra)}. Juntas suman S/ {expense}.','p9_1')

for i,(object_,x,y,who) in enumerate([
 ('paquetes de libros',4,6,'las bibliotecas'),('sacos de arroz',6,9,'los comedores'),
 ('cajas de frutas',5,7,'los mercados'),('lotes de papel',3,5,'los colegios'),('juegos de fichas',8,11,'los clubes')]):
    size=5+i*3
    surplus=2+i
    deficit=(y-x)*size-surplus
    count=x*size+surplus
    assert deficit>0 and count==y*size-deficit
    n(2,'Reparto con sobrantes',f'Se repartirán {object_} entre {who} de un distrito. Si cada entidad recibe {x}, sobran {surplus}. Si recibe {y}, faltan {deficit}. ¿Cuántas entidades participan?',
      size,[size+1,size+2,size-1,size-2,deficit+surplus],
      [f'Si hay n entidades, el total disponible se expresa como {x}n + {surplus}.',
       f'El reparto con faltante exige {y}n unidades, así que el total real es {y}n − {deficit}.',
       f'Iguala las expresiones. {y-x}n = {deficit} + {surplus} = {deficit+surplus}, de donde n = {size}.'],
      f'El total es {count}. Para repartir {y} a cada entidad se requerirían {y*size}, exactamente {deficit} más.','p9_1')

for i,(name,x,y) in enumerate([('un depósito',6,12),('una piscina',10,15),('un reservorio',12,20),('un tanque elevado',15,30),('una cisterna',8,24)]):
    t=Fr(x*y,x+y)
    n(2,'Trabajo conjunto',f'Dos llaves independientes llenan {name} inicialmente vacío. La primera tarda {x} horas si trabaja sola y la segunda, {y}. Sin pérdidas y con caudales constantes, ¿cuánto demoran juntas?',
      t,[Fr(x+y,2),Fr(y-x),Fr(x,2),Fr(y,2),t+1,x+y],
      [f'En una hora las llaves aportan 1/{x} y 1/{y} de la capacidad total.',
       f'La tasa combinada es 1/{x} + 1/{y} = {fmt(1/t)} del depósito por hora.',
       f'Calcula el tiempo como trabajo entre tasa. Para una unidad completa se requieren {fmt(t)} horas.'],
      f'Comprueba que {fmt(t/ x)} + {fmt(t/y)} = 1. Juntas deben tardar menos que la llave más rápida, que tarda {x} horas.',suffix=' h')

for i,(fill,drain,elapsed) in enumerate([(6,12,2),(8,24,2),(9,18,5),(10,30,4),(12,20,6)]):
    eff=Fr(1,fill)-Fr(1,drain)
    left=Fr(fill-elapsed,fill)
    t=left/eff
    assert t.denominator==1
    n(3,'Caudal con pérdida',f'Un tanque vacío se llena con una llave en {fill} horas y se vacía con un desagüe en {drain}. La llave trabaja sola {elapsed} horas. Luego se abre también el desagüe. Si los caudales son constantes, ¿cuántas horas adicionales toma llenar el tanque?',
      t,[fill-elapsed,t+elapsed,Fr(1,1)/eff,t-1,t+1,t+3],
      [f'La llave adelantó {elapsed}/{fill} de la capacidad. Falta 1 − {elapsed}/{fill} = {fmt(left)}.',
       f'Con el desagüe abierto la tasa neta es 1/{fill} − 1/{drain} = {fmt(eff)} por hora.',
       f'El tiempo restante es {fmt(left)} ÷ ({fmt(eff)}) = {fmt(t)} horas.'],
      'Se pide solo la segunda etapa. El caudal del desagüe se resta porque extrae agua, aunque ambos conductos trabajen simultáneamente.',suffix=' h')

for i,(fast,slow,delay) in enumerate([(70,50,2),(90,60,2),(60,40,2),(90,45,3),(100,60,4)]):
    gap=slow*delay
    catch=Fr(gap,fast-slow)
    assert catch.denominator==1
    n(2,'Problemas de alcance',f'De un terminal en {places[i]} sale un bus a {slow} km/h. Otro sale {delay} horas después por la misma ruta a {fast} km/h. Ambos mantienen su rapidez. ¿Cuántas horas viaja el segundo hasta alcanzar al primero?',
      catch,[catch+delay,catch+1,catch-1,delay,catch+3,catch+4],
      [f'Cuando parte el segundo, el primero lleva {slow} × {delay} = {gap} km de ventaja.',
       f'La distancia se acorta en {fast} − {slow} = {fast-slow} km cada hora.',
       f'El alcance requiere {gap}/{fast-slow} = {catch} horas desde la segunda partida.'],
      f'Ambos quedan a {catch*fast} km del terminal. El primero viajó {catch+delay} horas y el segundo, {catch}.',suffix=' h')

for i,(a,b,d) in enumerate([(10,6,4),(8,7,5),(14,5,6),(12,8,7),(16,9,4)]):
    distance=(a+b)*d
    n(1,'Problemas de encuentro',f'Dos ciclistas parten simultáneamente de localidades unidas por una ruta de {distance} km. Avanzan uno hacia el otro a {a} km/h y {b} km/h. ¿Cuántos kilómetros recorre el más rápido hasta encontrarse?',
      a*d,[b*d,distance,distance//2,(a-b)*d,a*(d-1),a*(d+1)],
      [f'La distancia entre ambos se reduce a razón de {a} + {b} = {a+b} km/h.',
       f'Los dos pedalean {distance} ÷ {a+b} = {d} horas.',
       f'El de mayor rapidez recorre {a} × {d} = {a*d} km.'],
      f'El otro ciclista avanza {b*d} km en el mismo tiempo. Sus recorridos suman los {distance} km que los separaban.',suffix=' km')

for i,(a,b,diff) in enumerate([(4,6,5),(7,5,4),(9,4,8),(8,5,3),(10,7,2)]):
    total=2*a*b*diff
    ans=Fr(2*a*b,a+b)
    # Los tiempos a ambos ritmos son enteros.
    n(3,'Rapidez media',f'Una ciclista recorre {total//2} km de ida a {a} km/h y vuelve por la misma ruta a {b} km/h. No descansa. ¿Cuál es su rapidez media de todo el recorrido en km/h?',
      ans,[Fr(a+b,2),Fr(a*b,a+b),Fr(total,total//a+total//b),Fr(a+b),Fr(a*b,2),Fr(a),Fr(b)],
      [f'El recorrido completo es de {total} km, con dos tramos de {total//2} km.',
       f'Los tiempos son {total//2}/{a} = {total//(2*a)} h y {total//2}/{b} = {total//(2*b)} h.',
       f'Divide la distancia total entre el tiempo total. Resulta {total}/{total//(2*a)+total//(2*b)} = {fmt(ans)} km/h.'],
      'El promedio simple de las dos rapideces supone tiempos iguales. Con distancias iguales pesa más el tramo lento, pues toma más tiempo.','m3_2')

for i,(letters,base,step,inc) in enumerate([
 ('cajas en cada fila',2,3,2),('sillas en cada sector',10,4,3),('fichas en cada tablero',4,2,4),
 ('plantas en cada hilera',9,6,2),('hojas en cada paquete',12,9,3)]):
    a=[base]
    for j in range(6):a.append(a[-1]+step+j*inc)
    n(2,'Diferencias sucesivas',f'La cantidad de {letters} sigue la lista {series(a[:5])}, … Las diferencias entre términos consecutivos aumentan siempre en la misma cantidad. ¿Cuál es el séptimo término?',
      a[6],[a[5],a[6]-inc,a[6]+inc,a[6]-2*inc,a[6]+1],
      [f'Resta cada término del siguiente. Aparecen las diferencias {series([step+j*inc for j in range(4)])}.',
       f'El aumento constante es {inc}. Las dos diferencias siguientes son {step+4*inc} y {step+5*inc}.',
       f'El sexto término es {a[4]} + {step+4*inc} = {a[5]}. El séptimo es {a[5]} + {step+5*inc} = {a[6]}.'],
      'La condición sobre las diferencias fija la regla de continuación. Sin esa restricción, una lista finita admitiría otros patrones.','p11_2')

for i,(a,b,c,d) in enumerate([(2,3,4,5),(4,2,5,3),(5,4,3,2),(3,5,2,4),(6,2,7,3)]):
    # Operación asociada a un ejemplo no conmutativo
    op=lambda u,v:a*u+b*v-u*v
    inner=op(c,d)
    ans=op(inner,2)
    n(2,'Operadores definidos',f'Se define x ◇ y = {a}x + {b}y − xy. Calcula ({c} ◇ {d}) ◇ 2.',
      ans,[op(c,op(d,2)),op(2,inner),inner,ans+c*d,ans+2*inner,ans+b,ans-2],
      [f'El paréntesis obliga a empezar por {c} ◇ {d}. Sustituye x = {c} e y = {d}.',
       f'El resultado interno es {a}×{c} + {b}×{d} − {c}×{d} = {inner}.',
       f'Ahora sustituye x = {inner} e y = 2. Queda {a}×{inner} + {b}×2 − {inner}×2 = {ans}.'],
      'Cada aparición del símbolo exige una nueva sustitución. No se puede cambiar el orden ni desplazar los paréntesis sin demostrar esas propiedades.')

for i,(t,x) in enumerate([(2,6),(3,7),(4,5),(5,8),(6,9)]):
    result=(t+1)*x+2*t
    n(2,'Operación inversa',f'Para números reales se define a ★ b = ab + a + 2b. Si x ★ {t} = {result}, ¿cuál es el valor de x?',
      x,[x+1,x-1,result-2*t,x+2,result-x],
      [f'Reemplaza a por x y b por {t}. Obtienes {t}x + x + {2*t} = {result}.',
       f'Agrupa los términos con x. La igualdad queda {t+1}x = {result-2*t}.',
       f'Al dividir entre {t+1}, se obtiene x = {x}.'],
      f'Para verificar, calcula {x}×{t} + {x} + 2×{t}. El resultado vuelve a ser {result}.')

for i,(cr,cb,cg,t) in enumerate([(8,10,12,4),(11,14,16,5),(17,12,15,7),(15,20,14,9),(18,22,19,10)]):
    ans=3*(t-1)+1
    assert min(cr,cb,cg)>=t
    n(2,'Principio del palomar',f'Una bolsa opaca contiene {cr} fichas rojas, {cb} verdes y {cg} azules, iguales al tacto. Sin mirar y sin reponer, ¿cuántas fichas hay que sacar como mínimo para garantizar {t} de un mismo color, cualquiera que sea?',
      ans,[t,3*t,3*(t-1),2*t+1,ans+1,ans-2],
      [f'Para retrasar el objetivo, imagina que extraes {t-1} fichas de cada color.',
       f'Así puedes sacar 3 × {t-1} = {ans-1} sin completar {t} de un color.',
       f'La ficha siguiente necesariamente completa un grupo de {t}. Por eso el mínimo que garantiza el resultado es {ans}.'],
      'Una garantía exige razonar con el peor caso posible. Además de demostrar que basta esa cantidad, se ha mostrado que una menos puede fallar.')

for i,(red,blue,green,target) in enumerate([(14,15,9,7),(12,21,18,9),(15,8,11,5),(10,14,7,6),(24,13,8,12)]):
    ans=blue+green+target
    assert red>=target
    n(2,'Certeza de un color específico',f'Se mezclan {red} tarjetas rojas, {blue} blancas y {green} verdes. Se extraen al azar sin reemplazo. ¿Cuántas extracciones garantizan, como mínimo, obtener {target} tarjetas rojas?',
      ans,[blue+green+target-1,blue+green+1,red+blue+green,target+max(blue,green),target*3],
      [f'Para obtener la menor cantidad de rojas posible, podrían salir antes todas las blancas y verdes, {blue+green} en total.',
       f'Después de esas, aún se necesitan {target} rojas. Hay {red} disponibles, suficientes.',
       f'El mínimo seguro es {blue+green} + {target} = {ans}.'],
      f'Con {ans-1} extracciones aún sería posible tener solo {target-1} rojas. Es distinto de pedir un grupo de cualquier color.')

for i,(total,a,b,neither) in enumerate([(70,45,32,8),(90,53,38,15),(80,46,41,12),(120,75,51,17),(110,58,69,10)]):
    x,y=[('teatro','música'),('robótica','danza'),('ajedrez','pintura'),('fotografía','oratoria'),('lectura','escritura')][i]
    both=a+b+neither-total
    assert a+neither<=total and b+neither<=total and both>=0
    n(2,'Conjuntos e inclusión',f'De {total} estudiantes, {a} asisten a {x}, {b} a {y} y {neither} a ninguno de los dos talleres. ¿Cuántos asisten a exactamente uno de ellos?',
      a+b-2*both,[both,total-neither,a-both,b-both,a+b-both-1,a+b],
      [f'La unión reúne a {total} − {neither} = {total-neither} estudiantes.',
       f'En la suma de inscripciones los que van a ambos talleres se cuentan dos veces. Son {a} + {b} − {total-neither} = {both}.',
       f'De la unión retira los que asisten a ambos. Quedan {total-neither} − {both} = {a+b-2*both}.'],
      f'Efectivamente, {a-both} van solo a {x} y {b-both} solo a {y}. Esos grupos no se superponen.','e3_5')

for i,(a,b,c,ab,ac,bc,abc) in enumerate([(40,37,25,14,10,9,4),(48,55,41,23,12,18,6),(55,39,25,11,16,8,5),(70,48,52,20,26,21,12),(80,65,59,29,23,24,17)]):
    only=(a-ab-ac+abc,b-ab-bc+abc,c-ac-bc+abc)
    exactly2=ab+ac+bc-3*abc
    assert min(only)>=0 and abc<=min(ab,ac,bc)
    n(3,'Tres conjuntos',f'En {places[i]}, {a} postulantes repasan Álgebra, {b} Física y {c} Química. Repasan Álgebra y Física {ab}, Álgebra y Química {ac}, Física y Química {bc}. Estos pares incluyen a {abc} que estudian las tres. ¿Cuántos repasan exactamente dos materias?',
      exactly2,[ab+ac+bc,ab+ac+bc-abc,ab+ac+bc-2*abc,exactly2+1,sum(only)],
      [f'Quita los {abc} de la triple intersección de cada pareja, ya que se pide estudiar solo dos cursos.',
       f'Los pares exclusivos reúnen a {ab-abc}, {ac-abc} y {bc-abc} personas respectivamente.',
       f'Al ser grupos separados se suman. Hay {ab-abc} + {ac-abc} + {bc-abc} = {exactly2}.'],
      'La suma de las tres intersecciones por parejas incluye tres veces a cada estudiante que repasa todos los cursos. Restar ese grupo una sola vez no basta.','e3_5')

days=['lunes','martes','miércoles','jueves','viernes','sábado','domingo']
for i,(day,offset,delta) in enumerate([(1,123,3),(0,217,4),(5,360,2),(3,154,5),(4,235,6)]):
    weekday=days[(day+delta)%7]
    target=(day+offset)%7
    opts=[days[target]]+[days[(target+j)%7] for j in (1,-1,2,-2)]
    q(2,'Calendarios',f'Dentro de {delta} días será {weekday}. ¿Qué día de la semana será exactamente {offset} días después de hoy?',opts,
      [f'Retrocede {delta} días desde el {weekday}. Por lo tanto, hoy es {days[day]}.',
       f'Divide el plazo en semanas y días. {offset} = 7 × {offset//7} + {offset%7}.',
       f'Las semanas enteras conservan el día. Avanzar {offset%7} desde el {days[day]} lleva al {days[target]}.'],
      'Se toma hoy como el instante cero. Contar hoy como el primer día del plazo desplazaría la respuesta un día.')

for i,(h,m) in enumerate([(3,40),(8,20),(5,50),(10,14),(2,48)]):
    min_a=6*m
    hour_a=30*h+m/2
    raw=abs(min_a-hour_a)
    ang=min(raw,360-raw)
    assert 0<ang<=180
    n(2,'Ángulo de las manecillas',f'Un reloj analógico funciona continuamente. A las {h}:{m:02d}, ¿cuánto mide el menor ángulo entre las manecillas de las horas y los minutos?',
      ang,[min(abs(min_a-30*h),360-abs(min_a-30*h)),360-ang,ang+m/2,ang-5,ang+5,ang+10],
      [f'El minutero recorre 360° en 60 minutos. Desde las doce lleva 6° × {m} = {min_a}°.',
       f'La aguja horaria recorre 30° por hora y 0,5° por minuto. Su orientación es 30° × {h} + 0,5° × {m} = {fmt(hour_a)}°.',
       f'La diferencia absoluta es {fmt(raw)}°. Compara con la vuelta restante de {fmt(360-raw)}°. El menor es {fmt(ang)}°.'],
      'La aguja horaria también se desplaza durante los minutos transcurridos. Suponer que sigue exactamente sobre el número de la hora produce otra medida.',suffix='°')

for i,(rows,k) in enumerate([(5,3),(7,4),(9,7),(12,6),(16,5)]):
    x=rows+k
    total=x*(x-1)//2
    n(2,'Conteo de parejas',f'En un encuentro de {places[i]} participan {x} delegaciones. Se imprime una tarjeta de recuerdo para cada pareja distinta de delegaciones, con los nombres de ambas. ¿Cuántas tarjetas se necesitan?',
      total,[x*(x-1),x*(x+1)//2,x*x,total-1,total+1],
      [f'Una delegación se puede vincular con {x-1} de las otras. Con {x} delegaciones se obtienen {x*(x-1)} pares ordenados.',
       'La tarjeta de A y B es la misma que la de B y A. El recuento anterior incluye cada pareja dos veces.',
       f'Divide por dos. Se precisan {x*(x-1)} ÷ 2 = {total} tarjetas.'],
      f'Como verificación alternativa, la primera delegación forma {x-1} parejas nuevas, la siguiente {x-2} y así hasta 1. Su suma es {total}.','p11_5')

for i,(npoints,blocked) in enumerate([(5,2),(6,3),(7,2),(8,4),(10,3)]):
    cnt=comb(npoints,2)
    subcnt=comb(blocked,2)
    n(3,'Conteo de segmentos',f'Sobre una recta se marcan {npoints} puntos distintos, de los cuales {blocked} son rojos y los demás azules. ¿Cuántos segmentos con extremos en los puntos marcados tienen al menos un extremo azul?',
      cnt-subcnt,[cnt,subcnt,(npoints-blocked)*blocked,comb(npoints-blocked,2),cnt-blocked,cnt-subcnt-1,cnt-subcnt+2],
      [f'Cada segmento se determina eligiendo dos extremos sin importar el orden. Hay {npoints} × {npoints-1}/2 = {cnt} en total.',
       f'Los únicos segmentos prohibidos tienen ambos extremos rojos. Hay {blocked} × {blocked-1}/2 = {subcnt}.',
       f'Resta estos casos del total. Son válidos {cnt} − {subcnt} = {cnt-subcnt} segmentos.'],
      'El complemento de «al menos un azul» es «ningún azul». Los segmentos con ambos extremos azules sí deben contarse.','p11_5')

for i,(w,h,a,b) in enumerate([(4,3,2,1),(5,4,3,1),(6,3,1,2),(5,5,2,2),(7,4,4,2)]):
    first=comb(a+b,a)
    second=comb(w+h-a-b,w-a)
    total=comb(w+h,h)
    n(3,'Rutas con una parada',f'En una cuadrícula, de la plaza al colegio hay que avanzar {w} cuadras al este y {h} al norte. Una biblioteca está {a} al este y {b} al norte de la plaza. Solo se avanza al este o al norte. ¿Cuántas rutas pasan por la biblioteca?',
      first*second,[first+second,total,total-first*second,second,first,first*second//2,first*second+1],
      [f'Hasta la biblioteca hay {a+b} pasos. Sitúa los {a} pasos al este entre todos ellos. Se obtienen C({a+b}, {a}) = {first} rutas.',
       f'Después faltan {w-a} al este y {h-b} al norte. Hay C({w+h-a-b}, {w-a}) = {second} maneras de ordenar esos pasos.',
       f'Cada primera parte admite cualquier segunda parte. Multiplica {first} × {second} = {first*second}.'],
      'C(n, k) cuenta maneras de elegir k posiciones entre n. Las alternativas de un solo tramo se cuentan por combinación y los tramos sucesivos, por multiplicación.','p11_5')

for i,(w,h) in enumerate([(2,3),(3,4),(4,5),(3,6),(5,6)]):
    total=comb(w+1,2)*comb(h+1,2)
    assert total==sum((w-a+1)*(h-b+1) for a in range(1,w+1) for b in range(1,h+1))
    n(3,'Rectángulos en una cuadrícula',f'Un tablero rectangular tiene {w} columnas y {h} filas de casillas cuadradas. ¿Cuántos rectángulos de todos los tamaños, incluidos los cuadrados, tienen lados sobre las líneas del tablero?',
      total,[w*h,(w+1)*(h+1),comb(w,2)*comb(h,2),2*total,total-w*h,total+w+h],
      [f'Hay {w+1} líneas verticales. Para fijar los lados izquierdo y derecho elige dos, en C({w+1}, 2) = {comb(w+1,2)} formas.',
       f'Haz lo mismo con las {h+1} líneas horizontales. Se obtienen C({h+1}, 2) = {comb(h+1,2)} pares.',
       f'Cada combinación de pares define un rectángulo único. El total es {comb(w+1,2)} × {comb(h+1,2)} = {total}.'],
      'La estrategia incluye figuras formadas por varias casillas y evita un recuento doble. Una línea más que el número de casillas delimita cada dirección.','p11_5')

for i,(points,base) in enumerate([(6,2),(7,3),(8,4),(10,5),(12,6)]):
    # Todo el contorno salvo el grupo alineado está en posición general.
    k=base+1
    total=comb(points,3)-comb(k,3)
    n(3,'Triángulos y puntos alineados',f'Hay {points} puntos distintos en un plano. Exactamente {k} de ellos están sobre una recta y ninguna otra recta pasa por tres puntos del conjunto. ¿Cuántos triángulos se pueden formar usando los puntos como vértices?',
      total,[comb(points,3),comb(k,3),comb(points-k,3),comb(points,3)-k,comb(points,3)-comb(k,2),total+2,total-2],
      [f'Elige tres puntos sin distinguir el orden. Se obtienen C({points}, 3) = {comb(points,3)} ternas.',
       f'Las ternas formadas solo con los {k} puntos alineados tienen área cero. Hay C({k}, 3) = {comb(k,3)} de ellas.',
       f'Como no hay otras ternas colineales, la diferencia {comb(points,3)} − {comb(k,3)} = {total} es el total de triángulos.'],
      'Elegir dos de los puntos alineados y un vértice fuera de la recta sí produce un triángulo. Se descartan exclusivamente ternas alineadas.','p11_5')

for i,(a,b,c,k) in enumerate([(2,3,5,25),(3,4,6,44),(2,5,7,60),(3,5,8,87),(4,6,7,103)]):
    seq=[a,b,c]
    pos=(k-1)%3
    total=k//3*sum(seq)+sum(seq[:k%3])
    assert sum(seq[x%3] for x in range(k))==total
    n(2,'Patrones periódicos',f'En un telar se alternan grupos de {a}, {b} y {c} hilos de colores, siempre en ese orden. Al terminar el grupo número {k}, ¿cuántos hilos se usaron en total?',
      total,[k//3*sum(seq),total+seq[(pos+1)%3],total-seq[pos],total+sum(seq),total+1,total-1],
      [f'Cada ciclo completo tiene tres grupos y reúne {a} + {b} + {c} = {sum(seq)} hilos.',
       f'Divide {k} entre 3. Hay {k//3} ciclos completos y un residuo de {k%3}.',
       f'Suma los ciclos y los grupos sobrantes. En total se usan {k//3} × {sum(seq)} + {sum(seq[:k%3])} = {total} hilos.'],
      'El residuo indica cuántos grupos iniciales del ciclo se han añadido. No indica directamente la cantidad de hilos.')

for i,(units,tens) in enumerate([(2,6),(4,9),(3,7),(5,8),(1,8)]):
    x=tens*10+units
    y=units*10+tens
    n(2,'Problemas de cifras',f'La suma de las cifras de un número de dos cifras es {tens+units}. Al invertirlas se obtiene un número menor en {x-y} unidades. ¿Cuál es el número original?',
      x,[y,x+9,x-9,x-18,x-1,x-2],
      [f'Sean a la decena y b la unidad. Se sabe que a + b = {tens+units}.',
       f'Al restar 10b + a de 10a + b se obtiene 9(a − b) = {x-y}. Entonces a − b = {tens-units}.',
       f'Suma ambas igualdades para hallar 2a = {2*tens}. Así, a = {tens}, b = {units} y el número es {x}.'],
      f'Al invertir las cifras se obtiene {y}. La diferencia {x} − {y} es {x-y}, con el signo que exige el problema.','p9_1')

for i,npage in enumerate([128,217,304,461,659]):
    digits=9+90*2+(npage-99)*3
    assert digits==sum(len(str(z)) for z in range(1,npage+1))
    n(3,'Numeración de páginas',f'Para imprimir la numeración de un libro desde la página 1 hasta la última, sin ceros iniciales, se usaron {digits} dígitos. ¿Cuántas páginas tiene el libro?',
      npage,[npage+1,npage-1,npage-9,npage+10,digits//3],
      ['Las páginas 1 a 9 requieren 9 dígitos. De 10 a 99 hay 90 páginas y se emplean 180 dígitos.',
       f'Quedan {digits} − 189 = {digits-189} dígitos para páginas de tres cifras. Alcanzan para {digits-189} ÷ 3 = {npage-99} páginas.',
       f'A las 99 primeras añade las de tres cifras. La última página es {99} + {npage-99} = {npage}.'],
      'Se cuenta cada símbolo usado para imprimir un número de página. Un número como 100 consume tres dígitos, incluidos los dos ceros.')

for i,t in enumerate([13,9,11,7,15]):
    count=[3,4,4,5,5][i]
    money=t*(2**count-1)
    last=money
    for j in range(count):
        assert (last-t)%2==0
        last=(last-t)//2
    assert last==0
    n(3,'Reconstrucción hacia atrás',f'{people[i]} visita {count} puestos de una feria. En cada puesto gasta primero S/ {t} y después la mitad de lo que queda. Tras el último no le queda dinero. ¿Con cuánto empezó?',
      money,[money+t,money-t,money*2,money//2,money+t*2],
      [f'Si al salir de un puesto quedan S/ r, justo antes de gastar la mitad había S/ 2r. Al entrar había S/ (2r + {t}).',
       f'Empieza por el saldo final de cero y repite la regla inversa {count} veces.',
       f'Los saldos reconstruidos son {series([t*(2**j-1) for j in range(1,count+1)])} soles. El último es el monto inicial.'],
      f'En sentido directo, tras el primer puesto quedan ({money} − {t})/2 = {(money-t)//2} soles. El orden de las operaciones importa.',prefix='S/ ')

for i,(days0,workers,extra,worked) in enumerate([(12,8,4,3),(15,10,5,6),(18,12,6,3),(24,15,5,8),(20,14,7,5)]):
    rest=Fr((days0-worked)*workers,workers+extra)
    assert rest.denominator==1
    n(3,'Trabajo por etapas',f'{workers} personas completarían un inventario en {days0} días. Después de {worked} días se incorporan {extra} personas con igual rendimiento. Todas trabajan jornadas iguales. ¿Cuántos días tardan en total desde el inicio?',
      worked+rest,[rest,days0,worked+rest+1,worked+rest-1,days0-worked,worked+rest+2],
      [f'La tarea completa equivale a {workers} × {days0} = {workers*days0} jornadas individuales.',
       f'Ya se hicieron {workers*worked} jornadas. Restan {workers*(days0-worked)}, repartidas entre {workers+extra} personas. Necesitan {rest} días adicionales.',
       f'Suma ambas etapas. La duración total es {worked} + {rest} = {worked+rest} días.'],
      'La incorporación de más personal solo acelera el trabajo pendiente. Aplicar la nueva cantidad de personas desde el primer día falsea el total.',suffix=' días')

for i,(a,b,c,L) in enumerate([(6,8,12,120),(8,9,12,288),(4,10,15,450),(14,21,12,540),(9,12,15,610)]):
    freq=lcm(a,b,c)
    count=L//freq
    corr=sum(1 for t in range(1,L+1) if t%a==t%b==t%c==0)
    assert count==corr
    n(3,'Coincidencias periódicas',f'Tres líneas de buses comienzan sus salidas juntas. Luego parten cada {a}, {b} y {c} minutos, respectivamente. En los siguientes {L} minutos, sin contar la salida inicial y contando el final, ¿cuántas veces vuelven a coincidir?',
      count,[count+1,count-1,L//max(a,b,c),L//min(a,b,c),L//lcm(a,b),count+2],
      [f'Una salida común debe ocurrir en un minuto divisible por {a}, {b} y {c}.',
       f'El menor intervalo compartido es mcm({a}, {b}, {c}) = {freq} minutos. Las coincidencias se repiten cada {freq}.',
       f'En {L} minutos caben {count} intervalos completos y sobran {L%freq} minutos. Hay {count} coincidencias posteriores.'],
      'Solo se incluyen múltiplos positivos que no superen la duración indicada. Sumar uno introduciría la salida inicial, que está excluida.','es_arit')

for i,(a,b,block) in enumerate([(6,11,3),(8,13,5),(10,15,7),(11,20,6),(13,22,8)]):
    # Reasignar: una compra se completa con más personas, un sobrante al exceder el precio.
    cnt=block+5
    cost=cnt*a+block
    excess=cnt*b-cost
    assert excess>0
    n(2,'Aportes comunes',f'Para comprar un mapa, si cada integrante aporta S/ {a}, faltan S/ {block}. Si cada uno aporta S/ {b}, sobran S/ {excess}. ¿Cuánto cuesta el mapa?',
      cost,[cnt*a,cnt*b,cost+block,cost-2*block,cost+2*block],
      [f'Sea n el número de integrantes. El precio se expresa como {a}n + {block} o como {b}n − {excess}.',
       f'Iguala ambos precios. {b-a}n = {block+excess}, de modo que n = {cnt}.',
       f'El precio es {a} × {cnt} + {block} = {cost} soles.'],
      f'El segundo plan reúne S/ {b*cnt}. Después de pagar S/ {cost}, efectivamente quedan S/ {excess}.','p9_1',prefix='S/ ')

for i,(a,b,t) in enumerate([(4,3,20),(5,2,35),(6,4,36),(7,5,46),(8,3,50)]):
    days=1+ceil((t-a)/(a-b))
    ht=(days-1)*(a-b)
    assert ht<t<=ht+a and ht-(a-b)+a<t
    n(3,'Avance y retroceso',f'Un caracol asciende por una pared de {t} m. Cada día sube {a} m y cada noche resbala {b} m mientras no haya llegado arriba. Si parte del suelo al amanecer, ¿en qué día alcanza la cima?',
      days,[days-1,days+1,ceil(t/(a-b)),floor(t/(a-b))+1,days+2,days-2],
      [f'Una jornada completa con noche deja un avance de {a} − {b} = {a-b} m.',
       f'En el último día basta empezar a {t-a} m o más. Para llegar a esa altura hacen falta {days-1} jornadas completas, redondeando hacia arriba.',
       f'Al iniciar el día {days} ya está a {ht} m. Al subir {a} m alcanza la parte superior sin volver a resbalar.'],
      'El último ascenso no lleva asociado un retroceso nocturno. Dividir toda la altura por el avance neto puede añadir días ficticios.',prefix='Día ')

for i,(r,c) in enumerate([(3,5),(4,6),(5,7),(6,9),(7,8)]):
    total=sum((r-k+1)*(c-k+1) for k in range(1,min(r,c)+1))
    pieces=[(r-k+1)*(c-k+1) for k in range(1,r+1)]
    n(3,'Cuadrados de distintos tamaños',f'Un mosaico rectangular tiene {r} filas y {c} columnas de baldosas cuadradas iguales. ¿Cuántos cuadrados se distinguen si sus lados deben seguir juntas o bordes, incluidos los de una sola baldosa?',
      total,[r*c,total-r*c,total-1,total+r-1,total+1],
      [f'Un cuadrado de lado k baldosas puede empezar en {r} − k + 1 filas y {c} − k + 1 columnas.',
       f'El lado máximo es {r}. Al multiplicar las posiciones para cada tamaño se obtienen {series(pieces)} cuadrados.',
       f'Suma las cantidades sin mezclar tamaños. El total es {" + ".join(map(str,pieces))} = {total}.'],
      'Escoger la esquina superior izquierda y el lado determina un único cuadrado. No se consideran figuras oblicuas porque no siguen las juntas del mosaico.','p11_5')
