"""Registros de autonomía y decisiones de estudio para cuarto de secundaria."""
from figures import SVG, ink as tinta, white as blanco

tonos = ('#20548b', '#7d407f', '#006353', '#9b4a0c', '#a12c43')
fondos = ('#e0efff', '#f5e7ff', '#c9f4e7', '#fff0cf', '#ffe6e9')
borde = '#bccdd8'


def nota(d, x, y, ancho, alto, rotulo, k=0, fuerte=False, tamano=22):
    d.box(x-ancho/2, y-alto/2, ancho, alto, tonos[k] if fuerte else fondos[k], 9)
    d.lines(x, y, rotulo, ancho-16, alto-4, tamano, blanco if fuerte else tonos[k], True, 3)


def cinta(d, elementos, unidad='min'):
    duraciones=[int(valor.split()[0]) for _,valor in elementos]
    total=sum(duraciones)
    d.text(360, 57, f'Tiempo previsto · {total} {unidad}', 26, tinta)
    x=39
    for k,((etiqueta,valor),duracion) in enumerate(zip(elementos,duraciones)):
        ancho=642*duracion/total
        d.box(x,76,ancho,51,tonos[k],0)
        d.text(x+ancho/2,109,duracion,24,blanco,True,ancho-8)
        x+=ancho
        centro=145+215*k
        d.box(centro-101,142,202,91,fondos[k],10)
        d.lines(centro,169,etiqueta,184,50,22,tonos[k],True,2)
        d.text(centro,220,valor,21,tinta,True,188)


def fracciones(d, partes):
    for i,(nombre,fraccion) in enumerate(partes):
        y=57+i*77
        a,b=map(int,fraccion.split('/'))
        assert 0<=a<=b
        d.lines(137,y,nombre,204,59,23,tonos[i],True,2)
        for j in range(b):
            paso=335/b
            x=251+paso*j
            d.box(x,y-19,paso-5,38,tonos[i] if j<a else blanco,5,tonos[i],2)
            if j<a:
                d.dot(x+paso/2-2.5,y,4,blanco)
        nota(d,637,y,89,48,fraccion,i)


def parejas(d, partes, invertida=False):
    x=488 if invertida else 231
    for k,(nombre,detalle)in enumerate(partes[:2]):
        y=76+112*k
        d.box(x-184,y-49,368,98,fondos[k],13)
        d.box(x-184,y-49,7,98,tonos[k],3)
        d.text(x,y-16,nombre,22,tonos[k],True,336)
        d.lines(x,y+17,detalle,336,55,22,tinta,True,2)
        d.arrow(296 if invertida else 422,y,264 if invertida else 454,116+35*k,tonos[k],3)
    x=151 if invertida else 569
    d.box(x-108,30,216,205,tonos[2],15)
    d.lines(x,72,partes[2][0],196,58,22,blanco,True,2)
    d.line(x-73,108,x+73,108,blanco,2)
    d.lines(x,165,partes[2][1],190,110,22,blanco,True,4)


def ficha(d,partes):
    d.box(49,24,622,213,'#fff9e5',10)
    for i,(nombre,detalle)in enumerate(partes):
        y=60+70*i
        d.dot(72,y,12,blanco,tonos[i],3)
        d.line(41,y,73,y,tonos[i],6)
        d.line(97,30,97,230,'#d1ac89',2)
        d.lines(198,y,nombre,184,63,22,tonos[i],True,2)
        d.lines(475,y,detalle,352,60,22,tinta,True,2)
        if i<2:d.line(105,y+35,656,y+35,borde,2)


