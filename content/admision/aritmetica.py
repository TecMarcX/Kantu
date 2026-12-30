"""Aritmética, matemática financiera, estadística, probabilidad y conjuntos."""
from bank import add,num,fmt,Fr,power
from math import gcd,lcm,comb,prod,factorial
from statistics import mean,median,pvariance

def n(*a,**kw):num('A',*a,**kw)
def q(*a,**kw):add('A',*a,**kw)
def seq(a):return ', '.join(map(str,a))
def d(x):
    # Finito en los contextos monetarios.
    return fmt(float(x))
def pct(x):return d(x*100)+' %'
towns=['Cusco','Iquitos','Lima','Pucallpa','Arequipa']

for i,(item,original,a,b) in enumerate([
 ('mochila',160,20,15),('bicicleta',700,10,20),('tableta',1200,25,12),
 ('calculadora',250,20,8),('impresora',540,15,10)]):
    y=Fr(original*(100-a),100)
    z=y*Fr(100-b,100)
    assert z==Fr(original*(100-a)*(100-b),10000)
    n(1,'Descuentos sucesivos',f'Una {item} cuesta S/ {original} en {towns[i]}. Se aplica una rebaja del {a} % y después un cupón del {b} % sobre el precio ya rebajado. ¿Cuánto se paga?',
      float(z),[float(original*(100-a-b)/100),float(y),float(original*(100-b)/100),float(original-z),float(z)+1],
      [f'Tras el primer descuento se paga el {100-a} % del precio. Es decir, S/ {original} × {d(Fr(100-a,100))} = S/ {d(y)}.',
       f'El cupón se aplica a S/ {d(y)}. Multiplica por {d(Fr(100-b,100))} y obtienes S/ {d(z)}.'],
      f'Sumar los descuentos daría una rebaja de {a+b} %. La rebaja efectiva es {pct(1-z/original)} porque el segundo descuento usa una base menor.',prefix='S/ ')

for i,(product,p,rate) in enumerate([
 ('saco de papa',80,25),('cajón de uvas',125,20),('lote de quinua',200,15),
 ('rollo de tela',150,12),('paquete de cartulina',50,10)]):
    y=p*(100+rate)/100
    z=Fr(p*(100-rate)*(100+rate),10000)
    fall=Fr(rate*rate,100)
    q(2,'Variaciones porcentuales',f'En una feria, el precio de un {product} de S/ {p} sube {rate} % y después baja {rate} % con respecto al nuevo precio. ¿Cómo queda respecto del inicial?',
      [f'Disminuye {d(fall)} %',f'Aumenta {d(fall)} %','No varía',f'Disminuye {rate} %',f'Aumenta {rate} %'],
      [f'Luego del aumento cuesta {p} × {d(Fr(100+rate,100))} = S/ {d(y)}.',
       f'La rebaja se calcula sobre S/ {d(y)}. El precio queda en S/ {d(z)}.',
       f'La diferencia es S/ {d(p-z)}. Al dividirla entre {p} y multiplicar por cien, la caída es {d(fall)} %.'],
      'Subir y bajar en el mismo porcentaje no restaura el precio. El descuento se calcula sobre un valor mayor que el usado en el aumento.')

for i,(total,down) in enumerate([(360,20),(480,25),(750,40),(900,30),(1200,35)]):
    original=total*100//(100-down)
    if total*100%(100-down): original=total*2
    paid=Fr(original*(100-down),100)
    n(1,'Precio antes de una rebaja',f'Un equipo de estudio de {towns[i]} pagó S/ {d(paid)} después de obtener un descuento del {down} %. ¿Cuál era el precio de lista?',
      original,[float(paid*(100+down)/100),float(paid),original+down,original-down,2*original],
      [f'El monto pagado corresponde a {100-down} de cada 100 soles del precio de lista.',
       f'Si p es el precio original, {d(Fr(100-down,100))}p = {d(paid)}.',
       f'Divide por la proporción conservada. El precio original era S/ {d(paid)} ÷ {d(Fr(100-down,100))} = S/ {original}.'],
      'Recuperar el precio inicial requiere dividir entre el factor de descuento. Agregar el porcentaje al monto pagado toma una base diferente.',prefix='S/ ')

for i,(net,qty) in enumerate([(25,4),(50,6),(75,8),(80,5),(35,10)]):
    gross=Fr(net*qty*118,100)
    tax=gross-net*qty
    n(2,'Impuesto incluido',f'Una factura por {qty} artículos idénticos suma S/ {d(gross)} con un impuesto del 18 % incluido. Supón que todos tributan a esa tasa. ¿Cuánto impuesto incluye la factura en total?',
      float(tax),[float(gross*18/100),float(net*qty),float(tax/qty),float(tax*2),float(tax+18)],
      [f'El monto total representa el 118 % del valor sin impuesto. Al dividir {d(gross)} entre 1,18 se obtiene S/ {net*qty}.',
       f'Resta el valor base del total facturado. El impuesto es {d(gross)} − {net*qty} = {d(tax)} soles.',
       f'Verifica calculando el 18 % del valor base de S/ {net*qty}. También resulta S/ {d(tax)}.'],
      'El porcentaje se aplica al valor sin impuesto. Multiplicar directamente el precio final por 0,18 incorporaría impuesto sobre impuesto.',prefix='S/ ')

