"""Bocetos de creación escénica de tercero de secundaria."""
from math import cos, sin, pi
from figures import SVG as Lienzo, ink as tinta, white as blanco, blue as azul, mint as verde, violet as morado
from convivencia_secundaria_dos import _tarjetas as tarjetas, _titulo as titulo
from geografia_secundaria_dos import _fichas as fichas, _tramos as franjas, _cuadros as filas
from geografia_secundaria_tres import matriz

cielo = '#e3efff'
menta = '#d8f5ed'
lila = '#efe7ff'


def rueda(h, abierta):
    titulo(h, 'Una rueda permite el ingreso' if abierta else 'Seis figuras y un lugar libre')
    for i in range(6):
        angulo = (i+1)*2*pi/7
        x, y = 295+164*cos(angulo), 151+74*sin(angulo)
        h.dot(x,y,15,azul)
        if i in (0,5) and not abierta:
            h.arrow(x+15,y,449,151+15*(1-2*i/5),verde,4)
    if abierta:
        h.dot(612,151,16,morado)
        h.arrow(581,151,318,151,verde,6)
        h.text(510,118,'Entrada',22,verde,w=130)
        h.cap('La tarjeta exterior puede ocupar un sitio en el grupo')
    else:
        h.dot(466,151,18,blanco,morado,3)
        h.text(573,158,'Ausencia',22,morado,w=125)
        h.cap('La orientación dirige la atención al hueco')


def plano(h):
    titulo(h,'Vista desde arriba · cartel detrás del sobre')
    h.box(151,61,127,33,menta,6)
    h.text(214,85,'Cartel',20,verde)
    for x in (120,360,600):
        h.line(x,192,360,114,azul,3)
        h.dot(x,192,10,azul)
    h.box(330,96,60,36,lila,3,morado,3)
    h.path('M 331 97 L 360 118 L 389 97','none',morado,3)
    h.text(464,119,'Sobre',21,morado)
    h.text(360,231,'Tres sitios del público',22,tinta)
    h.cap('Ninguna línea de visión cruza el cartel')


def umbral(h, libro=False):
    titulo(h,'De la bienvenida al relato' if libro else 'Volver al comienzo con una diferencia')
    for x,nombre in zip((148,360,572),('Puerta','Transformación','Página') if libro else ('A · Cerrada','B · Intercambio','A′ · Abierta')):
        h.text(x,226,nombre,22,tinta,w=193)
        if x==360:
            h.arrow(278,108,438,108,verde,6)
            h.arrow(438,154,278,154,verde,6)
        elif libro and x==572:
            h.box(x-61,73,122,119,lila,6,morado,4)
            for y in (99,122,145,168):
                h.line(x-39,y,x+37,y,morado,4)
        else:
            h.box(x-52,69,104,122,cielo,3,azul,5)
            if x==148:
                h.dot(x+30,131,7,azul)
            else:
                h.path(f'M {x-52} 69 l 61 19 v 87 l -61 16 Z',lila,morado,4)
                h.dot(x-3,132,6,morado)
    h.cap('Se conserva el marco y cambia el mundo imaginado' if libro else 'La puerta reaparece después de la conversación')


