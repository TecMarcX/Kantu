"""Química general de ingreso. Cálculos simbólicos y problemas de papel y lápiz."""
from bank import add,num,fmt,Fr,power,sub,signed
from math import gcd

def n(level,topic,stem,ans,other,steps,exp,ref,unit=''):
    num('Q',level,topic,stem,ans,other,steps,exp,ref,' '+unit if unit else '')
def q(*a,**kw):add('Q',*a,**kw)

ions=[('Na',11,23,1),('Mg',12,24,2),('Al',13,27,3),('Cl',17,35,-1),('O',8,18,-2)]
for symbol,z,a,c in ions:
    charge=(power(abs(c)) if abs(c)>1 else '')+('⁺' if c>0 else '⁻')
    neut=a-z
    electrons=z-c
    def pair(n,e):return f'{n} neutrones y {e} electrones'
    options=list(dict.fromkeys([pair(neut,electrons),pair(neut,z),pair(a,electrons),pair(z,neut),pair(neut,z+c),pair(a,z),pair(z,electrons)]))[:5]
    q(1,'Número másico e iones',f'El ion {symbol}{charge} tiene número atómico Z = {z} y número másico A = {a}. ¿Qué composición presenta?',
      options,
      [f'El número atómico fija los protones, {z}. Los neutrones se obtienen por diferencia A − Z = {a} − {z} = {neut}.',
       f'La carga del ion, en unidades elementales, es protones menos electrones. Por eso el número de electrones vale {z} − ({fmt(c)}) = {electrons}.',
       f'El ion tiene {neut} neutrones y {electrons} electrones. Su carga neta es {z} − {electrons} = {fmt(c)}.'],
      'Al formar un ion cambia la población electrónica. El número de protones identifica al elemento y la masa indicada corresponde a la suma de protones y neutrones.','q2_3')

for a,b,part in [(10,11,20),(20,22,90),(35,37,75),(63,65,70),(78,80,30)]:
    mass=round((a*part+b*(100-part))/100,5)
    reverse=round((a*(100-part)+b*part)/100,5)
    n(2,'Abundancia isotópica',f'Un modelo simplificado usa dos isótopos de masas {a} u y {b} u. Sus abundancias son {part} % y {100-part} %, en ese orden. ¿Qué masa atómica media predice?',
      mass,[reverse,(a+b)/2,a,b,mass+1],
      [f'Convierte las abundancias en proporciones. Son {fmt(part/100)} y {fmt((100-part)/100)} y suman 1.',
       f'La media ponderada es {a} × {fmt(part/100)} + {b} × {fmt((100-part)/100)}.',
       f'Los aportes son {fmt(a*part/100)} u y {fmt(b*(100-part)/100)} u. Al sumarlos se obtiene {fmt(mass)} u.'],
      'La masa media debe quedar entre las dos masas isotópicas y más cerca del isótopo con mayor abundancia. La media simple solo serviría para abundancias iguales.','q2_3','u')

for el,z,last,period,group in [('Na',11,1,3,1),('Mg',12,2,3,2),('Al',13,3,3,13),('Si',14,4,3,14),('Cl',17,7,3,17)]:
    q(1,'Electrones de valencia',f'Un átomo neutro de {el}, Z = {z}, está en su estado fundamental. ¿Cuántos electrones tiene en el nivel principal más externo?',
      [str(v) for v in dict.fromkeys([last,z,8,10,18,6,5])][:5],
      [f'El átomo neutro tiene {z} electrones. En los niveles n = 1 y n = 2 se distribuyen 2 y 8, respectivamente.',
       f'Quedan {z} − 10 = {last} en el nivel n = 3. Ese es el nivel más externo ocupado.',
       f'La distribución por niveles es 2, 8, {last}. Corresponde al grupo {group} y al periodo {period}.'],
      'La cantidad de electrones externos coincide con los de valencia en estos elementos representativos. El número de niveles ocupados determina el periodo.','q6_4')