def fila(d,partes,modo):
    if modo=='cadena':
        for i in range(2):
            d.line(143+217*i,64,345+217*i,64,borde,6)
    for i,(nombre,detalle)in enumerate(partes):
        x=143+217*i
        if modo=='agenda':
            d.box(x-100,32,200,198,fondos[i],13)
            d.box(x-100,32,200,67,tonos[i],12)
            for j in [-1,1]:d.box(x+j*61-7,21,14,28,blanco,6,tonos[i],3)
            d.lines(x,69,nombre,177,49,22,blanco,True,2)
            d.lines(x,164,detalle,178,123,23,tinta,True,4)
        elif modo=='cadena':
            d.dot(x,64,35,tonos[i])
            d.text(x,75,i+1,33,blanco)
            d.lines(x,128,nombre,197,52,22,tonos[i],True,2)
            d.lines(x,191,detalle,189,86,22,tinta,True,3)
        else:
            d.box(x-94,29,188,207,fondos[i],11)
            d.box(x-78,43,156,7,tonos[i],3)
            d.lines(x,85,nombre,175,60,22,tonos[i],True,2)
            d.lines(x,166,detalle,173,109,22,tinta,True,4)
            if i<2:d.arrow(x+96,137,x+119,137,tinta,3)


def comparar(d,partes,modo):
    for i,(nombre,detalle)in enumerate(partes):
        y=55+78*i
        if modo=='registro':
            d.box(42,y-31,635,62,fondos[i],10)
            d.box(42,y-31,10,62,tonos[i],4)
            d.lines(164,y,nombre,211,57,22,tonos[i],True,2)
            d.line(277,y-20,277,y+20,tonos[i],2)
            d.lines(476,y,detalle,380,58,22,tinta,True,2)
        elif modo=='comparar':
            nota(d,146,y,215,64,nombre,i,True)
            d.arrow(263,y,290,y,tinta,3)
            nota(d,492,y,378,65,detalle,i)
        else:
            d.dot(65,y,22,tonos[i])
            d.text(65,y+7,i+1,22,blanco)
            if i<2:d.line(65,y+22,65,y+56,tonos[i],4)
            d.lines(192,y,nombre,187,60,22,tonos[i],True,2)
            nota(d,484,y,390,64,detalle,i)


def lista(d,partes):
    for k,(nombre,detalle)in enumerate(partes):
        x=141+219*k
        d.box(x-92,34,184,114,blanco,3,tonos[k],0 if k==0 else 4)
        if k==0:
            for y in (34,148):
                for j in range(12):d.line(x-92+j*16,y,x-84+j*16,y,tonos[k],3)
            for lado in (-92,92):
                for j in range(7):d.line(x+lado,40+j*16,x+lado,48+j*16,tonos[k],3)
        if k==1:d.box(x-85,41,170,100,blanco,3,tonos[k],2)
        d.lines(x,91,nombre,154,78,26,tonos[k],True,2)
        d.lines(x,194,detalle,192,75,22,tinta,True,3)


def circulo(d):
    for i,(rotulo,diametro)in enumerate([('Dibujo inicial',2),('Dibujo corregido',3)]):
        x=192+336*i
        r=diametro*22
        d.text(x,45,rotulo,22,tonos[i])
        d.dot(x,128,r,fondos[i],tonos[i],3)
        d.line(x-r,128,x+r,128,tonos[i],3)
        for lado in (-1,1):d.dot(x+lado*r,128,5,tonos[i])
        d.text(x,230,f'{diametro} cm de diámetro',23,tinta)


def matriz(d,datos):
    for i,fila_datos in enumerate(datos):
        for j,celda in enumerate(fila_datos):
            x=143+217*j
            nota(d,x,56+78*i,210,68,celda,j if i==0 else i-1,i==0,22)


def barras(d,etiquetas,cifras,valores,techo,unidad):
    for i,(nombre,cifra,valor) in enumerate(zip(etiquetas,cifras,valores)):
        x=144+216*i
        alto=114*valor/techo
        d.box(x-59,175-alto,118,alto,tonos[i],5)
        d.text(x,164-alto,cifra,22,tonos[i],True,195)
        d.lines(x,207,nombre,198,56,21,tinta,True,2)
    d.line(45,176,675,176,tinta,3)
    if unidad:d.text(360,248,unidad,17,tinta)


