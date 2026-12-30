"""Esquemas para analizar y adaptar los movimientos de sexto de primaria."""
from figures import SVG,ink as tinta,gray as gris,blue as azul,mint as verde,red as rojo,white as blanco,violet as violeta,gold as oro,orange as naranja
from tecnologia_quinto import texto,tabla,menta,cielo,lila,arena,oscuro,rosa
from movimiento_quinto import persona,suelo,letra,etiqueta,piel,noche
from math import sin,cos,pi

salas=[144,360,576]
celeste='#68c7dc'
coral='#ab383e'
cobre='#955d13'

def frente(d,x,y,k=1,acciones=(0,0),color=azul,espalda=False,sentado=False):
    def punto(a,b):return x+a*k,y+b*k
    def trazo(a,b,c,ancho):d.line(*punto(*a),*punto(*b),c,ancho*k)
    brazos=[((26,-70),(30,-47)),((39,-100),(42,-126)),((38,-78),(62,-75)),((37,-56),(17,-42)),((39,-104),(62,-106)),((18,-73),(5,-61)),((40,-85),(62,-89))]
    if sentado:
        d.box(x-38*k,y-112*k,k*76,k*74,arena,6,cobre,3)
        for i in [-1,1]:trazo((i*32,-42),(i*32,-3),cobre,6)
    for i in [-1,1]:
        rodilla=(i*(18 if sentado else 14),-37 if sentado else -27)
        trazo((i*9,-50),rodilla,noche,14)
        trazo(rodilla,(i*17,-6),noche,11)
        trazo((i*16,-5),(i*25,-5),oscuro,8)
    d.box(x-20*k,y-97*k,40*k,50*k,color,9)
    for i,a in zip([-1,1],acciones):
        c,m=brazos[a]
        codo=(c[0]*i,c[1]);mano=(m[0]*i,m[1])
        trazo((16*i,-91),codo,color,12)
        trazo(codo,mano,piel,8)
        d.dot(*punto(*mano),6*k,piel)
    d.dot(*punto(0,-117),17*k,noche if espalda else piel)
    if not espalda:
        for i in [-1,1]:d.dot(*punto(6*i,-119),1.8*k,noche)
        d.path(f'M{x-k*8} {y-k*112} q{k*8} {k*5} {k*16} 0','none',noche,1.6*k)
        d.path(f'M{x-k*17} {y-k*120} q{k*15} {-k*32} {k*34} 0 q{-k*9} {-k*7} {-k*13} {-k*4}Z',noche)

def cuentas(d,filas,y=32,alto=48):
    total=len(filas[0][1]);paso=483/total
    for i in range(total):texto(d,189+paso*(i+.5),y+15,i+1,paso-6,gris,19)
    for j,(titulo,letras) in enumerate(filas):
        a=y+25+j*alto
        texto(d,106,a+alto*.5+6,titulo,149,tinta,20)
        for i,v in enumerate(letras):
            color=blanco if v in ['·','—','P'] else [cielo,menta,lila][j%3]
            d.box(189+paso*i,a,paso-4,alto-3,color,5,gris,1)
            texto(d,189+paso*(i+.5)-2,a+alto*.5+6,v,paso-10,coral if v in ['P','?'] else tinta,22)

