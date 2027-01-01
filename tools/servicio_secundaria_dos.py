"""Recursos gráficos de Educación Religiosa. Segundo de secundaria, competencia 31."""
from tecnologia_quinto import SVG, blanco, tinta, azul, verde, violeta, oro, gris, rojo, madera, cielo, agua, arena, lila, rosa, menta, texto, oscuro
from proyecto_vida_secundaria_uno import simbolo

fondos = (cielo, menta, lila)
tintas = (azul, oscuro, violeta)


def rotulo(d, x, y, ancho, alto, valor, fondo, color=tinta, tamano=23):
    d.box(x-ancho/2, y-alto/2, ancho, alto, fondo, 12)
    d.lines(x, y, valor, ancho-20, alto-8, tamano, color, True, 3)


def verificacion(d, x, y, bien, radio=12):
    tono = oscuro if bien else madera
    d.dot(x, y, radio, tono)
    if bien:
        d.path(f'M{x-radio*.5} {y} l{radio*.35} {radio*.35} {radio*.63} {-radio*.74}', 'none', blanco, 3)
    else:
        d.line(x-radio*.42, y, x+radio*.42, y, blanco, 3)


def icono(d, x, y, nombre, color):
    if nombre == 'candado':
        d.path(f'M{x-15} {y-3}v-10a15 15 0 0 1 30 0v10','none',color,6)
        d.box(x-24,y-5,48,31,color,6)
        d.dot(x,y+8,5,blanco)
        d.line(x,y+8,x,y+16,blanco,4)
    elif nombre == 'mapa':
        d.path(f'M{x-31} {y-22}l20 -5 21 7 20 -6v46l-20 6 -21 -7 -20 5Z',blanco,color,3)
        d.path(f'M{x-11} {y-27}v46 M{x+10} {y-20}v46','none',color,2)
        d.path(f'M{x-23} {y+11}l19 -21 6 16 17 -12','none',madera,4)
        d.dot(x+19,y-6,6,oro,madera,2)
    elif nombre == 'puerta':
        d.path(f'M{x-24} {y+23}v-48h44v48M{x-30} {y+23}h60','none',color,5)
        d.path(f'M{x-22} {y-25}l21 8v44l-21 -4Z',color)
        d.dot(x-6,y+4,3,blanco)
        d.arrow(x+31,y,x+10,y,color,3)
    elif nombre == 'diario':
        d.box(x-23,y-26,46,52,blanco,3,color,3)
        for delta in (-15,0,15):
            d.line(x-29,y+delta,x-17,y+delta,color,4)
        d.line(x-10,y-14,x+10,y-14,color,3)
        d.line(x-10,y-4,x+12,y-4,color,3)
        d.line(x-10,y+6,x+6,y+6,color,3)
    elif nombre == 'puentes':
        d.arrow(x-26,y-13,x+24,y-13,color,4)
        d.arrow(x+26,y+13,x-24,y+13,color,4)
    elif nombre == 'estrella':
        d.star(x,y,28,oro)
        d.line(x-24,y+24,x+24,y-24,madera,5)
    elif nombre == 'cartel':
        d.line(x,y+8,x,y+31,color,5)
        d.box(x-31,y-25,62,39,blanco,5,color,3)
        d.arrow(x-19,y-6,x+17,y-6,color,4)
    elif nombre == 'equipo':
        d.dot(x,y-12,14,color)
        d.path(f'M{x-24} {y+26}v-6a24 18 0 0 1 48 0v6Z',color)
    elif nombre == 'pausa':
        for lado in (-1,1):
            d.box(x+lado*12-6,y-22,12,44,color,4)
    elif nombre == 'aviso':
        d.box(x-28,y-11,19,24,color,5)
        d.path(f'M{x-12} {y-10}L{x+11} {y-23}v46L{x-12} {y+10}Z',color)
        d.line(x-18,y+12,x-14,y+24,color,7)
        for k in (-1,0,1):
            d.line(x+20,y+k*8,x+28,y+k*14,color,4)
    else:
        simbolo(d,nombre,x,y,color)


