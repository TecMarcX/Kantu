"""Planos de papel y recorridos de producción de tercero de secundaria."""
from figures import SVG as Lienzo, ink as tinta, white as blanco, gray as gris, blue as azul, mint as verde, violet as morado
from convivencia_secundaria_dos import _tarjetas as tarjetas, _titulo as titulo
from geografia_secundaria_dos import _fichas as fichas, _tramos as franjas, _cuadros as filas
from tecnica_secundaria_dos import _cronograma as horario
from geografia_secundaria_tres import matriz

rojo = '#ac3843'
cielo = '#e3efff'
menta = '#d8f5ed'
lila = '#efe7ff'


def tejido(h):
    titulo(h, 'Sarga de repetición tres · seis pasadas')
    for i in range(6):
        for j in range(6):
            marca = int((j-i)%3 != 2)
            x, y = 182+28*j, 71+28*i
            h.box(x-13,y-13,26,26,azul if marca else menta,3)
            h.text(x,y+7,str(marca),18,blanco if marca else tinta)
    h.text(475,102,'1 · Urdimbre visible',23,azul)
    h.text(475,150,'0 · Trama visible',23,verde)
    h.text(475,201,'110 → 011 → 101',23,morado)
    h.cap('La figura se desplaza una columna a la derecha')


