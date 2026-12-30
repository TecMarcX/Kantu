"""Razones, identidades, ecuaciones trigonométricas y triángulos oblicuángulos."""
from bank import add,num,fmt,Fr,power,sub,signed,coeff
from math import gcd,pi,cos,sin,radians,isclose
def n(*a,**kw):num('T',*a,**kw)
def q(*a,**kw):add('T',*a,**kw)
def pair(x,y):return f'({fmt(x)}; {fmt(y)})'
triples=[(3,4,5),(5,12,13),(8,15,17),(7,24,25),(20,21,29)]
def pi_text(x):
    v=Fr(x)
    return ('' if v.numerator==1 else str(v.numerator))+'π'+('' if v.denominator==1 else '/'+str(v.denominator))

for angle in [30,45,120,150,225]:
    r=Fr(angle,180)
    q(1,'Grados y radianes',f'¿Cuál es la medida equivalente en radianes de un ángulo de {angle}°?',
      [pi_text(v) for v in [r,r*2,r/2,Fr(180,angle),r+1]],
      ['Una media vuelta mide a la vez 180° y π radianes. Por ello el factor de conversión de grados a radianes es π/180°.',
       f'Al multiplicar se obtiene {angle}π/180. Cancela el máximo común divisor de {angle} y 180, que es {gcd(angle,180)}.',
       f'La medida simplificada es {pi_text(r)} radianes.'],
      'Para volver a grados se multiplica el resultado por 180°/π. La operación inversa permite comprobar la conversión.','p5_1')

for r,angle in [(6,120),(9,80),(12,150),(15,48),(18,70)]:
    arc=Fr(r*angle,180)
    n(2,'Longitud de arco',f'En una circunferencia de radio {r} cm se considera un arco de {angle}°. Si su longitud es kπ cm, ¿cuánto vale k?',
      arc,[2*arc,arc/2,r,Fr(r*r*angle,360),arc+1,arc+2],
      [f'Pasa el ángulo central a radianes. {angle}° equivale a {pi_text(Fr(angle,180))}.',
       f'La longitud de arco es radio por ángulo en radianes. Resulta {r} × {pi_text(Fr(angle,180))} = {pi_text(arc)} cm.',
       f'El coeficiente de π es {fmt(arc)}.'],
      'Multiplicar el radio por un número expresado en grados sin convertirlo antes altera la longitud. También se puede usar la fracción correspondiente de 2πr.','p5_1')

for a,b,c in triples:
    assert a*a+b*b==c*c
    n(1,'Razones en un triángulo rectángulo',f'Para un ángulo agudo θ se cumple sen θ = {a}/{c}. ¿Cuál es el valor de tan θ?',
      Fr(a,b),[Fr(b,a),Fr(b,c),Fr(a,c),Fr(c,b),Fr(c,a)],
      [f'Representa un triángulo rectángulo con hipotenusa {c} y cateto opuesto a θ de longitud {a}.',
       f'El cateto adyacente mide √({c*c} − {a*a}) = {b}.',
       f'Divide el cateto opuesto por el adyacente. Así, tan θ = {a}/{b}.'],
      'Todas las razones son positivas para un ángulo agudo. Intercambiar los catetos daría la cotangente.','p5_4')

for a,b,c in triples:
    n(2,'Signos por cuadrantes',f'Si cos θ = −{a}/{c} y 90° < θ < 180°, ¿cuál es el valor de sen θ?',
      Fr(b,c),[Fr(-b,c),Fr(a,c),Fr(-a,c),Fr(b,a),Fr(c,b)],
      [f'Por la identidad fundamental, sen² θ = 1 − cos² θ = 1 − {a*a}/{c*c} = {b*b}/{c*c}.',
       f'Tomar la raíz deja en principio dos posibilidades, {b}/{c} y −{b}/{c}.',
       f'El ángulo se encuentra en el segundo cuadrante, donde la ordenada del círculo unitario es positiva. Por ello sen θ = {b}/{c}.'],
      'El signo negativo del coseno indica una abscisa negativa. No obliga al seno a ser negativo, ya que corresponde a otra coordenada.','p5_2')

for a,b,c in triples:
    n(2,'Identidades recíprocas',f'Para un ángulo agudo α se cumple cot α = {b}/{a}. ¿Cuál es el valor de csc α?',
      Fr(c,a),[Fr(a,c),Fr(c,b),Fr(b,c),Fr(a,b),Fr(b,a)],
      [f'La cotangente es adyacente entre opuesto. Usa un triángulo con esos catetos de longitudes {b} y {a}.',
       f'La hipotenusa mide √({b*b} + {a*a}) = {c}.',
       f'La cosecante es el recíproco del seno. Así, csc α = {c}/{a}.'],
      'Otra comprobación usa csc² α = 1 + cot² α. Se toma la raíz positiva por tratarse de un ángulo agudo.','p5_3')