def control(d,n):
    if n==1:
        for i,x in enumerate([195,525]):
            suelo(d,x,193,226)
            frente(d,x,190,1.15,(0,1) if not i else (1,0),verde if not i else violeta,not i)
            letra(d,x+(88 if not i else -88),56,'D',violeta,21)
            etiqueta(d,x,['De espaldas','De frente'][i])
        return 'La D señala la derecha de quien hace el gesto'
    if n==2:
        for i,x in enumerate(salas):
            d.box(x-95,43,190,147,cielo,8)
            for a,v in zip([-63,0,63],['I','C','D']):texto(d,x+a,72,v,39,gris,20)
            d.line(x-61,124,x+61,124,azul,4)
            d.box(x-60+60*i-20,104,40,39,oro,6,cobre,2)
            etiqueta(d,x,['1 · Traslada','2 · Apoya','3 · Continúa'][i],192)
        return 'Vista propia · pasar la tarjeta de un lado al otro'
    if n==3:
        cuentas(d,[('Figura',['Sol','Luna','Luna','Sol']),('Regla A','IDDI'),('Regla B','DII?')])
        etiqueta(d,363,'I · izquierda        D · derecha',490)
        return 'El mismo dibujo recibe una respuesta diferente'
    if n==4:
        cuentas(d,[('Mano','IDID'),('Talón','IDDI')],39,69)
        etiqueta(d,360,'I · izquierda          D · derecha',510)
        return '¿En qué cuenta se empieza a usar lados opuestos?'
    if n==5:
        for i,x in enumerate(salas):
            d.box(x-93,48,186,131,menta,8)
            d.line(x,56,x,171,gris,2)
            for lado in [-1,1]:
                inicio=x+lado*(62 if i==1 else 19)
                d.dot(inicio,112,11,azul if lado<0 else violeta)
                if i<2:d.arrow(inicio,112,x+lado*(19 if i==1 else 62),112,azul if lado<0 else violeta,4)
            etiqueta(d,x,['Separar','Acercar','Reposo'][i],186)
        return 'Dos manos, sentidos opuestos y un mismo centro'
    if n==6:
        cuentas(d,[('Previsto','IDPIDP'),('Ensayo','IDPDIP')],39,70)
        etiqueta(d,360,'I · izquierda      D · derecha      P · pausa',603)
        return 'Compara el primer movimiento tras la pausa'

def avance(d,n):
    if n==7:
        for x,cruza in [(189,True),(531,False)]:
            d.box(x-120,34,240,160,cielo,7)
            d.line(x,47,x,180,gris,2)
            d.oval(x,119,70,27,azul)
            d.dot(x,110,25,noche)
            for i in [-1,1]:
                d.arrow(x+i*60,105,x+i*(16 if cruza else 60),50,coral if cruza else verde,5)
            etiqueta(d,x,'A · Hacia el centro' if cruza else 'B · Hacia delante',275)
        return 'Vista superior · dos recorridos posibles de las manos'
    if n==8:
        for j,valores in enumerate([[3,3,3],[2,3,4]]):
            y=67+96*j
            letra(d,61,y,'AB'[j])
            for i,cantidad in enumerate(valores):
                x=109+i*191
                d.box(x,y-32,178,64,[cielo,menta,lila][i],7)
                for a in range(cantidad):
                    u=x+91+(a-(cantidad-1)/2)*39
                    d.oval(u,y+6*(-1)**(a+sum(valores[:i])),9,17,azul if (a+sum(valores[:i]))%2==0 else violeta)
        etiqueta(d,360,'Cada recuadro representa el mismo tiempo',590)
        return 'Cada óvalo representa un apoyo del pie'
    if n==9:
        for y,inicio,v in [(71,494,'A'),(165,314,'B')]:
            letra(d,58,y,v)
            d.box(96,y-28,539,56,cielo,6)
            d.box(inicio,y-28,578-inicio,56,menta,2)
            d.line(578,y-34,578,y+34,noche,5)
            d.arrow(120,y,inicio-12,y,azul,5)
            d.line(inicio,y-26,inicio,y+26,verde,4)
            d.box(582,y-28,69,56,arena,2)
        etiqueta(d,360,'Verde · bajar el ritmo      Amarillo · espacio libre',625)
        return 'La línea oscura indica el final previsto de la marcha'
    if n==10:
        for i,y in enumerate([70,169]):
            letra(d,61,y,'AB'[i])
            d.box(97,y-34,548,68,[menta,cielo][i],7)
            x=523 if not i else 165
            frente(d,x,y+30,.45,(0,1) if not i else (0,0),verde if not i else azul)
            if not i:
                for j in range(3):d.oval(334+j*54,y,15-j*2,7,verde)
            else:d.arrow(237,y,563,y,azul,4)
            texto(d,211 if not i else 449,y-9 if i else y+7,'Ya se detuvo' if not i else 'Espera la señal',190,tinta,20)
        return 'Relevo con señal en espacios separados'
    if n==11:
        for x,v,i in zip(salas,['Paso suave','Pausa estable','Salto opcional'],range(3)):
            suelo(d,x,186,158)
            persona(d,x,184,1.02,[3,0,3][i],[.3,0,.87][i],[azul,verde,violeta][i],[0,0,15][i],i==0)
            etiqueta(d,x,v,190)
        return 'Entre el último paso y el pequeño salto'
    if n==12:
        for x,v,i in zip(salas,['Contacto','Amortiguación','Recuperación'],range(3)):
            suelo(d,x,189,156)
            persona(d,x,187,1.14,[6,16,0][i],[.57,.81,.3][i],[azul,verde,violeta][i])
            d.line(x-44,58+[6,16,0][i]*1.14,x-70,58+[6,16,0][i]*1.14,gris,3)
            etiqueta(d,x,v,194)
        return 'Después del contacto, la flexión acompaña el descenso'
    if n==13:
        tabla(d,[['Prueba','Al llegar','Al terminar'],['A','Dos apoyos','Paso extra'],['B','Dos apoyos','Postura cómoda'],['C','Sin salto','Postura cómoda']],606,57,49,32)
        return '¿Qué dato sirve para elegir cómo continuar?'

