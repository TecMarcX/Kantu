"""Geometría plana, espacial y analítica."""
from bank import add,num,fmt,Fr,power,sub,signed,coeff
from math import comb,isqrt,pi
from fractions import Fraction
def n(*a,**kw):num('G',*a,**kw)
def q(*a,**kw):add('G',*a,**kw)
def br(x,y):return f'({fmt(x)}; {fmt(y)})'
def root_form(v):
    k=max(j for j in range(1,isqrt(v)+1) if v%(j*j)==0)
    rad=v//(k*k)
    if rad==1:return str(k)
    return (str(k) if k!=1 else '')+f'√{rad}'
def py(triple):
    a,b,c=triple
    assert a*a+b*b==c*c
    return a,b,c
triangles=[(3,4,5),(5,12,13),(8,15,17),(7,24,25),(20,21,29)]
cities=['Huancayo','Sicuani','Chiclayo','Cajamarca','Tarapoto']
for a,b,c in [(2,3,4),(3,4,5),(1,2,3),(2,3,5),(4,5,6)]:
    unit=180//(a+b+c)
    assert unit*(a+b+c)==180
    n(1,'Ángulos interiores de un triángulo',f'Los ángulos interiores de un triángulo están en la razón {a} a {b} a {c}. ¿Cuánto mide el mayor?',
      c*unit,[a*unit,b*unit,180-c*unit,c*unit+unit,c*unit+5],
      [f'Los tres ángulos suman 180°. La razón indicada reúne {a} + {b} + {c} = {a+b+c} partes.',
       f'Cada parte mide 180°/{a+b+c} = {unit}°. El ángulo mayor contiene {c} partes y mide {c*unit}°.'],
      f'Los ángulos son {a*unit}°, {b*unit}° y {c*unit}°. Su suma es 180°, como exige un triángulo plano.',suffix='°')

for a,b in [(4,7),(5,9),(6,11),(8,13),(9,15)]:
    lo=b-a+1
    hi=b+a-1
    n(2,'Desigualdad triangular',f'Dos lados de un triángulo no degenerado miden {a} y {b} cm. Si el tercer lado mide una cantidad entera de centímetros, ¿cuántos valores diferentes puede tomar?',
      hi-lo+1,[a+b,b-a,hi,2*a,2*a+1,2*a-2],
      [f'Por desigualdad triangular, el tercer lado x es mayor que {b} − {a} = {b-a} y menor que {a+b}.',
       f'Los valores enteros admisibles van desde {lo} hasta {hi}, ambos incluidos.',
       f'La cantidad es {hi} − {lo} + 1 = {hi-lo+1}.'],
      'Los extremos de la desigualdad original quedarían sobre una misma recta. Por eso se excluyen antes de contar los enteros.')

for i,triple in enumerate(triangles):
    a,b,c=py(triple)
    n(1,'Teorema de Pitágoras',f'En un parque de {cities[i]}, una ruta rectangular tiene lados de {a} m y {b} m. ¿Cuánto se ahorra al unir dos esquinas opuestas por la diagonal en vez de seguir dos lados?',
      a+b-c,[c,a+b,b-a,a+b+c,a+b-c+1,a+b-c+2],
      [f'La ruta de dos lados mide {a} + {b} = {a+b} m.',
       f'Por Pitágoras, la diagonal mide √({a}² + {b}²) = √{c*c} = {c} m.',
       f'Resta la ruta corta de la larga. El ahorro es {a+b} − {c} = {a+b-c} m.'],
      'La diagonal es la longitud del nuevo recorrido. Para hallar el ahorro hace falta compararla con el recorrido anterior.',suffix=' m')