def estados(d):
    d.text(360,52,'16 tarjetas en cada momento',24,tinta)
    for i,(nombre,datos)in enumerate([('Inicio',[6,10,0]),('Final',[2,13,1])]):
        d.text(90,108+61*i,nombre,22,tinta)
        x=149
        for j,valor in enumerate(datos):
            if not valor:continue
            d.box(x,78+61*i,valor*32,45,tonos[j],0)
            d.text(x+16*valor,108+61*i,valor,23,blanco)
            x+=32*valor
    for i,nombre in enumerate(['Prestadas','Disponibles','En revisión']):
        x=134+i*217
        d.box(x-81,207,19,19,tonos[i],3)
        d.text(x+22,224,nombre,20,tinta,True,160)


def autonomia10(codigo):
    n=int(codigo)
    titulo,partes,modo=esquemas[n]
    d=SVG(n%5)
    d.box(17,11,686,245,blanco,18)
    if n==4:
        matriz(d,[['Recorrido','Atención','Suma'],['8 minutos','9 minutos','17 minutos'],['Recreo','15 minutos','Faltan 2 min']])
    elif n==6:cinta(d,partes)
    elif n==8:lista(d,partes)
    elif n==17:circulo(d)
    elif n==18:cinta(d,[('Hipótesis','10 min'),('Reunión','12 min'),('Otra ruta','6 min')])
    elif n==28:barras(d,['Inicio','Hoy','Meta'],['4','6','8'],[4,6,8],10,'Aciertos en diez ejercicios')
    elif n==32:barras(d,['Inicio','Lectura','Devolución'],['3','2','1'],[3,2,1],3,'Menciones en cinco mensajes')
    elif n==35:matriz(d,[['Ancho','Pases libres','Atascos'],['8 cm','4','0'],['9 cm','1','3']])
    elif n==39:matriz(d,[['Ronda','Primero','Después'],['Una','Diagrama · 5/6','Tabla · 3/6'],['Dos','Tabla · 5/6','Diagrama · 3/6']])
    elif n==43:barras(d,[p[0]for p in partes],['5,8','4,9','2,1'],[5.8,4.9,2.1],6,'')
    elif n==47:matriz(d,[['Rubro (S/)','Marzo','Junio'],['Papel','461,60','461,60'],['Cartuchos','1971,49','1671,60']])
    elif n==53:barras(d,['Gusta el dibujo','Hallan el punto','Meta de uso'],['9','4','8'],[9,4,8],10,'Personas de un total de diez')
    elif n==57:estados(d)
    elif modo=='minutos':cinta(d,partes,'s' if n==52 else 'min')
    elif modo=='medida':fracciones(d,partes)
    elif modo in ('contraste','decision'):parejas(d,partes,n in (10,33,45))
    elif modo=='ficha':ficha(d,partes)
    elif modo in ('ruta','agenda','cadena'):fila(d,partes,modo)
    elif modo in ('comparar','registro','cambio'):comparar(d,partes,modo)
    else:raise ValueError(f'Tipo de esquema desconocido {modo}')
    d.box(23,263,674,62,blanco,18)
    d.lines(360,294,titulo,635,58,26,tinta,True,2)
    return d.out()


