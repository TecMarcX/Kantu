"""Álgebra preuniversitaria con pruebas de sustitución y de dominio."""
from bank import add,num,fmt,Fr,power,sub,signed,coeff
from math import comb,gcd,prod

def n(*a,**kw):num('R',*a,**kw)
def q(*a,**kw):add('R',*a,**kw)
def line(a,b):return coeff(a)+(signed(b) if b else '')
def p2(a,b,c):
    return coeff(a,'x²')+((' + ' if b>0 else ' − ')+coeff(abs(b)) if b else '')+(signed(c) if c else '')
def sq(a,b):return f'({line(a,b)})²'
def pos(x):return f'({fmt(x)})' if x<0 else str(x)
def rt(x):return f'√({x})'
def pair(a,b):return f'({fmt(a)}; {fmt(b)})'
def br(a,b):return f'[{fmt(a)}; {fmt(b)}]'

for a,b,k,d in [(3,7,4,8),(5,6,3,7),(7,2,2,9),(6,4,2,11),(9,5,3,6)]:
    c=a*(d-b)-k*d
    assert c!=0 and a!=k
    n(1,'Ecuaciones lineales',f'Resuelve en los reales la ecuación {a}(x − {b}) = {line(k,c)}. ¿Cuál es el valor de x?',
      d,[d-1,d+1,-d,d+b,d+2],
      [f'Aplica la propiedad distributiva al lado izquierdo. Resulta {line(a,-a*b)} = {line(k,c)}.',
       f'Reúne los términos con x a la izquierda y las constantes a la derecha. Queda {coeff(a-k)} = {c+a*b}.',
       f'Divide ambos lados entre {fmt(a-k)}. La solución es x = {d}.'],
      f'Comprobación en la igualdad inicial. El lado izquierdo vale {a*(d-b)} y el derecho vale {k*d+c}.','es_alg2')

for a,b,c,d in [(3,2,4,5),(5,4,3,6),(2,7,5,4),(4,3,7,3),(6,5,2,7)]:
    x=a*b*d-c
    rhs=(x+c)//a+(x+c)//b
    n(2,'Ecuaciones con denominadores',f'Si (x + {c})/{a} + (x + {c})/{b} = {rhs}, ¿cuánto vale x?',
      x,[x+c,x+2*c,x-c,-x,x+1],
      [f'El factor x + {c} se repite. Sácalo fuera y obtén (x + {c})(1/{a} + 1/{b}) = {rhs}.',
       f'La suma de fracciones es {a+b}/{a*b}. Multiplica por el recíproco y obtén x + {c} = {rhs} × {a*b}/{a+b} = {x+c}.',
       f'Resta {c} para aislar la incógnita. Así, x = {x}.'],
      f'Con x = {x}, los dos sumandos valen {(x+c)//a} y {(x+c)//b}. Al sumarlos se obtiene {rhs}.','es_alg2')

for a,b,k in [(3,11,4),(4,18,6),(5,9,3),(7,24,5),(2,17,9)]:
    c=b-a*k
    q(1,'Inecuación lineal',f'Determina el conjunto de números reales que cumplen {b} − {a}x ≥ {fmt(c)}.',
      [f'x ≤ {k}',f'x ≥ {k}',f'x < {k}',f'x ≤ −{k}',f'x > −{k}'],
      [f'Resta {b} en ambos lados. Queda −{a}x ≥ {fmt(c-b)}.',
       f'Al dividir entre −{a} se invierte la desigualdad por ser un divisor negativo. Resulta x ≤ {k}.',
       f'El extremo x = {k} se incluye porque hace al lado izquierdo igual a {fmt(c)}.'],
      f'El valor x = {k-1} cumple la condición y x = {k+1} no la cumple. Esta prueba permite detectar un posible error de signo.','es_alg2')