for a,b,c in triples:
    n(2,'Seno del ángulo doble',f'Si α es agudo y tan α = {a}/{b}, calcula sen(2α).',
      Fr(2*a*b,c*c),[Fr(b*b-a*a,c*c),Fr(a*b,c*c),Fr(a,c),Fr(b,c),Fr(2*a*b,b*b-a*a)],
      [f'La tangente fija la razón de los catetos. Un triángulo posible tiene catetos {a}, {b} e hipotenusa {c}.',
       f'Obtén sen α = {a}/{c} y cos α = {b}/{c}.',
       f'Aplica sen(2α) = 2 sen α cos α. El resultado es 2 × {a}/{c} × {b}/{c} = {fmt(Fr(2*a*b,c*c))}.'],
      'El seno del ángulo doble no es el doble del seno original. El factor cos α ajusta la expresión para conservar el intervalo de valores entre −1 y 1.','p7_3')

for a,b,c in triples:
    n(2,'Coseno del ángulo doble',f'Dado que sen β = {b}/{c}, ¿cuál es el valor de cos(2β)?',
      Fr(a*a-b*b,c*c),[Fr(b*b-a*a,c*c),Fr(2*a*b,c*c),Fr(a,c),Fr(-a,c),Fr(-b,c)],
      [f'Usa cos(2β) = 1 − 2 sen² β. Esta identidad no requiere saber el cuadrante de β.',
       f'El cuadrado del seno es {b*b}/{c*c}. Sustituye para obtener 1 − {2*b*b}/{c*c}.',
       f'Reduce a una sola fracción. El resultado es {fmt(Fr(a*a-b*b,c*c))}.'],
      'Aunque el ángulo original no sea único, su seno determina el coseno del doble. El signo negativo es posible porque el doble puede tener coseno negativo.','p7_3')

for ratio in [2,3,4,5,7]:
    result=Fr(2*ratio,1-ratio**2)
    n(3,'Tangente del ángulo doble',f'Se sabe que tan x = {ratio}. Calcula tan(2x).',
      result,[-result,Fr(2*ratio,1+ratio**2),2*ratio,result/2,Fr(1,ratio)],
      ['Escribe tan(2x) como tan(x + x). La fórmula de suma da 2 tan x/(1 − tan² x).',
       f'El denominador vale 1 − {ratio**2} = {fmt(1-ratio**2)}, distinto de cero. El numerador vale {2*ratio}.',
       f'La razón buscada es {2*ratio}/({fmt(1-ratio**2)}) = {fmt(result)}.'],
      'El signo menos en el denominador de la tangente de una suma es esencial. Como tan² x es mayor que uno, la respuesta debe ser negativa.','p7_3')

for a,b,c in triples:
    n(3,'Tangente del ángulo mitad',f'El ángulo θ es agudo y cos θ = {a}/{c}. Halla tan(θ/2).',
      Fr(b,c+a),[Fr(b,c-a),Fr(b,c),Fr(b,a),Fr(a,b),Fr(a,c)],
      [f'Por ser θ agudo, sen θ es la raíz positiva de 1 − cos² θ. Resulta sen θ = {b}/{c}.',
       'La identidad tan(θ/2) = sen θ/(1 + cos θ) evita escoger el signo de una raíz adicional.',
       f'Sustituye ({b}/{c})/(1 + {a}/{c}) = {b}/{c+a} = {fmt(Fr(b,c+a))}.'],
      'La mitad de un ángulo agudo está entre 0° y 45°. Su tangente debe ser positiva y menor que uno, una comprobación útil del resultado.','p7_3')

for a,b,c,d in [(2,3,10,15),(3,2,12,18),(4,5,5,4),(1,4,10,5),(2,5,8,5)]:
    val=Fr(90-c-d,a+b)
    assert a*val+c>0 and b*val+d>0
    n(2,'Ángulos complementarios',f'Se cumple sen({coeff(a)} + {c}°) = cos({coeff(b)} + {d}°) y los dos ángulos entre paréntesis son agudos. ¿Cuánto vale x en grados?',
      val,[Fr(90+c+d,a+b),Fr(90-c+d,a+b),Fr(180-c-d,a+b),Fr(90,a+b),val+1],
      ['El coseno de un ángulo agudo es el seno de su complemento. Dentro del primer cuadrante, dos senos iguales corresponden al mismo ángulo.',
       f'Los dos argumentos deben sumar 90°. Por ello {a+b}x + {c+d}° = 90°.',
       f'Despeja x = {90-c-d}°/{a+b} = {fmt(val)}°.'],
      'Si los argumentos pudieran estar en otros cuadrantes, la igualdad podría tener más soluciones. El carácter agudo de ambos permite usar la complementariedad.','p5_4')