for i,(base,rate,months) in enumerate([(1500,12,8),(2400,15,5),(3600,10,9),(4800,8,15),(1250,16,18)]):
    t=Fr(months,12)
    inte=base*Fr(rate,100)*t
    n(1,'Interés simple',f'Una cooperativa de {towns[i]} coloca S/ {base} al {rate} % de interés simple anual durante {months} meses. Sin comisiones, ¿cuánto interés genera?',
      float(inte),[float(base*rate/100),float(base+inte),float(inte/2),float(inte*2),float(inte*12)],
      [f'Un año genera {base} × {d(Fr(rate,100))} = {d(base*rate/100)} soles sobre el capital inicial.',
       f'{months} meses equivalen a {months}/12 de año. Usa la misma unidad de tiempo que la tasa.',
       f'El interés es {d(base*rate/100)} × {months}/12 = S/ {d(inte)}.'],
      f'El saldo total sería S/ {d(base+inte)}. El problema pide solo la ganancia, sin volver a sumar el capital invertido.',prefix='S/ ')

for i,(capital,rate,t) in enumerate([(1200,10,2),(2500,8,2),(1000,20,3),(4000,5,3),(1600,25,2)]):
    amount=Fr(100+rate,100)**t*capital
    n(2,'Capitalización compuesta',f'Se ahorran S/ {capital} a una tasa efectiva anual del {rate} %. El interés se reinvierte al cumplir cada año. ¿Qué saldo se alcanza al cabo de {t} años sin retiros ni aportes?',
      float(amount),[capital*(1+t*rate/100),capital*(1+rate/100),float(amount-capital),float(amount)+rate,capital*t],
      [f'El factor de crecimiento anual es 1 + {rate}/100 = {d(Fr(100+rate,100))}.',
       f'Tras un año hay S/ {d(capital*(1+rate/100))}. El segundo año los intereses se aplican también a la ganancia previa.',
       f'Aplica el factor {t} veces. El saldo es {capital} × ({d(Fr(100+rate,100))}){power(t)} = S/ {d(amount)}.'],
      'En la capitalización compuesta se multiplica por el mismo factor en cada periodo. Sumar siempre el interés del primer año equivaldría a interés simple.','p4_1',prefix='S/ ')

for i,(part,ratio,price) in enumerate([(2,(2,3,5),960),(1,(3,5,7),600),(0,(4,7,9),1800),(2,(5,6,8),950),(1,(5,8,12),2250)]):
    words=['primera','segunda','tercera']
    r=ratio
    k=price//sum(r)
    assert k*sum(r)==price
    ask=r[part]*k
    n(1,'Reparto directamente proporcional',f'Tres asociaciones de {towns[i]} comparten un fondo de S/ {price} en proporción a {r[0]}, {r[1]} y {r[2]}, en ese orden. ¿Cuánto recibe la {words[part]}?',
      ask,[k*r[0],k*r[1],k*r[2],k,k*(r[part]+1),price/2],
      [f'El fondo se divide en {r[0]} + {r[1]} + {r[2]} = {sum(r)} partes iguales.',
       f'Una parte vale {price} ÷ {sum(r)} = {k} soles.',
       f'La {words[part]} asociación recibe {r[part]} partes. Le corresponden {r[part]} × {k} = S/ {ask}.'],
      f'Las cantidades distribuidas son S/ {r[0]*k}, S/ {r[1]*k} y S/ {r[2]*k}. Sumadas recuperan el fondo de S/ {price}.',prefix='S/ ')