for a,b,x,y in [(2,3,5,7),(3,2,7,4),(5,4,4,3),(4,7,6,2),(6,5,8,3)]:
    s=x+y
    target=a*x+b*y
    assert a!=b and (target-b*s)//(a-b)==x
    n(2,'Sistemas de dos ecuaciones',f'Si x + y = {s} y {a}x + {b}y = {target}, halla 2x − y.',
      2*x-y,[x,y,x-y,x+2*y,x+y,2*y-x,2*x+y],
      [f'De la primera igualdad despeja y = {s} − x. Sustituye en la segunda. Se obtiene {a}x + {b}({s} − x) = {target}.',
       f'Agrupa y despeja. {coeff(a-b)} = {fmt(target-b*s)}, así que x = {x} e y = {y}.',
       f'La pregunta pide una combinación de ambas incógnitas. Sustituye 2 × {x} − {y} = {2*x-y}.'],
      f'La pareja {pair(x,y)} verifica {x} + {y} = {s} y {a*x} + {b*y} = {target}. Conocer solo x no basta.','p9_1')

for a,b,c,d in [(2,3,5,7),(3,4,2,9),(4,7,3,8),(5,6,4,11),(7,8,5,13)]:
    k=b*c
    assert d!=a*c
    q(3,'Sistema con parámetro',f'El sistema {a}x + {b}y = {a} y {a*c}x + ky = {d} no tiene solución. ¿Cuál es el único valor posible de k?',
      [str(k),str(a*c),str(k+1),str(b),str(-k).replace('-','−')],
      [f'Multiplica la primera ecuación por {c}. Queda {a*c}x + {k}y = {a*c}.',
       f'Para que las dos rectas sean paralelas y diferentes sus coeficientes de x e y deben coincidir tras esta multiplicación. Esto exige k = {k}.',
       f'Con ese k, los lados izquierdos son iguales, pero los derechos son {a*c} y {d}. La contradicción impide una solución.'],
      'Si también coincidieran los términos independientes, habría infinitas soluciones. En este ejercicio las rectas nunca se confunden.','p9_1')

for a,b in [(7,3),(9,4),(10,7),(13,5),(14,9)]:
    s=a+b
    p=a*b
    n(1,'Cuadrado de una suma',f'Se sabe que x + y = {s} y xy = {p}. Halla el valor de x² + y² sin calcular necesariamente x e y.',
      s*s-2*p,[s*s,s*s-p,s*s+2*p,2*p,(a-b)**2],
      ['Expande el binomio. (x + y)² = x² + 2xy + y².',
       f'Aísla la suma de cuadrados. x² + y² = (x + y)² − 2xy = {s}² − 2 × {p}.',
       f'Evalúa las operaciones. {s*s} − {2*p} = {a*a+b*b}.'],
      f'Por ejemplo, x = {a} e y = {b} respetan los datos. Sus cuadrados suman {a*a+b*b}, tal como fija la identidad.','es_alg2')

for a,b in [(5,2),(6,3),(7,4),(9,2),(10,3)]:
    s=a+b
    p=a*b
    v=s**3-3*p*s
    assert v==a**3+b**3
    n(2,'Identidad de suma de cubos',f'Dados x + y = {s} y xy = {p}, ¿cuál es el valor de x³ + y³?',
      v,[s**3,s**3-p*s,s**3-2*p*s,s**3+3*p*s,a**3-b**3],
      ['Al desarrollar (x + y)³, los términos cruzados son 3x²y + 3xy² = 3xy(x + y).',
       f'Por ello x³ + y³ = (x + y)³ − 3xy(x + y). Sustituye {s}³ − 3 × {p} × {s}.',
       f'El cálculo queda {s**3} − {3*p*s} = {v}.'],
      'Elevar una suma al cubo no equivale a sumar los cubos. El término que se resta reúne precisamente las dos contribuciones cruzadas.','es_alg2')