def bola(d,x,y,r=12):
    d.dot(x,y,r,oro,cobre,1.9)
    d.dot(x-3,y-4,r*.26,blanco)

def guiar(d,n):
    if n==14:
        for i,x in enumerate([196,524]):
            d.box(x-140,43,280,147,cielo,6)
            d.line(x-124,166,x+124,166,noche,4)
            for j in range(6):
                bola(d,x-108+43*j,153-(62*sin(pi*j/5) if i else 0))
            etiqueta(d,x,'A · A ras del piso' if not i else 'B · Por el aire')
        return 'Una pelota blanda en instantes sucesivos'
    if n==15:
        for x,ultimo,nombre in zip(salas,[0,21,44],['A','B','C']):
            d.box(x-82,29,164,168,cielo,7)
            d.box(x-73,111,146,49,menta,3,verde,2)
            d.arrow(x,50,x,93+ultimo,azul,4)
            bola(d,x,114+ultimo,14)
            etiqueta(d,x,nombre,150)
        return 'Vista superior · detener la pelota dentro de la franja'
    if n==16:
        for i,x in enumerate([187,533]):
            d.box(x-129,38,258,157,cielo,8)
            d.box(x-113,148,226,25,menta,3)
            bola(d,x,66,15)
            d.arrow(x,91,x,124,azul,4)
            for signo in [-1,1]:
                a=x+signo*29
                d.line(a,152,a+signo*24,117,piel,14)
                d.line(a,152,a-signo*21,155,piel,13)
                if i:d.arrow(a+signo*52,123,a+signo*52,167,verde,4)
            etiqueta(d,x,['A · Espera','B · Acompaña'][i])
        return 'Sobre una mesa · recibir cerca sin perseguir la pelota'
    if n==17:
        for i,x in enumerate([191,529]):
            d.box(x-140,36,280,161,cielo,7)
            for signo in [-1,1]:d.line(x+signo*55,57,x+signo*55,175,gris,3)
            a=x+95 if i==0 else x+16
            d.box(a-31,50,62,50,menta,5,verde,3)
            d.arrow(x+17,161,a,82,azul,4)
            bola(d,x+17,169)
            etiqueta(d,x,'A · Fuera del pasillo' if not i else 'B · Dentro del pasillo')
        return 'La zona de llegada se adapta al espacio disponible'
    if n==18:
        d.line(62,180,657,180,noche,4)
        d.box(345,182,157,23,menta,0,verde,2)
        for j in range(7):
            bola(d,80+57*j,107-36*sin(pi*j/6)+61*(j/6)**3,10)
        for j in range(1,5):
            bola(d,422+j*48,168-21*sin(j*pi/4),10)
        texto(d,432,80,'Primer contacto',260,azul,22)
        d.arrow(428,92,421,146,azul,4)
        texto(d,589,121,'Reposo',155,verde,22)
        d.arrow(611,129,613,150,verde,4)
        etiqueta(d,423,'Zona elegida',290)
        return 'Llegar al piso y quedar en reposo son hechos distintos'
    if n==19:
        tabla(d,[['Ensayo','Primer contacto','Reposo'],['1','Dentro','Fuera'],['2','Dentro','Dentro'],['3','Antes','Dentro']],628,46,50,30)
        return 'Una misma serie, dos criterios de control'

