"""Juegos de interacción, rutas y apoyos para primero de secundaria."""
from math import hypot
from figures import SVG,ink as tinta,blue as azul,mint as verde,red as rojo,white as blanco,gray as gris,violet as violeta,gold as oro
from tecnologia_quinto import texto,tabla,menta,cielo,lila,arena,oscuro,rosa
from movimiento_sexto import frente
carmin='#983239'
hoja='#136254'
patio='#edf7ea'
cobre='#8a450d'
centros=[142,360,578]

def ficha(d,x,y,letra,color=azul,r=18):
    d.dot(x,y,r,color,blanco,2)
    texto(d,x,y+7,letra,2*r-6,blanco,20)

def cruz(d,x,y):
    d.box(x-18,y-18,36,36,carmin,5)
    for a in [-1,1]:d.line(x-9,y+9*a,x+9,y-9*a,blanco,3)

def flecha(d,a,b,color=hoja,doble=False):
    x,y=a
    h,v=b
    largo=hypot(h-x,v-y)
    k=(h-x)/largo
    m=(v-y)/largo
    d.arrow(x+22*k,y+22*m,h-23*k,v-23*m,color,3)
    if doble:d.arrow(h-22*k,v-22*m,x+23*k,y+23*m,color,3)

def trio(d,n,items):
    for i,((rotulo,det),x) in enumerate(zip(items,centros)):
        d.box(x-96,30,192,196,[cielo,menta,lila][i],12)
        color=[azul,hoja,violeta][i]
        if n in [1,4,5,6,12,31,32,36]:
            frente(d,x,142,.72,[(1,0),(2,2),(0,1),(4,0),(3,5),(2,0)][(n+i)%6],color,sentado=(n+i)%3==2)
        else:
            ficha(d,x,95,i+1,color,31)
        texto(d,x,168,rotulo,177,color,20)
        d.lines(x,198,det,175,49,18,tinta,True,2)
        if i<2:d.arrow(x+97,119,x+119,119,gris,3)

def cultura(d,n,items):
    for i,x in enumerate(centros):
        d.box(x-96,27,192,165,[cielo,menta,lila][i],12)
        if n==8:
            for j in range(i+1):
                for k in range(3-j):
                    a=x-20*(2-j)+k*40
                    y=163-j*41
                    d.box(a-18,y-19,36,38,[azul,hoja,violeta][j],4)
                    texto(d,a,y+7,[1,4,6][j]+k,27,blanco,18)
        if n==9:
            d.box(x-81,73,162,78,blanco,6)
            for j in [0,1]:d.dot(x+50,92+40*j,14,[azul,violeta][j])
            texto(d,x+50,98,'A',20,blanco,16)
            texto(d,x+50,138,'B',20,blanco,16)
            d.dot(x-59,112,13,hoja)
            if i<2:d.arrow(x-39,112,x+25,92+i*40,hoja,3)
            else:cruz(d,x+12,96)
        if n==10:
            for j,rot in enumerate(['I','C','D']):
                d.box(x-80+55*j,65,49,79,hoja if j==[0,2,1][i]else blanco,7)
                texto(d,x-56+55*j,114,rot,35,blanco if j==[0,2,1][i]else gris,27)
        if n==11:
            if i==0:
                d.oval(x,130,49,14,terracota)
                d.path(f'M{x-55} 85 Q{x} 188 {x+55} 85 Z',cobre)
                d.oval(x,85,55,13,arena)
                d.oval(x,85,47,7,cobre)
            elif i==1:
                d.box(x-65,77,130,66,blanco,8)
                texto(d,x,119,'CUENCO',116,azul,22)
            else:frente(d,x,170,.9,(3,3),violeta,False,True)
        texto(d,x,224,items[i][0],184,tinta,21)
terracota='#b45635'