for t in [3,4,5,6,8]:
    ans=t**4-4*t*t+2
    assert ans==(t*t-2)**2-2
    n(3,'Potencias recíprocas',f'Si x es real, x ≠ 0 y x + 1/x = {t}, determina x⁴ + 1/x⁴.',
      ans,[t**4,(t*t-2)**2,t**4-2,(t*t-1)**2,ans-2],
      [f'Eleva x + 1/x al cuadrado. El producto cruzado vale 2, por lo que x² + 1/x² = {t}² − 2 = {t*t-2}.',
       f'Eleva esta nueva igualdad al cuadrado. El término cruzado sigue siendo 2 porque x² · (1/x²) = 1.',
       f'Resta ese término. x⁴ + 1/x⁴ = {t*t-2}² − 2 = {ans}.'],
      'La simetría entre x y su recíproco permite hallar la expresión sin escoger una raíz concreta de la ecuación original.','es_alg2')

for a,b in [(3,7),(4,9),(2,11),(5,8),(6,13)]:
    s=a+b
    p=a*b
    n(1,'Factorización de una cuadrática',f'¿Cuál es la mayor raíz de {p2(1,-s,p)} = 0?',
      b,[a,-a,-b,s,p],
      [f'Busca dos números positivos cuya suma sea {s} y cuyo producto sea {p}. Son {a} y {b}.',
       f'Por tanto, {p2(1,-s,p)} = (x − {a})(x − {b}).',
       f'Cada factor puede anularse. Las raíces son {a} y {b}, y la mayor es {b}.'],
      f'Usa la raíz mayor en la ecuación. El resultado {b*b} − {s*b} + {p} es cero. Elegir la primera raíz hallada podría no contestar lo pedido.','p3_2')

for a,b in [(2,3),(3,4),(4,5),(5,2),(7,3)]:
    c=2*a*b
    d=a*b*b
    assert c*c==4*a*d
    n(2,'Discriminante nulo',f'¿Para qué valor de k la ecuación {a}x² − {c}x + k = 0 presenta una única raíz real distinta?',
      d,[b,c,c*c,d*2,d-1,d+1],
      [f'Una cuadrática tiene una raíz real doble si su discriminante es cero. Usa Δ = B² − 4AC.',
       f'Al sustituir los coeficientes se obtiene (−{c})² − 4 × {a} × k = 0.',
       f'Por tanto, k = {c*c}/{4*a} = {d}.'],
      f'Con ese valor se puede escribir {a}(x − {b})² = 0. Su única solución es x = {b}, con multiplicidad dos.','p3_2')

for a,b in [(5,3),(4,2),(7,2),(9,5),(6,5)]:
    s=a+b
    p=a*b
    ans=Fr(s,p)
    n(2,'Relaciones de Viète',f'Sean α y β las raíces de {p2(1,-s,p)} = 0. Halla 1/α + 1/β.',
      ans,[Fr(p,s),Fr(1,s),Fr(1,p),Fr(a-b,p),Fr(2,p)],
      [f'Por las relaciones de Viète, α + β = {s} y αβ = {p}. El producto es distinto de cero.',
       'Con denominador común, 1/α + 1/β = (α + β)/(αβ).',
       f'Sustituye los valores y simplifica. La suma es {s}/{p} = {fmt(ans)}.'],
      'Los recíprocos se suman usando el producto como denominador. Invertir la suma de raíces daría una cantidad diferente.','p3_2')

for a,b,c in [(2,5,2),(3,7,3),(1,8,4),(4,9,2),(5,11,3)]:
    poly=p2(c,-c*(a+b),c*a*b)
    ans=[br(a,b),f'({a}; {b})',br(-b,-a),f'[−{b}; {a}]',f'(−∞; {a}] ∪ [{b}; +∞)']
    q(2,'Inecuaciones cuadráticas',f'¿Qué conjunto de números reales satisface {poly} ≤ 0?',ans,
      [f'Factoriza el polinomio como {c}(x − {a})(x − {b}). Los puntos críticos son {a} y {b}.',
       f'Entre {a} y {b}, un factor es positivo y el otro negativo, por lo que el producto es negativo. Fuera de ese intervalo ambos tienen igual signo.',
       f'En los extremos el producto es cero y también se acepta. La solución es {br(a,b)}.'],
      'El símbolo ≤ admite la igualdad en ambos extremos. Con una desigualdad estricta se escribirían paréntesis en lugar de corchetes.','p3_2')

