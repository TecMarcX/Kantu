"""Aplicaciones de física. Se explicitan unidades y supuestos del modelo."""
from bank import add,num,fmt,Fr,power,signed
from math import isclose,sqrt

def n(level,topic,stem,ans,other,steps,exp,ref,unit):
    num('F',level,topic,stem,ans,other,steps,exp,ref,' '+unit if unit else '')
def q(*a,**kw):add('F',*a,**kw)
def f(x):return fmt(float(x))
def pr(x):return f'({fmt(x)})' if x<0 else str(x)
cities=['Ica','Arequipa','Chiclayo','Iquitos','Puno']
triples=[(6,8,10),(9,12,15),(10,24,26),(12,16,20),(15,20,25)]

for i,(v_km,time) in enumerate([(54,20),(72,35),(90,40),(36,45),(108,15)]):
    v=v_km*5//18
    dist=v*time
    n(1,'Movimiento rectilíneo uniforme',f'Un vehículo se mueve en línea recta a una rapidez constante de {v_km} km/h. ¿Qué distancia recorre en {time} segundos?',
      dist,[v_km*time,v+time,dist/2,dist*2,v*time//3],
      [f'Convierte la rapidez a unidades compatibles con segundos. {v_km} km/h × 1000/3600 = {v} m/s.',
       'Para rapidez constante, la distancia recorrida es el producto de rapidez y tiempo.',
       f'Al sustituir, d = {v} m/s × {time} s = {dist} m.'],
      'La unidad de tiempo se cancela al multiplicar metros por segundo por segundos. Usar kilómetros por hora directamente no sería coherente con el intervalo.','m3_2','m')

for i,(east,north,net) in enumerate(triples):
    n(1,'Desplazamiento vectorial',f'En un plano horizontal, una excursionista recorre {east} m al este y después {north} m al norte. ¿Cuál es el módulo de su desplazamiento desde el inicio?',
      net,[east+north,north-east,north,east,2*net,net+1],
      [f'Las componentes orientadas al este y al norte son perpendiculares. El módulo del vector resultante es la hipotenusa de un triángulo rectángulo.',
       f'Por Pitágoras, su cuadrado es {east}² + {north}² = {net*net} m².',
       f'Extrae la raíz cuadrada. El desplazamiento mide {net} m.'],
      f'El camino recorrido suma {east+north} m. El desplazamiento depende solo de las posiciones inicial y final.','m2_3','m')

for i,(vi,a,t) in enumerate([(3,2,6),(4,3,8),(0,2,12),(5,4,5),(2,5,4)]):
    vf=vi+a*t
    dist=vi*t+a*t*t/2
    assert dist==(vi+vf)*t/2
    n(2,'Movimiento uniformemente acelerado',f'Un carrito parte con rapidez de {vi} m/s y acelera uniformemente a {a} m/s² en el sentido de avance durante {t} s. ¿Cuánto recorre en ese intervalo?',
      dist,[vf*t,a*t*t,vi*t+a*t*t,dist/2,vf,dist+t,dist*3],
      [f'Calcula la rapidez final. v = v₀ + at = {vi} + {a} × {t} = {vf} m/s.',
       f'Como la aceleración es constante y no se invierte el sentido, la rapidez media es ({vi} + {vf})/2 = {fmt((vi+vf)/2)} m/s.',
       f'Multiplica la rapidez media por el tiempo. Se obtiene {fmt((vi+vf)/2)} × {t} = {fmt(dist)} m.'],
      f'Otra vía es aplicar d = v₀t + at²/2. Los aportes son {vi*t} m y {fmt(a*t*t/2)} m, respectivamente.','m3_4','m')

for vi,dec in [(12,3),(18,3),(16,4),(20,5),(24,4)]:
    t=vi//dec
    dist=vi*t//2
    n(2,'Frenado uniforme',f'Un ciclista avanza a {vi} m/s y reduce su rapidez de manera uniforme a razón de {dec} m/s cada segundo hasta detenerse. ¿Cuánto recorre durante el frenado?',
      dist,[vi*t,t,dist//2,vi*dec,dist+dec,dist+vi,dist-1],
      [f'Al disminuir {dec} m/s cada segundo, tarda {vi}/{dec} = {t} s en pasar de {vi} m/s a cero.',
       f'La rapidez media durante un frenado uniforme es ({vi} + 0)/2 = {vi//2} m/s.',
       f'El recorrido es {vi//2} × {t} = {dist} m.'],
      'El área bajo una gráfica de rapidez frente a tiempo es la distancia recorrida. Aquí esa área forma un triángulo y equivale a la mitad de base por altura.','m3_4','m')

for t in (2,3,4,5,6):
    h=5*t*t
    n(1,'Caída libre ideal',f'En una simulación sin resistencia del aire, una esfera cae desde el reposo y desciende {h} m. Usa g = 10 m/s². ¿Qué rapidez alcanza?',
      10*t,[h,5*t,10*t*t,20*t,t,10*t+5],
      [f'Desde el reposo, h = gt²/2. Con los datos, {h} = 5t², luego t² = {t*t}.',
       f'El tiempo transcurrido es positivo y vale {t} segundos.',
       f'Aplica v = gt. Así, la rapidez es 10 × {t} = {10*t} m/s.'],
      'La rapidez es un módulo y se reporta positiva. La velocidad tendría signo según la orientación elegida para el eje vertical.','m3_5','m/s')

for r,v in [(4,6),(9,12),(8,8),(12,18),(5,10)]:
    a=v*v/r
    n(2,'Aceleración centrípeta',f'Un punto de una plataforma gira uniformemente sobre una circunferencia de radio {r} m a {v} m/s. ¿Cuál es el módulo de su aceleración?',
      a,[Fr(v,r),v*v*r,0,v*r,a*2,a+1],
      [f'La rapidez no varía, pero la dirección de la velocidad sí cambia. Por eso existe aceleración radial hacia el centro.',
       f'En movimiento circular uniforme, a = v²/r. Sustituye {v}²/{r}.',
       f'El valor es {v*v}/{r} = {fmt(a)} m/s².'],
      'Rapidez constante no significa velocidad vectorial constante. La componente tangencial es nula y la centrípeta cambia la dirección.','m4_4','m/s²')

for mass,a,resist in [(4,3,5),(8,2,9),(10,4,15),(12,3,8),(15,2,6)]:
    force=mass*a+resist
    n(1,'Segunda ley de Newton',f'Un carrito de {mass} kg recibe un empuje horizontal de {force} N. Una fuerza resistente de {resist} N se opone al avance y las fuerzas verticales se equilibran. ¿Cuál es su aceleración horizontal?',
      a,[force/mass if (force*100)%mass==0 else a+2,force-resist,a*2,a+1,a+3,a+4],
      [f'Elige como positivo el sentido del empuje. La fuerza horizontal neta es {force} − {resist} = {force-resist} N.',
       f'La segunda ley de Newton da F neta = ma. Divide por la masa.',
       f'Así, a = {force-resist}/{mass} = {a} m/s².'],
      'La aceleración corresponde a la fuerza neta. Emplear solo el empuje ignoraría la contribución de la fuerza opuesta.','m5_3','m/s²')

for m,mu,force in [(10,0.2,50),(5,0.4,30),(20,0.3,100),(8,0.5,64),(12,0.25,78)]:
    friction=round(m*10*mu,7)
    a=(force-friction)/m
    n(2,'Rozamiento cinético',f'Una caja de {m} kg se desliza sobre un piso horizontal con coeficiente de rozamiento cinético {fmt(mu)}. Se aplica una fuerza horizontal de {force} N a favor de su movimiento. Usa g = 10 m/s². Calcula la aceleración.',
      a,[force/m,friction/m,(force+friction)/m,force-friction,a/2,a+1,a+2],
      [f'No hay aceleración vertical. La normal iguala al peso, N = {m} × 10 = {m*10} N.',
       f'El rozamiento se opone al deslizamiento y vale μN = {fmt(mu)} × {m*10} = {fmt(friction)} N.',
       f'Aplica la segunda ley en la horizontal. a = ({force} − {fmt(friction)})/{m} = {fmt(a)} m/s².'],
      'El coeficiente de rozamiento no tiene unidades. Multiplicarlo por la fuerza normal convierte ese coeficiente en la fuerza que se debe restar.','m6_2','m/s²')

for m,a,sgn in [(50,2,1),(60,3,-1),(55,2,-1),(70,1,1),(65,4,1)]:
    direct='arriba' if sgn>0 else 'abajo'
    normal=m*(10+a*sgn)
    n(2,'Peso aparente',f'Una persona de {m} kg está de pie sobre una balanza en un ascensor que acelera {a} m/s² hacia {direct}. Con g = 10 m/s², ¿qué fuerza normal registra la balanza?',
      normal,[10*m,m*(10-a*sgn),m*a,normal+10,normal-10],
      [f'Elige positivo hacia arriba. Sobre la persona actúan la fuerza normal N hacia arriba y el peso {m*10} N hacia abajo.',
       f'La ecuación vertical es N − {m*10} = {m} × ({fmt(a*sgn)}). El signo de la aceleración refleja su dirección.',
       f'Al despejar, N = {m*10}{signed(m*a*sgn)} = {normal} N.'],
      'La balanza mide una fuerza de contacto. El peso gravitatorio mg se conserva, mientras que la fuerza normal cambia si hay aceleración vertical.','m5_3','N')

for m,v,h in [(2,4,5),(5,6,8),(3,8,10),(4,10,12),(6,12,7)]:
    kin=m*v*v//2
    pot=m*10*h
    n(1,'Energía mecánica',f'Una esfera de masa {m} kg se desplaza a {v} m/s a una altura de {h} m respecto del suelo. Toma el suelo como nivel de energía potencial cero y g = 10 m/s². Sin rotación, ¿cuál es su energía mecánica?',
      kin+pot,[pot,kin,pot+2*kin,pot-kin,2*pot+kin],
      [f'La energía cinética traslacional es mv²/2 = {m} × {v}²/2 = {kin} J.',
       f'La energía potencial gravitatoria es mgh = {m} × 10 × {h} = {pot} J.',
       f'Suma ambas contribuciones. E = {kin} + {pot} = {kin+pot} J.'],
      'Se ha fijado el nivel de referencia para la energía potencial. Si se cambiara ese nivel, cambiarían los valores absolutos de energía potencial y mecánica.','m8_3','J')

for m,h0,h1 in [(2,10,5),(4,25,5),(8,50,5),(10,91,11),(12,148,23)]:
    v=round(sqrt(20*(h0-h1)))
    assert v*v==20*(h0-h1)
    n(2,'Conservación de energía',f'Un carro de {m} kg parte del reposo a {h0} m de altura y desciende por una pista sin rozamiento. Se desprecia la rotación de las ruedas. Con g = 10 m/s², ¿qué rapidez lleva al pasar por la altura de {h1} m?',
      v,[2*v,v/2,10*(h0-h1),v*v,v+5,v-5],
      [f'La pérdida de altura es {h0} − {h1} = {h0-h1} m. La energía potencial que se pierde se transforma en cinética.',
       f'Escribe mg({h0-h1}) = mv²/2. La masa aparece a ambos lados y se cancela.',
       f'Queda v² = 2 × 10 × {h0-h1} = {v*v}. Por tanto, v = {v} m/s.'],
      'El descenso vertical determina la variación de energía. La longitud y la forma de la pista no cambian el resultado bajo las condiciones ideales dadas.','m8_3','m/s')

for force,length in [(20,5),(30,8),(45,6),(60,7),(80,4)]:
    ans=force*length//2
    n(1,'Trabajo de una fuerza oblicua',f'Una fuerza constante de {force} N forma 60° con un desplazamiento rectilíneo de {length} m. ¿Qué trabajo realiza esa fuerza?',
      ans,[force*length,0,ans*3,force+length,-ans],
      ['Solo la componente paralela al desplazamiento realiza trabajo. La expresión es W = Fd cos θ.',
       f'Dado que cos 60° = 1/2, la componente útil es {fmt(force/2)} N.',
       f'Multiplica por el recorrido. W = {fmt(force/2)} × {length} = {ans} J.'],
      'El trabajo es positivo porque la fuerza tiene una componente en el mismo sentido que el desplazamiento. Con una fuerza perpendicular sería cero.','m7_1','J')

for m,h,t in [(24,5,4),(30,12,6),(40,8,5),(50,9,15),(32,15,8)]:
    work=m*10*h
    n(1,'Potencia media',f'Un elevador sube una carga de {m} kg a rapidez constante hasta una altura de {h} m en {t} s. Sin pérdidas y con g = 10 m/s², calcula la potencia mecánica media necesaria.',
      work//t,[work,m*h,m*10,2*work//t,work*t,work//t+10],
      [f'Como la rapidez es constante, la fuerza elevadora equilibra al peso de {m*10} N.',
       f'El trabajo necesario es mgh = {m} × 10 × {h} = {work} J.',
       f'La potencia media es trabajo entre tiempo. P = {work}/{t} = {work//t} W.'],
      'Un watt equivale a un joule por segundo. El trabajo indica energía transferida y la potencia añade cuánto tiempo tomó transferirla.','m7_4','W')

for m1,m2,v1,v2 in [(2,3,10,0),(4,2,8,2),(6,3,9,-3),(3,5,12,-4),(5,2,7,-7)]:
    total=m1*v1+m2*v2
    v=Fr(total,m1+m2)
    n(3,'Conservación del momento lineal',f'En un riel horizontal ideal se mueven dos carritos de {m1} kg y {m2} kg con velocidades de {v1} m/s y {fmt(v2)} m/s, respectivamente. Tras chocar quedan unidos. Sin impulso externo horizontal, ¿cuál es su velocidad común?',
      v,[Fr(total,m1),Fr(total,m2),Fr(v1+v2,2),v1+v2,v1-v2,v1,v+1,v-1,v+2,v+3],
      [f'El momento lineal inicial es la suma con signos, {m1} × {v1} + {m2} × ({fmt(v2)}) = {total} kg·m/s.',
       f'Después del choque se mueven juntos y su masa total es {m1+m2} kg. El momento final es {m1+m2}v.',
       f'Iguala los momentos y divide. v = {total}/{m1+m2} = {fmt(v)} m/s.'],
      'Un choque en el que quedan unidos es perfectamente inelástico. Puede perderse energía cinética, pero el momento total se conserva si no hay impulso externo.','m9_3','m/s')

for f1,d1,d2 in [(60,2,3),(90,4,6),(50,3,2),(80,5,4),(120,3,8)]:
    f2=f1*d1//d2
    n(2,'Equilibrio de momentos',f'Una barra horizontal de peso despreciable se apoya en un punto fijo. A {d1} m a la izquierda actúa una fuerza vertical de {f1} N hacia abajo. ¿Qué fuerza hacia abajo a {d2} m a la derecha mantiene el equilibrio?',
      f2,[f1*d1,f1,f1*d2,f2*2,f2//2,f2+10],
      ['Calcula los momentos con respecto al apoyo. La reacción en el apoyo no produce momento porque su brazo es cero.',
       f'Los giros producidos por las fuerzas son opuestos. Impón {f1} × {d1} = F × {d2}.',
       f'Despeja F = {f1*d1}/{d2} = {f2} N.'],
      f'Los dos momentos tienen módulo {f1*d1} N·m. El equilibrio rotacional depende tanto de la fuerza como de su distancia perpendicular al eje.','m12_2','N')

for rho,h in [(1000,3),(1000,5),(800,4),(900,6),(750,8)]:
    ans=rho*10*h
    n(1,'Presión hidrostática',f'Un líquido en reposo tiene densidad de {rho} kg/m³. A {h} m de profundidad, ¿cuál es la presión adicional debida solo a la columna de líquido? Usa g = 10 m/s².',
      ans,[rho*h,rho*10,ans+100000,ans/2,ans*2],
      ['La presión adicional respecto de la superficie se obtiene con Δp = ρgh. No se suma la presión atmosférica.',
       f'Sustituye los datos. Δp = {rho} × 10 × {h} = {ans} Pa.'],
      'La presión a una profundidad determinada depende de la densidad, la gravedad y la altura de la columna. La forma del recipiente no interviene.','m14_1','Pa')

for r1,r2,force in [(2,6,40),(3,9,55),(2,8,50),(4,12,65),(5,10,90)]:
    ratio=r2//r1
    n(2,'Principio de Pascal',f'En una prensa hidráulica ideal, los radios de los émbolos circulares son {r1} cm y {r2} cm. Se aplica una fuerza de {force} N al menor. A igual altura y sin pérdidas, ¿qué fuerza ejerce el mayor?',
      force*ratio**2,[force*ratio,force,Fr(force,ratio),Fr(force,ratio**2),force*ratio**2+force],
      [f'El aumento de presión se transmite a ambos émbolos. Por tanto, F₁/A₁ = F₂/A₂.',
       f'Las áreas son proporcionales al cuadrado de los radios. El cociente A₂/A₁ es ({r2}/{r1})² = {ratio**2}.',
       f'Multiplica la fuerza de entrada por el cociente de áreas. F₂ = {force} × {ratio**2} = {force*ratio**2} N.'],
      'El beneficio en fuerza se compensa con un desplazamiento menor del émbolo grande. La relación lineal de radios no basta porque intervienen áreas.','m14_3','N')

for volume,mass in [(3,6),(5,12),(8,11),(9,15),(12,20)]:
    apparent=10*(mass-volume)
    n(2,'Empuje de Arquímedes',f'Un cuerpo macizo de {mass} kg con volumen de {volume} L cuelga de un dinamómetro y se sumerge completamente en agua sin tocar el fondo. Si 1 L de agua tiene masa de 1 kg y g = 10 m/s², ¿qué indica el dinamómetro en reposo?',
      apparent,[mass*10,volume*10,(volume+mass)*10,apparent/2,apparent+10,apparent-5],
      [f'El peso real del cuerpo es {mass} × 10 = {mass*10} N.',
       f'Al estar sumergido desplaza {volume} L de agua. El empuje ascendente es el peso de esa agua, {volume*10} N.',
       f'En equilibrio, tensión más empuje igualan al peso. La tensión es {mass*10} − {volume*10} = {apparent} N.'],
      'El dinamómetro indica la tensión de la suspensión. El cuerpo conserva su masa y recibe además la fuerza ascendente del líquido.','m14_4','N')

for r,v in [(2,3),(3,2),(4,1.5),(2,5),(3,4)]:
    n(2,'Continuidad de un fluido',f'Por un tubo circula un líquido incompresible en régimen estacionario. En la zona ancha lleva rapidez de {fmt(v)} m/s. Si el diámetro se reduce a 1/{r} del original sin fugas, ¿cuál es la nueva rapidez?',
      v*r*r,[v*r,v,v/r if r==2 else Fr(round(v*2),2*r),v*r*r*2,v*r*r/2,v*r*r+1],
      ['El caudal volumétrico se conserva, así que A₁v₁ = A₂v₂.',
       f'La sección circular es proporcional al cuadrado del diámetro. Al reducirlo por un factor {r}, el área pasa a 1/{r*r} de la inicial.',
       f'La rapidez debe multiplicarse por {r*r} para mantener el producto. La nueva rapidez es {fmt(v*r*r)} m/s.'],
      'Reducir un diámetro no reduce el área por el mismo factor. El cuadrado de la relación de diámetros explica el incremento de rapidez.','m14_5','m/s')

for i,(period,count) in enumerate([(2,20),(3,40),(4,25),(5,30),(8,45)]):
    sec=period*count
    n(1,'Periodo y frecuencia',f'Un péndulo completa {count} oscilaciones en {sec} s con periodo constante. ¿Cuál es su frecuencia?',
      Fr(1,period),[period,Fr(2,period),Fr(1,sec),count,Fr(period,2)],
      [f'El periodo es el tiempo por oscilación. T = {sec}/{count} = {period} s.',
       f'La frecuencia cuenta oscilaciones en una unidad de tiempo. f = 1/T = 1/{period} Hz.'],
      'Los segundos por ciclo corresponden al periodo. Los ciclos por segundo corresponden a la frecuencia, cuya unidad es el hertz.','m15_1','Hz')

for speed,freq in [(340,170),(300,50),(120,30),(75,25),(240,60)]:
    lam=speed//freq
    n(1,'Longitud de onda',f'Una onda periódica se propaga a {speed} m/s y tiene frecuencia de {freq} Hz. ¿Qué distancia hay entre dos crestas consecutivas?',
      lam,[speed*freq,Fr(freq,speed),2*lam,Fr(lam,2),lam+1,lam+2],
      ['La distancia entre crestas consecutivas es la longitud de onda λ. Una cresta avanza esa distancia durante un periodo.',
       f'Aplica v = λf y despeja λ = v/f. El cociente vale {speed}/{freq} = {lam} m.'],
      'La longitud de onda mide una separación espacial. La frecuencia cuenta ciclos por segundo y permite traducir la rapidez en esa distancia.','m16_3','m')

for sec in [1,1.5,2,2.5,3]:
    dist=340*sec/2
    n(2,'Eco y tiempo de recorrido',f'Una guía oye el eco de su voz {fmt(sec)} s después de emitir un sonido breve, frente a una pared de roca. Si el sonido viaja a 340 m/s y la trayectoria es perpendicular a la pared, ¿a qué distancia está la pared?',
      dist,[340*sec,dist/2,dist*3,dist+10,dist-10],
      [f'El sonido va de la guía a la pared y regresa. La longitud total recorrida es 340 × {fmt(sec)} = {fmt(2*dist)} m.',
       f'Ambos trayectos tienen la misma longitud. Por ello la distancia a la pared es {fmt(2*dist)}/2 = {fmt(dist)} m.'],
      'El tiempo observado corresponde a la ida y la vuelta. Si se tratara de un sonido que viaja solo desde la pared, no habría que dividir entre dos.','m17_2','m')

for temp in [-10,5,20,35,60]:
    ans=temp*9/5+32
    n(1,'Escalas de temperatura',f'Un termómetro marca {fmt(temp)} °C. Usando que el agua se congela a 0 °C o 32 °F y hierve a 100 °C o 212 °F a presión normal, ¿cuál es la lectura equivalente en °F?',
      ans,[temp*9/5,temp+32,temp*9/5-32,temp+273.15,temp],
      ['Los 100 intervalos de la escala Celsius entre los puntos de referencia equivalen a 180 en la escala Fahrenheit.',
       f'La pendiente de conversión es 180/100 = 9/5 y el desplazamiento es 32. Por tanto, F = (9/5)C + 32.',
       f'Sustituye C = {fmt(temp)}. El resultado es {fmt(temp*9/5)} + 32 = {fmt(ans)} °F.'],
      'La conversión de una temperatura absoluta en estas dos escalas necesita el desplazamiento de 32 grados. Para una diferencia de temperatura solo se aplica la pendiente.','t1_2','')

for mass,delta in [(0.5,20),(1.2,10),(2,15),(1.5,30),(0.8,25)]:
    heat=round(mass*4200*delta/1000,8)
    n(1,'Calor sensible',f'¿Cuánto calor hay que aportar para elevar en {delta} °C la temperatura de {fmt(mass)} kg de agua líquida, sin cambio de fase ni pérdidas? Usa c = 4200 J/(kg·°C).',
      heat,[heat*1000,heat/2,heat*2,4.2*delta,4.2*mass,heat+5],
      [f'El calor sensible se calcula con Q = mcΔT. Las unidades dadas son compatibles con joules.',
       f'Multiplica {fmt(mass)} × 4200 × {delta} = {fmt(heat*1000)} J.',
       f'Convierte a kilojoules dividiendo entre 1000. Se requieren {fmt(heat)} kJ.'],
      'El modelo supone que toda la energía recibida aumenta la temperatura. Una transición de fase requeriría considerar además calor latente.','t1_4','kJ')

for m1,m2,t1,t2 in [(2,3,15,65),(3,1,20,80),(1,4,10,60),(3,2,25,75),(4,1,30,90)]:
    end=Fr(m1*t1+m2*t2,m1+m2)
    assert m1*(end-t1)==m2*(t2-end)
    n(2,'Equilibrio térmico',f'Se mezclan {m1} kg de agua a {t1} °C con {m2} kg de agua a {t2} °C en un recipiente aislado de capacidad calorífica despreciable. Sin cambios de fase, ¿qué temperatura final se obtiene?',
      end,[Fr(t1+t2,2),Fr(m2*t1+m1*t2,m1+m2),t2-t1,t1,t2,end+1],
      ['El calor cedido por el agua caliente iguala al absorbido por el agua fría. El calor específico se cancela por tratarse de la misma sustancia.',
       f'Con T como temperatura final, {m1}(T − {t1}) = {m2}({t2} − T).',
       f'Al reunir términos, {m1+m2}T = {m1*t1+m2*t2}. La temperatura final es {fmt(end)} °C.'],
      'La temperatura final se acerca más a la temperatura de la porción con mayor masa. El promedio simple solo sería válido para masas iguales.','t1_4','°C')

for energy,work in [(500,120),(360,60),(220,350),(800,180),(150,250)]:
    n(2,'Primera ley de la termodinámica',f'Un sistema recibe {energy} J de calor y realiza {work} J de trabajo sobre su entorno. Sin otros intercambios de energía, ¿cuál es la variación de su energía interna?',
      energy-work,[energy+work,work-energy,energy,-work,work],
      ['Usa la convención Q positivo si entra calor y W positivo si el sistema realiza trabajo. En ella, ΔU = Q − W.',
       f'Sustituye Q = {energy} J y W = {work} J. La variación resulta {energy} − {work} = {fmt(energy-work)} J.'],
      'El trabajo realizado hacia afuera extrae energía del sistema. Un resultado negativo indica que la energía interna disminuye incluso si el sistema recibió calor.','t3_3','J')

for r1,r2,v in [(3,6,12),(4,12,24),(6,12,20),(8,8,12),(10,15,30)]:
    req=Fr(r1*r2,r1+r2)
    current=Fr(v,1)/req
    assert current==Fr(v,r1)+Fr(v,r2)
    n(2,'Resistencias en paralelo',f'Dos resistencias ideales de {r1} Ω y {r2} Ω se conectan en paralelo a una fuente ideal de {v} V. ¿Qué corriente total entrega la fuente?',
      current,[Fr(v,r1),Fr(v,r2),Fr(v,r1+r2),req,current+1,current*2],
      [f'En una conexión en paralelo las dos resistencias están sometidas al mismo voltaje de {v} V.',
       f'La ley de Ohm da las corrientes de rama I₁ = {v}/{r1} = {fmt(Fr(v,r1))} A e I₂ = {v}/{r2} = {fmt(Fr(v,r2))} A.',
       f'La corriente suministrada por la fuente es la suma de las de rama, {fmt(current)} A.'],
      f'La resistencia equivalente es {fmt(req)} Ω, menor que la más pequeña. Dividir {v} V entre ese valor también da {fmt(current)} A.','t10_2','A')

for r1,r2,v in [(2,4,12),(3,6,18),(4,8,24),(5,7,36),(6,9,45)]:
    i=v//(r1+r2)
    n(1,'Divisor de tensión',f'Una fuente de {v} V alimenta dos resistencias de {r1} Ω y {r2} Ω conectadas en serie. Si los conductores son ideales, ¿cuál es la caída de tensión en la de {r2} Ω?',
      i*r2,[i*r1,i,v,r1+r2,2*i*r2,r2+1],
      [f'La resistencia equivalente es {r1} + {r2} = {r1+r2} Ω.',
       f'La corriente común es I = {v}/{r1+r2} = {i} A.',
       f'La caída buscada resulta V₂ = I × R₂ = {i} × {r2} = {i*r2} V.'],
      f'La otra resistencia recibe {i*r1} V. Las caídas suman {v} V, como exige la conservación de energía en el circuito ideal.','t10_2','V')

for power_,hours,days,rate in [(100,4,30,0.6),(120,5,20,0.8),(80,5,30,0.7),(200,3,20,0.75),(150,4,25,0.8)]:
    kwh=power_*hours*days/1000
    cost=round(kwh*rate,7)
    num('F',2,'Energía eléctrica y consumo',f'Un equipo de {power_} W se usa {hours} horas diarias durante {days} días. Si cada kWh cuesta S/ {fmt(rate)}, ¿cuál es el costo atribuible a ese consumo, sin cargos fijos?',
      cost,[kwh,cost*10,cost*2,cost/2,cost*1000],
      [f'Convierte la potencia a kilowatts. {power_} W equivalen a {fmt(power_/1000)} kW.',
       f'El tiempo total es {hours} × {days} = {hours*days} h. El consumo es {fmt(power_/1000)} × {hours*days} = {fmt(kwh)} kWh.',
       f'Multiplica el consumo por la tarifa. El importe es S/ {fmt(kwh)} × {fmt(rate)} = S/ {fmt(cost)}.'],
      'Un kWh es una unidad de energía y un kW mide potencia. La tarifa del ejercicio se aplica a la energía acumulada, no a la potencia nominal.','t9_5',prefix='S/ ')

for q0,f0 in [(2,10),(3,12),(4,24),(5,40),(6,54)]:
    field=f0*1000//q0
    n(1,'Campo eléctrico',f'Una carga de prueba positiva de {q0} μC experimenta una fuerza eléctrica de {f0} mN. ¿Cuál es el módulo del campo eléctrico en su posición?',
      field,[f0/q0,field*10,field/10,f0*q0,field*1000],
      [f'Convierte las unidades. La carga es {q0} × 10⁻⁶ C y la fuerza es {f0} × 10⁻³ N.',
       'El módulo del campo eléctrico se define como la fuerza por unidad de carga de prueba positiva. Entonces E = F/q.',
       f'Divide los valores. E = ({f0}/{q0}) × 10³ = {field} N/C.'],
      'El factor 10³ surge de dividir milinewtons entre microcoulombs. Olvidarlo haría que el resultado fuese mil veces menor.','t5_4','N/C')

for init,m,n0 in [(12,2,3),(18,3,2),(24,2,4),(45,5,3),(36,3,4)]:
    result=Fr(init*m,n0*n0)
    n(3,'Escala de la ley de Coulomb',f'Dos cargas puntuales ejercen entre sí una fuerza de módulo {init} N. Una de las cargas se multiplica por {m} y la separación se multiplica por {n0}. El resto se mantiene. ¿Cuál es el nuevo módulo de la fuerza?',
      result,[Fr(init*m,n0),Fr(init,n0*n0),init*m*n0,Fr(init*n0*n0,m),init,result*2],
      ['La fuerza electrostática es proporcional al producto de las cargas y al inverso del cuadrado de su separación.',
       f'El cambio de carga multiplica por {m}. El cambio de distancia divide por {n0}² = {n0*n0}.',
       f'Aplica ambos factores al valor inicial. F nueva = {init} × {m}/{n0*n0} = {fmt(result)} N.'],
      'No se necesita el valor de la constante eléctrica. Al comparar dos situaciones en el mismo medio, el factor común se cancela.','t5_3','N')

for c0,v0 in [(2,12),(4,9),(5,5),(8,6),(10,15)]:
    n(1,'Capacitancia',f'Un condensador ideal de capacitancia {c0} μF tiene una diferencia de potencial de {v0} V entre sus placas. ¿Qué módulo de carga hay en cada una?',
      c0*v0,[Fr(c0,v0),Fr(v0,c0),c0+v0,2*c0*v0,0,c0*v0+1],
      [f'Por definición C = Q/V. Despeja el módulo de la carga, Q = CV.',
       f'El producto de microfaradios por voltios da microcoulombs. Calcula Q = {c0} × {v0} = {c0*v0} μC.'],
      'Las placas presentan cargas de signos opuestos y del mismo módulo. La carga neta de las dos juntas sería cero, pero aquí se pregunta por cada placa.','t8_1','μC')

for n1,n2,sine in [(1,1.5,0.6),(1,1.2,0.6),(1.5,1,0.4),(1.6,1,0.5),(1.25,1,0.4)]:
    result=round(n1*sine/n2,7)
    n(2,'Ley de Snell',f'Un rayo de luz pasa de un medio de índice {fmt(n1)} a otro de índice {fmt(n2)}. Si el seno del ángulo de incidencia es {fmt(sine)}, calcula el seno del ángulo de refracción. Mide ambos ángulos desde la normal.',
      result,[sine,round(1-sine,7),round(result/2,7),round(result+0.1,7),round(result-0.1,7),0.2,0.9],
      ['La ley de Snell establece n₁ sen θ₁ = n₂ sen θ₂, con los ángulos medidos respecto de la normal.',
       f'Despeja el seno refractado. sen θ₂ = {fmt(n1)} × {fmt(sine)}/{fmt(n2)} = {fmt(result)}.'],
      'Al pasar a un índice mayor la luz se acerca a la normal y disminuye el seno. Al pasar a un índice menor ocurre lo contrario si se produce refracción.','o1_3','')

for focus,obj in [(10,30),(12,20),(15,25),(18,36),(20,60)]:
    image=Fr(focus*obj,obj-focus)
    n(3,'Lentes delgadas',f'Una lente convergente de distancia focal {focus} cm forma una imagen real de un objeto situado a {obj} cm de ella. En la aproximación de lente delgada, ¿a qué distancia de la lente aparece la imagen?',
      image,[Fr(focus*obj,focus+obj),obj-focus,obj+focus,focus,2*focus,image+1],
      [f'Para objeto e imagen reales usa 1/f = 1/dₒ + 1/dᵢ. Los datos son f = {focus} cm y dₒ = {obj} cm.',
       f'Aísla el término de imagen. 1/dᵢ = 1/{focus} − 1/{obj} = {fmt(1/image)} en cm⁻¹.',
       f'Invierte la fracción para hallar la distancia. El resultado es {fmt(image)} cm.'],
      'El objeto se ubica más lejos que el foco y el valor de la distancia de imagen es positivo. Ambas condiciones concuerdan con una imagen real.','o2_4','cm')