def mapa(d,n):
    d.box(40,34,640,167,patio,10,hoja,2)
    for x in [253,467]:d.line(x,36,x,198,blanco,4)
    planos={
    13:({'A':(112,126),'B':(352,67),'C':(605,126)},['AB','BC'],[(350,126)],'El centro está cerrado. B abre otra línea.'),
    14:({'A':(121,117),'B':(434,68),'C':(434,167)},['AB','AC'],[(411,117)],'Dos apoyos separados ofrecen dos rutas.'),
    15:({'A':(109,151),'B':(327,151),'C':(587,70)},['AB','BC'],[],'B revisa el próximo destino antes del pase.'),
    16:({'A':(454,73),'B':(183,117),'C':(450,165)},['AB','BC'],[(579,76)],'El pase de apoyo permite cambiar la salida.'),
    17:({'A':(125,78),'B':(353,78),'C':(599,154)},['AB','BC'],[],'Primero A con B. Tras la señal, B con C.'),
    18:({'A':(142,156),'B':(357,71),'C':(563,154)},['AB','BC'],[],'Cada apoyo ocupa una franja distinta.'),
    19:({'1':(146,118),'2':(359,118),'3':(576,118)},[],[],'Cada cuadrado representa una zona asignada.'),
    20:({'A':(104,80),'1':(323,80),'2':(555,152)},['A1','12'],[],'1 cubre la primera zona y 2 respalda otra.'),
    21:({'1':(131,80),'2':(351,80),'3':(573,80)},[],[],'El equipo desplaza sus coberturas hacia arriba.'),
    22:({'A':(146,78),'B':(360,78),'C':(575,78),'1':(146,155),'2':(360,155)},[],[],'Dos fichas de cobertura para tres entradas.'),
    23:({'A':(143,117),'B':(360,117),'C':(578,117)},['AB','BC'],[],'Primero se detiene el pase. Luego cambian los roles.'),
    24:({'1':(130,83),'2':(130,154),'3':(575,116)},[],[],'Dos en una franja y una zona sin cubrir.'),
    33:({'A':(114,118),'B':(350,72),'C':(350,163),'D':(601,119)},['AC','CD'],[(350,72)],'Si la estación de arriba cierra, se usa la de abajo.')}
    posiciones,pases,cierres,pie=planos[n]
    if n==19:
        for x in [146,359,576]:d.box(x-70,60,140,116,cielo,4)
    if n==21:
        for k,(x,y)in posiciones.items():
            d.dot(x,157,16,blanco,gris,2)
            d.arrow(x,136,x,103,gris,3)
    if n==24:
        d.box(260,41,200,152,arena,8)
        texto(d,359,131,"?",70,cobre,39)
    for i,p in enumerate(pases):
        a,b=posiciones[p[0]],posiciones[p[1]]
        flecha(d,a,b,hoja if i==0 else violeta)
    for k,(x,y)in posiciones.items():
        if (x,y)not in cierres:ficha(d,x,y,k,azul if k.isalpha()else cobre,19)
    for x,y in cierres:cruz(d,x,y)
    if n==33:texto(d,391,79,'B',32,carmin,18)
    texto(d,360,232,pie,632,tinta,21)