for a,b,k in [(1,3,4),(2,5,7),(3,4,11),(1,7,12),(4,9,15)]:
    lo=Fr(b-k,a)
    hi=Fr(b+k,a)
    result=lo+hi
    n(2,'Valor absoluto',f'Si |{line(a,-b)}| = {k}, ¿cuál es la suma de todas las soluciones reales?',
      result,[hi,lo,-result,hi-lo,Fr(b,a),result+1],
      [f'La expresión encerrada puede ser {k} o −{k}, pues ambas cantidades tienen ese valor absoluto.',
       f'Resuelve las dos ecuaciones lineales. Las soluciones son ({b} − {k})/{a} = {fmt(lo)} y ({b} + {k})/{a} = {fmt(hi)}.',
       f'Al sumarlas se cancelan los términos opuestos. La suma es {2*b}/{a} = {fmt(result)}.'],
      'No se elimina el signo de valor absoluto escogiendo únicamente el caso positivo. La distancia indicada admite ambos sentidos.','p1_6')

for a,k in [(3,5),(5,7),(6,9),(8,12),(9,14)]:
    b=(k-a)**2-k
    other=2*a+1-k
    assert other<a and (other-a)**2==other+b
    n(3,'Ecuación con radical',f'Resuelve en los reales √({line(1,b)}) = x − {a}. ¿Cuál es la solución?',
      k,[other,a,k+1,k+2,-k],
      [f'La raíz cuadrada principal es no negativa, por lo que necesariamente x ≥ {a}.',
       f'Eleva al cuadrado y ordena. Se obtiene {p2(1,-(2*a+1),a*a-b)} = 0, equivalente a (x − {k})(x − {other}) = 0.',
       f'Los candidatos son {k} y {other}. El segundo viola x ≥ {a}. El primero verifica √{k+b} = {k-a}.'],
      'Elevar al cuadrado puede introducir una solución extraña porque hace indistinguibles cantidades opuestas. La verificación se realiza en la ecuación original.','p3_8')

for a,b,c in [(3,2,5),(5,4,7),(2,6,3),(4,3,8),(6,5,9)]:
    v=a**2+b*a-c
    n(2,'Teorema del resto',f'¿Cuál es el resto al dividir P(x) = {p2(1,b,-c)} entre x − {a}?',
      v,[a**2-b*a-c,a**2+b*a+c,b*a-c,-v,v+1],
      [f'Por el teorema del resto, al dividir por x − {a} el resto es el valor P({a}).',
       f'Sustituye {a} en el polinomio. P({a}) = {a}² + {b} × {a} − {c}.',
       f'Calcula {a*a} + {a*b} − {c} = {v}. Ese valor constante es el resto.'],
      f'En P(x) = (x − {a})Q(x) + r, sustituir x = {a} elimina el primer término y deja r. Así se evita la división completa.','p3_5')

for a,b,c in [(2,3,10),(3,2,18),(4,3,20),(5,2,35),(6,4,60)]:
    k=(c-a**3+b*a*a)//a
    assert a**3-b*a*a+k*a==c
    n(3,'Factor de un polinomio',f'Si x − {a} es factor de P(x) = x³ − {b}x² + kx − {c}, ¿cuánto vale k?',
      k,[-k,k+1,k-1,k*a,c,k+2],
      [f'Al ser x − {a} un factor, el resto debe ser cero. Por ello P({a}) = 0.',
       f'La sustitución da {a**3} − {b*a*a} + {a}k − {c} = 0. Al reunir constantes se obtiene {a}k = {fmt(c-a**3+b*a*a)}.',
       f'Al dividir por {a} se halla k = {fmt(k)}.'],
      f'Comprueba el valor sustituyendo la incógnita. La suma de términos de grado positivo en x = {a} da {c}, que se cancela con la constante.','p3_6')

