"""Casos económicos y estadísticas del Perú para tercero de secundaria."""
from tecnologia_quinto import SVG, blanco, tinta, azul, rojo, verde, violeta, cielo, menta, arena, rosa, lila, oscuro, linea, tabla
from fisica_secundaria_uno import rotulo, tarjeta
from economia_secundaria_dos import barras, partes, recorrido, calendario, pares


def eco9(codigo):
    numero = int(codigo)
    d = SVG(numero % 5)
    d.box(18, 12, 684, 244, blanco, 18)
    grupos = [moneda, tributos, supervision, contexto, mercados, deudas, inversion, derechos, sostenibilidad]
    d.cap(grupos[(numero - 1) // 6](d, numero), tinta)
    return d.out()


def comparar(d, titulo, filas):
    rotulo(d, 360, 48, titulo, 633, tinta, 25)
    for i, (etiqueta, cuenta, valor) in enumerate(filas):
        y = 101 + i * 87
        d.box(38, y - 33, 645, 71, (cielo, lila)[i], 10)
        d.lines(140, y + 2, etiqueta, 180, 60, 21, tinta, True, 2)
        rotulo(d, 357, y + 9, cuenta, 235, tinta, 23)
        d.box(490, y - 24, 178, 53, (azul, violeta)[i], 9)
        rotulo(d, 579, y + 9, valor, 158, blanco, 24)


def posiciones(d, titulo, puntos, unidad):
    """Escala lineal. Los extremos representan las cifras de menor y mayor valor."""
    rotulo(d, 360, 47, titulo, 624, tinta, 24)
    d.line(115, 147, 605, 147, oscuro, 5)
    inicial, final = puntos[0][0], puntos[-1][0]
    for i, (valor, leyenda, cifra) in enumerate(puntos):
        x = 115 + 490 * (valor - inicial) / (final - inicial)
        color = (azul, violeta, verde)[i]
        d.line(x, 129, x, 164, color, 5)
        d.dot(x, 147, 9, color)
        rotulo(d, x, 105, leyenda, 168, color, 21)
        rotulo(d, x, 192, cifra, 166, tinta, 25)
    rotulo(d, 360, 232, unidad, 635, oscuro, 21)


def moneda(d, n):
    if n == 1:
        comparar(d, 'Dos respuestas a una emergencia', [('BCRP', 'Estabilidad monetaria', 'Tasa de referencia'), ('Gasto público', 'Obra de prevención', 'Presupuesto')])
        return 'Instrumentos distintos para tareas diferentes'
    if n == 2:
        calendario(d, 'Tasa de referencia del BCRP en 2026', [('Octubre', '4,25 %'), ('Noviembre', '4,50 %'), ('Diciembre', '4,50 %')])
        return 'Subió 25 puntos básicos y luego se mantuvo'
    if n == 3:
        rotulo(d, 360, 44, 'IPC de Lima Metropolitana hasta noviembre de 2026', 619)
        for i, (mes, lapso, tasa) in enumerate([('Nov. 2025', 12, '6,27 %'), ('Dic. 2025', 11, '6,01 %'), ('Oct. 2026', 1, '1,08 %')]):
            y = 83 + i * 60
            tono = (violeta, azul, verde)[i]
            rotulo(d, 102, y + 7, mes, 140)
            d.box(181, y - 13, 348, 26, '#e8eff6', 3)
            d.box(529 - lapso * 29, y - 13, lapso * 29, 26, tono, 3)
            rotulo(d, 604, y + 7, tasa, 120, tono, 24)
        return 'La longitud representa meses, no porcentajes'
    if n == 4:
        recorrido(d, 'Dos niveles del IPC de Lima en 2026', [('Octubre', '121,55 puntos'), ('Noviembre', '122,86 puntos'), ('Variación', '1,31 ÷ 121,55 × 100')])
        return 'El alza de 1,31 puntos equivale a cerca de 1,08 %'
    if n == 5:
        calendario(d, 'Indicadores de noviembre de 2026', [('Doce previos', 'IPC observado 6,27 %'), ('A doce meses', 'Expectativa 3,11 %'), ('A veinticuatro', 'Expectativa 2,47 %')])
        return 'El futuro se contrasta cuando termina el periodo'
    if n == 6:
        pares(d, 'Referencia y TAMN entre octubre y noviembre de 2026', [('Referencia', '4,25 %', '4,50 %', '+0,25 puntos'), ('TAMN', '17,0 %', '17,2 %', '+0,20 puntos')])
        return 'Cambios medidos en puntos porcentuales'


def tributos(d, n):
    if n == 7:
        partes(d, 'Déficit del sector público no financiero en 2025', [('Déficit primario', 7196, 'S/ 7196 millones', azul), ('Intereses', 19230, 'S/ 19 230 millones', violeta)], 26426)
        return 'El déficit total fue S/ 26 426 millones'
    if n == 8:
        barras(d, 'Magnitud del déficit como porcentaje del PBI', [('2024', 3.4, '3,4 %', azul), ('2025', 2.2, '2,2 %', violeta)], 3.4)
        return 'Mejoró el saldo y persistió el déficit'
    if n == 9:
        comparar(d, 'Dos conceptos que se miden de manera distinta', [('Resultado anual', 'Durante 2025', '−26 426 millones'), ('Deuda pendiente', 'A setiembre de 2026', '28,3 % del PBI')])
        return 'Un flujo en soles y un saldo relativo al PBI'
    if n == 10:
        posiciones(d, 'Un límite ficticio equivalente a 2,5 UIT', [(13750, 'Límite 2026', 'S/ 13 750'), (14000, 'Proyecto', 'S/ 14 000'), (14250, 'Límite 2027', 'S/ 14 250')], 'El proyecto se mantiene y cambia el valor de la UIT')
        return 'S/ 250 por encima y después S/ 250 por debajo'
    if n == 11:
        partes(d, 'Proyecto para el fenómeno El Niño de 2027', [('Preparación ante lluvias', 1138, 'S/ 1138 millones', azul), ('Resto por diferencia', 1350, 'S/ 1350 millones', verde)], 2488)
        return 'Se propuso dedicar 45,7 % del total a preparación'
    if n == 12:
        rotulo(d, 360, 49, 'Seis componentes redondeados en millones de soles', 635)
        for i, valor in enumerate([1138, 373, 462, 98, 64, 354]):
            tarjeta(d, 96 + i * 106, 107, 93, 57, valor, (cielo, menta, lila)[i % 3])
        tarjeta(d, 200, 193, 289, 64, 'Las partes suman 2489', arena)
        tarjeta(d, 516, 193, 295, 64, 'Total publicado de 2488', cielo)
        return 'Verifica las cifras originales antes de concluir'


def supervision(d, n):
    if n == 13:
        for i, (sigla, funcion) in enumerate([('SBS', 'Banca, seguros y AFP'), ('SMV', 'Mercado de valores'), ('MEF', 'Política fiscal'), ('BCRP', 'Política monetaria')]):
            x, y = 39 + (i % 2) * 326, 28 + (i // 2) * 111
            d.box(x, y, 316, 98, (cielo, menta, lila, arena)[i], 10)
            rotulo(d, x + 158, y + 36, sigla, 292, oscuro, 28)
            rotulo(d, x + 158, y + 75, funcion, 292)
        return 'Cuatro instituciones que pueden coordinar'
    if n == 14:
        partes(d, 'Participación en mil acciones de igual valor', [('Titular A', 480, '480 acciones', azul), ('Titular B', 320, '320 acciones', violeta), ('Titular C', 200, '200 acciones', verde)], 1000)
        return '48 %, 32 % y 20 % de las acciones'
    if n == 15:
        recorrido(d, 'Depósitos de una persona en una entidad cubierta', [('Capital', 'S/ 124 000'), ('Con intereses', 'S/ 126 100'), ('Límite del FSD', 'S/ 125 100')], True)
        return 'Enero de 2027 · S/ 1000 por encima del máximo'
    if n == 16:
        tabla(d, [('Titular', 'Ana', 'Luis'), ('Mitad común', 'S/ 75 000', 'S/ 75 000'), ('Individual', 'S/ 60 000', 'S/ 0'), ('Cubierto', 'S/ 125 100', 'S/ 75 000')], 640, 40, 53, 27)
        return 'El límite se aplica por titular y entidad'
    if n == 17:
        recorrido(d, 'Antes de comunicar una posible sanción', [('Incidencia', 'Constancias del servicio'), ('Investigación', 'Solicitud de información'), ('Decisión', 'Revisar si hay resolución')])
        return 'Investigar no prueba por sí solo responsabilidad'
    if n == 18:
        barras(d, 'Puntaje de atención de reclamos móviles de OSIPTEL', [('Ene. a jun. 2019', 8.6, '8,6 puntos', azul), ('Jul. a dic. 2025', 15.1, '15,1 puntos', violeta), ('Ene. a jun. 2026', 17.2, '17,2 puntos', verde)], 17.2)
        return 'De 2019 a 2026 el puntaje se duplicó'


def contexto(d, n):
    if n == 19:
        recorrido(d, 'PBI en millones de soles de 2007 según BCRPData', [('2024', '585 618'), ('2025', '605 708'), ('Cambio real', '20 090 entre 585 618')])
        return 'Crecimiento calculado con una serie comparable'
    if n == 20:
        rotulo(d, 360, 46, 'Apurímac en 2025 · Variación porcentual real', 624)
        d.line(315, 63, 315, 233, oscuro, 2)
        for i, (rubro, cantidad, valor, tono) in enumerate([('Extracción', 25.7, '+25,7 %', azul), ('PBI regional', 17, '+17,0 %', verde), ('Agro y bosques', -5.5, '−5,5 %', rojo)]):
            y = 87 + i * 58
            rotulo(d, 123, y + 7, rubro, 175)
            d.box(315 + min(0, cantidad * 10), y - 16, abs(cantidad * 10), 32, tono, 2)
            rotulo(d, 629, y + 7, valor, 101, tono)
        return 'El total regional puede crecer aunque un sector caiga'
    if n == 21:
        barras(d, 'Octubre de 2026 frente a octubre de 2025', [('Servicios a empresas', 3.63, '3,63 %', azul), ('Producción nacional', 1.58, '1,58 %', verde)], 3.63)
        return 'Una brecha de 2,05 puntos porcentuales'
    if n == 22:
        barras(d, 'Empresas en el Perú de julio a setiembre de 2026', [('Altas', 90628, '90 628', azul), ('Bajas', 51815, '51 815', rojo), ('Saldo', 38813, '38 813', verde)], 90628)
        return 'Las altas incluyen creaciones y reactivaciones'
    if n == 23:
        barras(d, 'Superávit comercial en millones de dólares', [('2024', 24144, '24 144', azul), ('2025', 35433, '35 433', violeta)], 35433)
        return 'El saldo creció en 11 289 millones de dólares'
    if n == 24:
        comparar(d, 'Faltante de US$ 800 al cambio promedio de 2026', [('Setiembre', '800 × 3,379', 'S/ 2703,20'), ('Octubre', '800 × 3,442', 'S/ 2753,60')])
        return 'S/ 50,40 más por el mismo faltante en dólares'


def mercados(d, n):
    if n == 25:
        recorrido(d, 'Dos cambios en los pedidos de polos', [('Sin campaña', '80 unidades a S/ 30'), ('En campaña', '110 polos a S/ 30'), ('Con rebaja', '130 polos a S/ 25')])
        return '30 por temporada y 20 por la rebaja simulada'
    if n == 26:
        rotulo(d, 145, 40, 'Precio en soles', 216)
        rotulo(d, 359, 40, 'Oferta', 114, azul)
        rotulo(d, 562, 40, 'Demanda', 129, violeta)
        for j in range(7):
            x = 111 + 81 * j
            d.line(x, 62, x, 198, linea, 1)
            rotulo(d, x, 221, str(70 + 10 * j), 49, tinta, 18)
        for j in range(5):
            y = 198 - 34 * j
            d.line(111, y, 597, y, linea, 1)
            rotulo(d, 73, y + 6, str(20 + j), 54, tinta, 18)
        for x, signo, color in [(111, 1, azul), (597, -1, violeta)]:
            d.line(x, 198, x + 324 * signo, 62, color, 5)
            for j in range(3):
                d.dot(x + signo * j * 162, 198 - 68 * j, 6, color)
        d.dot(354, 96, 9, rojo)
        rotulo(d, 353, 245, 'Cantidad de jabas', 336, tinta, 18)
        return 'Cruce de oferta y demanda en 100 jabas a S/ 23'
    if n == 27:
        recorrido(d, 'Del arroz cosechado al mercado local', [('Procesamiento', '1200 × 0,65 = 780 kg'), ('Con reservas', '780 + 100 = 880 kg'), ('Tras envíos', '880 − 280 = 600 kg')])
        return 'Al final se cuentan kilogramos de arroz pilado'
    if n == 28:
        barras(d, 'Uva producida en el Perú durante setiembre', [('2025 estimado', 27747 / 2.212, '12 544 t', azul), ('2026 publicado', 27747, '27 747 t', verde)], 27747)
        return 'El dato de 2026 equivale a 2,212 veces la base'
    if n == 29:
        comparar(d, 'Ingreso bruto de una tienda de prendas', [('Antes', '100 × S/ 40', 'S/ 4000'), ('Con rebaja', '120 × S/ 36', 'S/ 4320')])
        return 'La cantidad aumentó 20 % y el precio bajó 10 %'
    if n == 30:
        barras(d, 'Cajas por día después de ampliar el transporte', [('Disponibles', 160, '160 cajas', azul), ('Pedidos', 150, '150 cajas', violeta), ('Transporte', 140, '140 cajas', verde), ('Recepción', 120, '120 cajas', rojo)], 160)
        return 'La recepción limita la entrega a 120 cajas diarias'


def deudas(d, n):
    if n == 31:
        partes(d, 'Distribución de los S/ 1900 disponibles', [('Necesidades', 1280, 'S/ 1280', azul), ('Cuota', 260, 'S/ 260', violeta), ('Reserva', 200, 'S/ 200', verde), ('Herramientas', 160, 'S/ 160', oscuro)], 1900)
        return 'Las cuatro asignaciones agotan el presupuesto'
    if n == 32:
        comparar(d, 'Cuotas de S/ 480 y necesidades de S/ 1450', [('Carga de 20 %', '2400 − 480 − 1450', 'Sobran S/ 470'), ('Carga de 25 %', '1920 − 480 − 1450', 'Faltan S/ 10')])
        return 'El peso de las cuotas crece al reducirse el ingreso'
    if n == 33:
        barras(d, 'Intereses sobre el capital pendiente de cada mes', [('Mes 1 · S/ 900', 18, 'S/ 18', azul), ('Mes 2 · S/ 600', 12, 'S/ 12', violeta), ('Mes 3 · S/ 300', 6, 'S/ 6', verde)], 18)
        return 'Al interés de cada mes se suman S/ 300 de capital'
    if n == 34:
        comparar(d, 'Interés del mes con y sin prepago de S/ 500', [('Sin prepago', 'S/ 1800 × 1,5 %', 'S/ 27,00'), ('Con prepago', 'S/ 1300 × 1,5 %', 'S/ 19,50')])
        return 'El ahorro de intereses del mes es S/ 7,50'
    if n == 35:
        comparar(d, 'Un solo pago al año, sin otros flujos', [('Sol', '1160 ÷ 1000 − 1', '16 %'), ('Río', '1121 ÷ 950 − 1', '18 %')])
        return 'El desembolso neto determina la base de cálculo'
    if n == 36:
        calendario(d, 'Vencimientos alternativos en una finca ficticia', [('Abril', 'S/ 550 frente a cuota de S/ 800'), ('Mayo', 'Cobro previsto de S/ 900'), ('Junio', 'S/ 1450 si el cobro llegó')])
        return 'Las fechas afectan la capacidad de pago'


def inversion(d, n):
    if n == 37:
        partes(d, 'Usos previstos de un ahorro de S/ 1800', [('Gasto cercano', 640, 'S/ 640', azul), ('Reserva', 300, 'S/ 300', violeta), ('Plazo largo', 860, 'S/ 860', verde)], 1800)
        return 'S/ 940 necesitan disponibilidad temprana'
    if n == 38:
        comparar(d, 'Canastas equivalentes que permite comprar el saldo', [('Inicio', 'S/ 1000 ÷ S/ 100', '10 canastas'), ('Fin de año', 'S/ 1050 ÷ S/ 108', '9,72 canastas')])
        return 'El crecimiento de los precios superó al del ahorro'
    if n == 39:
        pares(d, 'Intereses al 4 % anual desde un saldo de S/ 2500', [('Sin reinvertir', 'S/ 2600', 'S/ 2700', '+S/ 100'), ('Reinvirtiendo', 'S/ 2600', 'S/ 2704', '+S/ 104')])
        return 'En el segundo año los intereses generan S/ 4 más'
    if n == 40:
        comparar(d, 'Aporte frente a un costo fijo de S/ 970', [('80 piezas', '80 × S/ 12 = S/ 960', 'Faltan S/ 10'), ('81 piezas', '81 × S/ 12 = S/ 972', 'Sobran S/ 2')])
        return 'La capacidad de 80 piezas no alcanza el mínimo'
    if n == 41:
        rotulo(d, 360, 49, 'Diez empresas ficticias con S/ 1000 de ventas iniciales', 627)
        for i in range(10):
            x = 81 + 62 * i
            d.box(x - 25, 74, 50, 62, verde if i < 8 else oscuro, 5)
            rotulo(d, x, 111, '+1 %' if i < 8 else '0 %', 44, blanco, 18)
        tarjeta(d, 206, 193, 325, 57, '8 de 10 mejoraron', menta)
        tarjeta(d, 527, 193, 276, 57, 'Cada una en S/ 10', cielo)
        return '80 % de empresas no significa 80 % de crecimiento'
    if n == 42:
        tabla(d, [('Escenario', 'Solo feria', 'Con reparto'), ('Día seco', '+S/ 120', '+S/ 80'), ('Lluvia', '−S/ 100', '−S/ 30')], 636, 42, 65, 36)
        return 'El reparto modera pérdidas y ganancias posibles'


def derechos(d, n):
    if n == 43:
        comparar(d, 'Proveedor que cumple las condiciones de trabajo', [('Plan inicial', '200 × S/ 5', 'S/ 1000'), ('Ajuste viable', '180 × S/ 5', 'S/ 900')])
        return 'Se ajusta la cantidad y se respeta el pago acordado'
    if n == 44:
        recorrido(d, 'Cobertura de la iniciativa de Sunafil en 2026', [('Alcance', '7391 estudiantes'), ('Centros', '50 instituciones'), ('Promedio', '147,82 por institución')])
        return 'Asistir a una charla y aprender son cosas distintas'
    if n == 45:
        comparar(d, 'Inserciones laborales respecto de personas atendidas', [('Meta del MTPE', '2765 ÷ 11 060', '25 %'), ('Cierre ficticio', '2600 ÷ 10 000', '26 %')])
        return 'La proporción sube y faltan 165 inserciones'
    if n == 46:
        recorrido(d, 'Comprobar un pedido de cuadernos', [('Oferta', '25 unidades a S/ 6'), ('Boleta', '25 unidades por S/ 150'), ('Recepción', 'Llegaron 23 unidades')], True)
        return 'Dos cuadernos pendientes equivalen a S/ 12'
    if n == 47:
        comparar(d, 'Comparación de lotes de 60 artículos', [('Formal', '60 × S/ 14', 'S/ 840'), ('Ilícito confirmado', '60 × S/ 11', 'S/ 660')])
        return 'La diferencia de S/ 180 no mide el tributo omitido'
    if n == 48:
        comparar(d, 'Comparación por kilogramo de contenido neto', [('400 gramos', 'S/ 6 ÷ 0,4 kg', 'S/ 15 por kg'), ('750 gramos', 'S/ 10,50 ÷ 0,75 kg', 'S/ 14 por kg')])
        return 'El gasto final depende de cuánto se puede usar'


def sostenibilidad(d, n):
    if n == 49:
        rotulo(d, 360, 46, 'Costo privado y daño externo estimado', 610)
        for i, (privado, externo) in enumerate([(700, 450), (950, 80)]):
            y = 100 + i * 65
            rotulo(d, 88, y + 7, ('Plan A', 'Plan B')[i], 103)
            x = 149
            for valor, tono in [(privado, azul), (externo, rojo)]:
                d.box(x, y - 22, valor * .38, 44, tono, 1)
                if valor >= 100:
                    rotulo(d, x + valor * .19, y + 7, 'S/ ' + str(valor), valor * .38 - 7, blanco)
                x += valor * .38
            rotulo(d, 647, y + 7, 'S/ ' + str(privado + externo), 93, tinta, 20)
        rotulo(d, 353, 229, 'El daño externo en rojo baja de S/ 450 a S/ 80', 620)
        return 'El costo conjunto medido baja S/ 120'
    if n == 50:
        partes(d, '86 puntos de acumulación de residuos en dos distritos', [('Piura', 66, '66 puntos', azul), ('Castilla', 20, '20 puntos', violeta)], 86)
        return 'El número de puntos no mide la masa de residuos'
    if n == 51:
        recorrido(d, 'Restauración de una ccocha en Puiso', [('Inversión', 'S/ 85 005,56'), ('Capacidad', '1100 metros cúbicos'), ('Por capacidad', 'S/ 77,28 por metro cúbico')])
        return 'La inversión por capacidad no es la tarifa del agua'
    if n == 52:
        rotulo(d, 360, 49, 'Material de fabricación para nueve servicios', 632)
        for i in range(9):
            d.box(55 + 51 * i, 81, 51, 45, azul if i < 8 else rojo, 2, blanco, 1)
            rotulo(d, 80 + 51 * i, 110, '60 g', 43, blanco, 18)
        rotulo(d, 595, 111, '540 g', 112)
        d.box(55, 153, 408, 45, verde, 3)
        rotulo(d, 259, 182, 'Una caja usada nueve veces', 377, blanco)
        rotulo(d, 595, 182, '480 g', 111)
        rotulo(d, 360, 231, 'El material de ocho descartables equivale al de una retornable', 632, tinta, 19)
        return 'La ventaja en material comienza en el noveno uso'
    if n == 53:
        comparar(d, 'Consumo de energía en el taller de calzado', [('Antes', '1000 × 4 kWh', '4000 kWh'), ('Después', '1300 × 3,5 kWh', '4550 kWh')])
        return 'Mejora por par y aumenta el consumo total'
    if n == 54:
        tabla(d, [('Requisito mínimo', 'Plan A', 'Plan B'), ('S/ 3000 de ingreso', 'S/ 4100', 'S/ 3300'), ('12 hogares', '14 hogares', '13 hogares'), ('95 de hábitat', '89 de 100', '97 de 100')], 648, 36, 53, 28)
        return 'Solo B supera los tres mínimos de la simulación'