def cancha(d,n):
    d.box(51,39,618,162,patio,5,hoja,3)
    d.line(360,39,360,201,gris,4)
    if n in [25,26,27,28,30]:
        d.line(362,120,664,120,blanco,3)
        d.line(514,41,514,198,blanco,3)
    if n==25:
        ficha(d,154,122,'A')
        for y,x,k in [(79,427,'1'),(160,591,'2')]:
            flecha(d,(154,122),(x,y),hoja)
            ficha(d,x,y,k,hoja)
        pie='1 queda cerca de la divisoria. 2 queda al fondo.'
    if n==26:
        ficha(d,118,160,'A')
        for y,x,k in [(79,586,'1'),(160,586,'2')]:
            flecha(d,(118,160),(x,y),hoja)
            ficha(d,x,y,k,hoja)
        pie='Desde A, 1 cambia de lado y 2 mantiene la franja.'
    if n==27:
        ficha(d,133,120,'A')
        for y,k in [(79,'1'),(161,'2')]:ficha(d,552,y,k,cobre)
        d.box(433,108,164,24,arena,3)
        d.arrow(162,120,480,120,hoja,3)
        pie='En la franja compartida se acuerda quién recibe.'
    if n==28:
        pos=[(118,69),(434,164),(550,77),(618,160)]
        for i,(x,y)in enumerate(pos):
            if i:flecha(d,pos[i-1],pos[i],hoja)
            ficha(d,x,y,'A'if not i else i,azul if not i else cobre)
        pie='1 recibe, 2 prepara y 3 elige cómo devolver.'
    if n==29:
        d.box(54,43,611,153,patio,0)
        d.dot(356,121,15,blanco,gris,3)
        for a,b,k,c in [(208,121,'A',azul),(430,121,'B',cobre)]:
            ficha(d,a,b,k,c)
        d.line(208,166,430,166,gris,2)
        for x in [208,356,430]:d.line(x,159,x,173,gris,3)
        texto(d,281,185,'8 cm',92,tinta,17)
        texto(d,393,185,'4 cm',66,tinta,17)
        pie='Distancias al centro de la referencia blanca.'
    if n==30:
        ficha(d,140,163,'A')
        ficha(d,580,75,'B',cobre)
        flecha(d,(140,163),(580,75),hoja,True)
        pie='La misma trayectoria puede servir a dos metas.'
    texto(d,360,232,pie,640,tinta,21)

def interaccion7(codigo):
    n=int(codigo)
    items,titulo,cuadro=esquemas[n]
    d=SVG(n%5)
    d.box(16,11,688,240,blanco,16)
    if n in [2,3,7,34,35]:
        h=min(53,208/len(cuadro))
        tabla(d,cuadro,650,35,h,131-h*len(cuadro)/2)
    elif n in [8,9,10,11]:cultura(d,n,items)
    elif 13<=n<=24 or n==33:mapa(d,n)
    elif 25<=n<=30:cancha(d,n)
    else:trio(d,n,items)
    d.cap(titulo,tinta)
    return d.out()