for a,b in [(2,5),(3,8),(1,4),(6,9),(7,12)]:
    both=f'x ≠ {a} y x ≠ {b}'
    q(2,'Simplificación y dominio',f'Para la expresión ({p2(1,-(a+b),a*b)})/(x − {a}), ¿qué forma simplificada conserva exactamente su dominio original?',
      [f'x − {b}, con x ≠ {a}',f'x − {b}, para todo real',f'x − {a}, con x ≠ {b}',f'x − {b}, con {both}',f'x + {b}, con x ≠ {a}'],
      [f'Antes de simplificar, el denominador excluye x = {a}. No hay otra restricción.',
       f'Factoriza el numerador en (x − {a})(x − {b}). El factor x − {a} puede cancelarse porque ya se excluyó su cero.',
       f'La expresión se reduce a x − {b} con x ≠ {a}. En x = {b} sí está definida y vale cero.'],
      'Cancelar un factor común no incorpora puntos ausentes del dominio. La gráfica original coincide con la recta excepto por un punto removido.','p3_7')

for a,b,c,u in [(2,3,5,4),(3,1,2,5),(4,2,3,6),(5,3,1,7),(6,4,2,8)]:
    v=u*u-c
    result=a*v+b
    n(1,'Composición de funciones',f'Sean f(x) = {line(a,b)} y g(x) = x² − {c}. Calcula (f ∘ g)({u}).',
      result,[(a*u+b)**2-c,a*u+b,v,a*u*u+b,result-b,result+1],
      [f'El orden de composición indica aplicar primero g a {u}. Así, g({u}) = {u}² − {c} = {v}.',
       f'Ahora aplica f al resultado. f({v}) = {a} × {v} + {b} = {result}.'],
      f'Aplicar primero f y después g daría {(a*u+b)**2-c}. El símbolo de composición indica qué función recibe la salida de la otra.','p1_4')

for a,b,c in [(3,2,5),(4,5,3),(6,1,8),(7,9,4),(5,3,7)]:
    image=a*c+b
    n(1,'Función inversa',f'Sea f de los reales en los reales dada por f(x) = {line(a,b)}. ¿Cuánto vale f⁻¹({image})?',
      c,[image-b,image+b,a*image+b,c+1,-c,Fr(1,image)],
      [f'La inversa busca el valor que produjo {image}. Por tanto, resuelve {line(a,b)} = {image}.',
       f'Resta {b} y divide entre {a}. El resultado es ({image} − {b})/{a} = {c}.'],
      f'Comprueba que f({c}) = {image}. El símbolo f⁻¹ denota una función inversa, que debe distinguirse del recíproco 1/f.','p1_7')

for a,b in [(2,5),(3,8),(1,6),(4,9),(7,11)]:
    q(2,'Dominio de una función',f'La función real f(x) = √(x − {a})/(x − {b}) consiste en una raíz dividida entre un factor lineal. ¿Cuál es su dominio?',
      [f'[{a}; {b}) ∪ ({b}; +∞)',f'[{a}; +∞)',f'({a}; {b}) ∪ ({b}; +∞)',f'({b}; +∞)',f'(−∞; {a}] ∪ ({b}; +∞)'],
      [f'La raíz real exige x − {a} ≥ 0. Por tanto, se debe tomar x ≥ {a}.',
       f'El denominador se anula en {b}. Este número debe excluirse aunque haga positivo el radicando.',
       f'Combina las exigencias. Se admite {a} y se retira {b} de la semirrecta. El dominio es [{a}; {b}) ∪ ({b}; +∞).'],
      'Una raíz cuadrada permite que el radicando sea cero. La prohibición de cero corresponde al denominador completo.','p1_2')