for a,b,c in map(py,triangles):
    h=Fr(a*b,c)
    n(2,'Altura sobre la hipotenusa',f'Los catetos de un triángulo rectángulo miden {a} y {b} cm. ¿Cuánto mide la altura trazada desde el ángulo recto hasta la hipotenusa, en centímetros?',
      h,[Fr(a*b,2*c),Fr(a*a,c),Fr(b*b,c),c,Fr(a+b,2)],
      [f'La hipotenusa es √({a*a} + {b*b}) = {c} cm.',
       f'El área se puede expresar con los catetos como base y altura, o usando la hipotenusa y su altura h. Entonces {a} × {b}/2 = {c}h/2.',
       f'Elimina el factor común 1/2. Así, h = {a*b}/{c} = {fmt(h)} cm.'],
      'La altura es menor que cualquiera de los catetos porque es la distancia perpendicular al lado opuesto. Esta estimación ayuda a descartar resultados imposibles.')

for a,b,c in map(py,triangles):
    r=Fr(a+b-c,2)
    n(2,'Inradio de un triángulo rectángulo',f'Un triángulo rectángulo tiene catetos de {a} cm y {b} cm. ¿Cuánto mide el radio de su circunferencia inscrita?',
      r,[Fr(c,2),Fr(a+b,2),a+b-c,Fr(a*b,c),r+1],
      [f'Por Pitágoras, la hipotenusa mide {c} cm. El semiperímetro es s = ({a} + {b} + {c})/2 = {fmt(Fr(a+b+c,2))} cm.',
       'Al unir el incentro con los vértices se forman tres triángulos de altura común r. La suma de sus áreas es r por el semiperímetro.',
       f'El área es {a} × {b}/2 = {a*b//2} cm². Por ello r = {a*b//2}/{fmt(Fr(a+b+c,2))} = {fmt(r)} cm.'],
      'El círculo inscrito es tangente a los tres lados. La mitad de la hipotenusa es el circunradio, que corresponde a un círculo diferente.',suffix=' cm')