def tarjetas(d, piezas, simbolos):
    for i, ((titulo, detalle), signo) in enumerate(zip(piezas,simbolos.split(),strict=True)):
        x=137+223*i
        d.box(x-103,24,206,215,fondos[i],14)
        d.dot(x,74,39,blanco)
        icono(d,x,74,signo,tintas[i])
        texto(d,x,142,titulo,187,tinta,23)
        d.lines(x,190,detalle,187,80,21,oscuro,True,3)


def contraste(d, piezas, iconos):
    for j,(etiqueta,detalle) in enumerate(piezas):
        y=58+73*j
        d.box(32,y-32,656,65,fondos[j],12)
        d.dot(72,y,30,blanco)
        d.add('<g transform="translate(72 '+str(y)+') scale(0.71)">')
        icono(d,0,0,iconos.split()[j],tintas[j])
        d.add('</g>')
        texto(d,205,y+7,etiqueta,187,tinta,22)
        d.line(308,y-20,308,y+20,blanco,4)
        d.lines(495,y,detalle,348,58,22,oscuro,True,2)


def cantidades(d,total,listos,unidad,terminado,pendiente):
    texto(d,360,54,f'{total} {unidad}',618,tinta,26)
    paso=min(98,620/total)
    for j in range(total):
        x=360+(j-(total-1)/2)*paso
        hecho=j<listos
        fondo,contorno=(menta,oscuro) if hecho else (arena,madera)
        ancho=min(47,paso-8)
        d.box(x-ancho/2,72,ancho,76,fondo,6,contorno,2)
        d.line(x-ancho*.28,86,x+ancho*.28,86,contorno,3)
        d.line(x-ancho*.28,98,x+ancho*.10,98,contorno,3)
        verificacion(d,x,123,hecho,13)
    rotulo(d,190,200,311,63,f'{listos} {terminado}',menta,oscuro)
    rotulo(d,530,200,311,63,f'{total-listos} {pendiente}',arena,madera)


def tramos(d,duraciones,nombres,leyenda):
    total=sum(duraciones)
    texto(d,360,55,f'{total} minutos en total',592,tinta,28)
    x=61
    for j, (minutos,nombre) in enumerate(zip(duraciones,nombres,strict=True)):
        ancho=598*minutos/total
        d.box(x,78,ancho-2,67,(arena,cielo,menta,lila,arena)[j],7)
        texto(d,x+ancho/2,119,nombre,ancho-15,tinta,20)
        d.line(x,149,x,158,oscuro,3)
        texto(d,x,181,str(sum(duraciones[:j])),53,oscuro,20)
        x+=ancho
    d.line(x,149,x,158,oscuro,3)
    texto(d,x,181,str(total),55,oscuro,20)
    texto(d,360,225,leyenda,618,violeta,23)


def conversacion(d,mensaje,inicio,final,rotulos):
    rotulo(d,360,60,620,64,mensaje,cielo,tinta,23)
    for i,(x,linea) in enumerate(((196,inicio),(524,final))):
        d.line(x,93,x,110,(madera,oscuro)[i],3)
        d.box(x-156,110,312,124,(arena,menta)[i],15)
        texto(d,x,141,rotulos[i],282,(madera,oscuro)[i],23)
        d.lines(x,187,linea,286,75,21,tinta,True,3)