for a,b,c in [(2,3,4),(3,2,7),(1,6,5),(4,3,8),(5,2,9)]:
    f=p2(a,-2*a*b,a*b*b+c)
    n(2,'Valor mínimo de una cuadrática',f'Para números reales x, ¿cuál es el mínimo de f(x) = {f}?',
      c,[b,-c,a*b*b+c,-b,2*c],
      [f'Completa el cuadrado de los términos con x. La función se escribe como {coeff(a,"")}(x − {b})² + {c}.',
       f'El cuadrado es no negativo y su coeficiente es positivo. Por ello f(x) ≥ {c}.',
       f'La igualdad ocurre en x = {b}. El mínimo de la función es {c}.'],
      f'La abscisa {b} es el valor de x que produce el mínimo. La pregunta solicita la altura del vértice, que aquí vale {c}.','p3_2')

for total in (24,32,40,54,66):
    # Tres lados delimitados, la pared completa el cuarto.
    x=Fr(total,4)
    y=Fr(total,2)
    val=x*y
    n(3,'Optimización cuadrática',f'Se cerca un huerto rectangular junto a una pared recta, usando {total} m de malla para sus otros tres lados. La pared es suficientemente larga. Si se usa toda la malla, ¿qué área máxima puede obtenerse en m²?',
      val,[Fr(total**2,16),Fr(total**2,4),val+Fr(total,2),val-Fr(total,2),val+1],
      [f'Llama x al ancho perpendicular a la pared. Se necesitan dos anchos, por lo que el largo paralelo a la pared es {total} − 2x.',
       f'El área es A(x) = {total}x − 2x². La parábola abre hacia abajo y alcanza su vértice en x = −{total}/(−4) = {fmt(x)} m.',
       f'El largo correspondiente es {fmt(y)} m. El área máxima es {fmt(x)} × {fmt(y)} = {fmt(val)} m².'],
      f'Las dimensiones halladas son positivas y satisfacen 2 × {fmt(x)} + {fmt(y)} = {total}. El cuarto lado no consume malla.','p3_2')

for a,b,k in [(2,5,2),(3,4,3),(5,2,4),(4,3,2),(7,1,3)]:
    power_val=2*k+b
    n(1,'Leyes de exponentes',f'Si {a}^(2x + {b}) = {a**power_val}, ¿cuánto vale x?',
      k,[power_val,k*2,k+b,k+1,k-1,k+2],
      [f'Reescribe el segundo miembro como una potencia con la misma base. {a**power_val} = {a}{power(power_val)}.',
       f'Como la función exponencial de base {a} es inyectiva, sus exponentes coinciden. Entonces 2x + {b} = {power_val}.',
       f'Resta {b} y divide por 2. Resulta x = {k}.'],
      f'Comprueba que 2 × {k} + {b} = {power_val}. Igualar exponentes es válido porque la base común es positiva y diferente de uno.','p4_6')

for base,k in [(2,5),(3,3),(4,4),(5,2),(6,3)]:
    rhs=base**k*(1+base)
    n(2,'Factorización de potencias',f'Encuentra x si {base}ˣ + {base}^(x + 1) = {rhs}.',
      k,[k-1,k+1,k+2,base**k,rhs-base,k+3],
      [f'Por la ley de exponentes, {base}^(x + 1) = {base} × {base}ˣ.',
       f'Factoriza {base}ˣ. Así, {base+1} × {base}ˣ = {rhs}, y al dividir se obtiene {base}ˣ = {base**k}.',
       f'Identifica {base**k} como {base}{power(k)}. Concluye que x = {k}.'],
      'Aquí se suma un par de potencias. La regla que suma exponentes se aplica directamente al producto de potencias, no a su suma.','p4_6')

for b,a,k in [(2,3,4),(3,6,3),(4,5,2),(5,2,3),(7,4,2)]:
    v=b**k+a
    n(1,'Definición de logaritmo',f'Resuelve log{sub(b)}(x − {a}) = {k}.',
      v,[b*k+a,b**k,b**k-a,v+1,v-1],
      [f'La ecuación significa que la potencia de base {b} y exponente {k} es x − {a}. Esto da x − {a} = {b**k}.',
       f'Suma {a} en ambos lados. El valor solicitado es x = {v}.'],
      f'El argumento {v} − {a} = {b**k} es positivo, de modo que el logaritmo está definido y devuelve {k}.','p4_5')

