"""Casos de convivencia, lectura de señales y decisiones de tercero de secundaria."""
from figures import SVG as Lienzo, ink as tinta, white as blanco, gray as gris, blue as azul, mint as verde, violet as morado, drawicon as dibujar
from convivencia_secundaria_dos import _tarjetas as tarjetas, _titulo as titulo, _duraciones as duraciones
from geografia_secundaria_dos import _barras as barras, _fichas as fichas, _tramos as franjas, _cuadros as filas
from geografia_secundaria_tres import matriz

rojo = '#b63034'
cielo = '#e3efff'
menta = '#d8f5ed'
lila = '#efe7ff'


def encuentros(hoja):
    titulo(hoja,'Cuatro equipos · dos parejas por ronda')
    ubicacion={'A':(-59,104),'B':(59,104),'C':(-59,192),'D':(59,192)}
    for x,pares in ((141,('AB','CD')),(360,('AC','BD')),(579,('AD','BC'))):
        hoja.box(x-101,67,202,164,cielo,12)
        for par,color in zip(pares,(azul,morado)):
            (a,b),(c,d)=(ubicacion[i]for i in par)
            hoja.line(x+a,b,x+c,d,color,7)
            for letra in par:
                u,v=ubicacion[letra]
                hoja.dot(x+u,v,23,color)
                hoja.text(x+u,v+7,letra,21,blanco)
    hoja.cap('Cada equipo colabora con los otros tres')


def calendario(hoja,numero):
    alternar=numero==19
    titulo(hoja,'Seis sesiones · quién empieza' if alternar else 'Cinco recreos · un uso por día')
    valores=['1','2','3','4','5','6'] if alternar else ['Lun','Mar','Mié','Jue','Vie']
    for i,dia in enumerate(valores):
        paso=636/len(valores)
        x=42+paso*(i+.5)
        hoja.text(x,88,dia,22,gris)
        hoja.box(x-paso/2+3,103,paso-6,127,(cielo,menta)[i%2],9)
        dibujar(hoja,x,147,(('🌳','🌲')if alternar else ('📚','🎶'))[i%2],58)
        hoja.text(x,209,(('Robles','Cedros')if alternar else ('Lectura','Ensayo'))[i%2],22,(azul,verde)[i%2],w=paso-14)
    hoja.cap('Tres inicios para cada grupo' if alternar else 'Tres recreos de lectura y dos de ensayo')


def preferencia(hoja):
    titulo(hoja,'Señales reguladoras · formas para estudio')
    hoja.path('M166 67 H222 L262 107 V163 L222 203 H166 L126 163 V107 Z',rojo,blanco,4)
    hoja.path('M170 75 H218 L254 111 V159 L218 195 H170 L134 159 V111 Z','none',blanco,3)
    hoja.text(194,145,'PARE',32,blanco)
    hoja.path('M445 72 H605 L525 211 Z',blanco,rojo,13)
    hoja.text(525,109,'CEDA',18,tinta)
    hoja.text(525,130,'EL PASO',16,tinta)
    hoja.text(194,233,'Detener siempre',20,tinta)
    hoja.text(525,233,'Reducir y ceder',20,tinta)
    hoja.cap('Al ceder, detenerse cuando sea necesario')


def acera(hoja):
    titulo(hoja,'Plano de aula · salida del estacionamiento')
    hoja.box(75,131,570,71,menta,8)
    hoja.box(306,64,108,66,'#e0e6eb',3)
    hoja.text(361,90,'Garaje',20,tinta)
    hoja.arrow(361,101,361,123,morado,4)
    hoja.arrow(121,162,605,162,verde,6)
    hoja.text(362,193,'La acera continúa',19,tinta)
    hoja.box(49,206,622,31,gris,3)
    hoja.text(360,229,'Calzada',18,blanco)
    dibujar(hoja,109,99,'♿',48)
    hoja.text(207,106,'Peatones',20,azul)
    hoja.text(544,108,'Salida de auto',20,morado)
    hoja.cap('El vehículo debe respetar el paso peatonal')


def circulo(hoja):
    titulo(hoja,'Cada equipo espera el producto del otro')
    for x,texto,detalle,fondo in ((149,'Mapas','Pide extensión',cielo),(571,'Redacción','Pide boceto',menta)):
        hoja.box(x-100,88,200,112,fondo,14)
        hoja.text(x,130,texto,24,tinta)
        hoja.text(x,168,detalle,21,gris)
    hoja.arrow(267,116,453,116,azul,5)
    hoja.arrow(453,173,267,173,verde,5)
    hoja.text(360,152,'Esperan',20,tinta)
    hoja.cap('Probar juntos un recuadro y un párrafo')


