"""Instrumentos de evaluación para proyectos escolares para cuarto de secundaria."""
from tecnologia_quinto import SVG, blanco, tinta, azul, rojo, verde, violeta, cielo, menta, rosa, lila, oscuro, linea, texto
from participacion_secundaria_dos import secuencia, dos_columnas, relacion, contraste
from participacion_secundaria_tres import acuerdo, cuadrantes
from economia_secundaria_dos import barras, partes, recorrido, calendario
from economia_secundaria_tres import comparar
from economia_secundaria_cuatro import cuadro


def indicador10(codigo):
    numero = int(codigo)
    d = SVG(numero % 5)
    d.box(18, 12, 684, 244, blanco, 18)
    grupos = (instrumentos, percepciones, calidad, ambiente, impacto)
    grupos[(numero - 1) // 12](d, numero)
    d.cap(titulos[numero - 1], tinta)
    return d.out()


def matriz(d, titulo, filas, columnas, celdas, pie):
    """Cuatro cantidades con los cruces de dos variables y un pie de lectura."""
    texto(d, 360, 43, titulo, 624, tinta, 24)
    for j, nombre in enumerate(columnas):
        texto(d, 314 + 240 * j, 82, nombre, 225, oscuro, 20)
    for i, (nombre, par) in enumerate(zip(filas, celdas)):
        y = 113 + 56 * i
        texto(d, 111, y + 8, nombre, 151, tinta, 20)
        for j, valor in enumerate(par):
            x = 314 + 240 * j
            d.box(x - 114, y - 22, 228, 48, (cielo, lila)[i], 10)
            texto(d, x, y + 10, str(valor), 205, tinta, 22)
    texto(d, 360, 235, pie, 637, oscuro, 21)


def instrumentos(d, n):
    if n == 1:
        cuadro(d, 'BNP · cuatro unidades de registro', [('Usuarios registrados', '5264'), ('Visitas', '19 784'), ('Consultas', '14 109'), ('Préstamos', '11 699')])
    elif n == 2:
        acuerdo(d, [('Lista de cotejo', '9 de 10 puestos con leyenda'), ('Cuestionario', '32 de 50 opiniones favorables')], 'Vincular por puesto y franja sin confundir puestos con respuestas')
    elif n == 3:
        barras(d, 'Entregas según dos reglas de plazo', [('Junio, mismo día', 90, '90 %', azul), ('Julio, mismo día', 96, '96 %', azul), ('Julio, dos horas', 78, '78 %', violeta)], 100)
    elif n == 4:
        recorrido(d, '¿Qué evidencia tenemos para cada paso?', [('Producción', '40 guías elaboradas'), ('Entrega', '32 entregas registradas'), ('Logro final', '25 aciertos de 30 tareas')])
    elif n == 5:
        acuerdo(d, [('Total del grupo', '24 respuestas'), ('Celdas visibles', '14 de texto y 9 de audio')], '24 − 14 − 9 = 1 respuesta que se puede deducir')
    elif n == 6:
        recorrido(d, 'Filtrar por clase de movimiento y por estado', [('Registro', '48 movimientos'), ('Altas', '41 pedidos nuevos'), ('Vigentes', '41 − 3 = 38 pedidos')])
    elif n == 7:
        comparar(d, 'Una marca por canal, varias por encuesta', [('Personas', '28 de 40', '70 %'), ('Menciones', '28 de 56', '50 %')])
    elif n == 8:
        matriz(d, 'Cruce de las decisiones de dos revisores', ['A · demora', 'A · información'], ['B · demora', 'B · información'], [(9, 2), (2, 7)], '9 + 7 = 16 acuerdos de 20 fragmentos')
    elif n == 9:
        barras(d, 'Casos por intervalo de espera', [('Menos de 5 min', 2, '2 casos', azul), ('5 a menos de 10', 4, '4 casos', violeta), ('10 min o más', 2, '2 casos', oscuro)], 4)
    elif n == 10:
        matriz(d, '¿La descarga predice el éxito del recorrido?', ['Descarga', 'No descarga'], ['Completa', 'No completa'], [(24, 6), (6, 4)], '6 + 6 = 12 discrepancias en 40 recorridos')
    elif n == 11:
        contraste(d, [('Pedido A', '10 afiches y 2 incidencias'), ('Pedido B', '20 afiches y 1 incidencia'), ('Pedido C', '30 afiches y 0 incidencias')])
    elif n == 12:
        partes(d, 'BNP · 11 699 préstamos en el tercer trimestre', [('Monografías', 5955, '5955', azul), ('Periódicas del Perú', 5182, '5182', violeta), ('Otros ocho tipos', 562, '562', oscuro)], 11699)


def percepciones(d, n):
    if n == 13:
        matriz(d, 'Dos valoraciones favorables de la espera', ['Encuesta PCM', 'Feria simulada'], ['Muy satisfecho', 'Satisfecho'], [('12 %', '74 %'), ('24 %', '62 %')], 'En ambos grupos las dos categorías reúnen el 86 %')
    elif n == 14:
        acuerdo(d, [('Promotores', '14 de 40, el 35 %'), ('Detractores', '16 de 40, el 40 %')], 'Saldo de recomendación · 35 − 40 = −5 puntos')
    elif n == 15:
        barras(d, 'Casos que llegan a cada etapa del canal', [('Conocen', 18, '18 de 30', azul), ('Ubican', 12, '12 de 30', violeta), ('Envían', 9, '9 de 30', oscuro)], 30)
    elif n == 16:
        partes(d, '¿Son fáciles de comprender? · 975 respuestas', [('Sí', 594, '594', azul), ('Regular', 353, '353', violeta), ('No', 28, '28', oscuro)], 975)
    elif n == 17:
        recorrido(d, 'Percepción menos reloj · minutos', [('Caso A', '9 − 6 = +3'), ('Caso B', '8 − 8 = 0'), ('Caso C', '7 − 10 = −3')])
    elif n == 18:
        partes(d, 'Finalidad de las 114 solicitudes', [('Académica', 76, '76', azul), ('Entretenimiento', 34, '34', violeta), ('Laboral', 4, '4', oscuro)], 114)
    elif n == 19:
        comparar(d, 'Variación en puntos porcentuales', [('Con índice', '78 % − 50 %', '+28 puntos'), ('Comparación', '72 % − 60 %', '+12 puntos')])
    elif n == 20:
        comparar(d, 'Logros según la oferta inicial', [('Con oferta', '(24 + 4) de 40', '70 %'), ('Sin oferta', '22 de 40', '55 %')])
    elif n == 21:
        matriz(d, 'Porcentaje resuelto por tipo de consulta', ['Abril', 'Mayo'], ['Sencillas', 'Complejas'], [('90 %', '60 %'), ('85 %', '55 %')], 'El total pasa del 66 % al 79 % al cambiar la mezcla')
    elif n == 22:
        acuerdo(d, [('Suma publicada', '99,9 %'), ('Diferencia frente al total', '0,1 punto porcentual')], 'Margen conjunto por redondeo · 5 × 0,05 = 0,25 puntos')
    elif n == 23:
        matriz(d, 'Porcentajes por sede y por indicador', ['Sede A', 'Sede B'], ['Puntualidad', 'Satisfacción'], [('90 %', '84 %'), ('70 %', '66 %')], 'Pendiente de comparar · carga de trabajo por persona')
    elif n == 24:
        barras(d, 'Una guía de decisiones en 40 tarjetas', [('Declaran claridad', 36, '36 de 40', azul), ('Deciden bien', 30, '30 de 40', violeta), ('Meta de aciertos', 32, '32 de 40', oscuro)], 40)


def calidad(d, n):
    if n == 25:
        partes(d, '¿Dónde se usó la tela del lote L?', [('Solo tapa', 9, '9 libretas', azul), ('Ambas piezas', 7, '7 libretas', violeta), ('Solo bolsillo', 4, '4 libretas', oscuro)], 20)
    elif n == 26:
        recorrido(d, 'Lectura de B menos lectura de A, en mm', [('Sobre 1', '102 − 100 = 2'), ('Sobre 2', '107 − 105 = 2'), ('Sobre 3', '112 − 110 = 2')])
    elif n == 27:
        comparar(d, 'Abertura mínima menos ancho máximo', [('Antes', '101 − 101', '0 mm'), ('Propuesta', '101 − 100', '1 mm')])
    elif n == 28:
        partes(d, '¿Qué resultado tienen los 30 estuches?', [('Cumplen', 17, '17 casos', azul), ('Falla temprana', 3, '3 casos', rojo), ('En observación', 10, '10 casos', violeta)], 30)
    elif n == 29:
        acuerdo(d, [('Empresas evaluadas', '330 beneficiarias'), ('Reportan un aumento', '80,6 % de las empresas')], '¿Cuánto crecieron las ventas? Hacen falta montos comparables.')
    elif n == 30:
        recorrido(d, 'Seguimiento de 60 cierres a siete días', [('Posteriores', '12 mensajes recibidos'), ('Mismo motivo', '9 mensajes en 6 casos'), ('Reabiertos', '6 de 60 · 10 %')])
    elif n == 31:
        comparar(d, 'Salidas en 3600 segundos disponibles', [('Necesarias', '3600 ÷ 120', '30 salidas'), ('Previstas', '3600 ÷ 150', '24 salidas')])
    elif n == 32:
        recorrido(d, 'Pendientes + llegadas − atenciones', [('Inicio', '0 + 2 − 2 = 0'), ('Medio', '0 + 8 − 5 = 3'), ('Cierre', '3 + 5 − 5 = 3')])
    elif n == 33:
        texto(d, 360, 49, 'Tiempos ordenados en minutos', 610)
        for j, valor in enumerate([2, 3, 3, 4, 4, 5, 5, 6, 9, 19]):
            x = 81 + j * 62
            color = violeta if j == 8 else azul
            texto(d, x, 99, f'{j + 1}.º', 55, color, 19)
            d.dot(x, 146, 26, color)
            texto(d, x, 154, str(valor), 41, blanco, 23)
        texto(d, 360, 223, 'El noveno registro es 9 min y la media es 6 min', 625, oscuro, 22)
    elif n == 34:
        texto(d, 360, 44, 'Minutos desde el inicio de la preparación', 631)
        for j in range(7):
            x = 190 + j * 78
            d.line(x, 86, x, 199, linea, 2)
            texto(d, x, 79, str(5 * j), 56, tinta, 20)
        for j, (etapa, inicio, fin) in enumerate([('Clasificar', 0, 3), ('Verificar', 2, 6)]):
            y = 96 + j * 54
            texto(d, 107, y + 29, etapa, 142, tinta, 21)
            d.box(190 + inicio * 78, y, (fin - inicio) * 78, 42, [azul, violeta][j], 6)
            texto(d, 190 + (inicio + fin) * 39, y + 29, f'{5 * (fin - inicio)} min', 172, blanco, 22)
        texto(d, 360, 233, '30 minutos de reloj · 35 minutos-persona', 622, oscuro, 21)
    elif n == 35:
        recorrido(d, 'Visitas por mesa · 40 + 14 + 4 = 58', [('Mesa 1', '40 ingresos y 26 soluciones'), ('Mesa 2', '14 consultas derivadas'), ('Mesa 3', '4 consultas derivadas')])
    elif n == 36:
        partes(d, 'Noventa pedidos confirmados antes del corte', [('Primera elección', 70, '70 casos', azul), ('Sustitución', 8, '8 casos', violeta), ('Sin entrega', 12, '12 casos', rojo)], 90)


def ambiente(d, n):
    if n == 37:
        comparar(d, 'Consumo en m³ por colaborador', [('Mayo', '814 ÷ 71', '11,46 m³'), ('Junio', '502 ÷ 71', '7,07 m³')])
    elif n == 38:
        acuerdo(d, [('Hora punta', '159 kWh menos'), ('Fuera de punta', '3325 kWh más')], 'Aumento neto · 3325 − 159 = 3166 kWh')
    elif n == 39:
        barras(d, 'Papel por un lote de ochenta ejemplares', [('Una cara', 320, '320 hojas', azul), ('Doble cara', 176, '176 hojas', violeta), ('Ahorro', 144, '144 hojas', oscuro)], 320)
    elif n == 40:
        acuerdo(d, [('Papel y plásticos', '794 + 33 = 827 kg'), ('Aparatos', '96 unidades registradas')], 'La masa conocida incluye 96,01 % de papel y cartones')
    elif n == 41:
        comparar(d, 'Consumo conjunto de hojas propias y externas', [('Antes', '500 + 0', '500 hojas'), ('Después', '280 + 250', '530 hojas')])
    elif n == 42:
        recorrido(d, 'Un solo uso frente a reutilización · litros', [('1 traslado', '5 frente a 25'), ('6 traslados', '30 frente a 30'), ('7 traslados', '35 frente a 31')])
    elif n == 43:
        partes(d, 'Distribución de 60 días-prenda', [('En uso', 45, '45 días', azul), ('Sin usar', 9, '9 días', violeta), ('Mantenimiento', 6, '6 días', oscuro)], 60)
    elif n == 44:
        partes(d, 'Destino final de 20 m² de tela', [('Cuerpos', 15, '15 m²', azul), ('Bolsillos', 3, '3 m²', violeta), ('Almacén', 2, '2 m²', oscuro)], 20)
    elif n == 45:
        comparar(d, '¿Quiénes declararían una compra nueva?', [('Mínimo', '24 de 50', '48 %'), ('Máximo', '(24 + 6) de 50', '60 %')])
    elif n == 46:
        texto(d, 360, 46, 'Días de uso por prenda · cada casilla es un día', 635)
        for j, (grupo, valores) in enumerate([('A', (10, 10, 0, 0)), ('B', (5, 5, 5, 5))]):
            x = 56 + j * 328
            texto(d, x + 138, 82, f'Grupo {grupo} · 20 días', 273, tinta, 20)
            for i, cantidad in enumerate(valores):
                for k in range(10):
                    d.box(x + k * 29, 96 + i * 25, 25, 21, [azul, violeta][j] if k < cantidad else '#dce5ed', 3)
            texto(d, x + 142, 232, f'{2 + j * 2} de 4 cumplen el mínimo', 292, oscuro, 20)
    elif n == 47:
        barras(d, 'Corte de devoluciones sobre cien entregas', [('Plazo cumplido', 80, '80 casos', azul), ('A tiempo', 60, '60 casos', violeta), ('Aptos a tiempo', 48, '48 casos', oscuro)], 100)
    elif n == 48:
        recorrido(d, 'Máximo 8 kg y mínimo 95 fundas aceptadas', [('Cumple', '7 kg y 96 aceptadas'), ('Revisar', '8 kg y 93 aceptadas'), ('Cumple', '6 kg y 97 aceptadas')])


def impacto(d, n):
    if n == 49:
        matriz(d, 'Revisión parcial de la sala · medidas reales', ['Sala A', 'Sala B'], ['Paso libre', 'Diámetro de giro'], [('80 cm', '160 cm'), ('95 cm', '150 cm')], 'Criterios mínimos · 90 cm de paso y 150 cm de giro')
    elif n == 50:
        comparar(d, 'Resultados inmediatos por barrera', [('Aviso oportuno', '12 de 15', '80 %'), ('Horario posible', '18 de 24', '75 %')])
    elif n == 51:
        texto(d, 360, 43, 'Dos ubicaciones para el noveno punto', 630)
        for i, (nombre, valores) in enumerate([('Ya cubierto', (6, 2, 1, 0, 0)), ('Nuevo', (5, 2, 1, 1, 0))]):
            y = 100 + i * 77
            texto(d, 102, y + 8, nombre, 130, tinta, 20)
            for j, valor in enumerate(valores):
                x = 184 + 79 * j
                d.box(x, y - 30, 66, 60, (cielo if i == 0 else lila) if valor else '#f2f5fa', 7)
                for k in range(valor):
                    d.dot(x + 20 + 25 * (k % 2), y - 18 + 18 * (k // 2), 7, [azul, violeta][i])
            texto(d, 626, y + 8, f'{60 + 20 * i} %', 100, tinta, 23)
        texto(d, 360, 238, 'Un recuadro por distrito y un círculo por punto de atención', 637, oscuro, 20)
    elif n == 52:
        contraste(d, [('Con guía', '36 de 40 aciertan · 90 %'), ('Sin guía', '27 de 40 aciertan · 67,5 %'), ('Mantienen', '27 de 36 aciertos · 75 %')])
    elif n == 53:
        matriz(d, 'Lecturas de dos instrumentos distintos', ['Antes', 'Después'], ['Avisos por 100', 'Barreras por 20'], [(2, 5), (6, 2)], 'Revisar los avisos y los criterios de atención')
    elif n == 54:
        partes(d, 'Elección para una muestra simulada', [('Exponer', 9, '9 obras', azul), ('Reservar', 2, '2 obras', violeta), ('Pendiente', 1, '1 obra', oscuro)], 12)
    elif n == 55:
        partes(d, 'Cada panel aparece una sola vez', [('Aceptados', 71, '71 paneles', azul), ('A sustituir', 4, '4 paneles', rojo), ('No recibidos', 5, '5 paneles', violeta)], 80)
    elif n == 56:
        texto(d, 360, 42, 'Cobertura en cada hora del taller', 638)
        for j in range(4):
            texto(d, 249 + 119 * j, 77, f'Hora {j + 1}', 105, oscuro, 19)
        for i, nombre in enumerate(['Propia A', 'Propia B', 'Prestada']):
            y = 88 + i * 51
            texto(d, 110, y + 28, nombre, 150, tinta, 20)
            for j in range(4):
                falta = i == 2 and j >= 2
                x = 193 + j * 119
                d.box(x, y, 112, 43, rosa if falta else cielo, 9)
                texto(d, x + 56, y + 29, 'Falta' if falta else 'Cubre', 100, rojo if falta else azul, 19)
    elif n == 57:
        barras(d, 'Porcentajes respecto de la meta de cada indicador', [('Pagado', 60, '60 %', azul), ('Asignado', 75, '75 %', violeta), ('Avance físico', 45, '45 %', oscuro)], 100)
    elif n == 58:
        recorrido(d, 'Un mismo ahorro en dos registros', [('Material', '24 pliegos a S/ 2'), ('Gasto', 'S/ 80 − S/ 32'), ('Uso de S/ 48', '16 consultas adicionales')])
    elif n == 59:
        matriz(d, 'Peso de la satisfacción en el puntaje', ['60 %', '40 %'], ['Propuesta A', 'Propuesta B'], [(78, 76), (72, 79)], 'Con más peso en la eficiencia se invierte la preferencia')
    elif n == 60:
        contraste(d, [('Falta un logro', '44 tareas de las 45 requeridas'), ('Cumple', '60 hojas de un máximo de 65'), ('Cumple', '100 minutos-persona de 100')])

titulos = ['San Borja de julio a setiembre de 2026',
 'Dos instrumentos en la feria simulada',
 'Dos plazos para una misma entrega',
 'Qué prueba el portafolio de lectura',
 'Un total puede revelar la celda tapada',
 'Movimientos de una agenda al cierre',
 'La misma cartelera con dos bases',
 'Veinte fragmentos con doble revisión',
 'Ocho esperas en la feria',
 'Dos totales iguales con doce discrepancias',
 'Tres pedidos después de agrupar',
 'Préstamos efectivos de San Borja',
 'Dos formas de reunir las respuestas',
 'Recomendación en el servicio de libros',
 'Recorrido de treinta personas con sugerencias',
 'INEI y comprensión de publicaciones digitales',
 'Tres esperas observadas y percibidas',
 'BNP y material en braille, segundo trimestre de 2026',
 'Dos sedes y un cambio adicional',
 'Resultados con la asignación original',
 'La mezcla de consultas cambia',
 'Cinco porcentajes publicados por el INEI',
 'Dos sedes de orientación simuladas',
 'Cuarenta tarjetas y dos indicadores',
 'Veinte libretas vinculadas al lote L',
 'Tres sobres leídos por dos revisores',
 'El encaje más ajustado',
 'Estuches al horizonte de cuatro semanas',
 'Una proporción de empresas, dos preguntas',
 'Del contacto al caso reabierto',
 'Ritmo del equipo en una hora útil',
 'Saldo al cierre de cada franja',
 'Dos maneras de resumir diez esperas',
 'Dos horarios sobre una misma escala',
 'Visitas que nacen de 40 consultas',
 'Solicitudes visibles al agotarse las guías',
 'Agua registrada por el MINAM en 2026',
 'Consumo por franjas en mayo y junio de 2026',
 'Ochenta boletines de cuatro páginas',
 'Dos tipos de registro en Magdalena del Mar',
 'Dos límites para los mismos 200 folletos',
 'Uso en que cambia la comparación',
 'Calendario de una colección compartida',
 'Recorrido de una tela de 20 m²',
 'Cincuenta alternativas a una feria',
 'Igual suma de días, distinto alcance',
 'De 100 empaques a la recuperación útil',
 'Tres controles antes de ampliar la mejora',
 'Primera revisión de dos planos',
 'Dos barreras para una muestra de teatro',
 'Cinco distritos y un punto adicional',
 'Dos pruebas y tres porcentajes',
 'Dos registros que deben revisarse juntos',
 'Doce obras y tres estados de decisión',
 'Estado de un pedido de 80 paneles',
 'Disponibilidad de tres mesas durante cuatro horas',
 'Tres lecturas del avance del proyecto',
 'Cómo se utilizaron los recursos liberados',
 'Dos prioridades con los mismos puntajes',
 'Un ensayo mejor y un criterio aún pendiente']