for a,b,c in [(3,4,5),(5,12,13),(8,15,17),(7,24,25),(20,21,29)]:
    assert c*c==a*a+b*b
    n(3,'Suma de logaritmos',f'En los reales, resuelve log{sub(b)}(x − {a}) + log{sub(b)}(x + {a}) = 2.',
      c,[-c,b,a,b*b,b+a,c+1],
      [f'Los argumentos deben ser positivos. Las dos condiciones se resumen en x > {a}.',
       f'Une los logaritmos mediante el producto. Resulta log{sub(b)}(x² − {a*a}) = 2 y, por tanto, x² − {a*a} = {b*b}.',
       f'Se llega a x² = {c*c}. Los candidatos son ±{c}. Solo {c} cumple la restricción x > {a}.'],
      'Aunque el producto de dos factores negativos puede ser positivo, los logaritmos originales requieren que cada argumento sea positivo por separado.','p4_5 p4_6')

for a,b,c,d in [(2,3,4,7),(3,5,2,9),(4,6,3,7),(5,4,6,3),(6,2,7,5)]:
    det=a*d-b*c
    n(1,'Determinante de orden dos',f'La matriz A tiene primera fila ({a}; {b}) y segunda fila ({c}; {d}). ¿Cuál es det(A)?',
      det,[a*d+b*c,-det,a*d,b*c,a+d,a*b-c*d,det+1],
      [f'Para una matriz de dos filas y dos columnas, multiplica las entradas de la diagonal principal. Se obtiene {a} × {d} = {a*d}.',
       f'El producto de la otra diagonal vale {b} × {c} = {b*c}.',
       f'Resta el segundo producto del primero. El determinante es {a*d} − {b*c} = {fmt(det)}.'],
      'Invertir el orden de la resta cambia el signo del determinante. La suma de la diagonal principal corresponde a la traza, otra operación.','p9_8')

for a,b,c,d in [(2,3,4,5),(3,2,5,7),(4,7,6,5),(5,2,1,4),(7,3,4,9)]:
    z1=complex(a,b);z2=complex(c,-d)
    real=a*c+b*d
    imag=b*c-a*d
    assert z1*z2==complex(real,imag)
    n(2,'Producto de números complejos',f'Si i² = −1, ¿cuál es la parte real de ({a} + {b}i)({c} − {d}i)?',
      real,[a*c-b*d,imag,a*c,b*d,abs(imag),real+1],
      [f'Al distribuir, se obtiene {a*c} − {a*d}i + {b*c}i − {b*d}i².',
       f'El último término es positivo y real, porque −{b*d}i² = {b*d}.',
       f'Los términos sin i suman {a*c} + {b*d} = {real}. La parte imaginaria es {fmt(imag)}.'],
      'La parte real incluye la contribución del producto de los dos términos imaginarios. Ignorar i² dejaría solo el primer producto.','p3_1')

for a,b,x in [(5,3,16),(7,5,18),(9,4,17),(12,7,20),(13,6,25)]:
    d=x-a
    k=a+3*d
    last=a+(b+6)*d
    n(2,'Progresión aritmética',f'En una progresión aritmética, el cuarto término es {k} y el término de lugar {b+7} es {last}. ¿Cuál es el primer término?',
      a,[d,a+d,k-d,k+3*d,a-1,a+1],
      [f'Entre ambos términos hay {b+7} − 4 = {b+3} saltos de igual tamaño.',
       f'La diferencia común vale ({last} − {k})/{b+3} = {d}.',
       f'Retrocede tres saltos desde el cuarto término. El primero es {k} − 3 × {d} = {a}.'],
      'El número de saltos entre dos posiciones es su diferencia, aunque ambos extremos se incluyan al contar los términos.','p11_2')