esquemas = {1: ('BNP de San Borja · Tercer trimestre de 2026',
     [['Usuarios', '5264 registrados'], ['Visitas', '19 784 ingresos'], ['Prueba', 'Explicar sin confundir']],
     'contraste'),
 2: ('Aciertos con datos iniciales revisados', [['Desnivel', '5/5'], ['Conversión', '2/5'], ['Interpretación', '5/5']], 'medida'),
 3: ('Una cédula con respaldo',
     [['Observar', 'Rasgos de cada puerta'], ['Consultar', 'Pie de la pieza'], ['Verificar', 'Nombre y vínculo']],
     'ficha'),
 4: ('El tiempo de un préstamo', [['Recorrido', '8 minutos'], ['Atención', '9 minutos'], ['Recreo', 'Solo hay 15 minutos']], 'decision'),
 5: ('Qué se corrige primero',
     [['Tabla', 'A tarda 18 min y B tarda 12'], ['Texto', 'A aparece como primero'], ['Revisión', 'B termina 6 min antes']],
     'registro'),
 6: ('Veinte minutos con el fascículo', [['Primer intento', '8 min'], ['Cotejo', '4 min'], ['Nueva prueba', '8 min']], 'ruta'),
 7: ('Aciertos de Luz en una ronda', [['Pistas pertinentes', '3/4'], ['Relaciones claras', '3/4'], ['Ambos criterios', '2/4']], 'medida'),
 8: ('Estados legibles en papel',
     [['Por hacer', 'Borde punteado y texto'], ['En curso', 'Borde doble y texto'], ['Listo', 'Borde continuo y texto']],
     'comparar'),
 9: ('Escenario con una quinta revisión', [['Cuatro fichas', '24 min'], ['Una adicional', '8 min'], ['Registro', '6 min']], 'minutos'),
 10: ('Una base y dos productos',
      [['Registro', '6, 3 y 8 minutos'], ['Mapa', 'Orden y duración'], ['Preguntas', 'Causas por explorar']],
      'decision'),
 11: ('Dos momentos para una misma tarea',
      [['Lunes', '4 ideas al terminar'], ['Martes', '2 ideas y 1 añadido'], ['Siguiente meta', '3 o más sin añadidos']],
      'agenda'),
 12: ('Cuándo cambiar de modelo', [['Con guía', '4 de 4 pares'], ['Sin guía', '3 de 4 pares'], ['Sin guía', '4 de 4, primer logro']], 'cambio'),
 13: ('Trabajo antes del cotejo', [['Imágenes', '9 min'], ['Cambio', '2 min'], ['Cédulas', '12 min']], 'minutos'),
 14: ('Dos días y una condición de continuidad',
      [['Lunes', '12 de 16 min en preguntas'], ['Martes', '22 min previstos para 18'], ['Ajuste', '10 de diálogo y 8 de revisión']],
      'agenda'),
 15: ('Antes de conversar con la biblioteca',
      [['Título', 'El parque en 1872'], ['Crédito', 'Publicación de 1987'], ['Consulta', '¿Cuándo se dibujó?']],
      'cadena'),
 16: ('Nota para continuar',
      [['Acuerdo', '2 tarjetas por cada mesa'], ['Registro', '9 utilizables de 12'], ['Pendiente', 'Completar 3 y verificar']],
      'registro'),
 17: ('Espacio de giro de 1,50 m a escala 1 a 50',
      [['Indispensable', 'Giro, entrada y control en 16 min'], ['Adicional', 'Texturas en 6 min'], ['Disponible', '18 minutos']],
      'contraste'),
 18: ('Trabajo personal y reunión',
      [['Antes', '10 min para dos hipótesis'], ['Durante', '12 min para contrastar'], ['Después', '6 min con otro escenario']],
      'agenda'),
 19: ('Dos fuentes y dos tipos de afirmación',
      [['Teatro', 'Orden de motivos'], ['Danza', 'Cambio entre 2016 y 2024'], ['Prueba', 'Explicar qué aporta cada pasaje']],
      'contraste'),
 20: ('De 40 % a 50 % en el ejemplo',
      [['Distancia', '10 puntos porcentuales'], ['Cambio relativo', '10 entre 40 equivale al 25 %'], ['Decisión', 'Leer qué comparación se pide']],
      'comparar'),
 21: ('Una ayuda distinta en cada momento',
      [['Modelo', 'Operación ya indicada'], ['Ensayo', 'Pregunta sobre la magnitud'], ['Prueba', 'Plano ampliado sin pista']],
      'agenda'),
 22: ('Una repregunta que nace de la escucha',
      [['Respuesta', 'Algunos días hay más consultas'], ['Precisión', '¿En qué días?'], ['Continuación', '¿Qué cambia los viernes?']],
      'ficha'),
 23: ('Dos preguntas distintas sobre una caja',
      [['Origen', 'Fibra nueva'], ['Destino', 'Se acepta en el sistema local'], ['Resultado', 'La caja M contradice la regla']],
      'cambio'),
 24: ('Del detalle a una explicación provisional',
      [['Hecho', 'Eva vuelve a abrir la carta'], ['Pista', 'Vio a su hermano esperando'], ['Inferencia', 'Quizá quiso compartirla']],
      'ruta'),
 25: ('Qué mide el 80 % en este ejemplo',
      [['Con atención', '8 distritos de 10'], ['Uso personal', 'Faltan registros de uso'], ['Meta', 'Delimitar cada conclusión']],
      'contraste'),
 26: ('Comparar solo fichas válidas',
      [['Método A', '30 min para 6 válidas'], ['Método B', '28 min para 7 válidas'], ['Segundo ensayo', 'Verificar el ahorro de B']],
      'registro'),
 27: ('Primera revisión de diez propuestas', [['Confirmadas', '7/10'], ['Meta', '8/10'], ['Máximo posible', '9/10']], 'medida'),
 28: ('Dos referencias para Claudia', [['Inicio', '4 aciertos de 10'], ['Ahora', '6 aciertos de 10'], ['Meta', '8 aciertos de 10']], 'comparar'),
 29: ('Lo que cambia entre dos rondas',
      [['Aciertos', '6 de 8 en ambas'], ['Con respaldo', 'Pasan de 2 a 5'], ['Pendiente', 'Dos casos de ironía']],
      'registro'),
 30: ('Cómo se distribuyen los seis juicios', [['Ambos aceptan', '3/6'], ['Ambos revisan', '1/6'], ['Discrepan', '2/6']], 'medida'),
 31: ('Antes de preparar ocho copias',
      [['Muestra', 'Una tarjeta completa'], ['Ensayo', '¿Qué criterio de orden se entiende?'], ['Corrección', '3 min en lugar de 24']],
      'ficha'),
 32: ('Cinco mensajes y seis observaciones', [['Inicio', '3 menciones'], ['Lectura', '2 menciones'], ['Devolución', '1 mención']], 'registro'),
 33: ('Qué hacer con el comentario',
      [['Problema', 'No ubico el dato errado'], ['Propuesta', 'Añadir una alarma'], ['Prueba', 'Texto junto a la casilla']],
      'decision'),
 34: ('Una lectura en dos momentos',
      [['Antes de leer', 'Recomendar sin revelar el final'],
       ['Después de leer', 'Discutir una decisión'],
       ['Control', 'Probar la reseña por separado']],
      'contraste'),
 35: ('El mismo soporte en dos condiciones',
      [['Tarjeta de 8 cm', '4 pases libres de 4'], ['Tarjeta de 9 cm', '1 pase libre de 4'], ['Revisión', 'Conservar ambas pruebas']],
      'comparar'),
 36: ('Una respuesta con seguimiento',
      [['Antes', '5 de 8 pedidos'], ['Después', '7 de 8 pedidos repetidos'], ['Viernes', '8 pedidos diferentes']],
      'cambio'),
 37: ('Hasta dónde llegó la pauta', [['Afirmación', '6/6'], ['Respaldo', '5/6'], ['Comprobación', '2/6']], 'medida'),
 38: ('Control de una exposición a las 11:00',
      [['10:25', 'Comienza la prueba'], ['10:32', 'Se inicia la corrección'], ['10:55', 'Segunda prueba terminada']],
      'comparar'),
 39: ('Dos órdenes con el mismo resultado por método',
      [['Diagrama', '8 de 12 en total'], ['Tabla', '8 de 12 en total'], ['Primer turno', '10 de 12 entre ambos']],
      'decision'),
 40: ('Velocidad y posibilidad de terminar',
      [['Versión A', '4 de 4 en 8 min de media'], ['Versión B', '3 de 4 en 5 min de media'], ['Pendiente', 'Reponer la leyenda']],
      'contraste'),
 41: ('Plan posible para los 25 minutos restantes', [['Plano', '16 min'], ['Prueba', '6 min'], ['Reserva', '3 min']], 'minutos'),
 42: ('Una revisión antes y otra después',
      [['Miércoles 11:35', 'Verificar la fecha'], ['Miércoles 12:00', 'Imprimir tras corregir'], ['Viernes', 'Examinar errores repetidos']],
      'registro'),
 43: ('Aumentos anuales en puntos porcentuales',
      [['2021 a 2022', '5,8 puntos'], ['2022 a 2023', '4,9 puntos'], ['2023 a 2024', '2,1 puntos']],
      'contraste'),
 44: ('La misma etiqueta de 18 %',
      [['Ministerio', '924 encuestas'], ['Gobierno regional', '930 encuestas'], ['Diferencia', '6 encuestas']],
      'comparar'),
 45: ('Encuesta de satisfacción de la PCM',
      [['Programadas', '5020 encuestas'], ['Realizadas', '5166 encuestas'], ['Campo', 'Noviembre de 2025 a enero de 2026']],
      'decision'),
 46: ('Comprensión de publicaciones digitales',
      [['Base correcta', '975 respuestas'], ['Dato publicado', '594 respuestas afirmativas'], ['Control', '60,9 % aproxima el recuento']],
      'registro'),
 47: ('MINAM · Papel y cartuchos en dos meses de 2026',
      [['Papel', 'S/ 461,60 en cada mes'], ['Cartuchos', 'S/ 299,89 menos en junio'], ['Control', 'La diferencia total coincide']],
      'registro'),
 48: ('Ejemplo simulado de precipitación',
      [['Estación A', '2 mm más 200 % dan 6 mm'], ['Estación B', '20 mm más 50 % dan 30 mm'], ['Control', 'Comparar las bases']],
      'contraste'),
 49: ('Qué permite defender una elección',
      [['Manglar', 'Estuario y agua salobre'], ['Bofedal', 'Terreno andino saturado'], ['Si falta un rasgo', 'Preguntar antes de elegir']],
      'contraste'),
 50: ('Dos funciones en una etiqueta ficticia',
      [['Marca', 'Luna Clara'], ['Información', 'Elaborado con Café Villa Rica'], ['Prueba', 'Identificar ambas funciones']],
      'ficha'),
 51: ('Primero se identifica el servicio',
      [['Caso', 'Cobro duplicado'], ['Dato decisivo', 'Agua o telefonía'], ['Consulta', 'Apartado del servicio']],
      'cadena'),
 52: ('Guion ensayado de 180 segundos', [['Apertura', '50 s'], ['Acción', '85 s'], ['Revisión', '45 s']], 'minutos'),
 53: ('Dos resultados para una misma tarjeta',
      [['Preferencia', '9 de 10 eligen el dibujo'], ['Uso', '4 de 10 hallan el punto'], ['Objetivo', '8 de 10 sin ayuda']],
      'decision'),
 54: ('El recorrido de una interpretación',
      [['Antes', 'Forma parecida, ¿uso común?'], ['Durante', 'Almacenar o servir'], ['Después', 'La forma sola no decide']],
      'agenda'),
 55: ('Banco de vestuario · Mi objetivo',
      [['Fortaleza', 'Reconozco 8 prendas'], ['Dificultad', 'Confundo dos movimientos'], ['Prueba', 'Explicar 3 de 4 en cada ronda']],
      'cadena'),
 56: ('Una sesión de control de inventario', [['Preparación', '8 min'], ['Préstamo y control', '20 min'], ['Cierre', '2 min']], 'minutos'),
 57: ('Dieciséis tarjetas después del retorno',
      [['Prestadas', '2 continúan fuera'], ['Disponibles', '10 anteriores y 3 habilitadas'], ['En revisión', '1 aún no disponible']],
      'registro'),
 58: ('Elegir entre ocho tarjetas por diseño',
      [['Diseño A', '8 libres, falta el estado'], ['Diseños B y C', '16 y 24 libres, ambos legibles'], ['Elección', 'B cumple y deja menos']],
      'decision'),
 59: ('Préstamos simulados sin ayuda oral', [['Mesa autora', '10/10'], ['Otra mesa', '6/10'], ['Tras la revisión', '9/10']], 'medida'),
 60: ('Una decisión que puedo defender',
      [['Inicio', '2 de 5 movimientos'], ['Cambio', 'Anotar el estado previo'], ['Próximo reto', '4 de 5 en otro servicio']],
      'ruta')}