for symbol,formula,cation,anion,a,b in [('Mg','MgCl₂',2,1,1,2),('Al','Al₂O₃',3,2,2,3),('Na','Na₂O',1,2,2,1),('Ca','Ca₃N₂',2,3,3,2),('Al','AlF₃',3,1,1,3)]:
    anion_name={'MgCl₂':'Cl','Al₂O₃':'O','Na₂O':'O','Ca₃N₂':'N','AlF₃':'F'}[formula]
    def ion(sym,mult,charge):return sym+(power(mult) if mult>1 else '')+charge
    def group(x,y):return symbol+(sub(x) if x>1 else '')+anion_name+(sub(y) if y>1 else '')
    assert formula==group(a,b) and a*cation==b*anion
    opts=list(dict.fromkeys([formula,group(b,a),group(1,1),group(a+1,b),group(a,b+1),group(a+1,b+2),group(a+2,b+1)]))[:5]
    q(2,'Neutralidad eléctrica',f'En un compuesto iónico formado solo por {ion(symbol,cation,"⁺")} y {ion(anion_name,anion,"⁻")}, ¿cuál es la fórmula de la unidad neutra con los menores subíndices enteros?',
      opts,
      [f'Cada catión aporta {cation} unidades de carga positiva y cada anión aporta {anion} de carga negativa.',
       f'La menor carga total que ambos tipos pueden compensar es mcm({cation}, {anion}) = {a*cation}.',
       f'Se requieren {a} unidades de {symbol} y {b} de {anion_name}. Comprueba {a} × {cation} − {b} × {anion} = 0. La fórmula es {formula}.'],
      'El subíndice indica la cantidad de iones de cada especie en la proporción mínima. Cuando el subíndice vale uno, se omite.','q2_6')

for compound,formula,hint,mass,t in [
 ('agua','H₂O','2 × 1 + 16',18,2),('dióxido de carbono','CO₂','12 + 2 × 16',44,1.5),
 ('glucosa','C₆H₁₂O₆','6 × 12 + 12 × 1 + 6 × 16',180,0.5),
 ('carbonato de calcio','CaCO₃','40 + 12 + 3 × 16',100,2.5),('cloruro de sodio','NaCl','23 + 35,5',58.5,2)]:
    data={'H₂O':'H = 1, O = 16','CO₂':'C = 12, O = 16','C₆H₁₂O₆':'C = 12, H = 1, O = 16','CaCO₃':'Ca = 40, C = 12, O = 16','NaCl':'Na = 23, Cl = 35,5'}[formula]
    sample=mass*t
    n(1,'Masa molar y cantidad de sustancia',f'Una muestra contiene {fmt(sample)} g de {compound} ({formula}). ¿Qué cantidad de sustancia representa? Considera las masas molares atómicas en g/mol, {data}.',
      t,[mass,sample,1/t if t in (2,0.5) else t+1,t*2,t/2,t+2],
      [f'Suma las contribuciones de cada elemento. La masa molar de {formula} es {hint} = {fmt(mass)} g/mol.',
       'La cantidad de sustancia se obtiene dividiendo la masa de la muestra entre la masa molar.',
       f'Así, n = {fmt(sample)} g ÷ {fmt(mass)} g/mol = {fmt(t)} mol.'],
      'Los subíndices de la fórmula multiplican las masas molares de los elementos correspondientes. Cuando las unidades de masa se cancelan, queda la cantidad en moles.','q3_1','mol')

for formula,mass,atom,count,atom_mass in [('H₂O',18,'O',1,16),('CO₂',44,'C',1,12),('C₆H₁₂O₆',180,'C',6,12),('CaCO₃',100,'O',3,16),('C₂H₆O',46,'H',6,1)]:
    p=round(100*count*atom_mass/mass,1)
    n(2,'Composición porcentual',f'La masa molar de {formula} es {mass} g/mol y la del elemento {atom} es {atom_mass} g/mol. ¿Cuál es el porcentaje en masa de {atom} en el compuesto, redondeado a una cifra decimal si es necesario?',
      p,[round(100-p,1),count*atom_mass,round(100*atom_mass/mass,1),round(p/2,1),round(p/10,1),p-1],
      [f'Una unidad de {formula} contiene {count} {"átomo" if count==1 else "átomos"} de {atom}. En un mol de compuesto, este elemento aporta {count} × {atom_mass} = {count*atom_mass} g.',
       f'Divide la masa del elemento entre la masa total y multiplica por 100. Se obtiene ({count*atom_mass}/{mass}) × 100.',
       f'Redondeando solo al final, el porcentaje es {fmt(p)} %.'],
      'El porcentaje másico depende tanto del número de átomos de cada elemento como de la masa de cada átomo. Contar solo átomos daría otra proporción.','q3_2','%')

