"""Guías de lectura para los casos ficticios de vida saludable en tercero."""
from figures import SVG as Lienzo, ink as tinta, white as blanco, blue as azul, mint as verde, violet as morado
from convivencia_secundaria_dos import _tarjetas as tarjetas, _titulo as titulo
from geografia_secundaria_dos import _barras as barras, _fichas as fichas, _tramos as franjas, _cuadros as filas
from tecnica_secundaria_dos import _cronograma as horario
from geografia_secundaria_tres import matriz

cielo = '#e3efff'
menta = '#d8f5ed'
lila = '#efe7ff'


def recorridos(h):
    titulo(h,'Dos opciones en el plano · tres idas y vueltas')
    for y,m,color in [(105,5,azul),(196,3,verde)]:
        h.text(130,y+7,'Tramo de '+str(m)+' m',21,tinta)
        h.arrow(237,y-16,237+79*m,y-16,color,5)
        h.arrow(237+79*m,y+16,237,y+16,color,5)
    h.cap('Seis tramos por ruta · 30 m frente a 18 m')


def lecturas(h):
    titulo(h,'Esfuerzo percibido · dos secuencias ficticias')
    for y,nombre,serie,color in [(103,'Estable',[4,4,4],azul),(188,'Variable',[2,8,2],morado)]:
        h.text(112,y+6,nombre,22,tinta)
        for i,n in enumerate(serie):
            x=252+i*174
            h.box(x-62,y-34,124,66,cielo if color==azul else lila,12)
            h.text(x,y+8,n,25,color)
            h.box(x-50,y+16,100,8,blanco,4)
            h.box(x-50,y+16,10*n,8,color,4)
    h.cap('Promedio 4 en ambas · la señal central cambia')


def zonas(h):
    titulo(h,'Ensayo de dirección desde el centro')
    for x,nombre,fondo,color in [(144,'Izquierda',cielo,azul),(576,'Derecha',lila,morado)]:
        h.box(x-84,72,168,133,fondo,16)
        h.text(x,145,nombre,23,color)
        sentido=1 if x==144 else -1
        h.arrow(360-35*sentido,112,x+95*sentido,112,color,5)
        h.arrow(x+95*sentido,173,360-35*sentido,173,verde,5)
    h.dot(360,143,24,verde)
    h.text(360,223,'Centro',22,tinta)
    h.cap('Elegir una señal y representar el retorno')


def zona_alcance(h):
    titulo(h,'Plano de mesa · distancia desde el borde')
    paso=15
    h.box(106,113,24*paso,58,menta,8)
    h.text(258,151,'Zona cómoda',22,verde)
    h.line(106,183,630,183,tinta,3)
    for i in [0,18,24,31]:
        x=106+i*paso
        h.line(x,178,x,189,tinta,3)
        h.text(x,219,str(i)+' cm',20,tinta)
    h.dot(376,143,11,azul)
    h.dot(571,143,11,morado)
    h.arrow(553,143,466,143,morado,5)
    h.text(518,109,'Acercar 7 cm',21,morado)
    h.cap('La tarjeta a 18 cm ya está dentro del área')


def signos(h):
    titulo(h,'Balance simulado en kcal · extremos posibles')
    h.line(79,152,650,152,tinta,3)
    h.line(94,133,484,133,morado,12)
    h.line(484,133,634,133,verde,12)
    for x,v,color in [(94,'−130',morado),(484,'0',tinta),(634,'+50',verde)]:
        h.line(x,126,x,161,color,4)
        h.text(x,200,v,26,color)
    h.text(285,102,'Puede ser negativo',23,morado)
    h.text(558,102,'O positivo',22,verde)
    h.cap('El intervalo incluye cero y valores de ambos signos')