def entorno(d, n, rotulos):
    d.box(34,25,652,154,cielo,14)
    d.dot(603,64,25,oro)
    if n == 31:
        d.path('M34 135Q180 100 380 127T686 121V179H34Z',arena)
        d.path('M330 150v-16h35v-16h37v-19h40v-21h80v21h38v19h36v16h33v16Z','#bf7441',madera,3)
        for y in (98,117,133):
            d.line(455,y,503,y,madera,3)
        for x,y,tamano in ((83,148,.8),(180,162,1.1),(267,133,.69)):
            d.add(f'<g transform="translate({x} {y}) scale({tamano})">')
            d.path('M0 0v-51m-30 -15 30 33 27 -26','none',madera,7)
            for u,v in ((-31,-69),(29,-69),(-8,-81),(6,-62)):
                d.oval(u,v,31,16,oscuro if u<0 else verde)
            d.add('</g>')
        rotulo(d,475,47,175,35,'Esquema libre',blanco,oscuro,17)
    elif n == 32:
        d.box(34,140,652,39,menta,4)
        for j,x in enumerate((90,167,308,393,570,650)):
            y=124-21*(j%2)
            d.line(x,y,x,161,oscuro,4)
            for dx,dy in ((-12,0),(12,0),(0,-12),(0,12)):
                d.dot(x+dx,y+dy,10,(blanco,lila,rosa)[j%3])
            d.dot(x,y,8,oro)
        for lado in (-1,1):
            d.oval(243+lado*19,61,19,26,violeta)
            d.oval(243+lado*15,92,16,14,oro)
            d.line(243,59,243+lado*9,39,tinta,3)
        d.oval(243,75,5,24,tinta)
        for x in (475,502):
            d.oval(x,63,17,19,blanco)
        d.oval(489,86,34,20,oro)
        for x in (471,486,500):
            d.line(x,71,x+3,102,tinta,6)
        d.dot(522,83,14,oscuro)
        d.dot(527,80,3,blanco)
    else:
        d.path('M35 112Q200 98 380 116T685 116V179H35Z',agua)
        for x in (63,77,90,107,141,540,552,581,623,643,661):
            y=76+(x%35)
            d.path(f'M{x} 168q-1 -29 -10 -47M{x} 168l8 -43M{x} 168V{y}','none',oscuro,4)
            d.line(x,y,x,y+19,madera,6)
        for x,y in ((245,65),(401,56),(470,82)):
            d.path(f'M{x-25} {y-12}q18 -6 25 12q8 -18 25 -12','none',tinta,4)
        d.oval(315,124,42,15,blanco)
        d.path('M346 120Q316 85 351 90','none',blanco,13)
        d.dot(351,90,10,blanco)
        d.dot(354,87,3,tinta)
        d.path('M360 88l17 3 -17 2Z',madera)
        for x,y in ((200,150),(318,147),(429,136),(371,166)):
            d.line(x-26,y,x+26,y,azul,3)
    for j,s in enumerate(rotulos):
        rotulo(d,141+219*j,212,205,51,s,fondos[j],tinta,20)