esquemas = {1: ([['Elegir', 'Señalar la puerta'], ['Confirmar', 'Acordar el envío'], ['Intercambiar', 'Cambiar de función']],
     'Dos formas de actuar con la misma meta',
     []),
 2: ([['Proponer', 'Elegir un recorrido'], ['Revisar', 'Confirmar la ruta'], ['Mover', 'Ejecutar la decisión']],
     'Cada fila es una ronda completa',
     [['Propone', 'Comprueba', 'Mueve'], ['A', 'B', 'C'], ['B', 'C', 'A'], ['C', 'A', 'B']]),
 3: ([['Detectar', 'Dos códigos sin inicio'], ['Responder', 'Retirar la exclusión'], ['Revisar', 'Dos turnos por código']],
     'Ocho inicios en dos distribuciones ficticias',
     [['Código', 'Primera ronda', 'Nueva ronda'], ['A', '4', '2'], ['B', '4', '2'], ['C', '0', '2'], ['D', '0', '2']]),
 4: ([['Señal', 'Detener la jugada'], ['Cuidado', 'Revisar el entorno'], ['Regreso', 'Confirmar si se desea']],
     'La pausa también forma parte del acuerdo',
     []),
 5: ([['Preguntar', '¿Qué apoyo prefieres?'], ['Esperar', 'Escuchar la elección'], ['Actuar', 'Seguir lo acordado']],
     'Facilitar el acceso conserva la decisión',
     []),
 6: ([['Escuchar', 'Expresar una razón'], ['Probar', 'Iguales oportunidades'], ['Decidir', 'Usar el acuerdo inicial']],
     'Dos ideas pueden someterse al mismo criterio',
     [['Ruta', 'Llegadas', 'Confirmaciones'], ['Directa', '3 de 3', '1 de 3'], ['Lateral', '2 de 3', '3 de 3']]),
 7: ([['Pasco', 'Encuentro citado por el IPD'], ['Lima', 'Jornada de juegos tradicionales'], ['Aula', 'Variante creada por el grupo']],
     'Cada registro tiene un lugar y un alcance',
     [['Contexto', 'Registro', 'Ejemplo'],
      ['Pasco', 'IPD 2015', 'Fútbol siete'],
      ['Lima', 'IPD 2018', 'Kiwi y ligas'],
      ['Aula', 'Propuesta propia', 'Tarjetas']]),
 8: ([['Base', 'Uno, dos y tres'], ['Fila intermedia', 'Cuatro y cinco'], ['Cierre', 'Seis necesita dos apoyos']],
     'Una tarjeta central habilita dos opciones',
     [['Casilla', 'Apoyos previos'], ['4', '1 y 2'], ['5', '2 y 3'], ['6', '4 y 5']]),
 9: ([['Destino A', 'Opción superior'], ['Destino B', 'Opción inferior'], ['Cierre de A', 'Confirmar B antes del turno']],
     'La ruta se revisa antes de mover la ficha',
     []),
 10: ([['Turno uno', 'I de izquierda'], ['Turno dos', 'D de derecha'], ['Turno tres', 'C de centro']],
      'El orden depende de las tarjetas de turno',
      []),
 11: ([['Forma', 'Observar el cuenco'], ['Palabra', 'Elegir su nombre'], ['Gesto propio', 'Representar la curva abierta']],
      'La clase añade una pista a la memoria visual',
      []),
 12: ([['Detener', 'Frenar la burla'], ['Acompañar', 'Pedir apoyo al docente'], ['Elegir', 'Ofrecer formas de participar']],
      'El respeto permite compartir las variantes',
      []),
 13: ([['A · Inicio', 'Revisar la línea directa'], ['B · Apoyo', 'Controlar antes de seguir'], ['C · Destino', 'Confirmar la recepción']],
      'Un apoyo permite rodear la zona cerrada',
      []),
 14: ([['A · Lectura', 'Ver las dos opciones'], ['B · Arriba', 'Esperar confirmación'], ['C · Abajo', 'Alternativa disponible']],
      'La amplitud ofrece más de una salida',
      []),
 15: ([['Antes', 'Identificar el destino'], ['Durante', 'Recibir la ficha en B'], ['Después', 'Revisar la opción C']],
      'Observar y controlar ayudan a continuar',
      []),
 16: ([['A · Cierre', 'La vía superior está ocupada'], ['B · Respaldo', 'Se permite volver atrás'], ['C · Continuación', 'Nueva ruta disponible']],
      'Ceder espacio para recuperar una salida',
      []),
 17: ([['A entrega', 'B confirma disponibilidad'], ['B controla', 'Mostrar la señal después'], ['C responde', 'Habilitar el segundo pase']],
      'Una ruta válida también necesita su momento',
      []),
 18: ([['Franja uno', 'A prepara la salida'], ['Franja dos', 'B controla la ficha'], ['Franja tres', 'C confirma el destino']],
      'La franja central exige una recepción',
      []),
 19: ([['Uno', 'Vigilar la izquierda'], ['Dos', 'Atender el centro'], ['Tres', 'Conservar la derecha']],
      'Tres zonas con una responsabilidad por sector',
      []),
 20: ([['A · Inicio', 'Origen de la situación'], ['Uno', 'Zona inmediata'], ['Dos', 'Continuación posible']],
      'Una cobertura y un respaldo escalonado',
      []),
 21: ([['Antes', 'Fila inferior'], ['Acuerdo', 'Cada ficha conserva su columna'], ['Después', 'Tres sectores arriba']],
      'Cambiar de fila sin juntar las coberturas',
      []),
 22: ([['A · Izquierda', 'Inicio de la jugada'], ['B · Centro', 'Entrada de dos puntos'], ['C · Derecha', 'Opción aún libre']],
      'Priorizar cuando quedan opciones abiertas',
      [['Entrada', 'Valor', 'Estado inicial'], ['A', '1', 'Cubierta'], ['B', '2', 'Cubierta'], ['C', '1', 'Disponible']]),
 23: ([['A · Inicio', 'Primer apoyo'], ['B · Continuación', 'Control intermedio'], ['C · Cierre', 'Pausa y transición']],
      'Una secuencia termina y cambian las funciones',
      []),
 24: ([['Izquierda', 'Dos fichas disponibles'], ['Centro', 'Zona sin responsable'], ['Derecha', 'Una ficha asignada']],
      'La franja central necesita una cobertura',
      [['Zona', 'Antes', 'Después'], ['Izquierda', '2', '1'], ['Centro', '0', '1'], ['Derecha', '1', '1']]),
 25: ([['A · Salida', 'Lectura del tablero'], ['Uno', 'Destino corto'], ['Dos', 'Destino profundo']],
      'La posición de la cobertura orienta el destino',
      []),
 26: ([['A · Salida', 'Franja inferior'], ['Uno', 'Diagonal hacia arriba'], ['Dos', 'Paralela al borde']],
      'Dos direcciones con igual profundidad final',
      []),
 27: ([['Uno', 'Sector superior'], ['Dos', 'Sector inferior'], ['Zona común', 'Prioridad y confirmación']],
      'La dupla comparte la franja amarilla',
      []),
 28: ([['Uno', 'Controlar la llegada'], ['Dos', 'Preparar para el equipo'], ['Tres', 'Elegir la devolución']],
      'La segunda intervención prepara una opción',
      []),
 29: ([['Ficha A', 'Ocho centímetros'], ['Referencia', 'Centro de la marca blanca'], ['Ficha B', 'Cuatro centímetros']],
      'La menor distancia indica mayor cercanía',
      []),
 30: ([['Desde A', 'Leer la meta del turno'], ['Hacia B', 'Buscar continuidad'], ['Otra zona', 'Elegir un espacio libre']],
      'La consigna da sentido a la trayectoria',
      []),
 31: ([['Patio', 'Elegir entre rutas'], ['Carpeta', 'Marcar dos caminos'], ['Revisión', 'Justificar el destino']],
      'El soporte cambia y la decisión permanece',
      []),
 32: ([['Entorno', 'Advertir un cambio'], ['Pausa', 'Seguir al docente'], ['Alternativa', 'Analizar o aplazar']],
      'La seguridad puede exigir detener la ronda',
      []),
 33: ([['A · Salida', 'Conservar el origen'], ['C · Enlace', 'Evitar el cierre superior'], ['D · Meta', 'Confirmar la llegada']],
      'Dos pases y una estación disponible',
      []),
 34: ([['Código A', 'Cuatro elecciones'], ['Código B', 'Tres elecciones'], ['Código C', 'Una elección']],
      'Los turnos no siempre incluyen una decisión',
      [['Código', 'Turnos', 'Decisiones'], ['A', '4', '4'], ['B', '4', '3'], ['C', '4', '1']]),
 35: ([['Norte', 'Cinco llegadas'], ['Sur', 'Seis confirmaciones'], ['Revisión', 'Registrar coincidencias']],
      'Dos planes con seis intentos cada uno',
      [['Plan', 'Llegadas', 'Confirmaciones'], ['Norte', '5 de 6', '4 de 6'], ['Sur', '4 de 6', '6 de 6']]),
 36: ([['Explicar', 'Definir la meta común'], ['Ensayar', 'Dar opciones accesibles'], ['Ajustar', 'Escuchar otra propuesta']],
      'Un festival muestra decisiones y oportunidades',
      [])}