def expresion(d,n):
    if n==20:
        for i,x in enumerate(salas):
            d.box(x-95,33,190,166,cielo,9)
            d.path(f'M{x-95} 175 q24 -7 47 0 t48 0 t47 0 t48 0 v22 h-190 Z',celeste)
            frente(d,x,172,.96,[(5,5),(6,6),(4,4)][i],[azul,verde,violeta][i])
            etiqueta(d,x,['Reposo','Extensión','Vuelo imaginado'][i],195)
        return 'Un ave de Paracas inspira un gesto original'
    if n==21:
        cuentas(d,[('Grupo Mar','IDID'),('Grupo Sol','DIDI')],37,69)
        etiqueta(d,360,'I · izquierda       D · derecha',520)
        return 'Una pareja inicia con lados distintos sin desplazarse'
    if n==22:
        cuentas(d,[('Primera voz','ABCP··'),('Segunda voz','·ABCP·'),('Tercera voz','··ABCP')])
        etiqueta(d,360,'A · reunir     B · abrir     C · volver     P · pausa',610)
        return 'Entradas sucesivas para formar una ola'
    if n==23:
        for x,i in zip(salas,[0,1,2]):
            frente(d,x,193,1.11,[(2,2),(0,1),(1,0)][i],[verde,violeta,azul][i])
            if i<2:d.arrow(x+74,113,x+137,113,cobre,4)
            etiqueta(d,x,['Propone','Responde','Guía el cierre'][i],185)
        return 'Cada persona aporta una decisión corporal'
    if n==24:
        for i in range(8):
            x=78+i*80
            d.box(x-31,44,62,133,cielo,6)
            d.box(x-26,65 if i in [2,6] else 123,52,51 if i in [2,6] else 29,violeta if i in [2,6] else azul,6)
            if i in [2,6]:d.star(x,52,17,oro)
            texto(d,x,206,i+1,55,noche,23)
        return 'Las estrellas marcan el gesto que se destaca'
    if n==25:
        for i,x in enumerate(salas):
            d.box(x-91,31,182,168,[cielo,lila,menta][i],8)
            if i==1:
                texto(d,x,101,'?',80,violeta,54)
                texto(d,x,159,'3 y 4',132,noche,23)
            else:
                frente(d,x,144,.8,(5,5) if not i else (6,6),verde)
                texto(d,x,179,'1 y 2' if not i else '5 y 6',133,noche,23)
            etiqueta(d,x,['Inicio acordado','Elección propia','Cierre acordado'][i],193)
        return 'Improvisar en un espacio de dos cuentas'
    if n==26:
        for x,i in zip(salas,range(3)):
            suelo(d,x,193,152)
            frente(d,x,190,1.13,[(4,4),(6,6),(5,1)][i],[verde,azul,violeta][i],False,i>0)
            etiqueta(d,x,['Dos brazos','Con apoyo','Con un lado'][i],186)
        return 'Tres gestos válidos para anunciar la llegada'
    if n==27:
        tabla(d,[['Cuentas','Idea','Recurso'],['1 a 4','Calma','Gesto pequeño'],['5 a 8','Viento','Ola de brazos'],['9 a 12','Encuentro','Señal común']],621,49,50,29)
        return 'Guion corporal para una escena de doce cuentas'

def mot6(codigo):
    numero=int(codigo)
    d=SVG((numero+3)%5)
    d.box(17,12,686,237,blanco,19)
    dibujar=control if numero<=6 else avance if numero<=13 else guiar if numero<=19 else expresion
    d.cap(dibujar(d,numero))
    return d.out()