def servicio8(codigo):
    n=int(codigo)
    piezas,pie=titulos[n]
    d=SVG(n%5)
    d.box(18,12,684,240,blanco,18)
    series={
        1:'corazon dialogo candado', 7:'dialogo pausa grupo',
        8:'candado libro lista', 9:'mirar dialogo puente', 10:'libro dialogo tiempo',
        12:'vela aviso puerta', 13:'dialogo pausa puente', 15:'corazon casa tiempo',
        18:'equipo grupo candado', 20:'mapa libro cartel', 22:'tiempo casa dialogo',
        23:'estrella corazon lista', 25:'libro diario puerta', 26:'puerta candado mapa',
        27:'diario lista puentes', 28:'mapa aviso mirar', 34:'libro cartel dialogo',
        35:'casa aviso tiempo', 37:'vela grupo casa', 38:'grupo libro lista',
        39:'brujula diario meta', 41:'puerta mapa mirar', 42:'casa libro puentes'
    }
    comparaciones={10,13,18,22,26,27,34,35,38,41}
    if n in series:
        if n in comparaciones:
            contraste(d,piezas,series[n])
        else:
            tarjetas(d,piezas,series[n])
    elif n==2:
        conversacion(d,'Guía de bienvenida. ¿Qué quedó hecho?', 'Reconsideró su respuesta y entregó dos ejemplos.','Aceptó revisar la guía. Falta acordar cómo cumplirá.',('Saúl al inicio dijo que no','Rosa al inicio dijo que sí'))
    elif n==3:
        texto(d,360,54,'La pauta pide dar una razón',610,tinta,27)
        for j in range(3):
            d.box(43+91*j,82,78,119,cielo,7)
            texto(d,82+91*j,122,'«mal»',69,madera,22)
            for y in (143,160,177):
                d.line(59+j*91,y,103+j*91,y,azul,3)
        d.arrow(321,142,394,142,oscuro,5)
        rotulo(d,543,142,262,119,'¿Qué detalle observé y por qué conviene revisarlo?',menta,tinta,23)
    elif n==4:
        cantidades(d,6,4,'guiones comprometidos','viables en dos sesiones','por reprogramar')
    elif n==5:
        cantidades(d,12,10,'cuadernos preparados','listos para usar','en corrección')
    elif n==6:
        cantidades(d,9,8,'fechas por revisar','comprobadas','sin fuente')
    elif n==11:
        conversacion(d,'«Podría ayudar una tarde al mes si confirmamos el regreso»','El acta le asigna una tarea todas las semanas.','Una tarde al mes si se confirma el regreso.',('Se altera la frecuencia','Se conserva la condición'))
    elif n==14:
        conversacion(d,'¿Qué ocurrió y qué protección se necesita?', 'Aclarar con respeto si la fecha era viernes y corregir el aviso.','Pedir protección de inmediato a una persona adulta de confianza.',('Error en el calendario','Temor por burlas reiteradas'))
    elif n==16:
        rotulo(d,360,51,580,47,'Causa confirmada • mantenimiento del local',cielo)
        for x,grupo in ((172,'Grupo 1'),(548,'Grupo 2')):
            simbolo(d,'grupo',x,148,azul)
            texto(d,x,221,grupo,210,tinta,24)
        d.arrow(297,145,227,145,oscuro,5)
        d.arrow(423,145,493,145,oscuro,5)
        icono(d,360,145,'aviso',violeta)
        texto(d,360,221,'Aclaración',155,violeta,22)
    elif n==17:
        cantidades(d,6,4,'textos retirados','con copia verificada','por consultar')
    elif n==19:
        tramos(d,[5,10,10,10,5],['Elegir','Imagen A','Imagen B','Imagen C','Cierre'],'La visita reserva 30 minutos para comentar tres imágenes.')
    elif n==21:
        d.box(58,27,604,208,tinta,18)
        d.box(80,44,560,174,cielo,14)
        simbolo(d,'grupo',172,107,azul)
        rotulo(d,436,84,348,56,'Avisos del juego',arena,madera)
        texto(d,436,142,'Se posponen para después',323,oscuro,21)
        rotulo(d,360,184,512,50,'Texto de apoyo y fecha para confirmar',blanco,tinta,23)
    elif n==24:
        for j,(x,rotulo_corto,cantidad,fondo) in enumerate(((127,'Utilizables',4,cielo),(360,'Se añaden',3,menta),(593,'Total',7,lila))):
            d.box(x-97,36,194,189,fondo,12)
            texto(d,x,69,rotulo_corto,177,tinta,24)
            texto(d,x,126,cantidad,165,tintas[j],44)
            texto(d,x,169,('6 − 2 privadas','Caja común','Falta 1 de 8')[j],168,oscuro,20)
            for k in range(cantidad):
                d.box(x+21*(k-(cantidad-1)/2)-8,188,16,21,tintas[j],3)
        texto(d,241,136,'+',37,tinta,34)
        texto(d,477,136,'=',37,tinta,34)
    elif n==29:
        rotulo(d,360,55,614,56,'¿Quiénes diseñaron las señales?',cielo,tinta,26)
        for x,titulo in ((174,'Familias'),(546,'Docentes')):
            simbolo(d,'grupo',x,133,oscuro)
            texto(d,x,210,titulo,200,tinta,23)
        d.arrow(226,133,296,133,azul,4)
        d.arrow(494,133,424,133,azul,4)
        icono(d,360,132,'cartel',violeta)
        texto(d,360,210,'Coautoría',171,violeta,23)
    elif n==30:
        for x,label in ((128,'Escuela Río'),(592,'Escuela Valle')):
            simbolo(d,'casa',x,106,azul)
            texto(d,x,174,label,167,tinta,22)
        texto(d,360,56,'Guía para probar',334,tinta,23)
        d.arrow(196,80,524,80,azul,5)
        d.arrow(524,118,196,118,oscuro,5)
        texto(d,360,164,'Dos hallazgos',274,oscuro,23)
        rotulo(d,360,213,604,49,'Ambas escuelas revisan y vuelven a probar',lila,tinta,23)
    elif n==31:
        entorno(d,n,['Bosque seco','Huaca El Oro','Dibujo sin extraer'])
    elif n==32:
        entorno(d,n,['Polinizadores','Aporte al cultivo','Valor propio'])
    elif n==33:
        tramos(d,[1,1,1,1,2],['Voz 1','Voz 2','Voz 3','Pausa','Consultas'],'Hay un resumen escrito disponible durante la visita.')
    elif n==36:
        entorno(d,n,['Humedal urbano','3 de 5 explican','Revisar la guía'])
    elif n==40:
        texto(d,360,56,'12 asistentes a la ruta de lectura',625,tinta,26)
        for j in range(12):
            x=96+j*48
            c=oscuro if j<8 else madera
            d.dot(x,99,13,c)
            d.path(f'M{x-18} 150v-16a18 18 0 0 1 36 0v16Z',c)
        rotulo(d,262,198,373,56,'8 eligieron su lectura',menta,oscuro,23)
        rotulo(d,550,198,190,69,'Por otros 4 eligió el guía',arena,madera,19)
    else:
        raise ValueError(codigo)
    d.cap(pie,tinta)
    return d.out()