for first,diff,count in [(8,3,20),(12,2,25),(15,4,18),(14,5,16),(10,6,22)]:
    last=first+(count-1)*diff
    total=sum(first+diff*j for j in range(count))
    n(2,'Suma de progresión aritmética',f'Un auditorio tiene {count} filas de asientos. La primera tiene {first} y cada fila posterior tiene {diff} más que la anterior. ¿Cuántos asientos hay?',
      total,[count*last,count*first,total+diff*count,total+diff,total-count],
      [f'Del primer al último nivel hay {count-1} incrementos. La última fila tiene {first} + {count-1} × {diff} = {last} asientos.',
       f'El promedio de los términos de una progresión aritmética es la semisuma de sus extremos, ({first} + {last})/2.',
       f'Multiplica por el número de filas. Hay {count} × ({first} + {last})/2 = {total} asientos.'],
      'La primera fila ya forma parte del total. Usar tantos incrementos como filas elevaría indebidamente la cantidad del último término.','p11_2 p11_4')

for a,r,nth in [(3,2,7),(4,3,6),(5,2,9),(2,4,5),(6,3,5)]:
    val=a*r**(nth-1)
    n(2,'Progresión geométrica',f'En una progresión geométrica de razón positiva, el segundo término es {a*r} y el cuarto es {a*r**3}. ¿Cuál es el término de lugar {nth}?',
      val,[val*r,val//r,val+r,a*r*nth,val-1],
      [f'Del segundo al cuarto término se multiplica dos veces por la razón r. Así, r² = {a*r**3}/{a*r} = {r*r}.',
       f'Como la razón es positiva, r = {r}. El primer término es {a*r}/{r} = {a}.',
       f'El término solicitado es {a} × {r}{power(nth-1)} = {val}.'],
      'La restricción de razón positiva descarta la raíz negativa. El exponente del término de posición n es n − 1 si se parte del primer término.','p11_3')

for a,r in [(12,3),(8,2),(20,5),(18,4),(21,8)]:
    ratio=Fr(1,r)
    s=Fr(a,1-ratio)
    n(3,'Serie geométrica infinita',f'Una serie geométrica infinita tiene primer término {a} y razón 1/{r}. ¿A qué valor converge la suma de sus términos?',
      s,[Fr(a,1+ratio),Fr(a,r),a*r,Fr(a)*ratio+s,Fr(a)*(1+ratio),a],
      [f'La razón 1/{r} tiene valor absoluto menor que 1. Eso garantiza que la serie geométrica converge.',
       f'Llama S a la suma. Al multiplicar por 1/{r} queda la misma serie sin el primer término, así que S − S/{r} = {a}.',
       f'Despeja S = {a}/(1 − 1/{r}) = {fmt(s)}.'],
      'La fórmula de suma infinita requiere que la razón tenga módulo menor que uno. Si esta condición falla, el mismo despeje no justifica una suma finita.','p11_4')

for r,b,k in [(5,2,3),(6,3,4),(7,2,5),(8,2,6),(9,3,7)]:
    count=comb(r,k)
    coef=count*b**(r-k)
    n(3,'Teorema del binomio',f'En el desarrollo de (x + {b}){power(r)}, ¿cuál es el coeficiente de x{power(k)}?',
      coef,[count,count*b**k,b**(r-k),coef*b,coef+count,coef-1],
      [f'Para obtener x{power(k)}, elige x en {k} de los {r} factores y {b} en los {r-k} restantes.',
       f'Hay C({r}, {k}) = {count} maneras de elegir las posiciones de x. Cada una aporta el factor {b}{power(r-k)} = {b**(r-k)}.',
       f'El coeficiente resulta de multiplicar {count} × {b**(r-k)} = {coef}.'],
      'El exponente de la constante complementa el del término variable. Ambos exponentes suman el grado del binomio.','p11_6')