def tapiz(h):
    titulo(h, 'Motivo de cuatro columnas · tres repeticiones')
    for j in range(12):
        x = 118+44*j
        h.text(x,85,j+1,19,azul if j%4==0 else gris)
        for i in range(3):
            tono = (azul,verde,morado)[j//4]
            h.box(x-20,96+44*i,40,40,tono if (j%4,i) in ((0,0),(0,1),(1,1)) else cielo,5)
    for x in (272,448):
        h.line(x,91,x,232,tinta,2)
    h.cap('Las marcas superiores ocupan las columnas 1, 5 y 9')


def planos(h,n):
    if n==17:
        titulo(h,'Cada cara necesita dos márgenes de 1 cm')
        for i in range(2):
            x = 80+280*i
            h.box(x,79,280,100,morado,0)
            h.box(x+20,79,240,100,cielo if i==0 else menta,0)
            h.text(x+140,137,'12 cm útiles',24,tinta)
            h.text(x+140,216,'1 + 12 + 1 = 14 cm',22,morado)
        h.line(360,78,360,180,blanco,2)
        h.cap('Patrones juntos · 14 + 14 = 28 cm de ancho')
    elif n==18:
        titulo(h,'Tablero de 18 × 12 cm · vista frontal')
        for i in range(2):
            for x,a,color in ((198,120,cielo),(318,96,menta)):
                y=76+72*i
                h.box(x,y,a,72,color,0)
                h.arrow(x+a/2,y+33,x+a/2,y+9,tinta,3)
                h.text(x+a/2,y+60,str(a//12)+' × 6',19,tinta)
        for y in (76,148,220):
            h.line(198,y,414,y,azul,2)
        for x in (198,318,414):
            h.line(x,76,x,220,azul,2)
        h.text(151,155,'12 cm',21,gris)
        h.text(535,117,'10 + 8 = 18',22,azul)
        h.text(535,186,'6 + 6 = 12',22,verde)
        h.cap('Medidas en cm · las cuatro flechas apuntan arriba')
    elif n==19:
        titulo(h,'Cuadrado ABCD · dos trazos distintos')
        h.box(134,78,144,144,cielo,0)
        for i,letra in enumerate('ABCD'):
            h.text(115 if i in (0,3) else 297,86 if i<2 else 228,letra,23,tinta)
        h.line(278,78,134,222,morado,5)
        h.arrow(134,78,277,221,azul,4)
        h.text(489,123,'Flecha · A hacia C',24,azul)
        h.text(489,184,'Pliegue · B con D',24,morado)
        h.cap('Al doblar por BD se hacen coincidir A y C')
    elif n==20:
        titulo(h,'Fila de cuatro módulos · longitudes en mm')
        for x,color in ((120,verde),(480,rojo)):
            h.box(x,108,360 if x==120 else 120,32,color,0)
        for valor in range(196,205):
            x=120+(valor-196)*60
            h.line(x,143,x,157,tinta,2)
            h.text(x,183,valor,21,tinta)
        h.line(480,82,480,159,tinta,4)
        h.text(480,76,'Límite 202',20,tinta)
        h.text(300,220,'Cabe hasta 202',21,verde)
        h.text(550,220,'Exceso',21,rojo)
        h.cap('4 × 49 = 196 mm · 4 × 51 = 204 mm')
    else:
        titulo(h,'Lectura del módulo incluso sin color')
        h.dot(205,119,46,tinta)
        h.path("M510 70 L458 165 L562 165 Z",tinta,tinta,1)
        h.text(205,207,'Canje',26,tinta)
        h.text(510,207,'Consulta',26,tinta)
        h.cap('El nombre y la forma distinguen los dos servicios')


def tecnica9(clave):
    n=int(clave)
    h=Lienzo((n-1)%5)
    h.box(19,12,682,235,blanco,18)
    if n==1:
        fichas(h,'Una maleta de lectura',[('Dentro','3 carpetas','4 fichas en cada una'),('Fichas','3 × 4 = 12','Por maleta'),('Además','1 guía','Para el conjunto')],'Cinco maletas · 60 fichas y 5 guías')
    elif n==2:
        matriz(h,'Una base y dos modelos de tapa',['Base B','Tapa C','Tapa M'],[('Cuentos',['8','8','0']),('Mapas',['6','0','6']),('Total',['14','8','6'])],'Agrupar las bases conserva la diferencia de tapas')
    elif n==3:
        filas(h,'Bandas continuas de treinta centímetros',[(8,'A · cuatro bandas de 80 cm rinden ocho tramos'),(10,'B · cinco bandas de 60 cm rinden diez tramos')],10,'Un sobrante de 20 cm no sirve como tramo completo')
    elif n==4:
        fichas(h,'Comprobación por componente',[('Base','P7','Origen documentado'),('Cubierta','P8','Sin constancia')],'Solo la base tiene procedencia comprobada')
    elif n==5:
        matriz(h,'Consulta sobre un bolsillo para tarjetas',['A','B'],[('Tarjeta',['Oculta','Visible']),('Título',['No se lee','Se lee'])],'¿Qué medida del bolsillo deja visible el título?')
    elif n==6:
        tarjetas(h,'Alcance del permiso de ilustración',[('🏫','Mural interno','Uso autorizado'),('📖','Guía externa','Permiso pendiente'),('✏️','Alternativa','Dibujo propio')],'Comprobar cada uso previsto')
    elif n==7:
        horario(h,'Disponibilidad · minutos después de las 9',60,[0,10,20,30,40,50,60],[('Sala',[(0,60,'9:00 a 10:00',0)]),('Material',[(10,55,'9:10 a 9:55',1)]),('Docente',[(20,50,'9:20 a 9:50',2)])],'Coinciden de 9:20 a 9:50 · treinta minutos')
    elif n==8:
        horario(h,'Cuatro días antes del armado · días transcurridos',4,[0,1,2,3,4],[('Diseño',[(0,4,'Cuatro días de trabajo',0)]),('Instrucciones',[(0,2,'Margen de dos días',2),(2,4,'Redacción',1)])],'Las instrucciones pueden ocupar los días tres y cuatro')
    elif n==9:
        horario(h,'Serie B, A, A · tiempo en minutos',20,[0,6,8,10,14,20],[('Producción',[(0,6,'B',0),(8,14,'A',1),(14,20,'A',1)]),('Cambio',[(6,8,'2',2)])],'B está lista en el minuto 6 · un solo cambio')
    elif n==10:
        fichas(h,'Separar los dos bloques de trabajo',[('Bloque de 12 min','Ordenar','12 minutos'),('Intermedio','Recreo','Sin tareas'),('Bloque de 18 min','Narrar','15 min y sobran 3')],'El relato completo necesita un tramo continuo')
    elif n==11:
        matriz(h,'Los caminos del relato sin conexión',['Inicio','Elección','Final'],[('Ruta A',['I','A','F']),('Ruta B',['I','Falta B','F'])],'Incluir B para ofrecer ambos recorridos')
    elif n==12:
        franjas(h,'Invitaciones · 26 en total',[('M2 · Norte',8),('M2 · Sur',5),('M1 · Centro',9),('Sin registro',4)],'Apartar 8 + 5 + 4 = 17 para revisión')
    elif n==13:
        matriz(h,'Veinticuatro bases para las dos salas',['Arte','Ciencia'],[('Previstas',['12','12']),('Confirmadas',['16','8'])],'El rótulo final sigue al destino confirmado')
    elif n==14:
        tarjetas(h,'¿La alternativa depende del mismo equipo?',[('🖨️','Impresora','No disponible'),('📄','Otro archivo','Misma impresora'),('✏️','Plantillas','Rotulado manual')],'Doce plantillas cubren las diez mesas')
    elif n==15:
        tejido(h)
    elif n==16:
        tapiz(h)
    elif 17<=n<=21:
        planos(h,n)
    elif n==22:
        matriz(h,'Directorios · referencias y cantidades',['Pedido','En bandeja','Cumplen'],[('N2',['8','8','8']),('S1',['6','4','4']),('S2',['0','2','0'])],'Faltan dos S1 aunque haya catorce unidades')
    elif n==23:
        tarjetas(h,'Información para resguardar un objeto',[('🗺️','Leyenda','Buscar custodia'),('🕒','Horario','Confirmar vigencia'),('📦','Recepción','Consultar condiciones')],'El plano localiza el servicio')
    elif n==24:
        fichas(h,'Libro L8 · dos estados distintos',[('Movimiento','Devuelto','Retorno registrado'),('Novedad','Cubierta','Desprendida'),('Préstamo','En revisión','Falta autorización')],'Una devolución no implica disponibilidad')
    elif n==25:
        matriz(h,'Reserva R7 · una solicitud en dos canales',['Código','Turno','Estado'],[('Mesa',['R7','10:00','Confirmado']),('Mensaje',['R7','10:00','Confirmado'])],'El segundo contacto conserva el mismo cupo')
    elif n==26:
        fichas(h,'Entrega de una lámina reservada',[('Comprobar','Código','Del registro'),('Ofrecer','Apoyo','Lectura en voz alta'),('Evitar','Prejuicio','Juzgar por el habla')],'Mantener la condición y facilitar su comprensión')
    elif n==27:
        titulo(h,'Descripción de una figura escolar')
        h.dot(186,150,83,cielo)
        h.path('M186 81 L157 129 L215 129 Z',azul,azul,1)
        for x in (158,214):
            h.dot(x,182,13,morado)
        h.text(464,115,'Triángulo en la parte superior',22,azul,w=355)
        h.text(464,189,'Dos puntos bajo el centro',22,morado,w=355)
        h.cap('Dentro del círculo · figura ficticia')
    elif n==28:
        tarjetas(h,'Solicitud H5 · ampliar la atención',[('📝','Recepción','Registrar el pedido'),('📤','Coordinación','Decisión pendiente'),('📩','Cierre','Comunicar la decisión')],'La derivación cambia de responsable')
    elif n==29:
        horario(h,'Relevo · minutos desde las 9:50',10,[0,2,4,6,8,9,10],[('Pendientes',[(0,6,'6 min',0)]),('Material',[(6,9,'3 min',1)]),('Margen',[(9,10,'1',2)])],'Diez minutos compartidos con atención cubierta')
    elif n==30:
        matriz(h,'Ciclo de mejora · adaptación de PRODUCE',['Primera tarea','Tarea siguiente'],[('Reconocer',['Autoevaluar','Ubicar el estadio']),('Actuar',['Elegir acciones','Implementar']),('Revisar',['Medir resultados','Reevaluar'])],'Usar los resultados para orientar el siguiente ciclo')
    elif n==31:
        franjas(h,'Diez soportes del aula vecina',[('En reserva',2),('En revisión',2),('Transferibles',6)],'Seis disponibles para una necesidad de nueve')
    elif n==32:
        matriz(h,'Una salida de A es una entrada de B',['Taller A','Traspaso','Quedan en A'],[('8 × 5 cm',['6','6','0']),('7 × 6 cm',['4','0','4'])],'La orden de siete unidades queda a una de completarse')
    elif n==33:
        franjas(h,'Destino de las veinte carpetas',[('Listas',13),('En revisión',3),('Por retornar',4)],'Regresaron 16 · el recuento cierra con 13 + 3 + 4')
    elif n==34:
        titulo(h,'Ventana visible del marco · 12 × 8 cm')
        h.box(115,63,256,176,morado,6)
        h.box(135,79,216,144,cielo,0)
        h.text(243,132,'Título',24,tinta)
        h.text(243,194,'Autoría',20,azul)
        h.arrow(243,196,415,196,azul,3)
        h.text(524,113,'Ficha removible',23,tinta)
        h.text(535,201,'Créditos visibles',22,azul)
        h.cap('Conservar el marco al sustituir el inserto')
    elif n==35:
        tarjetas(h,'Representar las capas sin exposición',[('🛑','Detener','Útil sin identificar'),('💬','Avisar','Apoyo docente'),('✏️','Sustituir','Dibujar las capas')],'Comprobar el orden con un esquema autorizado')
    elif n==36:
        matriz(h,'Cambios de rol y descanso',['Actividad A','Actividad B','Pausa'],[('Plan inicial',['Copiar','Transcribir','Más copia']),('Revisión',['Escribir','Explicar','Descansar'])],'Alternar acciones y respetar la pausa')
    elif n==37:
        fichas(h,'La seguridad se atiende de inmediato',[('Antes','A y B','Verificados'),('Señal','Interrumpir','Seguir el protocolo'),('Con permiso','Lote C','Retomar su revisión')],'Solo se vuelve con autorización')
    elif n==38:
        franjas(h,'Cinco guiones · estados sin duplicación',[('Entregados',3),('Por entregar',1),('Por revisar',1)],'Cuatro revisados incluyen los tres entregados')
    elif n==39:
        titulo(h,'Una letra de dirección y un número de cuadros')
        for x,codigo,nombre in ((175,'H4','Ejemplo'),(365,'V3','Práctica'),(550,'H2','Nuevo caso')):
            h.text(x,88,codigo,24,tinta)
            for i in range(int(codigo[1])):
                vertical=codigo[0]=='V'
                h.box(x-15+(0 if vertical else (i-(int(codigo[1])-1)/2)*34),132+((i-1)*34 if vertical else 0),30,30,morado if vertical else azul,4)
            h.text(x,230,nombre,20,gris)
        h.cap('H · fila horizontal  V · columna vertical')
    elif n==40:
        matriz(h,'Dos requisitos obligatorios',['Sin conexión','Letra grande'],[('Transmisión',['No','Sí']),('Ficha común',['Sí','No']),('Ampliada',['Sí','Sí'])],'La ficha ampliada cumple los dos requisitos')
    elif n==41:
        fichas(h,'Entrega por módulo · registro del cambio',[('Lunes','Propuesta','En discusión'),('Martes','Aprobación','Sin vigencia aún'),('Miércoles','Aplicación','Pedidos nuevos')],'El pedido del martes sigue por aula')
    elif n==42:
        tarjetas(h,'Una ayuda delimitada entre equipos',[('🧩','Equipo A','Duda sobre el inicio'),('🔍','Equipo B','Explica una fila'),('✍️','Equipo A','Resuelve la siguiente')],'El apoyo conserva la responsabilidad del encargo')
    elif n==43:
        horario(h,'Feria · minutos desde las diez',30,[0,5,10,15,20,25,30],[('Orientación',[(0,20,'8 planos',0)]),('Consulta',[(10,30,'6 planos',1)]),('Coinciden',[(10,20,'14 planos',2)])],'Entre las 10:10 y las 10:20 se requieren dos más')
    elif n==44:
        horario(h,'Mesa A · 35 minutos disponibles',35,[0,5,10,15,18,25,30,33,35],[('Orientación',[(0,15,'15 min',0)]),('Cambio',[(15,18,'3',2)]),('Consulta',[(18,33,'15 min',1)])],'Dos minutos de margen con una mesa autorizada')
    elif n==45:
        fichas(h,'Carpeta de continuidad · feria de Juanjuí',[('Antecedente','Dos mesas','Plan inicial'),('Aprobado','Solo A','Turnos sucesivos'),('Pendiente','Aviso','Confirmar difusión')],'Distinguir el acuerdo de su ejecución')
    else:
        raise ValueError(clave)
    return h.out()