for i,(a,b,c,k,idx) in enumerate([(2,3,6,90,0),(3,4,6,75,1),(4,6,12,140,2),(5,10,15,60,0),(6,8,12,120,1)]):
    nums=[a,b,c]
    multiple=lcm(a,b,c)
    shares=[multiple//v for v in nums]
    total=sum(shares)*k
    amounts=[s*k for s in shares]
    ans=amounts[idx]
    assert len(set(t*f for t,f in zip(nums,amounts)))==1
    n(2,'Reparto inversamente proporcional',f'Tres equipos tardaron {a}, {b} y {c} horas en resolver tareas iguales. Distribuyen un premio de S/ {total} en proporción inversa a sus tiempos. ¿Cuánto gana el equipo de {nums[idx]} horas?',
      ans,[*amounts,ans+k/2,ans*2,ans+2*k,ans+3*k,ans+4*k],
      [f'La proporción es 1/{a} a 1/{b} a 1/{c}. Multiplica las tres fracciones por {multiple} para obtener los pesos {seq(shares)}.',
       f'Hay {sum(shares)} partes. Cada una vale {total}/{sum(shares)} = {k} soles.',
       f'El equipo elegido tiene {shares[idx]} partes y obtiene S/ {ans}.'],
      f'El producto del tiempo por el premio es {a*amounts[0]} para cada grupo. Esta igualdad comprueba la proporcionalidad inversa.',prefix='S/ ')

for i,(old,new,h1,h2,days) in enumerate([(8,10,6,8,20),(12,8,5,6,16),(15,20,8,6,12),(6,9,7,4,18),(18,24,8,9,24)]):
    value=Fr(old*h1*days,new*h2)
    n(2,'Regla de tres compuesta',f'{old} personas organizan un archivo en {days} días trabajando {h1} horas al día. Con el mismo rendimiento por hora, ¿en cuántos días harán igual trabajo {new} personas que laboran {h2} horas diarias?',
      float(value),[float(value*2),float(value/2),float(value+2),float(value+4),float(value-1)],
      [f'El archivo requiere {old} × {days} × {h1} = {old*days*h1} horas de trabajo individual.',
       f'El segundo equipo puede aportar {new} × {h2} = {new*h2} horas de trabajo individual por día.',
       f'El cociente es {old*days*h1}/{new*h2} = {d(value)} días.'],
      'Al fijar la tarea, la duración es inversamente proporcional a cada factor de capacidad. La cantidad de personas y las horas por día se multiplican.',suffix=' días')

for i,(price_a,price_b,mean_price,weight) in enumerate([(8,14,10,36),(12,20,15,64),(24,36,29,48),(14,19,17,60),(16,28,25,80)]):
    high=weight*(mean_price-price_a)//(price_b-price_a)
    assert high*(price_b-price_a)==weight*(mean_price-price_a)
    n(2,'Mezclas a precio medio',f'Para una feria se mezclan dos variedades de café de S/ {price_a} y S/ {price_b} por kg. Si {weight} kg de mezcla cuestan en promedio S/ {mean_price} por kg, ¿cuántos kilogramos del café más caro se utilizaron?',
      high,[weight-high,weight//2,high+1,high-2,high+3],
      [f'Con x kg del café de mayor precio, el costo sería {price_b}x + {price_a}({weight} − x).',
       f'El costo conocido es {weight} × {mean_price} = S/ {weight*mean_price}. Agrupa términos para obtener {price_b-price_a}x = {weight*(mean_price-price_a)}.',
       f'Divide por {price_b-price_a}. La cantidad más cara es {high} kg.'],
      f'Los {weight-high} kg restantes son de la variedad económica. El promedio ponderado verifica ({high} × {price_b} + {weight-high} × {price_a})/{weight} = {mean_price}.','p9_1',suffix=' kg')

for i,(aa,bb,cc) in enumerate([(84,126,210),(120,160,200),(144,192,240),(108,144,252),(150,225,375)]):
    g=gcd(aa,bb,cc)
    n(1,'Máximo común divisor',f'Se dispone de {aa} lápices, {bb} cuadernos y {cc} borradores. Se armará el mayor número posible de paquetes idénticos, sin sobrantes y con los tres productos. ¿Cuántos paquetes se obtienen?',
      g,[g//2,g//3,g*2,aa,(aa+bb+cc)//g,g-1,g+1],
      [f'La cantidad de paquetes debe dividir exactamente a {aa}, {bb} y {cc}. Busca el mayor divisor común.',
       f'Primero MCD({aa}, {bb}) = {gcd(aa,bb)}. Luego MCD({gcd(aa,bb)}, {cc}) = {g}.',
       f'Se arman {g} paquetes con {aa//g} lápices, {bb//g} cuadernos y {cc//g} borradores cada uno.'],
      'Se maximiza la cantidad de paquetes, no el tamaño de cada paquete. Un divisor común menor también funcionaría, pero formaría menos paquetes.')

for i,(a,b,c,rest) in enumerate([(6,8,9,2),(5,6,7,3),(4,9,10,3),(9,12,15,7),(8,10,12,5)]):
    l=lcm(a,b,c)
    target=l+rest
    assert [v for v in range(max(a,b,c)+1,target+1) if v%a==v%b==v%c==rest]==[target]
    n(2,'Residuos y mínimo común múltiplo',f'Una caja contiene más de {max(a,b,c)} cuentas. Al agruparlas de {a} en {a}, de {b} en {b} o de {c} en {c}, siempre sobran {rest}. ¿Cuál es la menor cantidad posible?',
      target,[l,l-rest,2*l+rest,target-1,target+1],
      [f'Si retiras las {rest} sobrantes, el resto se divide exactamente en grupos de {a}, {b} o {c}.',
       f'El menor múltiplo común positivo es mcm({a}, {b}, {c}) = {l}. La cantidad original no puede ser solo {rest}.',
       f'Devuelve las cuentas apartadas. El mínimo es {l} + {rest} = {target}.'],
      f'Al quitar {rest}, los cocientes son {l//a}, {l//b} y {l//c}. Esto confirma la condición para los tres tamaños de agrupación.')

for i,(a,b,c) in enumerate([(3,2,1),(4,3,2),(2,4,1),(5,2,3),(3,4,2)]):
    x=2**a*3**b*5**c
    count=(a+1)*(b+1)*(c+1)
    assert sum(x%v==0 for v in range(1,x+1))==count
    n(2,'Cantidad de divisores',f'¿Cuántos divisores enteros positivos tiene {x}, incluidos 1 y el propio número?',
      count,[a*b*c,a+b+c,(a+1)*(b+1)*c,count-1,count+1,count//2],
      [f'Descompón en números primos. {x} = 2{power(a)} × 3{power(b)} × 5{power(c)}.',
       f'Cada divisor toma exponentes entre cero y los indicados. Hay {a+1}, {b+1} y {c+1} posibilidades, respectivamente.',
       f'Las elecciones son independientes. El total es {a+1} × {b+1} × {c+1} = {count}.'],
      'El exponente cero permite omitir un primo en el divisor. Por eso se suma uno a cada exponente antes de multiplicar.')

for i,(a,b) in enumerate([(4,2),(2,3),(5,4),(6,2),(3,5)]):
    x=2**a*3**b
    s1=sum(2**v for v in range(a+1))
    s2=sum(3**v for v in range(b+1))
    ans=s1*s2
    assert sum(v for v in range(1,x+1) if x%v==0)==ans
    n(3,'Suma de divisores',f'Un número se descompone como {x} = 2{power(a)} × 3{power(b)}. ¿Cuál es la suma de todos sus divisores positivos?',
      ans,[s1+s2,(a+1)*(b+1),ans-x,ans-1,ans+1,ans//2],
      ['Cada divisor se obtiene eligiendo una potencia admisible de 2 y otra de 3. Para sumar todos sus productos, aplica la propiedad distributiva.',
       f'Las potencias de 2 suman {" + ".join(str(2**j) for j in range(a+1))} = {s1}. Las de 3 suman {" + ".join(str(3**j) for j in range(b+1))} = {s2}.',
       f'El producto de las dos sumas es {s1} × {s2} = {ans}.'],
      f'Cada término de la expansión es un divisor distinto. Para obtener solo la suma de divisores propios se habría restado {x}, que aquí está incluido.','p11_4')

for i,(base,digs) in enumerate([(3,[1,2,0,1]),(4,[2,1,3,0]),(5,[1,4,2,3]),(6,[3,1,5,2]),(7,[2,3,1,4])]):
    rep=''.join(map(str,digs))
    x=int(rep,base)
    terms=[f'{d}×{base}{power(3-j)}' for j,d in enumerate(digs)]
    n(1,'Numeración posicional',f'El numeral {rep} está escrito en base {base}. ¿Qué cantidad representa en el sistema decimal?',
      x,[int(rep),sum(digs),x+base,x-base,x*base,x-1],
      [f'Cada posición vale una potencia de {base}. Comienza por el exponente 0 en el extremo derecho.',
       f'La expansión es {" + ".join(terms)}.',
       f'Calcula los aportes y súmalos. {" + ".join(str(d*base**(3-j)) for j,d in enumerate(digs))} = {x}.'],
      f'La cifra de la izquierda ocupa la posición con peso {base}³. Leer el numeral directamente en base diez cambiaría el valor posicional.')

for i,(a,b,c,k) in enumerate([(3,1,2,6),(5,3,1,8),(1,4,3,7),(2,3,5,9),(4,2,4,6)]):
    number=a*k*k+b*k+c
    assert max(a,b,c)<k
    n(3,'Base de un numeral',f'El numeral {a}{b}{c}, escrito en una base entera desconocida b, equivale a {number} en decimal. ¿Cuál es b?',
      k,[k+1,k-1,k+2,k+3,k+4],
      [f'Por valor posicional, {a}b² + {b}b + {c} = {number}. Toda base admisible tiene que superar la cifra {max(a,b,c)}.',
       f'Comprueba b = {k}. Se obtiene {a} × {k*k} + {b} × {k} + {c} = {number}.',
       f'Para bases positivas, aumentar b aumenta estrictamente la expresión. Por eso b = {k} es la única solución admisible.'],
      'Las unidades no dependen de la base. Las decenas y centenas convencionales aquí son múltiplos de b y b², respectivamente.','p3_2')

for i,(a,b,c) in enumerate([(3,2,6),(1,1,8),(2,1,3),(7,4,5),(9,3,4)]):
    # La fracción inicial es 1/(a+2) y la segunda es b/c del saldo.
    denom=a+2
    f=Fr(1,denom)
    h=Fr(b,c)
    rem=(1-f)*(1-h)
    value=(i+3)*lcm(rem.denominator,denom)*10
    rest=value*rem
    n(2,'Fracciones sucesivas',f'Una biblioteca de {towns[i]} presta 1/{denom} de sus ejemplares y luego {b}/{c} de los que le quedan. Al final conserva {rest} ejemplares. ¿Cuántos tenía al inicio?',
      value,[int(rest),int(rest)*2,2*value,value+10,value-10,value-20],
      [f'Tras el primer préstamo conserva {fmt(1-f)} del total.',
       f'Tras el segundo conserva {fmt(1-h)} del saldo. La fracción final del total es ({fmt(1-f)}) × ({fmt(1-h)}) = {fmt(rem)}.',
       f'Si esa fracción corresponde a {rest}, el total es {rest} ÷ ({fmt(rem)}) = {value}.'],
      f'El primer préstamo deja {fmt(value*(1-f))} ejemplares y al retirar {b}/{c} de ese saldo se llega a {rest}. La segunda fracción no se aplica al total inicial.')

for i,(a,b) in enumerate([(1,6),(2,7),(4,3),(5,4),(8,1)]):
    x=Fr(9*a+b,90)
    n(2,'Fracción generatriz',f'En el decimal 0,{a}{b}{b}{b}… solo se repite indefinidamente el dígito {b}. ¿Cuál es su fracción irreducible?',
      x,[Fr(10*a+b,99),Fr(10*a+b,100),Fr(a+b,90),Fr(9*a+b,99),Fr(10*a+b,90)],
      [f'Sea x el decimal dado. Entonces 10x = {a},{b}{b}{b}… y 100x = {a}{b},{b}{b}{b}…',
       f'Resta las expresiones para eliminar la cola periódica. Resulta 90x = {10*a+b} − {a} = {9*a+b}.',
       f'Divide entre 90 y reduce por el máximo común divisor. La fracción es {fmt(x)}.'],
      'Multiplicar por 99 corresponde a dos cifras periódicas desde la coma. En este caso existe primero una cifra decimal que no se repite.')

for i,(mean_old,count,addend) in enumerate([(13,8,19),(14,6,20),(15,5,18),(16,7,12),(12,9,17)]):
    new=Fr(mean_old*count+addend,count+1)
    n(1,'Promedio al incorporar un dato',f'El promedio de las {count} primeras prácticas de un curso es {mean_old} puntos. En la práctica siguiente un estudiante obtiene {addend}. Con todas las prácticas de igual peso, ¿cuál es su nuevo promedio exacto?',
      new,[Fr(mean_old+addend,2),mean_old,Fr(mean_old*count+addend,count),addend,new+1,new-1],
      [f'Las {count} notas originales suman {count} × {mean_old} = {mean_old*count}.',
       f'Al agregar {addend} puntos, la suma se convierte en {mean_old*count+addend} y la cantidad de notas sube a {count+1}.',
       f'El nuevo promedio es {mean_old*count+addend}/{count+1} = {fmt(new)}.'],
      'Promediar el promedio anterior con la última nota daría a esa sola nota el mismo peso que a todas las anteriores juntas.','e2_5')

for i,(a,b,c,u,v) in enumerate([(2,3,5,12,16),(2,4,4,15,14),(3,3,4,13,17),(1,3,6,18,12),(2,2,6,17,15)]):
    final=[14,18,15,16,19][i]
    goal=Fr(a*u+b*v+c*final,10)
    assert a+b+c==10 and 0<=final<=20
    n(2,'Media ponderada',f'La nota del curso se compone de un trabajo ({a*10} %), un parcial ({b*10} %) y un examen final ({c*10} %). Si el trabajo vale {u} y el parcial {v}, ¿qué nota hace falta en el final para obtener exactamente {d(goal)} de promedio?',
      final,[final+1,final-1,final-2,final-3,final-4],
      [f'Los dos primeros aportes suman ({a} × {u} + {b} × {v})/10 = {d(Fr(a*u+b*v,10))}.',
       f'Falta aportar {d(Fr(c*final,10))} puntos. Como la nota del examen aporta {c*10} %, se debe cumplir {d(Fr(c,10))}x = {d(Fr(c*final,10))}.',
       f'Divide el aporte pendiente por el peso del final. La nota es {final}.'],
      f'Sustituye la nota en la fórmula. ({a*u} + {b*v} + {c*final})/10 = {d(goal)}. No todos los componentes tienen el mismo peso.','e2_5')

for i,values in enumerate([[14,7,22,12,16,5],[31,18,21,25,17,28,24,32],[3,12,7,15,9,4,1,22],[5,14,12,7,19,13],[8,18,20,16,24,9]]):
    ordered=sorted(values)
    mid=len(values)//2
    a,b=ordered[mid-1:mid+1]
    med=median(values)
    n(1,'Mediana de datos no agrupados',f'Los tiempos en minutos de un grupo para resolver una práctica fueron {seq(values)}. ¿Cuál fue la mediana?',
      med,[a,b,ordered[0],ordered[-1],med+1],
      [f'Ordena los datos de menor a mayor. Resulta {seq(ordered)}.',
       f'Hay un número par de datos. Los centrales ocupan los lugares {mid} y {mid+1}, con valores {a} y {b}.',
       f'Promedia solo esos dos. La mediana es ({a} + {b})/2 = {fmt(med)} minutos.'],
      'El orden de registro puede ser arbitrario. La mediana se define por posiciones en la lista ordenada y admite un valor que no aparezca entre los datos.','e2_5',suffix=' min')

for i,(mu,step) in enumerate([(16,2),(30,3),(22,4),(44,5),(55,6)]):
    values=[mu+j*step for j in [1,-2,2,-1,0]]
    ss=[(v-mu)**2 for v in values]
    var=sum(ss)//5
    assert var==pvariance(values)
    n(2,'Varianza poblacional',f'En una medición se obtuvieron los valores {seq(values)}. Si esos cinco datos son la población completa, ¿cuál es su varianza poblacional?',
      var,[sum(ss)/4,sum(ss),max(values)-min(values),step**2,mu,var+2],
      [f'Calcula la media de los cinco datos. {sum(values)}/5 = {mu}.',
       f'Resta {mu} a cada dato y eleva las diferencias al cuadrado. Obtienes {seq(ss)}, que suman {sum(ss)}.',
       f'Para una población completa se divide entre N = 5. Así, σ² = {sum(ss)}/5 = {var}.'],
      'El divisor N − 1 se usa para la varianza muestral corregida. Aquí el enunciado identifica la población completa de interés.','e2_7')

for i,(r,b,g) in enumerate([(4,6,2),(6,8,4),(5,7,3),(8,6,5),(9,11,4)]):
    total=r+b+g
    chance=Fr(r*(r-1),total*(total-1))
    assert chance==Fr(comb(r,2),comb(total,2))
    n(2,'Extracción sin reemplazo',f'En una bolsa hay {r} bolitas rojas, {b} azules y {g} amarillas. Se extraen dos seguidas al azar, sin devolver la primera. ¿Cuál es la probabilidad de que ambas sean rojas?',
      chance,[Fr(r*r,total*total),Fr(r,total),Fr(r*r,total*(total-1)),Fr(r*(r-1),total**2),Fr(r-1,total-1)],
      [f'La primera extracción tiene probabilidad {r}/{total} de ser roja.',
       f'Si fue roja, quedan {r-1} rojas entre {total-1} bolitas. La segunda probabilidad, condicionada a la primera, es {r-1}/{total-1}.',
       f'Multiplica ambas probabilidades. ({r}/{total}) × ({r-1}/{total-1}) = {fmt(chance)}.'],
      'El segundo denominador disminuye porque se retiró una bolita y el numerador disminuye porque se supone que fue roja.','e3_3')

for i,(steps,bad,total) in enumerate([(3,1,4),(4,1,3),(3,2,5),(4,1,5),(5,1,2)]):
    none=Fr(total-bad,total)**steps
    chance=1-none
    n(2,'Probabilidad por complemento',f'Una ruleta tiene {total} sectores iguales, {"uno de color azul" if bad==1 else "dos de color azul"}. Se realizan {steps} giros independientes. ¿Qué probabilidad hay de caer en azul al menos una vez?',
      chance,[none,Fr(bad,total)**steps,Fr(bad,total),Fr(steps*bad,total)*Fr(total-bad,total)**(steps-1),1-Fr(bad,total)**steps,Fr(1,steps+1)],
      [f'El evento opuesto a obtener azul al menos una vez es no obtener azul en ningún giro.',
       f'La probabilidad de evitar azul en un giro es {total-bad}/{total}. La independencia permite multiplicar, así que en todos es ({total-bad}/{total}){power(steps)} = {fmt(none)}.',
       f'Resta ese valor de 1. El resultado es 1 − {fmt(none)} = {fmt(chance)}.'],
      'La expresión «al menos una vez» incluye dos o más éxitos. Calcular la probabilidad de un único éxito dejaría fuera esos casos.','e3_2 e3_3')

for i,(a,b,c,d1) in enumerate([(12,13,16,9),(18,12,10,20),(15,10,5,20),(24,16,18,22),(14,28,21,7)]):
    ans=Fr(a,a+b)
    total=a+b+c+d1
    n(2,'Probabilidad condicional',f'En un instituto de {towns[i]}, {a+b} estudiantes asisten por la mañana y {c+d1} por la tarde. Aprobaron {a} del turno mañana y {c} del turno tarde. Se elige alguien al azar del turno mañana. ¿Cuál es la probabilidad de que haya aprobado?',
      ans,[Fr(a,a+c),Fr(a,total),Fr(c,c+d1),Fr(a+c,total),Fr(b,a+b),Fr(d1,total),Fr(b,total)],
      [f'La selección se restringe al turno mañana, cuyo tamaño es {a+b}. No se sortea entre los {total} estudiantes.',
       f'De las personas elegibles, {a} aprobaron.',
       f'La fracción de casos favorables en el grupo es {a}/{a+b} = {fmt(ans)}.'],
      'Se condiciona al turno, no al resultado. Partir únicamente del grupo de aprobados respondería a la pregunta inversa.','e3_4')

for i,(sum_,target) in enumerate([(5,1),(6,2),(7,3),(8,2),(9,5)]):
    pairs=[(a,b) for a in range(1,7) for b in range(1,7) if a+b==sum_]
    count=sum(target in p for p in pairs)
    assert count==2
    n(3,'Espacio muestral condicionado',f'Se lanzan dos dados justos e independientes de seis caras numeradas del 1 al 6. Si se sabe que la suma es {sum_}, ¿cuál es la probabilidad de que alguno de los dados muestre {target}?',
      Fr(count,len(pairs)),[Fr(1,len(pairs)),Fr(count,36),Fr(1,6),Fr(len(pairs),36),Fr(1,3),Fr(5,6),Fr(1,4)],
      [f'Con la suma conocida, los pares ordenados posibles son {seq(pairs)}.',
       f'De los {len(pairs)} casos equiprobables, son favorables {seq([p for p in pairs if target in p])}.',
       f'La probabilidad solicitada es {count}/{len(pairs)} = {fmt(Fr(count,len(pairs)))}.'],
      'Se distinguen el primer y el segundo dado. Como la suma ya es conocida, los demás resultados del espacio original dejan de ser posibles.','e3_3')

for i,(cnt,k) in enumerate([(4,2),(5,2),(6,3),(7,3),(8,5)]):
    ans=Fr(comb(cnt,k),2**cnt)
    n(3,'Ensayos de Bernoulli',f'Una moneda equilibrada se lanza {cnt} veces de manera independiente. ¿Cuál es la probabilidad de obtener exactamente {k} caras?',
      ans,[Fr(1,2**k),Fr(1,2**cnt),Fr(k,cnt),Fr(comb(cnt,k-1),2**cnt),Fr(comb(cnt,k+1),2**cnt),Fr(1,2),Fr(k,2**cnt)],
      [f'Los {cnt} lanzamientos generan 2{power(cnt)} = {2**cnt} secuencias igualmente probables.',
       f'Elige las {k} posiciones de las caras entre {cnt}. Hay C({cnt}, {k}) = {comb(cnt,k)} secuencias favorables, porque el resto debe ser sello.',
       f'Divide los casos favorables entre todos los posibles. El resultado es {comb(cnt,k)}/{2**cnt} = {fmt(ans)}.'],
      'No basta considerar una sola secuencia con todas las caras juntas. Se incluyen todos los órdenes en los que aparece el número exacto de caras.','e4_3')

for i,(x,y,need) in enumerate([(5,4,2),(6,5,3),(7,6,2),(8,5,4),(9,7,3)]):
    count=comb(x,need)*comb(y,2)
    n(2,'Comités por grupos',f'En {towns[i]} se forma una comisión sin cargos con {need} representantes de {x} postulantes de ciencias y 2 de {y} postulantes de letras. Los grupos son disjuntos. ¿Cuántas comisiones distintas pueden formarse?',
      count,[comb(x,need)+comb(y,2),comb(x+y,need+2),count*2,count//2,count-need],
      [f'En ciencias, elige {need} personas de {x}. Sin importar el orden se tienen C({x}, {need}) = {comb(x,need)} posibilidades.',
       f'En letras hay C({y}, 2) = {comb(y,2)} parejas posibles.',
       f'Combina cualquier elección del primer grupo con cualquiera del segundo. El producto es {comb(x,need)} × {comb(y,2)} = {count}.'],
      'No se distinguen puestos dentro de la comisión. Elegir personas de la lista completa sin separar grupos incumpliría las cuotas exigidas.','p11_5')

for i,(n0,positions) in enumerate([(7,3),(8,4),(9,3),(6,4),(10,5)]):
    count=prod(range(n0-positions+1,n0+1))
    n(2,'Asignación de cargos',f'{n0} personas están disponibles para cubrir {positions} cargos diferentes de una asociación. Cada persona puede asumir a lo sumo un cargo y todos deben cubrirse. ¿Cuántas asignaciones son posibles?',
      count,[comb(n0,positions),n0**positions,factorial(n0),count//positions,count//2],
      [f'El primer cargo puede ocuparse de {n0} formas. Para el segundo quedan {n0-1} candidatos disponibles.',
       f'Repite el razonamiento hasta el cargo {positions}, para el cual quedan {n0-positions+1} candidatos.',
       f'El producto {" × ".join(str(n0-j) for j in range(positions))} = {count} da todas las asignaciones.'],
      'Ahora cambiar de cargo a dos personas sí produce otra asignación. Una combinación sin orden contaría solamente los grupos seleccionados.','p11_5')

for i,word in enumerate(['CUSCO','ICAICA','TACNA','LIMA','CALLAO']):
    from collections import Counter
    hist=Counter(word)
    total=factorial(len(word))
    repeat=prod(factorial(v) for v in hist.values())
    if repeat==1:continue
    ans=total//repeat
    labels=[f'{c} aparece {t} veces' for c,t in hist.items() if t>1]
    q_options=[total,total//2,total//3,total//4,ans*2,ans//2,ans+1]
    n(2,'Permutación con letras repetidas',f'Considera la cadena de letras {word}. ¿Cuántos arreglos distintos pueden obtenerse usando todas sus letras una sola vez, sin exigir que formen palabras con significado?',
      ans,q_options,
      [f'Si las {len(word)} posiciones se llenaran con letras distinguibles, habría {len(word)}! = {total} formas.',
       f'Las copias de una misma letra son indistinguibles. En esta cadena {", ".join(labels)}. Los intercambios internos multiplican el recuento por {repeat}.',
       f'Divide {total} entre {repeat} para contar solo arreglos diferentes. Se obtienen {ans}.'],
      'El factorial de cada frecuencia corrige las permutaciones internas que dejan la cadena exactamente igual. Las letras distintas no requieren corrección.','p11_5')

for i,(sizes,must,never) in enumerate([(7,2,1),(8,2,2),(9,3,1),(10,2,3),(11,4,1)]):
    free=sizes-must-never
    n(3,'Subconjuntos con restricciones',f'De {sizes} libros diferentes se puede tomar cualquier subconjunto si se incluyen {must} títulos concretos y se excluyen otros {never} títulos señalados. Los dos grupos no se superponen. ¿Cuántas selecciones cumplen las condiciones?',
      2**free,[2**sizes,2**(sizes-must),2**(sizes-never),2**free-1,2**(free+1),2**(free-1)],
      [f'Los {must} libros obligatorios y los {never} prohibidos ya tienen su situación fijada.',
       f'Quedan {sizes} − {must} − {never} = {free} libros sin restricción. Para cada uno se decide entre incluirlo o dejarlo fuera.',
       f'Las decisiones son independientes, así que hay 2{power(free)} = {2**free} subconjuntos posibles.'],
      'No se resta el caso de omitir todos los libros opcionales. Aun en ese caso permanecen los obligatorios y se cumplen las condiciones.','p11_5')

for i,(a,b,c,top) in enumerate([(3,5,7,200),(4,6,9,180),(2,5,8,160),(6,10,15,300),(4,7,12,252)]):
    def count(k):return top//k
    x,y,z=count(a),count(b),count(c)
    xy,xz,yz=[count(lcm(u,v)) for u,v in [(a,b),(a,c),(b,c)]]
    triple=count(lcm(a,b,c))
    ans=x+y+z-xy-xz-yz+triple
    assert ans==sum(any(k%v==0 for v in (a,b,c)) for k in range(1,top+1))
    n(3,'Inclusión y exclusión',f'Entre los enteros del 1 al {top}, ambos inclusive, ¿cuántos son múltiplos de al menos uno de los números {a}, {b} o {c}?',
      ans,[x+y+z,x+y+z-xy-xz-yz,top-ans,ans+1,ans-1,ans+2],
      [f'Al tomar la parte entera de {top} dividida por cada número, los recuentos son {x}, {y} y {z}.',
       f'Las coincidencias de dos conjuntos se cuentan con el mcm de cada par. Hay {xy}, {xz} y {yz}. Los múltiplos comunes a los tres son {triple}.',
       f'Aplica inclusión y exclusión. {x} + {y} + {z} − {xy} − {xz} − {yz} + {triple} = {ans}.'],
      'Un múltiplo de los tres números aparece tres veces en el primer recuento y se elimina tres veces al quitar las parejas. Por eso debe sumarse una vez al final.','e3_5')

for i,(price,prize,won,total) in enumerate([(3,20,1,10),(4,18,1,6),(6,24,2,12),(5,30,1,5),(7,20,3,10)]):
    gain=Fr(prize*won,total)-price
    n(3,'Esperanza matemática',f'Para analizar una rifa benéfica, se sabe que de {total} boletos, {won} reciben un premio de S/ {prize} cada uno y los demás reciben cero. Cada boleto cuesta S/ {price}. Si se elige uno al azar, ¿cuál es su ganancia neta esperada en soles?',
      gain,[gain+price,prize-price,price,0,-price,gain-1],
      [f'La probabilidad de premio es {won}/{total}. Recibir cero tiene probabilidad {total-won}/{total}.',
       f'El valor esperado del premio bruto es {prize} × {won}/{total} + 0 × {total-won}/{total} = {fmt(gain+price)} soles.',
       f'El costo se paga siempre. La expectativa neta es {fmt(gain+price)} − {price} = {fmt(gain)} soles.'],
      'El valor esperado es un promedio teórico. Un participante concreto puede obtener un resultado diferente, y un valor negativo indica pérdida media.','e4_2')