for ratio in [(1,2,1),(2,4,1),(2,6,1),(3,8,1),(2,4,2)]:
    # Masas ficticias para obtener una fórmula a partir de una razón molar.
    c,h,o=ratio
    g=gcd(*ratio)
    def emp(x,y,z):return ''.join(el+(sub(ct) if ct!=1 else '') for el,ct in zip(('C','H','O'),(x,y,z)))
    correct=emp(c//g,h//g,o//g)
    opts=list(dict.fromkeys([correct,emp(2*c,2*h,2*o),emp(c,h+1,o),emp(c+1,h,o),emp(h,c,o),emp(c,h,o+1)]))[:5]
    classdata=f'{12*c} g de C, {h} g de H y {16*o} g de O'
    q(2,'Fórmula empírica',f'Una sustancia contiene únicamente {classdata}. Toma C = 12, H = 1 y O = 16 en g/mol. ¿Cuál es la fórmula empírica?',
      opts,
      [f'Convierte las masas en cantidades de sustancia. C aporta {12*c}/12 = {c} mol, H aporta {h}/1 = {h} mol y O aporta {16*o}/16 = {o} mol.',
       f'La razón entre las cantidades de C, H y O es {c} a {h} a {o}. Simplifica sus tres términos por el divisor común máximo, {g}.',
       f'La proporción mínima es {c//g} a {h//g} a {o//g}. Por ello la fórmula empírica es {correct}.'],
      'La fórmula empírica representa una proporción mínima. Para conocer la fórmula molecular de una sustancia molecular también se necesitaría su masa molar.','q3_2')

for amount,vol in [(0.1,250),(0.25,500),(0.3,750),(0.4,200),(0.15,300)]:
    result=amount*1000/vol
    n(1,'Molaridad',f'En un ejercicio se tienen {fmt(amount)} mol de soluto en {vol} mL de disolución acuosa. ¿Cuál es la concentración molar?',
      result,[result/1000,result*10,amount,result/2,result*2,result+0.1],
      [f'Convierte el volumen de disolución en litros. {vol} mL = {fmt(vol/1000)} L.',
       f'La molaridad es cantidad de soluto entre volumen final de disolución. Divide {fmt(amount)} mol entre {fmt(vol/1000)} L.',
       f'El cociente es {fmt(result)} mol/L.'],
      'El volumen de referencia corresponde a la disolución completa. La conversión de mililitros a litros es indispensable para expresar una molaridad.','q3_3','mol/L')

for c1,v1,v2 in [(0.8,25,100),(0.6,50,150),(0.5,80,200),(1.2,40,120),(1.5,60,300)]:
    c2=round(c1*v1/v2,8)
    n(2,'Conservación del soluto',f'Un modelo de dilución conserva todo el soluto de {v1} mL de agua azucarada a {fmt(c1)} mol/L, pero aumenta el volumen final a {v2} mL. ¿Cuál es la concentración resultante?',
      c2,[c1*v2/v1,c1,c2/2,c2*2,c2+0.1,c2+0.2],
      ['La cantidad de azúcar no cambia durante la dilución. Por tanto, las concentraciones y los volúmenes cumplen C₁V₁ = C₂V₂.',
       f'Despeja C₂ = C₁V₁/V₂. En el cociente de volúmenes se cancelan las mismas unidades de mL.',
       f'Calcula {fmt(c1)} × {v1}/{v2} = {fmt(c2)} mol/L.'],
      'Aumentar el volumen mientras la cantidad de soluto se conserva hace que la concentración disminuya. El dato final es el volumen de la mezcla completa.','q3_3','mol/L')

for a,b in [(12,88),(15,60),(18,102),(25,175),(45,255)]:
    p=a*100/(a+b)
    n(1,'Porcentaje masa a masa',f'Una mezcla homogénea contiene {a} g de azúcar y {b} g de agua, sin otros componentes. ¿Cuál es su porcentaje en masa de azúcar?',
      p,[a,b,p/2,p*2,p+5,p-1],
      [f'El denominador es la masa total de la disolución. Suma {a} + {b} = {a+b} g.',
       f'Divide la masa del azúcar entre la masa total. Multiplica la fracción {a}/{a+b} por 100 para obtener {fmt(p)} %.'],
      'Usar solo la masa del agua como denominador compararía soluto y disolvente. El porcentaje solicitado compara una parte con el total.','q3_4','%')

for v1,p1,p2 in [(6,2,3),(10,3,2),(8,4,2),(12,2,8),(15,2,5)]:
    v2=p1*v1//p2
    n(1,'Ley de Boyle',f'Un gas ideal ocupa {v1} L a {p1} atm de presión absoluta. Sin modificar la cantidad de gas ni la temperatura, la presión pasa a {p2} atm. ¿Qué volumen ocupa ahora?',
      v2,[Fr(v1*p2,p1),p1*v1,Fr(v1,p2),v1,v2+1,v2+2],
      ['A temperatura y cantidad de sustancia constantes, la presión absoluta es inversamente proporcional al volumen. El producto PV se mantiene.',
       f'De P₁V₁ = P₂V₂ se obtiene V₂ = {p1} × {v1}/{p2} = {v2} L.'],
      f'Verifica los productos de presión por volumen. Tanto el inicial como el final valen {p1*v1} atm·L.','q9_2','L')

for v1,initial,final in [(4,27,177),(6,27,127),(9,27,227),(5,-23,27),(8,127,27)]:
    v2=Fr(v1*(final+273),initial+273)
    n(2,'Ley de Charles',f'Un gas ideal de cantidad fija ocupa {v1} L a {fmt(initial)} °C. Su presión se mantiene y la temperatura cambia a {final} °C. Calcula el nuevo volumen usando T(K) ≈ t(°C) + 273.',
      v2,[Fr(v1*(initial+273),final+273),v1,abs(Fr(v1*final,initial)),2*v1,v2+1,v2+2],
      [f'Convierte a escala absoluta. Las temperaturas son {initial+273} K y {final+273} K.',
       f'Con presión constante se conserva V/T. Despeja V₂ = V₁T₂/T₁.',
       f'Sustituye {v1} × {final+273}/{initial+273}. El resultado es {fmt(v2)} L.'],
      'Una razón de temperaturas en Celsius no representa la razón de temperaturas absolutas. Las leyes de los gases requieren la escala kelvin.','q9_2','L')

for initial in [2,4,6,8,10]:
    grams=initial*100
    expected=initial*44
    n(2,'Relación estequiométrica',f'En el modelo CaCO₃ → CaO + CO₂, se transforman completamente {grams} g de CaCO₃ puro. Toma M(CaCO₃) = 100 g/mol y M(CO₂) = 44 g/mol. ¿Qué masa de CO₂ corresponde a esa transformación?',
      expected,[initial*56,initial,grams,expected/2,expected*2],
      [f'La cantidad de CaCO₃ es {grams}/100 = {initial} mol.',
       f'La igualdad estequiométrica indica un mol de CO₂ por cada mol de CaCO₃. Se producen {initial} mol de CO₂.',
       f'Convierte de moles a masa. m = {initial} × 44 = {expected} g.'],
      f'Los {grams-expected} g restantes corresponden al CaO. La suma de masas de ambos productos concuerda con los {grams} g iniciales.','q4_3','g')

for expected,real in [(80,64),(150,120),(240,180),(50,45),(320,272)]:
    perf=real*100/expected
    n(1,'Rendimiento porcentual',f'Un cálculo estequiométrico predice {expected} g de producto. En un registro se informan {real} g de producto puro recuperado. ¿Cuál es el rendimiento porcentual?',
      perf,[100-perf,expected-real,real,perf/2,perf+5,perf-5],
      [f'La cantidad teórica fija la referencia del 100 %. Divide la cantidad real entre esa referencia.',
       f'El cociente es {real}/{expected} = {fmt(perf/100)}. Al multiplicar por 100 se obtiene {fmt(perf)} %.'],
      'El porcentaje de producto no recuperado sería el complemento hasta 100 %. El rendimiento compara directamente lo recuperado con lo esperado.','q4_4','%')

for value in [3,4,5,6,8]:
    n(1,'Escala de pH',f'Para una disolución diluida se aproxima el pH mediante −log₁₀[H₃O⁺], usando la concentración en mol/L. Si [H₃O⁺] = 10{power(-value)} mol/L, ¿qué pH se obtiene?',
      value,[-value,14-value,value+1,value-1,10],
      [f'El logaritmo decimal de 10{power(-value)} es el exponente, −{value}.',
       f'La definición del pH introduce un signo negativo adicional. El valor es −(−{value}) = {value}.'],
      'La escala es logarítmica. Si la concentración se multiplica por diez, el valor de pH de este modelo desciende una unidad.','q14_2')

for t in [2,3,4,5,6]:
    n(2,'Hidrocarburos saturados',f'Un alcano acíclico tiene {t} átomos de carbono por molécula. ¿Cuántos átomos de hidrógeno contiene cada molécula?',
      2*t+2,[2*t,2*t-2,t,4*t,2*t+1,2*t+3],
      [f'Para un alcano de cadena abierta, todos los enlaces entre carbonos son simples. La fórmula general es CₙH₂ₙ₊₂.',
       f'Con n = {t}, el número de hidrógenos vale 2 × {t} + 2 = {2*t+2}. La fórmula es C{sub(t)}H{sub(2*t+2)}.'],
      'Una cadena de n carbonos posee n − 1 enlaces entre carbonos. Cada uno ocupa dos valencias, por lo que quedan 4n − 2(n − 1) = 2n + 2 para hidrógenos.','q20_1')