for k in [2,3,4,5,6]:
    n(2,'Periodo de una función trigonométrica',f'¿Cuál es el menor periodo positivo, en grados, de f(x) = 3 sen({k}x + 20°) − 1?',
      Fr(360,k),[Fr(180,k),360,360*k,Fr(360,k)+20,Fr(360,k)-20],
      ['El seno completa un ciclo cuando su argumento aumenta 360°. Ni el desplazamiento vertical ni el factor de amplitud alteran el periodo.',
       f'Si x aumenta T, el argumento aumenta {k}T. Impón {k}T = 360°.',
       f'Así, T = 360°/{k} = {fmt(Fr(360,k))}°.'],
      'El término de fase cambia dónde empieza la onda. La frecuencia angular, que multiplica a x, sí modifica la separación entre ciclos.','p6_1',suffix='°')

for a,b in [(3,2),(4,5),(6,7),(2,9),(8,3)]:
    n(1,'Recorrido de seno y coseno',f'Para cualquier x real, ¿qué valor máximo puede alcanzar f(x) = {b} − {a} cos x?',
      a+b,[b-a,b,a,-a-b,a+b-1],
      ['El coseno siempre está entre −1 y 1, e incluye ambos extremos.',
       f'Como el coeficiente es negativo, se maximiza la expresión eligiendo cos x = −1.',
       f'El valor máximo es {b} − {a} × (−1) = {a+b}.'],
      f'El máximo sí se alcanza, por ejemplo en x = π. El otro extremo, {fmt(b-a)}, corresponde a cos x = 1.','p6_1')

for a,b,c in triples:
    n(3,'Combinación lineal de seno y coseno',f'¿Cuál es el valor máximo de {a} sen x + {b} cos x para x real?',
      c,[a+b,a,b,c*c,b-a,c+1],
      [f'Calcula R = √({a}² + {b}²) = {c}. Hay un ángulo φ con cos φ = {a}/{c} y sen φ = {b}/{c}.',
       f'Por la fórmula de adición, {a} sen x + {b} cos x = {c} sen(x + φ).',
       f'El seno alcanza el máximo 1. Basta elegir x + φ = π/2 para obtener {c}.'],
      'No se pueden maximizar por separado seno y coseno del mismo ángulo. Ambos están ligados por sen² x + cos² x = 1.','p7_2')

for i,(angle,ratio,initial) in enumerate([(45,'1',12),(30,'1/√3',9),(60,'√3',7),(45,'1',21),(60,'√3',11)]):
    if angle==30:dist=f'{initial}√3';height=str(initial)
    elif angle==60:dist=str(initial);height=f'{initial}√3'
    else:dist=height=str(initial)
    city=['Chachapoyas','Tacna','Chimbote','Ayacucho','Puno'][i]
    wrong=[str(initial*2),f'{initial}√2',str(initial*3),f'{initial*2}√3',str(initial)]
    q(1,'Ángulo de elevación',f'En {city}, un instrumento a nivel del suelo observa la parte superior de una torre vertical con ángulo de elevación de {angle}°. La distancia horizontal hasta la base es {dist} m. ¿Cuál es la altura de la torre?',
      [height+' m']+[w+' m' for w in wrong if w!=height][:4],
      [f'La altura h es el cateto opuesto y {dist} m es la medida del cateto adyacente.',
       f'La tangente del ángulo es h/({dist}) = {ratio}.',
       f'Despeja h multiplicando por la distancia horizontal. Se obtiene h = ({dist}) × ({ratio}) = {height} m.'],
      'Como el instrumento está al nivel del suelo, no hay que sumar la estatura de un observador. La distancia dada es horizontal y no la visual inclinada.','p5_4')

for a,b,c in triples:
    n(2,'Ángulos de depresión',f'Desde un mirador de {a} m de altura se observa un punto del suelo horizontal a una distancia visual de {c} m. ¿Cuánto vale la tangente del ángulo de depresión hacia ese punto?',
      Fr(a,b),[Fr(b,a),Fr(a,c),Fr(b,c),Fr(c,b),Fr(c,a)],
      ['El ángulo de depresión se mide respecto de la horizontal. Coincide con el ángulo de elevación desde el punto observado por ser alternos internos.',
       f'La distancia horizontal vale √({c}² − {a}²) = {b} m, pues la visual es la hipotenusa.',
       f'La tangente pedida es la razón de altura a distancia horizontal, {a}/{b}.'],
      'Dividir la altura entre la distancia visual daría el seno. Se debe recuperar el cateto horizontal para calcular la tangente.','p5_4')