def salud_tres(clave):
    n=int(clave)
    h=Lienzo((n-1)%5)
    h.box(19,12,682,235,blanco,18)
    if n==1:
        fichas(h,'Dos referencias para una misma tarea',[('Absoluta','4 veces','El gasto de reposo'),('Relativa','7 sobre 10','Percepción del personaje')],'La petición de descanso tiene prioridad')
    elif n==2:
        tarjetas(h,'Una señal de cuidado cambia el plan',[('🏫','Antes','Zona despejada'),('🛑','Durante','Se avisa de mareo'),('💬','Respuesta','Parar y avisar')],'La ronda prevista se suspende para ese personaje')
    elif n==3:
        horario(h,'Minutos distintos de intervención por rol',8,[0,2,4,6,8],[('Rol A',[(0,6,'Juego',0),(6,8,'Muestra',1)]),('Rol B',[(0,2,'Juego',0),(2,4,'Ambas',2),(4,6,'Juego',0)])],'En B, dos minutos de demostración coinciden con el juego')
    elif n==4:
        horario(h,'El momento del relevo · minutos',12,[0,2,4,6,8,10,12],[('Plan A',[(0,6,'Juego',0),(6,10,'Pausa',1),(10,12,'Juego',0)]),('Plan B',[(0,4,'Juego',0),(4,8,'Pausa',1),(8,12,'Juego',0)])],'Ocho minutos de juego con relevos diferentes')
    elif n==5:
        fichas(h,'Precisión de mesa en Arequipa',[('Observación','Se detiene','Antes de dos turnos'),('Comunicación','Tarjeta','Solicita pausa'),('Apoyo','Relevo','Sin exponer motivos')],'La señal importa más que una suposición')
    elif n==6:
        recorridos(h)
    elif n==7:
        barras(h,'Proporción activa del bloque observado',[('A · 8 de 16',50),('B · 9 de 20',45)],'B tiene un minuto más de acción y una proporción menor',' %',100)
    elif n==8:
        lecturas(h)
    elif n==9:
        zonas(h)
    elif n==10:
        tarjetas(h,'Intercambio de mesa con señal previa',[('🖐️','Preparar','Mano cómoda'),('💬','Acordar','Receptor listo'),('⚪','Entregar','Trayecto corto')],'La coordinación empieza antes de mover el objeto')
    elif n==11:
        matriz(h,'Gestos durante tres tramos de igual duración',['Tramo 1','Tramo 2','Tramo 3'],[('Versión A',['14','10','6']),('Versión B',['10','10','10'])],'Treinta gestos en ambas · solo B mantiene el ritmo')
    elif n==12:
        fichas(h,'Un cartel visible sin postura prolongada',[('Acción breve','Elevar','Tarjeta liviana'),('Tarea sostenida','Mantener','Revisar duración'),('Alternativa','Apoyar','Cambiar el rol')],'El propósito es comunicar la señal')
    elif n==13:
        barras(h,'Precisión de respuestas · mínimo ficticio de 75 %',[('A · 8 de 10',80),('B · 9 de 15',60)],'Más aciertos totales en B y mayor precisión en A',' %',100)
        h.line(214+323*.75,69,214+323*.75,231,tinta,3)
    elif n==14:
        zona_alcance(h)
    elif n==15:
        titulo(h,'Un saludo que termina en reposo')
        for x,amplitud,etiqueta,color in [(146,77,'Saludo',azul),(360,44,'Gesto menor',verde),(575,0,'Manos apoyadas',morado)]:
            if amplitud:
                h.path(f'M {x-amplitud} 165 Q {x} {165-amplitud*2} {x+amplitud} 165','none',color,8)
            else:
                h.line(x-74,166,x+74,166,tinta,5)
                h.oval(x-25,150,19,11,color)
                h.oval(x+25,150,19,11,color)
            h.text(x,221,etiqueta,22,color,w=194)
        h.cap('Disminuir el ritmo y conservar una respiración natural')
    elif n==16:
        matriz(h,'Alternativas para toda la secuencia',['Movimiento','En mesa'],[('Inicio',['Movilidad','Dibujar gesto']),('Desarrollo',['Señalar','Elegir ficha']),('Cierre',['Bajar ritmo','Viñetas'])],'Tres fases y dos alternativas forman seis cruces')
    elif n==17:
        matriz(h,'Ánimo, experiencia y apoyo',['Rol A','Rol B'],[('Ánimo',['Alegría','Inquietud']),('Otra señal',['Cansancio','Exposición']),('Apoyo',['Pausa','En pareja'])],'Disfrutar del juego es compatible con descansar')
    elif n==18:
        filas(h,'Tarjetas de tranquilidad en un grupo ficticio',[(4,'Antes · 4 de 12'),(9,'Después · 9 de 12')],12,'También se aplazó una evaluación durante la jornada')
    elif n==19:
        tarjetas(h,'Tras un error de pase',[('💭','Reconocer','Un reproche'),('⏸️','Detenerse','Pedir apoyo'),('🤝','Reparar','Revisar la señal')],'Una disculpa no fija el momento de regresar')
    elif n==20:
        matriz(h,'Cupos y condiciones de participación',['Taller A','Taller B'],[('Cupos',['20','15']),('Elección',['Sin dato','Elige rol']),('Revisión',['Sin dato','En pareja'])],'Los cupos y el apoyo responden preguntas distintas')
    elif n==21:
        fichas(h,'Un horario cruza la medianoche',[('21:45 a 0:00','2 h 15 min','Tramo inicial'),('0:00 a 6:15','6 h 15 min','Tramo final'),('Vigilia','30 min','20 min y 10 min')],'Ventana de 8 h 30 min · sueño estimado de 8 h')
    elif n==22:
        titulo(h,'Reconstrucción por posición')
        for i,(nombre,serie) in enumerate([('Modelo','Luna Sol Hoja Río'),('Al inicio','Luna Hoja Sol Río'),('Tras repaso','Luna Sol Hoja Río')]):
            y=91+54*i
            h.text(120,y+8,nombre,21,tinta)
            for j,valor in enumerate(serie.split()):
                x=262+j*116
                h.box(x-54,y-22,108,44,cielo if i==0 else lila if i==1 and j in (1,2) else menta,8)
                h.text(x,y+8,valor,21,tinta)
        h.cap('Dos coincidencias al inicio y cuatro tras el repaso')
    elif n==23:
        franjas(h,'Cuatro tramos ficticios · minutos',[('Lectura',20),('Traslado activo',10),('Sueño',15),('Observación',30)],'Sedentarios en el caso · lectura y observación, 50 min')
    elif n==24:
        horario(h,'Alternar el estudio y las pausas · minutos',50,[0,15,20,35,40,50],[('Antes',[(0,40,'Lectura',0),(40,50,'Pausa',1)]),('Ahora',[(0,15,'Lectura',0),(15,20,'P',1),(20,35,'Lectura',0),(35,40,'P',1),(40,50,'Lectura',0)])],'P indica pausa · la lectura se mantiene en 40 minutos')
    elif n==25:
        franjas(h,'Gasto de un día ficticio en kcal',[('Reposo',1480),('Procesamiento',180),('Movimiento',460)],'2120 kcal · las 120 del juego ya están en movimiento')
    elif n==26:
        matriz(h,'Un bloque sustituye a otro · caso ficticio en kcal',['Antes','Después'],[('Resto del día',['2035','2035']),('Bloque',['65','155']),('Total',['2100','2190'])],'El gasto cambia en 155 − 65 = 90 kcal')
    elif n==27:
        matriz(h,'Balance ficticio en kcal · aporte menos gasto',['Aporte','Gasto','Balance'],[('Caso A',['2230','2170','+60']),('Caso B',['2190','2240','−50'])],'El signo expresa una diferencia del registro')
    elif n==28:
        fichas(h,'Equivalencia de energía para la misma cantidad',[('Valor inicial','125 kcal','Una muestra'),('Conversión','× 4,184','De kcal a kJ'),('Equivalente','523 kJ','La misma muestra')],'Son dos expresiones de un solo dato')
    elif n==29:
        fichas(h,'Arroz cocido · código A 2 del INS, edición 2017',[('Base','100 g','115 kcal'),('Factor','150 ÷ 100','Se multiplica por 1,5'),('Muestra','150 g','172,5 kcal')],'Cálculo de una muestra, sin fijar una porción personal')
    elif n==30:
        fichas(h,'De dónde proviene la tabla del INS',[('Fuente citada','2015','Publicación previa'),('Cartilla','2022','Página digital 5'),('Ámbito','Urbano','Grupos de escolares')],'La fecha de consulta no cambia la de la fuente')
    elif n==31:
        signos(h)
    elif n==32:
        matriz(h,'Cerrar el registro antes de restar · kcal',['Hasta las 12','Resto del día','Total'],[('Incompleto',['980','Sin dato','Pendiente']),('Completo',['980','1260','2240'])],'Con el día completo · 2240 − 2180 = +60 kcal')
    elif n==33:
        fichas(h,'Contraste en la página digital 9 del INS',[('Título','Asado','Describe el plátano'),('Texto','Freír','Otro método'),('Conclusión','Aclarar','Registrar la duda')],'El aporte de la ficha se refiere a la ración completa')
    elif n==34:
        filas(h,'Cinco días de oferta simulada',[(4,'Cuatro días con una oferta limitada'),(1,'Un día con otra opción')],5,'En cuatro de cinco días falta la alternativa · 80 %')
    elif n==35:
        titulo(h,'Una bebida ficticia de 300 mL')
        for i in range(3):
            x=166+194*i
            h.box(x-76,73,152,131,cielo,13)
            h.text(x,116,'100 mL',24,azul)
            h.text(x,171,'6 g',28,tinta)
            if i<2:
                h.text(x+97,149,'+',26,verde)
        h.cap('18 g de azúcares totales · el origen no está separado')
    elif n==36:
        tarjetas(h,'Reconocer al equipo sin presionar',[('🏅','Celebración','Logro compartido'),('💬','Acuerdo','Sin alcohol'),('🤝','Reconocer','La colaboración')],'La pertenencia no depende de aceptar una bebida')
    elif n==37:
        fichas(h,'Análisis de una asociación publicitaria',[('Recurso','Trofeo','Sugiere prestigio'),('Límite','Sin prueba','No explica el logro'),('Respuesta','Retirar','La promoción')],'El mérito corresponde al trabajo del equipo')
    elif n==38:
        matriz(h,'Cambios que una anécdota no separa',['Al inicio','Después'],[('Tarjetas',['Pequeñas','Grandes']),('Lectura',['Referencia','Puede mejorar'])],'La visibilidad también puede influir en los aciertos')
    elif n==39:
        franjas(h,'Un taller de 25 minutos en Iquitos',[('Simulación',10),('Caso',6),('Orientación',4),('Reconocer',5)],'Practicar una decisión y facilitar el acceso a apoyo')
    elif n==40:
        titulo(h,'Dos puntos de entrada sin conexión')
        for y,nombre,color,fondo in [(103,'Tutoría',azul,cielo),(194,'Docente a cargo',morado,lila)]:
            h.box(54,y-32,213,64,fondo,13)
            h.text(160,y+7,nombre,22,color,w=194)
            h.arrow(281,y,410,148,color,5)
        h.box(426,97,236,105,menta,13)
        h.text(544,139,'Orientación',24,verde)
        h.text(544,176,'en privado',23,verde)
        h.cap('Información general en el mural y consulta reservada')
    elif n==41:
        fichas(h,'Lima Sur · comunicación del 25 de abril de 2026',[('Actividad','35','Vigilancias'),('Posibilidad','Revisitas','Al mismo lugar'),('Falta precisar','Locales','Cuántos distintos')],'Las visitas y los establecimientos son unidades distintas')
    elif n==42:
        tarjetas(h,'¿Qué muestra el expediente del agua?',[('📷','Fotografía','Hay un caño'),('📅','Aviso','Servicio en recreo'),('🔍','Pendiente','Verificar calidad')],'Una foto no acredita la calidad del agua')
    elif n==43:
        matriz(h,'Dos presentaciones de una fruta',['Opción A','Opción B'],[('Presentación',['Entera','Preparación']),('Conservación',['Verificada','Pendiente']),('Decisión',['Disponible','Revisar'])],'La condición de seguridad precede al precio')
    elif n==44:
        fichas(h,'Tres preguntas sobre el producto industrializado',[('Advertencias','Foto parcial','Solo una vista'),('Fecha','Borrosa','Sin lectura segura'),('Registro','Falta dato','Revisión pendiente')],'Una sola imagen no confirma todos los criterios')
    elif n==45:
        matriz(h,'Puestos ficticios y preguntas compartidas',['Interior A','Exterior B'],[('Agua segura',['Consta','Pendiente']),('Protección',['Consta','Consta']),('Variedad',['Pendiente','Consta'])],'La comparación de aula no certifica un establecimiento')
    elif n==46:
        matriz(h,'Huancayo · tope ficticio de tres soles',['Precio','Disponible','Accesible'],[('A',['S/ 2,50','No','No']),('B',['S/ 3,00','Sí','Sí']),('C',['S/ 3,50','Sí','No'])],'Solo B combina disponibilidad y precio dentro del tope')
    elif n==47:
        barras(h,'Descartables por cada cien servicios',[('A · 36 de 120',30),('B · 30 de 75',40)],'B tiene menos descartables en total y más por cien','',50)
    elif n==48:
        barras(h,'Días con alternativa en el último recreo de la semana',[('Inicio',2),('Meta',4),('Revisión',3)],'Se avanzó un día y falta uno para alcanzar la meta',' de 5',5)
    else:
        raise ValueError(clave)
    return h.out()