for a,b,c in map(py,triangles):
    x=2*a
    n(1,'Triángulo isósceles',f'Una pieza triangular isósceles tiene base de {x} cm y lados iguales de {c} cm. ¿Cuánto mide su área?',
      a*b,[x*b,x*c//2,x*c,a*c//2,a*b+b,b*c],
      [f'La altura desde el vértice principal divide la base por la mitad. Cada mitad mide {a} cm.',
       f'Aplica Pitágoras en una mitad. La altura es √({c}² − {a}²) = √{b*b} = {b} cm.',
       f'El área es la mitad del producto de base y altura. Así, {x} × {b}/2 = {a*b} cm².'],
      'Los lados iguales son oblicuos. Usarlos como altura con la base completa no da el área, pues la altura debe ser perpendicular.',suffix=' cm²')

for a,b,c in [(6,9,10),(8,12,15),(10,15,20),(9,12,14),(12,16,21)]:
    assert abs(a-b)<c<a+b
    x=Fr(c*a,a+b)
    n(2,'Bisectriz interior',f'En el triángulo ABC se sabe que AB = {a}, AC = {b} y BC = {c}. La bisectriz interior de A corta BC en D. ¿Cuánto mide BD?',
      x,[c-x,Fr(c,2),Fr(a*b,c),Fr(c*a,b),x+1,x-1],
      [f'La bisectriz interior divide el lado opuesto en la misma razón que los lados adyacentes. Por ello BD/DC = {a}/{b}.',
       f'Como BD + DC = {c}, el segmento BD corresponde a {a} de un total de {a+b} partes.',
       f'Calcula BD = {c} × {a}/{a+b} = {fmt(x)}.'],
      f'El otro segmento mide {fmt(c-x)}. El segmento cercano a B debe ser menor, pues AB es más corto que AC.')

for i,(pole,small,large) in enumerate([(2,3,21),(3,2,14),(4,5,25),(5,4,20),(6,5,30)]):
    result=Fr(pole*large,small)
    n(1,'Semejanza por sombras',f'En {cities[i]}, una vara vertical de {pole} m proyecta una sombra de {small} m. En el mismo instante, una torre vertical proyecta una de {large} m sobre el mismo terreno horizontal. ¿Cuánto mide la torre?',
      result,[Fr(large*small,pole),large,large+pole,result+small,result-1,result+1],
      ['La luz del Sol se aproxima mediante rayos paralelos. Los dos triángulos tienen un ángulo recto y el mismo ángulo de inclinación solar.',
       f'La semejanza conserva la razón altura/sombra. Para la torre se cumple h/{large} = {pole}/{small}.',
       f'Al multiplicar por {large} resulta h = {large} × {pole}/{small} = {fmt(result)} m.'],
      'Comparar sombras solo es válido si se conserva la dirección de la luz y se mide en terrenos con la inclinación prevista. Aquí ambas condiciones se cumplen.',suffix=' m')

for a,b,k in [(2,3,8),(3,5,6),(4,7,4),(5,6,3),(3,8,5)]:
    n(2,'Semejanza de áreas',f'Los lados correspondientes de dos triángulos semejantes están en razón {a} a {b}. El menor tiene área {k*a*a} cm². ¿Cuál es el área del mayor?',
      k*b*b,[k*a*b,k*a*a,k*b*b*2,k*(b-a)**2,k*b*b+k,k*b*b-1],
      [f'Para pasar del triángulo menor al mayor, cada longitud se multiplica por {b}/{a}.',
       f'La base y la altura reciben ese factor. Por tanto, el área se multiplica por ({b}/{a})².',
       f'Calcula {k*a*a} × {b*b}/{a*a} = {k*b*b} cm².'],
      'El perímetro cambia como una longitud. El área cambia con el cuadrado de la escala, porque intervienen dos dimensiones.',suffix=' cm²')

for a,b in [(7,13),(9,17),(11,21),(15,24),(14,26)]:
    q(1,'Trapecio y segmento medio',f'Las bases paralelas de un trapecio miden {a} y {b} cm. ¿Cuánto mide el segmento que une los puntos medios de sus lados no paralelos?',
      [fmt(Fr(a+b,2))+' cm',str(a+b)+' cm',str(b-a)+' cm',fmt(Fr(b-a,2))+' cm',str(a)+' cm'],
      ['El segmento que une los puntos medios de los lados no paralelos es paralelo a las dos bases. Su longitud es la media de sus longitudes.',
       f'Suma las bases y divide el total por dos. Se obtiene ({a} + {b})/2 = {fmt(Fr(a+b,2))} cm.'],
      'El segmento medio tiene una longitud comprendida entre las dos bases. No hace falta conocer la altura ni los ángulos del trapecio.')

for a,b,h in [(6,14,8),(9,15,10),(12,18,6),(7,17,12),(10,22,9)]:
    x=(a+b)*h//2
    n(2,'Área del trapecio',f'Un terreno trapezoidal tiene bases paralelas de {a} y {b} m. Si su área es de {x} m², ¿cuál es la distancia perpendicular entre las bases?',
      h,[h//2 if h%2==0 else Fr(h,2),h*2,Fr(x,b),Fr(x,a),h+1,h+2],
      [f'La distancia entre las bases es la altura h. Para el trapecio se cumple A = ({a} + {b})h/2.',
       f'Reemplaza A por {x}. Así, {x} = {(a+b)//2}h.',
       f'Divide el área entre la semisuma de las bases. El resultado es h = {x}/{(a+b)//2} = {h} m.'],
      'Multiplicar el trapecio por dos formando un paralelogramo explica por qué se suma la longitud de ambas bases y luego se divide por dos.',suffix=' m')

for a,b,c in map(py,triangles):
    n(2,'Rombo y diagonales',f'Un rombo tiene perímetro {4*c} cm y una diagonal de {2*a} cm. ¿Qué valor tiene su área?',
      2*a*b,[a*b,4*a*b,2*a*c,2*b*c,c*c,2*a*b+1],
      [f'Cada lado mide {4*c}/4 = {c} cm. Las diagonales se cortan perpendicularmente en sus puntos medios.',
       f'La mitad de la diagonal conocida mide {a}. La otra semidiagonal vale √({c*c} − {a*a}) = {b}.',
       f'Las diagonales completas miden {2*a} y {2*b}. Luego A = {2*a} × {2*b}/2 = {2*a*b} cm².'],
      'Se usa media diagonal para formar el triángulo rectángulo y la diagonal completa para calcular el área. Confundir estas dos etapas divide indebidamente el resultado.',suffix=' cm²')

for k in [5,6,8,9,12]:
    diag=k*(k-3)//2
    n(1,'Diagonales de un polígono',f'Un polígono convexo tiene {k} vértices. ¿Cuántas diagonales distintas se pueden trazar?',
      diag,[k*(k-3),k-3,comb(k,2),diag+1,diag-1,diag+2],
      [f'Desde un vértice se excluyen ese mismo punto y sus dos vecinos. Quedan {k} − 3 = {k-3} diagonales.',
       f'Los {k} vértices aportan {k*(k-3)} trazos si se cuentan por origen.',
       f'Cada diagonal se trazó desde ambos extremos. El total sin repeticiones es {k*(k-3)}/2 = {diag}.'],
      f'Otra forma consiste en elegir dos vértices y quitar los {k} lados. Así se obtiene {comb(k,2)} − {k} = {diag}.','p11_5 es_geo2')

for k in [6,8,10,12,15]:
    ext=360//k
    angle=180-ext
    n(2,'Ángulos de un polígono regular',f'Cada ángulo interior de un polígono regular convexo mide {angle}°. ¿Cuántos lados tiene?',
      k,[k-2,k+2,k*2,k-1,k+1],
      [f'El ángulo exterior suplementario mide 180° − {angle}° = {ext}°.',
       'Al recorrer el contorno de un polígono convexo se completa un giro de 360°. En uno regular todos los giros exteriores son iguales.',
       f'Divide el giro total entre el exterior. Resultan 360°/{ext}° = {k} lados.'],
      f'Verificación mediante la suma de ángulos interiores. {k} × {angle}° coincide con ({k} − 2) × 180°.')

for k in (2,3,4,5,7):
    side=2*k
    n(2,'Hexágono regular',f'Un hexágono regular tiene lado {side} cm. Su área se expresa como a√3 cm². ¿Cuál es a?',
      6*k*k,[k*k,3*k*k,12*k*k,6*k,24*k*k,6*k*k+1],
      [f'Une el centro con todos los vértices. El hexágono queda dividido en seis triángulos equiláteros de lado {side} cm.',
       f'El área de cada triángulo es ({side}²/4)√3 = {k*k}√3 cm².',
       f'El área total es 6 × {k*k}√3 = {6*k*k}√3 cm². Así, el coeficiente a es {6*k*k}.'],
      'Los seis triángulos son equiláteros porque cada ángulo central mide 60° y sus dos radios son iguales.')

for a,b,c in map(py,triangles):
    n(2,'Cuerdas de una circunferencia',f'Una cuerda está a {a} cm del centro de una circunferencia de radio {c} cm. ¿Cuánto mide la cuerda?',
      b*2,[b,c*2,c-a,2*(c-a),a+b,c+b],
      ['Traza la perpendicular desde el centro hasta la cuerda. Por simetría, esta perpendicular la divide en dos segmentos iguales.',
       f'Un radio, la distancia al centro y la media cuerda forman un triángulo rectángulo. La media cuerda mide √({c}² − {a}²) = {b} cm.',
       f'Duplica esa medida para obtener la cuerda completa, 2 × {b} = {2*b} cm.'],
      f'La cuerda debe medir menos que el diámetro de {2*c} cm porque no pasa por el centro. La respuesta satisface esa condición.',suffix=' cm')

for a,b,c in map(py,triangles):
    n(1,'Tangente y radio',f'Desde un punto P situado a {c} cm del centro O se traza una tangente a una circunferencia de radio {a} cm. Si T es el punto de tangencia, ¿cuánto mide PT?',
      b,[c-a,c+a,a,2*c,b+1,b+2],
      ['El radio OT es perpendicular a la tangente PT. El triángulo OTP es rectángulo en T.',
       f'La hipotenusa es OP = {c} cm. Aplica PT² = OP² − OT² = {c*c} − {a*a} = {b*b}.',
       f'Toma la raíz positiva de la longitud al cuadrado. Se obtiene PT = {b} cm.'],
      'Restar directamente la longitud del radio a la distancia al centro da la mínima separación entre P y la circunferencia. No da la tangente.',suffix=' cm')

for outer,all_,tang in [(4,9,6),(5,20,10),(8,18,12),(9,25,15),(12,27,18)]:
    assert outer*all_==tang*tang
    n(3,'Potencia de un punto',f'Desde P se traza una tangente PT de {tang} cm y una secante que corta una circunferencia primero en A y después en B. Si PA = {outer} cm, ¿cuánto mide AB?',
      all_-outer,[all_,tang,outer,tang+outer,tang-outer,all_+outer,all_-outer+1],
      ['Por el teorema de la tangente y la secante, PT² = PA × PB. Se usa la secante completa PB desde el punto exterior.',
       f'Despeja PB = {tang}²/{outer} = {all_} cm.',
       f'El orden P, A, B indica que AB = PB − PA = {all_} − {outer} = {all_-outer} cm.'],
      f'Al recomponer la longitud se cumple {outer} × ({outer} + {all_-outer}) = {tang*tang}. La longitud exterior y la interior no deben intercambiarse.',suffix=' cm')

for a,b,c in [(3,12,4),(4,15,5),(6,14,7),(8,10,16),(9,16,6)]:
    d=a*b//c
    assert a*b==c*d
    n(2,'Intersección de cuerdas',f'Dos cuerdas AB y CD de una misma circunferencia se cortan en un punto interior P. Si PA = {a}, PB = {b} y PC = {c}, halla PD.',
      d,[a+b-c,a*b,a+b,a+c,b+c,d+1],
      ['Los triángulos que forman las cuerdas dentro de la circunferencia permiten obtener la relación PA × PB = PC × PD por semejanza.',
       f'Sustituye las longitudes conocidas. {a} × {b} = {c} × PD.',
       f'Divide el producto de la primera cuerda por PC. PD = {a*b}/{c} = {d}.'],
      'Los segmentos se multiplican en pares que pertenecen a la misma cuerda. La propiedad no exige que las cuerdas completas midan lo mismo.')

for r,alpha in [(6,120),(9,80),(12,45),(15,72),(18,40)]:
    coeffa=Fr(r*r*alpha,360)
    n(1,'Área de un sector circular',f'Un sector circular de radio {r} cm abarca un ángulo central de {alpha}°. Su área es kπ cm². ¿Cuánto vale k?',
      coeffa,[r*r,2*coeffa,Fr(2*r*alpha,360),coeffa/2,coeffa+1],
      [f'El sector ocupa {alpha}/360 = {fmt(Fr(alpha,360))} de una vuelta completa.',
       f'El área total del círculo es π × {r}² = {r*r}π cm².',
       f'Multiplica por la fracción angular. El área es {fmt(coeffa)}π cm² y el valor pedido es {fmt(coeffa)}.'],
      'La fórmula usa el cuadrado del radio porque se mide superficie. La longitud de arco, en cambio, parte de 2πr.','p5_1 es_geo2')

for a,b in [(24,56),(36,74),(48,68),(42,94),(66,78)]:
    n(2,'Ángulo inscrito',f'En una circunferencia, el arco de A a C que no contiene a B se divide en dos arcos de {a}° y {b}°. ¿Cuánto mide el ángulo inscrito ABC?',
      (a+b)//2,[a+b,(b-a)//2,180-(a+b)//2,a//2,b//2,(a+b)//2+1],
      [f'El arco interceptado por los lados BA y BC no contiene al vértice B. Su medida es {a}° + {b}° = {a+b}°.',
       f'Un ángulo inscrito mide la mitad del arco que intercepta. Por tanto, ABC mide {a+b}°/2 = {(a+b)//2}°.'],
      'El ángulo con vértice en el centro sí mediría lo mismo que el arco. La ubicación del vértice en la circunferencia obliga a aplicar el factor 1/2.',suffix='°')

for u,v in [(3,5),(4,7),(5,8),(7,12),(8,13)]:
    n(2,'Corona circular',f'Un jardín circular de radio {u} m está rodeado por un sendero de ancho uniforme {v-u} m. Si el área del sendero es kπ m², ¿cuál es k?',
      v*v-u*u,[(v-u)**2,v*v,u*u,2*(v-u),v*v+u*u,2*u*v],
      [f'El radio exterior incluye el ancho del sendero. Mide {u} + {v-u} = {v} m.',
       f'Resta el área del jardín del área exterior. La diferencia es π({v}² − {u}²).',
       f'El coeficiente de π es {v*v} − {u*u} = {v*v-u*u}.'],
      'La superficie del sendero es una diferencia de áreas. Elevar al cuadrado la diferencia de radios daría el área de otro círculo.')

for a,b,c in [(2,3,6),(3,4,12),(4,12,18),(8,9,12),(6,6,7)]:
    s=a*a+b*b+c*c
    root=root_form(s)
    q(2,'Diagonal de un prisma rectangular',f'Una caja rectangular tiene dimensiones internas de {a}, {b} y {c} cm. ¿Cuál es la máxima distancia en línea recta entre dos de sus vértices?',
      [root+' cm',root_form(a*a+b*b)+' cm',root_form(b*b+c*c)+' cm',str(a+b+c)+' cm',str(a*b*c)+' cm'],
      [f'En la base rectangular, el cuadrado de la diagonal es {a}² + {b}² = {a*a+b*b}.',
       f'La altura es perpendicular a la base. Una segunda aplicación de Pitágoras da D² = {a*a+b*b} + {c}² = {s}.',
       f'Extrae la raíz positiva y simplifica. La diagonal espacial mide {root} cm.'],
      'Una diagonal de una cara usa solo dos dimensiones. Para alcanzar el vértice opuesto de la caja se añade el cuadrado de la tercera longitud.')

for a in [3,4,5,7,9]:
    n(2,'Cubo y superficie total',f'El área total de las seis caras de un cubo es {6*a*a} cm². ¿Cuánto mide su volumen?',
      a**3,[a*a,6*a*a,a*3,a**3*6,a**3+a,a**3-1],
      [f'Cada cara cuadrada mide {6*a*a}/6 = {a*a} cm².',
       f'El lado del cuadrado, que es la arista del cubo, mide √{a*a} = {a} cm.',
       f'El volumen es la tercera potencia de la arista. V = {a}³ = {a**3} cm³.'],
      'Antes de elevar al cubo se recupera una longitud. La superficie total se mide en centímetros cuadrados y el volumen, en centímetros cúbicos.',suffix=' cm³')

for r,h in [(3,8),(4,9),(5,12),(6,10),(7,15)]:
    n(1,'Capacidad de un cilindro',f'Un recipiente cilíndrico de diámetro interior {2*r} cm y altura útil {h} cm se llena por completo. El volumen de agua es kπ cm³. ¿Cuánto vale k?',
      r*r*h,[2*r*h,4*r*r*h,r*r,h*r,r*r*h//2],
      [f'El radio es la mitad del diámetro. Su medida es {2*r}/2 = {r} cm.',
       f'La base tiene área π × {r}² = {r*r}π cm². Multiplica por la altura {h} cm.',
       f'El volumen es {r*r*h}π cm³. El coeficiente pedido es {r*r*h}.'],
      'Tomar el diámetro como radio multiplicaría por cuatro el volumen, ya que el radio aparece elevado al cuadrado.')

for r,h in [(2,9),(3,12),(4,15),(5,18),(6,21)]:
    volume=r*r*h//3
    n(2,'Volumen del cono',f'Un cono circular recto tiene radio de base {r} cm y volumen {volume}π cm³. ¿Qué altura tiene?',
      h,[h//3,3*h,h+r,h-r,2*h,h+1],
      [f'Usa el volumen del cono, V = πr²h/3. Al sustituir, {volume}π = {r*r}πh/3.',
       f'Cancela el factor π en ambos miembros y multiplica por 3. Queda {3*volume} = {r*r}h.',
       f'Divide entre {r*r}. La altura del cono es {h} cm.'],
      'La altura es perpendicular al plano de la base. No debe confundirse con la generatriz inclinada de la superficie lateral.',suffix=' cm')

for r,b,g in map(py,triangles):
    n(3,'Superficie lateral de un cono',f'Un cono circular recto tiene radio {r} cm y altura {b} cm. Para cubrir solo su superficie lateral se requieren kπ cm² sin desperdicio. ¿Cuál es k?',
      r*g,[r*b,r*(r+g),2*r*g,r*r,g*b,r*g+1],
      [f'La generatriz forma un triángulo rectángulo con radio y altura. Mide √({r}² + {b}²) = {g} cm.',
       'Al desplegar la superficie lateral aparece un sector de radio igual a la generatriz y arco igual a la circunferencia de la base.',
       f'Su área es πrg = π × {r} × {g} = {r*g}π cm². Por tanto, k = {r*g}.'],
      'El área lateral excluye la base. Para hallar la superficie total haría falta sumar el área del círculo inferior.')

for r in [2,3,4,5,6]:
    n(2,'Volumen de una esfera',f'La superficie de una esfera mide {4*r*r}π cm². Si su volumen se expresa como kπ cm³, determina k.',
      Fr(4*r**3,3),[r**3,4*r*r,Fr(r**3,3),4*r**3,Fr(8*r**3,3),2*r*r],
      [f'La superficie de una esfera es 4πr². Al comparar con {4*r*r}π, resulta r² = {r*r}.',
       f'Como el radio es positivo, r = {r} cm.',
       f'Sustituye en V = 4πr³/3. El coeficiente buscado es 4 × {r**3}/3 = {fmt(Fr(4*r**3,3))}.'],
      'El área permite recuperar el radio por una raíz cuadrada. La fórmula de volumen utiliza después su cubo y el factor 4/3.')

for i,(a,b,c) in enumerate(map(py,triangles)):
    x0,y0=[(-2,3),(4,-8),(-6,-9),(9,7),(-16,4)][i]
    x1,y1=x0+a,y0+b
    n(1,'Distancia entre dos puntos',f'En el plano cartesiano se marcan A{br(x0,y0)} y B{br(x1,y1)}. ¿Cuál es la distancia euclidiana entre esos puntos?',
      c,[a+b,a,b,a*a+b*b,b-a,c+1],
      [f'La diferencia horizontal es {fmt(x1)} − ({fmt(x0)}) = {a}. La diferencia vertical es {fmt(y1)} − ({fmt(y0)}) = {b}.',
       f'Esas dos diferencias forman los catetos de un triángulo rectángulo. La distancia es √({a*a} + {b*b}) = {c}.'],
      'Sumar las diferencias absolutas mide el recorrido siguiendo dos ejes perpendiculares. La distancia euclidiana es la longitud del segmento recto.')

for i,(x,y,m,n0) in enumerate([(2,-1,4,5),(-3,2,1,6),(-4,7,2,5),(7,3,4,1),(9,-5,5,2)]):
    a,b=2*m-x,2*n0-y
    q(2,'Punto medio de un segmento',f'El punto medio de AB es M{br(m,n0)}. Si A{br(x,y)}, ¿cuáles son las coordenadas de B?',
      [br(a,b),br(m-x,n0-y),br(2*m+x,2*n0+y),br(a,-b),br(a+1,b-1)],
      [f'La primera coordenada del punto medio es la media de las abscisas. Así, x de B = 2 × {m} − ({fmt(x)}) = {fmt(a)}.',
       f'Usa la misma fórmula para las ordenadas. La segunda coordenada es 2 × {n0} − ({fmt(y)}) = {fmt(b)}.',
       f'El extremo B es {br(a,b)}. La media de cada par de coordenadas devuelve M{br(m,n0)}.'],
      'El punto medio está a igual desplazamiento de ambos extremos. Restar las coordenadas de A a las de M solo da el vector de medio segmento.')

for i,(a,b) in enumerate([(2,3),(3,5),(4,7),(5,6),(7,9)]):
    x0=i-2;y0=i+3
    n(2,'Rectas perpendiculares',f'Una recta pasa por los puntos {br(x0,y0)} y {br(x0+a,y0+b)}. ¿Cuál es la pendiente de una recta perpendicular a ella?',
      Fr(-a,b),[Fr(b,a),Fr(a,b),Fr(-b,a),b-a,a+b],
      [f'La pendiente de la primera recta es el cambio vertical dividido por el horizontal, m = {b}/{a}.',
       'Para dos rectas perpendiculares de pendientes definidas y no nulas, el producto de las pendientes es −1.',
       f'Despeja la segunda pendiente. Debe ser −1/({b}/{a}) = {fmt(Fr(-a,b))}.'],
      'Para formar la pendiente perpendicular hay que intercambiar numerador y denominador y cambiar el signo. Aplicar solo una transformación da una inclinación distinta.','p2_1')

for a,b,c in [(2,3,5),(3,4,7),(4,5,8),(5,6,9),(6,7,10)]:
    d=a*a+b*b-c*c
    q(3,'Ecuación de la circunferencia',f'La curva x² + y² − {2*a}x + {2*b}y{signed(d)} = 0 es una circunferencia. ¿Cuál es su centro y su radio?',
      [f'Centro {br(a,-b)}, radio {c}',f'Centro {br(-a,b)}, radio {c}',f'Centro {br(a,b)}, radio {c}',f'Centro {br(a,-b)}, radio {c*c}',f'Centro {br(2*a,-2*b)}, radio {c}'],
      [f'Completa cuadrados. El grupo x² − {2*a}x se transforma en (x − {a})² − {a*a} y el grupo de y en (y + {b})² − {b*b}.',
       f'Trasladando constantes queda (x − {a})² + (y + {b})² = {c*c}.',
       f'En la forma (x − h)² + (y − k)² = r² se lee el centro {br(a,-b)} y el radio {c}.'],
      'El signo de cada coordenada se deduce al comparar con la resta estándar. El número del lado derecho representa el cuadrado del radio.')

for a,b,c in map(py,triangles):
    n(3,'Focos de una elipse',f'La elipse está dada por x²/{c*c} + y²/{a*a} = 1. ¿Qué distancia separa sus focos?',
      2*b,[b,2*c,2*a,c-a,c+a,b+2],
      [f'El mayor denominador es {c*c}. Por tanto, el semieje mayor mide {c} y el menor mide {a}.',
       f'La distancia del centro a cada foco es √({c*c} − {a*a}) = {b}.',
       f'Los focos están a ambos lados del centro. La distancia entre ellos es 2 × {b} = {2*b}.'],
      'La resta de los cuadrados de los semiejes permite hallar la distancia focal desde el centro. Para medir de foco a foco se duplica esa longitud.','p10_1')

for p in [2,3,4,5,7]:
    q(2,'Foco de una parábola',f'¿Cuál es el foco de la parábola y² = {4*p}x?',
      [br(p,0),br(-p,0),br(0,p),br(0,-p),br(4*p,0)],
      [f'Compara con la forma estándar y² = 4px. Así, 4p = {4*p}, de donde p = {p}.',
       f'Como se eleva y al cuadrado y p es positivo, el eje es horizontal y la abertura apunta hacia la derecha.',
       f'El vértice está en el origen y el foco se ubica a {p} unidades sobre el eje x positivo. Es el punto {br(p,0)}.'],
      f'La directriz es x = −{p}. El vértice está a la misma distancia del foco que de esa recta, como exige la definición.','p10_3')