for a,b in [(5,7),(6,8),(7,10),(8,12),(9,14)]:
    val=a*a+b*b-a*b
    n(2,'Ley de cosenos',f'Dos lados de un triángulo miden {a} cm y {b} cm. El ángulo comprendido es 60°. Si c es la longitud del lado opuesto a ese ángulo, ¿cuál es el valor de c² en cm²?',
      val,[a*a+b*b,a*a+b*b+a*b,(a-b)**2,(a+b)**2,a*b,val+1],
      [f'Aplica la ley de cosenos, c² = {a}² + {b}² − 2 × {a} × {b} × cos 60°.',
       f'Como cos 60° = 1/2, el último producto equivale a {a*b}.',
       f'En consecuencia c² = {a*a} + {b*b} − {a*b} = {val}.'],
      'No se debe aplicar Pitágoras a un ángulo de 60°. La corrección con el coseno reduce el cuadrado del tercer lado respecto del caso rectángulo.','p8_2')

for a in (3,5,7,8,11):
    q(2,'Ley de senos',f'En un triángulo ABC, A = 30°, B = 45° y el lado opuesto a A mide {a} cm. ¿Cuánto mide el lado opuesto a B?',
      [f'{a}√2 cm',f'{a}√3 cm',f'{a}√2/2 cm',f'{2*a} cm',f'{a} cm'],
      [f'Sean a y b los lados opuestos a los ángulos A y B. La ley de senos establece b/sen 45° = {a}/sen 30°.',
       f'Reemplaza los valores exactos. b = {a} × (√2/2)/(1/2).',
       f'Cancela el factor 1/2 en numerador y denominador. El lado mide {a}√2 cm.'],
      f'El ángulo de 45° es mayor que el de 30°. Su lado opuesto debe medir más de {a} cm, lo que coincide con el resultado.','p8_1')

for k in (2,3,4,5,6):
    n(3,'Ecuaciones trigonométricas',f'¿Cuántas soluciones distintas tiene sen({k}x) = 1/2 en el intervalo 0° ≤ x < 360°?',
      2*k,[k,2*k+1,2*k-1,4*k,k+1,k+2],
      [f'El argumento {k}x recorre el intervalo de 0° incluido a {360*k}° sin incluir. Eso abarca {k} vueltas completas.',
       'En cada vuelta el seno vale 1/2 en dos posiciones, las equivalentes a 30° y 150°.',
       f'Hay 2 × {k} = {2*k} soluciones distintas. Dividir los argumentos entre {k} conserva esa cantidad.'],
      'Contar solo los ángulos de la primera vuelta ignora el factor que multiplica a x. Ningún extremo del intervalo tiene seno igual a 1/2.','p7_5')

for i,(a,b,c) in enumerate(triples):
    n(3,'Tangente de una diferencia',f'Si tan α = {b}/{a} y 45° < α < 90°, halla tan(α − 45°).',
      Fr(b-a,b+a),[Fr(a-b,b+a),Fr(b+a,b-a),Fr(b-a,a),Fr(a,b),Fr(b,a),Fr(1,b)],
      ['La identidad para una diferencia es tan(α − β) = (tan α − tan β)/(1 + tan α tan β).',
       f'Dado que tan 45° = 1, la fracción queda ({b}/{a} − 1)/(1 + {b}/{a}).',
       f'Multiplica el numerador y el denominador por {a}. Resulta ({b} − {a})/({a} + {b}) = {fmt(Fr(b-a,b+a))}.'],
      'La diferencia angular está entre 0° y 45°. Su tangente debe ser positiva y menor que uno.','p7_2')

for i,(l,r) in enumerate([(30,390),(45,405),(60,420),(90,450),(150,510)]):
    turns=i+1
    angle=l+360*turns
    n(1,'Ángulos coterminales',f'¿Cuál es el ángulo entre 0° incluido y 360° sin incluir que comparte el mismo lado terminal que {angle}° en posición estándar?',
      l,[360-l,180+l,180-l,l+15,l+10,l+5],
      [f'Los ángulos con el mismo lado terminal difieren en un número entero de vueltas de 360°.',
       f'Resta las vueltas completas de {angle}°. Se obtiene {angle}° − {turns} × 360° = {l}°.'],
      'El intervalo indicado tiene una sola vuelta completa y solo incluye uno de sus dos extremos. Por eso la representación solicitada es única.','p5_1',suffix='°')