def escena_tres(clave):
    n=int(clave)
    h=Lienzo((n-1)%5)
    h.box(19,12,682,235,blanco,18)
    if n==1:
        fichas(h,'Namora · dos marcas para anticipar llegadas',[('Reparte cartas','Viento','Quena imaginada'),('Guarda cartas','Cuerda','Guitarra imaginada')],'La fuente del sonido ayuda a reconocer al personaje')
    elif n==2:
        titulo(h,'Una decisión breve que deja una huella')
        h.text(138,111,'Gesto',21,tinta)
        h.text(138,185,'Marca',21,tinta)
        h.box(237,82,96,42,azul,12)
        h.path('M 237 141 L 627 178 L 237 213 Z',menta,verde,3)
        h.text(285,110,'Breve',21,blanco)
        h.text(387,185,'Rastro',20,tinta)
        h.cap('El gesto ya terminó y la marca aún se percibe')
    elif n==3:
        tarjetas(h,'Referencia histórica y ficción escolar',[('🏛️','Museo','Réplica de pututo'),('📝','Autoría','Señal inventada'),('🎭','Escena','Tres figuras acuden')],'La cantidad de figuras pertenece a la ficción')
    elif n==4:
        fichas(h,'Un planteamiento y una respuesta',[('Grupo norte','Falta espacio','Expone el problema'),('Grupo sur','Dos planos','Propone reunir mesas')],'Cada intervención agrega información distinta')
    elif n==5:
        titulo(h,'Una llamada desde el patio dibujado')
        h.box(58,67,235,158,cielo,12)
        h.box(408,67,243,158,menta,12)
        h.text(176,106,'Patio',24,azul)
        h.text(530,106,'Biblioteca',24,verde)
        h.dot(258,144,13,azul)
        h.arrow(281,144,469,144,azul,5)
        h.dot(509,144,13,verde)
        h.arrow(503,187,257,187,verde,5)
        h.cap('Origen de la llamada y dirección de la respuesta')
    elif n==6:
        matriz(h,'Dos niveles de un guion sonoro',['Cierre','Recuerdo'],[('Lo perciben',['Visitantes','Público']),('Indicio',['Guardan plano','Comentario'])],'La reacción revela a qué mundo pertenece la señal')
    elif n in (7,44):
        umbral(h,n==44)
    elif n==8:
        matriz(h,'Capas presentes en cada cuadro',['Inicio','Encuentro','Final'],[('Viento',['Sí','Sí','—']),('Conversación',['—','Sí','—']),('Aves',['—','Sí','Sí']),('Capas',['1','3','1'])],'Más fuentes simultáneas no implican más volumen')
    elif n in (9,11):
        rueda(h,n==11)
    elif n==10:
        titulo(h,'Los planos cambian de orientación')
        for y,rotulo,entrada in [(103,'Cada equipo',False),(192,'Compartir',True)]:
            h.text(136,y+8,rotulo,23,tinta)
            for sentido,color in [(-1,azul),(1,morado)]:
                x=131*sentido+447
                h.dot(x,y,18,color)
                giro=sentido*(-1 if entrada else 1)
                h.arrow(x+30*giro,y,x+94*giro,y,color,5)
        h.cap('La dirección muestra quién puede leer cada plano')
    elif n==12:
        titulo(h,'Conversación entre curvas de distinta amplitud')
        h.path('M 88 172 Q 213 -14 338 172','none',azul,9)
        h.path('M 436 172 Q 518 79 600 172','none',verde,9)
        h.text(210,218,'Propuesta amplia',23,azul)
        h.text(517,218,'Respuesta pequeña',23,verde)
        h.cap('En otra prueba cambia quién inicia el intercambio')
    elif n==13:
        titulo(h,'Lectura del gesto por su contorno')
        for x,final in [(195,236),(493,634)]:
            h.dot(x,87,21,morado)
            h.path(f'M {x-37} 112 h 74 l 42 81 h -158 Z',lila,morado,3)
            h.arrow(x-11,142,final,142,azul,5)
        h.text(195,227,'Dentro del traje',23,tinta)
        h.text(501,227,'Dirección visible',23,tinta)
        h.cap('Separar la señal de los detalles interiores')
    elif n==14:
        titulo(h,'Dos recorridos llegan a una misma plaza')
        h.box(279,65,162,54,menta,13)
        h.text(360,102,'Plaza',26,verde)
        for x,fin,color in [(119,299,azul),(601,421,morado)]:
            h.dot(x,207,16,color)
            h.arrow(x,188,fin,130,color,6)
        h.cap('Dos decisiones independientes con un destino común')
    elif n==15:
        titulo(h,'De un trazo pequeño a cinco posiciones')
        h.arrow(93,154,193,107,morado,6)
        for i in range(5):
            h.dot(305+i*80,194-29*i,15,azul)
        h.text(141,216,'Detalle',24,morado)
        h.text(504,222,'Grupo',24,azul)
        h.cap('Se conserva el ascenso de izquierda a derecha')
    elif n==16:
        matriz(h,'Improvisación con un cierre compartido',['Elección','Llegada'],[('Camino A',['Consultar','Centro']),('Camino B',['Probar','Centro'])],'Cada camino entrega su tarjeta en el centro')
    elif n==17:
        titulo(h,'Pantomima · guía de una pared imaginaria')
        h.line(98,140,457,140,morado,7)
        h.text(275,104,'Límite fijo',22,morado)
        h.text(550,97,'Abertura',22,verde)
        for x in (178,345):
            h.arrow(x,218,x,149,azul,5)
        h.arrow(554,218,554,118,verde,5)
        h.cap('Dos contactos se detienen y uno pasa por el extremo')
    elif n==18:
        tarjetas(h,'Una carpeta guarda un sitio',[('💬','Nota','Anuncia el regreso'),('📁','Acción','Reserva el lugar'),('🚪','Atención','Mira a la entrada')],'El contexto permite leer la espera')
    elif n==19:
        titulo(h,'Antes de mover el personaje de papel')
        h.text(124,146,'Mapa',24,tinta)
        h.text(598,146,'Carta',24,tinta)
        h.dot(360,137,20,morado)
        h.arrow(331,137,190,137,azul,6)
        h.arrow(389,137,533,137,verde,6)
        h.text(253,103,'1 · Mira',21,azul)
        h.text(468,103,'2 · Elige',21,verde)
        h.text(360,211,'3 · Traslado hacia la carta',22,tinta)
        h.cap('Dos orientaciones desde un mismo punto inicial')
    elif n==20:
        fichas(h,'La iniciativa cambia de manos',[('Ensayo 1','Sigue','La señal aparece'),('Ensayo 2','Repite','Se reconoce la regla'),('Señal de ayuda','Anticipa','Actúa antes')],'El contraste permite percibir la autonomía')
    elif n==21:
        titulo(h,'El ave pasa por detrás de un muro')
        for i,rotulo in enumerate(['Antes','Abertura','Después']):
            x=145+215*i
            h.box(x-98,67,196,126,cielo,7)
            centro=x+69*(i-1)
            h.path(f'M {centro-29} 135 q 15 -29 29 0 q 15 -29 29 0', 'none',morado,6)
            h.box(x-34,68,68,124,menta,1,verde,2)
            h.box(x-16,103,32,47,cielo,2,verde,2)
            if i==1:
                h.path(f'M {x-11} 121 l 11 14 l 11 -14','none',morado,6)
            h.text(x,226,rotulo,21,tinta)
        h.cap('En la abertura queda visible solo una parte')
    elif n==22:
        matriz(h,'Guion de luz sobre papel',['Presentación','Duda'],[('Dirección',['Frontal','Lateral']),('Rostro',['Completo','Contraste']),('Cartela',['Visible','Visible'])],'El sobre sigue siendo legible en ambos cuadros')
    elif n==23:
        fichas(h,'La respuesta que tarda en llegar',[('Pregunta','Proyecto','¿Se acepta?'),('Evasión','Sellos','Sobre cerrado'),('Giro','Al centro','Lectura en grupo')],'La entrega permite compartir la decisión')
    elif n==24:
        matriz(h,'Una votación con consecuencias',['Acción','Hallazgo'],[('Páginas',['Ordenar','Secuencia']),('Voces',['Agrupar','Personajes'])],'Mostrar el resultado elegido antes del cierre común')
    elif n==25:
        plano(h)
    elif n==26:
        titulo(h,'Dos niveles de la biblioteca imaginada')
        h.box(60,63,600,70,cielo,12)
        h.box(60,151,600,70,menta,12)
        h.text(167,105,'Proyecto',23,azul)
        h.text(167,193,'Uso',23,verde)
        h.box(316,82,259,34,azul,5)
        h.box(316,169,259,34,verde,5)
        for x in (282,608):
            h.dot(x,186,11,morado)
        for x in (354,446,536):
            for y in (158,214):
                h.dot(x,y,8,morado)
        h.cap('Mover la mesa arriba y mostrar su efecto abajo')
    elif n==27:
        titulo(h,'¿Qué aula falta en la visita de la caja?')
        for i,x in enumerate((151,360,569)):
            h.box(x-74,85,148,68,(cielo,menta,lila)[i],9)
            h.text(x,126,'Aula '+str(i+1),23,tinta)
        h.line(151,165,151,201,azul,5)
        h.line(151,201,569,201,azul,5)
        h.arrow(569,201,569,165,azul,5)
        h.cap('La ruta une dos aulas y deja una por incorporar')
    elif n==28:
        matriz(h,'La realidad inspira un diálogo inventado',['Referencia','Personaje'],[('Viaje',['Servicio móvil','Una caja']),('Comas',['Biblioteca','Un estante'])],'La conversación pertenece a la obra escolar')
    elif n==29:
        matriz(h,'Tres datos por dos vías',['Vista','Escucha'],[('Destino',['Etiqueta','Nombre']),('Desvío',['Gesto','Descripción']),('Razón',['Texto breve','Diálogo'])],'Los apoyos preservan el motivo del cambio')
    elif n==30:
        franjas(h,'Cuatro sesiones de la misma duración',[('Explorar',1),('Integrar',1),('Revisar',1),('Mostrar',1)],'Una sesión completa para probar la corrección')
    elif n==31:
        matriz(h,'Relevo durante el encuentro',['Antes','Acción central'],[('Rol A',['Ubica la caja','Muestra el giro']),('Rol B',['Cierra la frase','Da el motivo']),('Rol C',['Verifica orden','Registra'])],'Caja y causa se presentan en el mismo momento')
    elif n==32:
        tarjetas(h,'Preparar la mirada sin revelar el final',[('🗺️','Antes','Cómo leer el plano'),('📦','Durante','Seguir la caja'),('💬','Después','Explicar el desvío')],'Una bienvenida orienta el descubrimiento')
    elif n==33:
        matriz(h,'Cambiar el orden transforma el sentido',['Comienzo','Después'],[('Iniciativa',['Llega la caja','Petición']),('Respuesta',['Petición','Llega la caja'])],'¿En qué versión la petición motiva la entrega?')
    elif n==34:
        matriz(h,'Bitácora de la flecha del mapa',['V2','V3'],[('Apunta hacia',['La salida','El aula']),('Lectura',['Ruta inversa','Pendiente']),('Decisión',['Revisar','Probar'])],'La mejora propuesta necesita otro ensayo')
    elif n==35:
        titulo(h,'Dos estados posibles tras la elección')
        h.box(57,102,176,85,cielo,15)
        h.text(145,152,'Elegir ruta',23,azul)
        for y,codigo,fondo,color in [(104,'A',menta,verde),(199,'B',lila,morado)]:
            h.arrow(248,145,359,y,color,5)
            h.box(377,y-34,284,65,fondo,12)
            h.text(519,y+7,'Desenlace '+codigo,23,color)
        h.cap('Cada final permite volver a la elección inicial')
    elif n==36:
        fichas(h,'Una interrupción observable',[('Acción','Saludo','Mano levantada'),('Estímulo','Aviso','Una señal aparece'),('Reacción','Atención','La mano se detiene')],'Representar la transición con tres viñetas')
    elif n==37:
        tarjetas(h,'Una acción que sucede fuera de vista',[('📦','Fuente','Una caja'),('🗺️','Ubicación','Detrás del mapa'),('💬','Cartela','Se abre la caja')],'Todavía se desconoce quién la abrió')
    elif n==38:
        matriz(h,'Una versión de dos minutos · segundos',['Inicio','Revisión','Ahorro'],[('Introducción',['35','25','10']),('Recorrido',['45','25','20']),('Decisión',['40','40','0']),('Cierre',['30','30','0'])],'Se pasa de 150 a 120 segundos sin acortar la decisión')
    elif n==39:
        fichas(h,'Falla ficticia de una señal de la obra',[('Falta','Etiqueta','¿Cuál es el aula?'),('Apoyo','Mapa','Señala el nombre'),('Continuar','Destino','Retoma la ruta')],'Una alerta real exige detener la actividad')
    elif n==40:
        filas(h,'Ocho respuestas en cada ensayo',[(3,'Sin etiqueta · tres reconocen el aula'),(6,'Con etiqueta · seis reconocen el aula')],8,'La repetición también pudo ayudar a recordar')
    elif n==41:
        fichas(h,'Invitación ficticia para primer grado',[('Sede','Aula 2','Muestra de tercero'),('Función','Viernes 14','10 de la mañana'),('Inspiración','Tacna','Teatro Municipal')],'Separar la referencia artística del lugar de la cita')
    elif n==42:
        matriz(h,'Antes de usar las siluetas en el aula',['Permiso','Decisión'],[('Dos figuras',['En clase','Revisar crédito']),('Otra figura',['Pendiente','Reservar'])],'Un crédito y un permiso cumplen funciones distintas')
    elif n==43:
        fichas(h,'Dos pruebas de circulación de una obra',[('Tiempo limitado','Ocho minutos','Seis para la obra'),('Otra aula','Obra de mesa','La obra se traslada')],'Ajustar la forma a cada situación escolar')
    elif n==45:
        franjas(h,'Tiempo de la muestra · minutos',[('Bienvenida',1),('Relato',6),('Ruta final',1),('Conversación',4)],'Programa de mano · 1 + 7 + 4 = 12 minutos')
    elif n==46:
        matriz(h,'Dos interpretaciones del final abierto',['Acción','Lectura'],[('Una mirada',['Mano quieta','Espera']),('Otra mirada',['Dobla el mapa','Despedida'])],'¿Cómo se relacionan los dos gestos?')
    elif n==47:
        fichas(h,'Carpeta para reponer la escena',[('Guion B','Aprobado','Se representa'),('Guion C','En prueba','Falta acuerdo'),('Plano','Recorrido','Desde el público')],'Validar el código y el sentido de la ruta')
    elif n==48:
        matriz(h,'Segunda temporada · el viaje de una carta',['Ensayo A','Ensayo B'],[('Tamaño',['Igual','Igual']),('Ruta',['Igual','Igual']),('Movimiento',['Se detiene','Continúa'])],'La pausa cambia al llegar al desvío')
    else:
        raise ValueError(clave)
    return h.out()