def convivencia_tres(clave):
    n=int(clave)
    h=Lienzo((n-1)%5)
    h.box(19,12,682,235,blanco,18)
    if n==1:
        fichas(h,'Feria de lectura · mismas condiciones',[('Ingreso usual','Ficha','Hay cupos'),('Exigencia adicional','Ficha y aval','Solo por la ropa')],'Un origen supuesto no justifica otro requisito')
    elif n==2:
        tarjetas(h,'Cambiar la causa del humor',[('🎙️','Voz','Habla regional'),('🏷️','Enredo','Carteles de precio'),('💡','Solución','La voz descubre el cambio')],'La situación sostiene el humor')
    elif n==3:
        barras(h,'Encuesta de Cultura · percepción del racismo',[('En el país',53),('En sí mismo',8)],'Diferencia de 45 puntos porcentuales',' %',100)
    elif n==4:
        fichas(h,'Diseñar un juego entre dos aulas',[('Sesión 1','Elegir','Comparar turnos'),('Sesión 2','Probar','Responder a los aportes')],'El diseño puede cambiar después de escuchar')
    elif n==5:
        fichas(h,'Dos fuentes · vínculo sin demostrar',[('Relato anónimo','Reporte','Una experiencia'),('Nota del Indecopi','Sanciones','27 proveedores')],'Falta vincular el caso con una decisión')
    elif n==6:
        encuentros(h)
    elif n==7:
        franjas(h,'Cultura · 392 avisos al 21 de diciembre de 2026',[('Entregados',220),('Por entregar',172)],'La entrega mide difusión')
    elif n==8:
        filas(h,'Ejemplo · doce sobres al cambiar de turno',[(12,'12 recibidos a tiempo'),(8,'8 listos para usar')],12,'4 sin rótulo por 3 minutos = 12 minutos')
    elif n==9:
        tarjetas(h,'Dos paisajes y un recurso',[('🌊','Huanchaco','Caballitos de totora'),('🌿','Planta','Usos y cuidados'),('📚','Yunguyo','Saberes en un proyecto')],'Preguntar qué se aprende en cada lugar')
    elif n==10:
        tarjetas(h,'Telar · continuidad y cambio',[('🧵','Saber','Técnica textil'),('⚙️','Piezas','Fabricación digital'),('💬','Uso','Escuchar a quien teje')],'Un prototipo es una posibilidad')
    elif n==11:
        fichas(h,'Cerámica de Chulucanas · dos registros',[('1993 · pieza','Santodio Paz','Ficha del objeto'),('2026 · homenaje','Gerásimo Sosa','Reconocimiento al maestro')],'Lugar común y aportes distintos')
    elif n==12:
        tarjetas(h,'Muestra de productos del Indecopi · 2026',[('🍪','Cajamarca','Rosquitas de manteca'),('🍫','Amazonas','Cacao para chocolate')],'La selección no describe cada hogar')
    elif n==13:
        matriz(h,'Semana simulada para el intercambio',['Mié','Jue','Vie'],[('Aula 1',['Libre','Faena','Sin dato']),('Aula 2',['Libre','Sin dato','Feria'])],'Miércoles · disponibilidad compartida')
    elif n==14:
        titulo(h,'Comunidades que renovaron el Q’eswachaka en 2025')
        for i,nombre in enumerate(('Huinchiri','Chaupibanda','Choccayhua','Ccollana Quehue')):
            x,y=204+312*(i%2),104+86*(i//2)
            h.box(x-149,y-37,298,74,(cielo,menta,lila,'#fff0c8')[i],11)
            h.text(x,y+8,nombre,24,tinta,w=267)
        h.cap('Quehue · Canas · Cusco')
    elif n==15:
        fichas(h,'Red MIA · leer la convocatoria',[('Lo que anuncia','Diseños','Conocimientos y moda'),('Lo que busca','Autonomía','Falta evaluar resultados')],'Distinguir intención y efecto')
    elif n==16:
        franjas(h,'Dos aulas · intercambio simulado de 20 minutos',[('Exposición A',6),('Exposición B',6),('Pregunta A',4),('Pregunta B',4)],'Diez minutos para cada aula')
    elif n in (17,19):
        calendario(h,n)
    elif n==18:
        franjas(h,'De una sesión simulada de 30 minutos',[('Tiempo utilizado',22),('Por recuperar',8)],'Restituir el tiempo perdido por la falla')
    elif n==20:
        matriz(h,'Devoluciones de práctica · base de 20 por mes',['Firmadas','Listas'],[('Abril',['14','18']),('Mayo',['20','15'])],'Más firmas y menos equipos disponibles')
    elif n==21:
        tarjetas(h,'Tablero de seguimiento',[('📌','Riesgo','Cargo único y día'),('📊','Público','Resumen amplio'),('🔒','Privado','Apoyo individual')],'Un cargo único puede revelar un nombre')
    elif n==22:
        duraciones(h,'Últimos minutos del turno · ejemplo',[(6,'Final del ensayo'),(6,'Orden de sala')],['10:48','10:54','11:00'],'El siguiente turno ingresa a las 11:00')
    elif n==23:
        fichas(h,'Traslado temporal de la sala de lectura',[('Plazo','Dos semanas','Momento de revisar'),('Condición','Confirmación','Reapertura autorizada')],'La fecha de revisión no autoriza el retorno')
    elif n==24:
        matriz(h,'Sala de práctica · dos registros independientes',['Avisos','Desperfectos'],[('Antes',['8','8']),('Después',['2','8'])],'Bajaron los avisos y persistieron las fallas')
    elif n==25:
        tarjetas(h,'Funciones de señales verticales · ejemplos',[('🏥','Orienta','Hospital cercano'),('⚠️','Advierte','Curva peligrosa'),('🚗','Regula','Prohibido estacionar')],'Un destino no anula una restricción')
    elif n==26:
        preferencia(h)
    elif n==27:
        acera(h)
    elif n==28:
        tarjetas(h,'Simulación · aún en la acera',[('🔘','Solicitud','Pedir el cambio'),('⏳','Espera','Pase intermitente'),('🚦','Verificar','Pase habilitado y sin peligro')],'Pulsar el botón no autoriza a cruzar')
    elif n==29:
        barras(h,'ATU · puntos con señalización ante lluvias',[('Antes',59),('Dic. 2026',88)],'29 puntos adicionales')
    elif n==30:
        fichas(h,'Ejemplo · dos mensajes durante un desvío',[('Policía de tránsito','Esperar','Instrucción oficial'),('Vecino','Avanzar','Sugerencia informal')],'Prevalece la instrucción oficial de esperar')
    elif n==31:
        filas(h,'Automóvil de práctica · plazas para pasajeros',[(4,'4 asientos libres'),(3,'3 con protección disponible')],4,'El plan no alcanza para cuatro pasajeros')
    elif n==32:
        filas(h,'Ejemplo · zona de ascenso y descenso',[(2,'Dos espacios para maniobras'),(1,'Solo uno libre si un auto ocupa el otro')],2,'De dos a uno · se pierde el 50 %')
    elif n==33:
        fichas(h,'Chancayllo · fuente del MTC del 23 de diciembre',[('22 dic. 2026','Reunión','Realizada'),('23 dic. 2026','Instalación','Inicio informado'),('Ene. 2027','Estudio','Entrega prevista')],'La medida es temporal')
    elif n==34:
        franjas(h,'Prueba · doce turnos compartidos',[('Sección A',4),('Sección B',4),('Sección C',4)],'Revisar el reparto cuando el grupo crece')
    elif n==35:
        tarjetas(h,'Una petición que vuelve al inicio',[('📥','Solicitud','Mesa de edición'),('🔄','Demora','Se repite el acta'),('🔑','Desbloqueo','Ensayar una franja')],'Probar un cambio y revisar sus efectos')
    elif n==36:
        fichas(h,'Revista escolar · dos momentos del conflicto',[('Marzo','Cambio','Nueva tarea'),('Abril','Necesidad','Faltan horarios'),('Mayo','Bloqueo','No se revisan')],'La causa que persiste puede cambiar')
    elif n==37:
        duraciones(h,'Después de la tutoría · tarde de práctica',[(15,'Orden de útiles'),(5,'Margen')],['5:40','5:55','6:00'],'Los útiles se necesitan a las seis')
    elif n==38:
        circulo(h)
    elif n==39:
        franjas(h,'Bienvenida en dos medios · 40 minutos',[('Audio breve',15),('Ficha',20),('Revisión',5)],'Comparar fechas y lugares en ambos medios')
    elif n==40:
        tarjetas(h,'Reserva de una sala comunal',[('🗓️','Solicitud','Mismo turno'),('💡','Alternativa','Sábado por la mañana'),('📋','Pendiente','Autorización del local')],'La propuesta todavía necesita confirmación')
    elif n==41:
        matriz(h,'Visita virtual · máximo de 45 minutos',['Duración','Audio','Lectura'],[('Plan A',['32 min','Sí','No']),('Plan B',['42 min','Sí','Sí']),('Plan C',['50 min','Sí','Sí'])],'Solo B cumple el plazo y ofrece ambos medios')
    elif n==42:
        barras(h,'Ejemplo · mínimo de 3 minutos por equipo',[('A',7),('B',6),('C',2),('D',1)],'Promedio de 4 minutos · dos bajo el mínimo',' min')
    elif n==43:
        tarjetas(h,'La amenaza impide decidir con libertad',[('🛡️','Protección','Espacio seguro'),('🏫','Apoyo','Adulto de confianza'),('🔒','Revisión','Sin represalias')],'Evitar la confrontación forzada')
    elif n==44:
        matriz(h,'Reservas de práctica · tres periodos',['Coinciden','Pedidos','Proporción'],[('Antes',['6','30','20 %']),('Semana 1',['2','10','20 %']),('Semana 2',['8','40','20 %'])],'Cambió el total y se mantuvo la proporción')
    else:
        raise ValueError(clave)
    return h.out()