titulos = {1: ([('Convicción', 'Escuchar a quien queda al margen'),
      ('Palabra', 'Consultar antes de redactar'),
      ('Hecho', 'La consulta llega con el texto cerrado')],
     'La consulta llegó después del cierre'),
 2: ([('Saúl al inicio', 'Declina la invitación'),
      ('Saúl después', 'Reconsidera y entrega ejemplos'),
      ('Rosa', 'Acepta y queda una revisión pendiente')],
     'Dos respuestas y dos resultados'),
 3: ([('Pauta', 'Explicar el motivo de la crítica'),
      ('Primera versión', 'Tres comentarios dicen solo «mal»'),
      ('Revisión', 'Indicar el detalle y abrir una pregunta')],
     'El espejo de los comentarios de Lía'),
 4: ([('Prometidos', 'Seis guiones revisados'),
      ('Viables', 'Dos en cada una de dos sesiones'),
      ('Por acordar', 'Fecha o apoyo para los dos restantes')],
     'Seis guiones y dos sesiones disponibles'),
 5: ([('Preparados', 'Doce cuadernos de práctica'),
      ('Disponibles', 'Diez listos para usar'),
      ('Pendientes', 'Dos en corrección, sin datos privados')],
     'El balance informa sin exponer identidades'),
 6: ([('Encargo', 'Verificar nueve fechas'),
      ('Evidencia', 'Ocho comprobadas y una sin fuente'),
      ('Decisión', 'Mantener la última fuera de la muestra')],
     'Qué significa marcar una tarjeta como revisada'),
 7: ([('Inicio', 'El grupo oye una dificultad'),
      ('Silencio libre', 'Orar, pensar o preparar preguntas'),
      ('Regreso', 'Se retoma la cuestión pendiente')],
     'Una pausa que devuelve la palabra'),
 8: ([('Texto íntimo', 'El personaje decide qué reservar'),
      ('Caso de aula', 'Se estudia una escena ficticia'),
      ('Evidencia', 'Explicar la discreción con razones')],
     'La bitácora permanece en privado'),
 9: ([('Observa', 'Alguien se detiene ante un panel'),
      ('Pregunta', 'Ofrece leer, ampliar o esperar'),
      ('Acompaña', 'Respeta la alternativa elegida')],
     'La guía revisa una primera impresión'),
 10: ([('Texto', 'Mirar también la conducta propia'),
       ('Situación', 'Pablo interrumpió dos veces'),
       ('Aplicación', 'Esperar y permitir que otros terminen')],
      'De leer para acusar a leer para revisar'),
 11: ([('Palabra original', 'Una tarde al mes si hay coordinación'),
       ('Error del acta', 'Promete trabajo cada semana'),
       ('Corrección', 'La colaboración sigue por confirmar')],
      'Escuchar también es cuidar las condiciones'),
 12: ([('Celebración', 'Motivación de la comunidad católica'),
       ('Barrera', 'El aviso queda dentro del grupo'),
       ('Acogida', 'Información pública y acceso libre')],
      'Dos espacios relacionados por el servicio'),
 13: ([('Conducta', 'Interrumpí con una burla'), ('Efecto', 'La idea quedó sin terminar'), ('Propuesta', 'Ofrecer otro turno con su acuerdo')],
      'Tres partes de una disculpa responsable'),
 14: ([('Error de fecha', 'Aclarar con respeto y corregir'),
       ('Temor o acoso', 'Pedir protección adulta inmediata'),
       ('En ambos casos', 'Evitar la exposición pública')],
      'Dos rutas de respuesta según la situación'),
 15: ([('Perdón', 'Pertenece a la persona afectada'),
       ('Protección', 'El adulto revisa las condiciones'),
       ('Confianza', 'Se reconstruye con hechos sostenidos')],
      'Tres decisiones que deben distinguirse'),
 16: ([('Mensaje inicial', 'Llegó a dos grupos'),
       ('Hecho verificado', 'El local está en mantenimiento'),
       ('Reparación', 'Aclarar ante esos dos grupos')],
      'El alcance de una rectificación'),
 17: ([('Recuperación', 'Cuatro copias verificadas'),
       ('Pendientes', 'Dos requieren decisión de sus autores'),
       ('Prevención', 'Guardar originales y pedir autorización')],
      'Seis textos retirados sin consultar'),
 18: ([('Propia', 'Avisar y proponer una revisión'),
       ('Compartida', 'Corregir el texto con el docente'),
       ('Personal de otros', 'Decidir si desean conversar')],
      'Una meta bajo responsabilidad de la delegada'),
 19: ([('Elección', 'Cinco minutos para tres imágenes'), ('Conversación', 'Diez minutos por imagen'), ('Cierre', 'Cinco minutos para compartir')],
      'Cuarenta minutos para una visita elegida'),
 20: ([('Necesidad', 'Relacionar símbolos con significados'),
       ('Ana', 'Muestra un ejemplo en otro plano'),
       ('Mario', 'Elige signos y explica su leyenda')],
      'Una dificultad concreta y dos aportes'),
 21: ([('Apoyo', 'Texto para seguir la llamada'),
       ('Distracción', 'Avisos que se pueden posponer'),
       ('Confirmación', 'La fecha se muestra y se revisa')],
      'Una pantalla cumple funciones diferentes'),
 22: ([('Preferencia', 'Elena quiere una visita breve'),
       ('Condición', 'Hay apoyo adulto el sábado'),
       ('Consulta', 'Proponer y esperar la decisión')],
      'La opción se consulta antes de confirmarla'),
 23: ([('Incentivo', 'Una estrella por ordenar'),
       ('Motivo declarado', 'Facilitar el taller a otra persona'),
       ('Efecto esperado', 'Las tarjetas se encuentran listas')],
      'Cuando se retira la estrella del tablero'),
 24: ([('Armario', 'Seis menos dos reservadas'), ('Caja común', 'Se añaden tres autorizadas'), ('Resultado', 'Siete utilizables y una pendiente')],
      'Carpetas que sí están disponibles'),
 25: ([('Referencia', 'Una jornada institucional de lectura'),
       ('Aula', 'Un texto propio sin datos privados'),
       ('Límite', 'La institución decide si lo acepta')],
      'De una noticia a una propuesta de cuidado'),
 26: ([('Acoger', 'Explicar cómo participar'), ('Proteger', 'La historia personal queda reservada'), ('Integrar', 'Incorporar el plano propuesto')],
      'De recibir una invitación a decidir en común'),
 27: ([('Al recibir', 'Tarjetas aún sin clasificar'), ('Durante el turno', 'Se revisan por tema'), ('Al entregar', 'Quedan dos temas por ordenar')],
      'El conocimiento de los turnos mejora la planilla'),
 28: ([('Prueba inicial', 'Dos personas usan el mapa ampliado'),
       ('Solicitud', 'Pasos escritos y explicación oral'),
       ('Revisión', 'Probar las vías elegidas por los usuarios')],
      'Un mapa puede necesitar otros apoyos'),
 29: ([('Hecho', 'Familias y docentes hicieron señales'),
       ('Problema', 'Se oculta una contribución real'),
       ('Cambio', 'Ambos grupos aparecen como autores')],
      'Qué recupera un titular revisado'),
 30: ([('Río', 'Prepara una guía'), ('Valle', 'Prueba y comunica dos hallazgos'), ('Ambas aulas', 'Revisan y vuelven a probar')],
      'Aprendizaje en las dos direcciones'),
 31: ([('Paisaje', 'Se observa vegetación'), ('Fuente', 'El MINAM identifica la huaca El Oro'), ('Cuidado', 'Dibujar sin retirar elementos')],
      'Dos vistas del Santuario Histórico Bosque de Pómac'),
 32: ([('Relato', 'Regresan distintos insectos'), ('Aporte', 'Contribuyen a los cultivos'), ('Valor propio', 'Merecen cuidado por sí mismos')],
      'Dos razones para cuidar a los polinizadores'),
 33: ([('Estaciones', 'Tres turnos de un minuto'), ('Pausa', 'Un minuto de escucha tranquila'), ('Participación', 'Dos minutos para consultas')],
      'Seis minutos para escuchar y participar'),
 34: ([('Dato', 'Fuente oficial y contexto'), ('Orientación', 'Flecha y pictograma'), ('Voz atribuida', 'Consulta y autorización')],
      'Quién puede validar cada parte de un rótulo'),
 35: ([('Dirección', 'Suspende la concentración'), ('Aula', 'Prepara aviso impreso y digital'), ('Pendiente', 'Fecha y formato autorizados')],
      'Qué cambia y qué se debe comunicar'),
 36: ([('Fuente', 'Fotografía y texto del MINAM'),
       ('Ensayo', 'Tres de cinco explican la indicación'),
       ('Continuidad', 'Mejorar el ejemplo y probarlo')],
      'Alcance de una guía sobre Los Pantanos de Villa'),
 37: ([('Origen', 'Encuentro de un grupo parroquial'),
       ('Decisión', 'El aula propone formas de acogida'),
       ('Apoyo', 'La escuela revisa el uso de la sala')],
      'Del origen de la idea al uso compartido'),
 38: ([('Agosto de 2026', 'Convocatoria de adultos'), ('18 de octubre', 'Acuerdo de capacitación'), ('22 de octubre', 'Gratuidad de credenciales')],
      'Cómo leer tres notas de una misma iniciativa'),
 39: ([('Horizonte', 'Servir y aprender a escuchar'),
       ('Actividad', 'Añadir el tema a las fichas'),
       ('Logro', 'Elegir una obra y explicar el motivo')],
      'Una meta para quien llega a la mesa de lectura'),
 40: ([('Asistencia', 'Llegaron doce personas'), ('Elección propia', 'Ocho pudieron escoger'), ('Por revisar', 'El guía eligió por otras cuatro')],
      'Dos preguntas sobre la misma ruta ficticia'),
 41: ([('Se mantiene', 'Orientar durante todo el año'),
       ('Se modifica', 'Recorrido sin fecha fija'),
       ('Se comprueba', 'Ensayo de ingreso en agosto')],
      'Lo que cambia y lo que da sentido al acuerdo'),
 42: ([('En casa', 'Compara dos finales antes de elegir'),
       ('En el taller', 'Imprime sin leer tres propuestas'),
       ('Siguiente paso', 'Reabre la decisión y da razones')],
      'El portafolio de Mar y la escucha de otras voces')}
