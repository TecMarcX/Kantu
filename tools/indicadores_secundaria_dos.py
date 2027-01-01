"""Indicadores y resultados de proyectos simulados de segundo de secundaria."""
from tecnologia_quinto import (
    SVG, blanco, tinta, azul, violeta, oscuro, linea, cielo, menta,
    arena, rosa, lila, madera, tabla, texto,
)
from fisica_secundaria_uno import tarjeta
from participacion_secundaria_dos import (
    secuencia, dos_columnas, reparto, contraste, colores, fondos,
)


def barras(d, campos, meta=False):
    (titulo, limite), *filas = campos
    maximo = 100 if meta else float(limite)
    texto(d, 360, 47, titulo, 623, tinta, 24)
    paso = 167 / len(filas)
    for i, (nombre, valor, rotulo) in enumerate(filas):
        y = 64 + (i + .5) * paso
        texto(d, 128, y + 7, nombre, 190, tinta, 22)
        d.box(237, y - 16, 340, 32, '#ebf1f5', 5)
        d.box(237, y - 16, 340 * float(valor) / maximo, 32, colores[i], 5)
        texto(d, 635, y + 7, rotulo, 101, colores[i], 23)
    d.line(237, 67, 237, 232, tinta, 3)
    if meta:
        x = 237 + 340 * float(limite) / maximo
        d.line(x, 64, x, 226, blanco, 8)
        d.line(x, 64, x, 226, madera, 4)
        d.dot(x, 64, 6, madera)


def grupos(d, campos):
    for i, (rotulo, fondo, color) in enumerate([('Conformes', azul, blanco), ('Por corregir', arena, madera)]):
        tarjeta(d, 217 + i * 286, 49, 266, 40, rotulo, fondo, color)
    for i, (nombre, total, correctas) in enumerate(campos):
        y = 116 + 80 * i
        texto(d, 115, y + 7, nombre, 162, tinta, 21)
        d.box(215, y - 26, 11 * int(total), 52, arena, 0)
        for j in range(int(total)):
            x = 215 + 11 * j
            d.box(x, y - 26, 11, 52, azul if j < int(correctas) else arena, 0, blanco, 1)
        for j in range(0, int(total) + 1, 10):
            d.line(215 + 11 * j, y - 30, 215 + 11 * j, y + 30, tinta, 2)


def tiempos(d, campos):
    cantidades, medidas = campos
    texto(d, 360, 44, 'Esperas ordenadas de menor a mayor, en minutos', 624, tinta, 22)
    for i, valor in enumerate(cantidades):
        centro = 110 + 125 * i
        tarjeta(d, centro, 99, 101, 63, valor, (cielo, cielo, violeta, cielo, arena)[i],
                (azul, azul, blanco, azul, madera)[i])
    for i, (nombre, valor) in enumerate(zip(('Mediana', 'Promedio', 'Máximo'), medidas)):
        x = 151 + 209 * i
        d.box(x - 97, 149, 194, 92, (lila, menta, arena)[i], 14)
        texto(d, x, 183, nombre, 179, tinta, 21)
        texto(d, x, 221, f'{valor} min', 173, (violeta, oscuro, madera)[i], 27)


def matriz(d, campos):
    (origen,), (destino,), columnas, valores = campos
    filas = {
        'Equipo A': ('Aprueba', 'Rechaza'),
        'Pauta rápida': ('Marca', 'Sin marca'),
        'Entrega': ('A tiempo', 'Tarde'),
        'Cartilla anterior': ('Resuelve', 'No resuelve')
    }[origen]
    texto(d, 472, 46, destino, 410, oscuro, 23)
    tarjeta(d, 147, 87, 212, 49, origen, lila, violeta)
    for i, titulo in enumerate(columnas):
        tarjeta(d, 364 + i * 216, 87, 208, 49, titulo, oscuro, blanco)
    for j, titulo in enumerate(filas):
        tarjeta(d, 147, 149 + 62 * j, 212, 55, titulo, violeta, blanco)
        for i in range(2):
            fondo = menta if i == j else arena
            if origen == 'Entrega':
                fondo = menta if i == j == 0 else arena
            elif origen == 'Cartilla anterior':
                fondo = ((cielo, rosa), (menta, arena))[j][i]
            tarjeta(d, 364 + 216 * i, 149 + 62 * j, 208, 55, valores[2 * j + i], fondo, tinta)


def serie(d, campos):
    (titulo, limite, umbral), *filas = campos
    limite = int(limite)
    texto(d, 214, 45, titulo, 358, tinta, 23)
    texto(d, 546, 45, f'Umbral de {umbral}', 234, madera, 21)
    puntos = []
    for valor in range(0, limite + 1, limite // 3):
        y = 210 - 144 * valor / limite
        d.line(89, y, 657, y, linea, 1)
        texto(d, 63, y + 7, valor, 42, tinta, 18)
    corte = 210 - 144 * int(umbral) / limite
    d.line(89, corte, 657, corte, madera, 3)
    for i, (rotulo, valor) in enumerate(filas):
        x = 154 + 440 * i / (len(filas) - 1)
        y = 210 - 144 * int(valor) / limite
        texto(d, x, 238, rotulo, 143, tinta, 19)
        puntos.append((x, y, valor))
    for (a, b, _), (x, y, _) in zip(puntos, puntos[1:]):
        d.line(a, b, x, y, azul, 5)
    for x, y, valor in puntos:
        d.dot(x, y, 16, azul, blanco, 2)
        texto(d, x, y + 6, valor, 25, blanco, 18)


def edades(d, campos):
    texto(d, 360, 49, 'Días transcurridos desde cada solicitud', 590, tinta, 23)
    for j, (mesa, *dias) in enumerate(campos):
        y = 107 + 86 * j
        texto(d, 119, y + 9, mesa, 155, tinta, 23)
        for i, valor in enumerate(dias):
            x = 266 + 113 * i
            d.dot(x, y, 34, madera if int(valor) > 2 else cielo)
            texto(d, x, y + 10, valor, 51, blanco if int(valor) > 2 else azul, 27)


def intervalo(d, campos):
    minimo, objetivo, maximo = map(int, campos[0])
    for i, (valor, titulo) in enumerate(((minimo, 'Seguras'), (objetivo, 'Meta'), (maximo, 'Posibles'))):
        x = 105 + 510 * (valor - minimo) / (maximo - minimo)
        texto(d, x, 57, titulo, 157, colores[i], 22)
        d.line(x, 72, x, 110, colores[i], 3)
    for i in range(minimo, maximo):
        x = 105 + 85 * (i - minimo)
        d.line(x, 124, x + 85, 124, azul if i < objetivo else violeta, 8)
    for i in range(minimo, maximo + 1):
        x = 105 + 85 * (i - minimo)
        d.dot(x, 124, 15, violeta if i == objetivo else blanco, violeta if i >= objetivo else azul, 4)
        texto(d, x, 173, i, 73, tinta, 22)
    tarjeta(d, 232, 216, 264, 43, 'Faltan tres', cielo, azul)
    tarjeta(d, 501, 216, 253, 43, 'Meta alcanzada', lila, violeta)


def escalones(d, campos):
    texto(d, 360, 46, 'Turnos utilizados por equipo', 605, tinta, 24)
    for i, (nombre, cantidad) in enumerate(campos):
        x = 110 + i * 100
        alto = 10 * int(cantidad)
        color = violeta if i < 2 else azul
        d.box(x - 34, 207 - alto, 68, alto, color, 3)
        texto(d, x, 198 - alto, cantidad, 67, color, 23)
        texto(d, x, 234, nombre, 71, tinta, 21)
    d.line(56, 207, 660, 207, oscuro, 3)


def papel(d, campos):
    for i, (ancho, alto) in enumerate(campos):
        a, b = int(ancho), int(alto)
        x = 69 + 342 * i
        texto(d, x + 120, 52, f'{30 // a} × {20 // b} fichas de {a} × {b} cm', 281, colores[i], 22)
        d.box(x, 70, 240, 160, arena, 0, oscuro, 3)
        for fila in range(20 // b):
            for columna in range(30 // a):
                d.box(x + columna * a * 8, 70 + fila * b * 8, a * 8, b * 8, colores[i], 0, blanco, 2)


def energia(d, campos):
    for i, nombre in enumerate(('Hora punta', 'Fuera de punta')):
        tarjeta(d, 223 + 274 * i, 51, 252, 43, nombre, colores[i], blanco)
    for j, (mes, pico, resto) in enumerate(campos):
        y = 119 + 78 * j
        x = 130
        texto(d, 78, y + 7, mes, 85, tinta, 22)
        for i, valor in enumerate((pico, resto)):
            ancho = 457 * int(valor) / 5492
            d.box(x, y - 25, ancho, 50, colores[i], 0)
            texto(d, x + ancho / 2, y + 7, valor, ancho - 9, blanco, 21)
            x += ancho
        texto(d, 638, y + 7, int(pico) + int(resto), 86, tinta, 24)


def paquetes(d, campos):
    tarjeta(d, 235, 52, 245, 40, '46 destinadas', azul, blanco)
    tarjeta(d, 497, 52, 245, 40, 'Saldo', arena, madera)
    for i, (nombre, tamano, cantidad) in enumerate(campos):
        y = 122 + i * 77
        texto(d, 94, y + 7, f'Plan {nombre}', 113, tinta, 21)
        tamano = int(tamano)
        cantidad = int(cantidad)
        for j in range(cantidad):
            x = 160 + j * (8 * tamano + 8)
            for k in range(tamano):
                color = azul if j * tamano + k < 46 else arena
                d.box(x + 8 * k, y - 23, 8, 46, color, 0, blanco, 1)
            d.box(x, y - 23, tamano * 8, 46, 'none', 1, oscuro, 2)


def meses(d, campos):
    texto(d, 139, 52, 'Mes de uso', 198, tinta, 21)
    for i in range(8):
        texto(d, 248 + 56 * i, 54, str(i + 1), 47, tinta, 22)
    for i, (nombre, inicial, reposicion) in enumerate(campos):
        y = 109 + 84 * i
        texto(d, 129, y + 7, f'{nombre} · S/ {int(inicial) + int(reposicion)}', 167, tinta, 22)
        for j, valor in enumerate((inicial, reposicion)):
            x = 220 + 224 * j
            d.box(x, y - 31, 222, 62, colores[i] if not j else fondos[i], 5)
            concepto = 'Inicio' if not j else ('Reposición' if not i else 'Refuerzo')
            texto(d, x + 111, y + 7, f'{concepto} S/ {valor}', 202, blanco if not j else colores[i], 21)
    d.line(444, 66, 444, 237, madera, 3)


def copias(d, campos):
    texto(d, 360, 49, 'Ensayo de tres copias por diseño', 589, tinta, 23)
    for i, (nombre, aciertos) in enumerate(campos):
        x = 126 + i * 155
        d.box(x - 72, 67, 144, 166, menta if aciertos == '3' else cielo, 13)
        texto(d, x, 101, f'Diseño {nombre}', 127, tinta, 21)
        for j in range(3):
            centro = x + 42 * (j - 1)
            d.box(centro - 17, 122, 34, 48, blanco, 4, oscuro, 2)
            if j < int(aciertos):
                d.path(f'M{centro-10} 145 l7 9 l13 -17', 'none', azul, 4)
            else:
                d.line(centro - 8, 136, centro + 8, 154, madera, 4)
                d.line(centro - 8, 154, centro + 8, 136, madera, 4)
        texto(d, x, 211, f'{aciertos} de 3', 122, oscuro, 22)


def avance(d, campos):
    texto(d, 360, 45, 'Aciertos iniciales y finales en 40 búsquedas', 623, tinta, 22)
    for v in range(0, 41, 10):
        x = 185 + 11 * v
        d.line(x, 67, x, 215, linea, 2)
        texto(d, x, 240, v, 58, tinta, 19)
    for i, (nombre, inicio, cierre) in enumerate(campos):
        a, b = 185 + 11 * int(inicio), 185 + 11 * int(cierre)
        y = 102 + i * 81
        texto(d, 103, y + 7, nombre, 137, tinta, 22)
        d.line(a, y, b, y, colores[i], 6)
        d.dot(a, y, 21, blanco, colores[i], 3)
        d.dot(b, y, 21, colores[i])
        texto(d, a, y + 7, inicio, 37, colores[i], 21)
        texto(d, b, y + 7, cierre, 37, blanco, 21)
        texto(d, 105, y + 31, f'+{int(cierre) - int(inicio)}', 71, colores[i], 21)


def cuadro(d, campos):
    alto = min(58, 219 / len(campos))
    tabla(d, campos, 646, 37, alto, 135 - len(campos) * alto / 2)


def indicador8(codigo):
    numero = int(codigo)
    tipo, campos, pie = esquemas[numero]
    d = SVG(numero % 5)
    d.box(18, 12, 684, 244, blanco, 18)
    procedimientos = {
        'metas': lambda d, campos: barras(d, campos, True),
        'barras': barras, 'grupos': grupos, 'cambio': secuencia,
        'tiempos': tiempos, 'matriz': matriz, 'doble': dos_columnas,
        'serie': serie, 'reparto': reparto, 'edades': edades, 'cuadro': cuadro,
        'intervalo': intervalo, 'escalones': escalones, 'papel': papel,
        'energia': energia, 'paquetes': paquetes, 'meses': meses,
        'copias': copias, 'avance': avance, 'prueba': contraste,
    }
    procedimientos[tipo](d, campos)
    d.cap(pie, tinta)
    return d.out()

esquemas = {1: ['metas',
     [['Orientaciones acertadas', '90'], ['A', '80', '80 %'], ['B', '95.454545', '95,5 %']],
     'La línea marca el mínimo de 90 % de acierto'],
 2: ['grupos', [['Lote menor', '10', '10'], ['Lote mayor', '40', '30']], 'Las franjas se dimensionan según el tamaño de cada lote'],
 3: ['cambio', [['Tasa inicial', '30 %'], ['Tasa posterior', '20 %'], ['Diferencia', '10 puntos']], 'Reducción relativa · 10 ÷ 30 × 100 ≈ 33,3 %'],
 4: ['tiempos', [['3', '4', '4', '5', '24'], ['4', '8', '24']], 'Una mediana de 4 minutos puede coexistir con una espera de 24'],
 5: ['matriz', [['Equipo A'], ['Equipo B'], ['Aprueba', 'Rechaza'], ['12', '3', '1', '4']], '16 coincidencias de 20 tarjetas revisadas'],
 6: ['matriz',
     [['Pauta rápida'], ['Referencia'], ['Con error', 'Correcta'], ['8', '4', '2', '26']],
     'De las doce marcas, cuatro recaen en fichas correctas'],
 7: ['doble',
     [['Ritmo inicial', '36, 24 y 30 guías', 'Límite de 24 por hora'], ['Con apoyo a revisión', '36, 32 y 30 guías', 'Límite de 30 por hora']],
     'La etapa que limita la salida puede cambiar'],
 8: ['serie',
     [['Pendientes en cada corte', '12', '8'], ['Inicio', '4'], ['Corte 1', '10'], ['Corte 2', '9'], ['Corte 3', '4']],
     'Se necesita apoyo por encima de ocho solicitudes'],
 9: ['reparto',
     [['Recepción', '3'], ['Preparación', '4'], ['Verificación', '2'], ['Espera acumulada', '21']],
     'Distribución de los 30 minutos del recorrido'],
 10: ['matriz', [['Entrega'], ['Contenido'], ['Completo', 'Incompleto'], ['39', '3', '5', '3']], '39 pedidos llegan completos y a tiempo'],
 11: ['doble',
      [['Corte inicial', '45 posibles y 42 por revisar', 'Margen de tres'], ['Corte siguiente', '30 posibles y 33 por revisar', 'Faltan tres']],
      'El momento de la revisión cambia las opciones de respuesta'],
 12: ['reparto', [['Corregir', '30'], ['Verificadas', '25'], ['Por revisar', '10']], 'De 65 fichas, diez siguen sin una versión identificada'],
 13: ['edades', [['Mesa A', '4', '3', '2', '0'], ['Mesa B', '2', '1', '1', '0']], 'Se resaltan esperas que superan los dos días'],
 14: ['reparto', [['Reaparece', '6'], ['Falla nueva', '4'], ['Sin fallas', '14']], 'La reaparición se calcula con 6 de las 24 tarjetas'],
 15: ['doble',
      [['Valor mostrado', '55 de 58 ≈ 94,83 %', 'Se muestra 95 %'], ['Prueba exacta', '5 500 < 5 510', 'Falta un acierto']],
      'La decisión se toma con los conteos originales'],
 16: ['cuadro',
      [['Mes', 'Pauta anterior', 'Pauta nueva'], ['Abril', '45 de 50', 'Sin medición'], ['Mayo', '47 de 50', '40 de 50']],
      'Con la pauta anterior, la aprobación sube de 90 % a 94 %'],
 17: ['cuadro',
      [['Consultas', 'Periodo A', 'Periodo B'],
       ['Breves', '72 de 80', '19 de 20'],
       ['Complejas', '8 de 20', '40 de 80'],
       ['Total', '80 de 100', '59 de 100']],
      'El peso de los casos complejos pasa de 20 % a 80 %'],
 18: ['intervalo', [['65', '68', '71']], 'Se necesitan tres aprobaciones entre seis casos dudosos'],
 19: ['doble',
      [['Uso de capacidad', '48 ÷ 48', '100 % de libros'], ['Atención de demanda', '48 ÷ 72', '66,7 % de pedidos']],
      'La ocupación completa puede dejar solicitudes pendientes'],
 20: ['escalones', [['A', '12'], ['B', '8'], ['C', '4'], ['D', '3'], ['E', '2'], ['F', '1']], 'A y B concentran 20 de los 30 turnos'],
 21: ['matriz',
      [['Cartilla anterior'], ['Cartilla nueva'], ['Resuelve', 'No resuelve'], ['16', '3', '8', '3']],
      'Ocho mejoras y tres retrocesos producen cinco aciertos netos'],
 22: ['barras',
      [['Participación sobre 20 integrantes', '20'], ['Aviso previo', '14', '70 %'], ['Deliberación', '8', '40 %'], ['Ejecución', '18', '90 %']],
      'Una misma persona puede cumplir más de un papel'],
 23: ['reparto', [['Sin ajuste', '3'], ['Sin confirmar', '3'], ['Resueltos', '6']], 'Seis de doce problemas tienen solución comprobada'],
 24: ['barras',
      [['Tarjetas con acceso sobre un total de veinte', '20'], ['Costo de S/ 2', '15', '75 %'], ['Costo de S/ 3', '6', '30 %']],
      'La diferencia es de nueve tarjetas ficticias'],
 25: ['papel', [['7', '5'], ['5', '7']], 'Área utilizada en una hoja de 30 cm por 20 cm'],
 26: ['reparto',
      [['Recuperados', '340'], ['Otros del cartón', '60'], ['Sin constancia', '100']],
      '340 de 500 gramos tienen origen recuperado acreditado'],
 27: ['cuadro',
      [['Indicador', 'Señal inicial', 'Señal revisada'],
       ['Papel colocado', '48 de 60', '48 de 60'],
       ['Otros en papel', '12', '2'],
       ['Pureza', '80 %', '96 %']],
      'La recuperación se mantiene y la pureza sube al 96 %'],
 28: ['energia', [['Abril', '899', '4593'], ['Mayo', '714', '3664']], 'Ceplan · Energía de la sede central en 2024, en kWh'],
 29: ['cambio',
      [['Importe menor', 'S/ 6,50'], ['En céntimos', '650'], ['Base común', '125 personas']],
      '650 ÷ 125 = 5,2 céntimos menos por trabajador'],
 30: ['barras',
      [['Material para cuatro versiones', '480'], ['Integrado', '480', '480 g'], ['Una base', '220', '220 g'], ['Dos bases', '320', '320 g']],
      'La duración de la base modifica la ventaja estimada'],
 31: ['paquetes', [['A', '20', '3'], ['B', '12', '4']], 'Cada fila incluye las 46 fundas solicitadas y su saldo'],
 32: ['reparto', [['Aula', '10'], ['Biblioteca', '24'], ['Taller', '6']], 'La biblioteca aporta el 60 % de los 40 soportes previstos'],
 33: ['doble',
      [['Pauta habitual', 'S/ 4 + S/ 18', 'Total de S/ 22'], ['Pauta temprana', 'S/ 10 + S/ 4,50', 'Total de S/ 14,50']],
      'Ambos ensayos terminan con 80 tarjetas legibles'],
 34: ['meses', [['A', '9', '9'], ['B', '14', '2']], 'En el mes 5 se repone A o se refuerza B'],
 35: ['cuadro',
      [['Plan', 'Se entrega al inicio', 'Gasto al cierre'], ['A', '34 fichas', '14 fichas'], ['B', '28 fichas', '18 fichas']],
      'Varias fichas se recuperan después de la exposición'],
 36: ['doble',
      [['Equipos que mejoran', '4 de 5', '80 % de equipos'], ['Crecimiento de ventas', 'S/ 20 sobre S/ 500', '4 % del importe inicial']],
      'Son cifras del ejercicio escolar y no del informe de PRODUCE'],
 37: ['copias', [['A', '3'], ['B', '2'], ['C', '3'], ['D', '1']], 'En el ensayo escolar solo A y C cumplen en las tres copias'],
 38: ['barras',
      [['Capacidad inicial en paneles completos', '14'], ['Revisión', '13', '13'], ['Material', '12', '12'], ['Espacio', '14', '14']],
      'El material limita la primera muestra a doce paneles'],
 39: ['cuadro',
      [['Plan y aciertos', 'Papel usado', 'Costo'],
       ['A · 40 de 50', '250 g', 'S/ 20'],
       ['B · 43 de 50', '230 g', 'S/ 20'],
       ['C · 45 de 50', '260 g', 'S/ 18']],
      'B mejora a A en dos criterios y mantiene el costo'],
 40: ['serie',
      [['Confusiones en 30 entregas', '6', '2'], ['Inicio', '6'], ['Ronda 1', '2'], ['Ronda 2', '3']],
      'Se requieren dos rondas seguidas con dos confusiones o menos'],
 41: ['avance', [['Piloto', '22', '34'], ['Referencia', '20', '27']], 'La ventaja en el avance es de cinco aciertos'],
 42: ['prueba',
      [['Servicio', 'Probar si se llega a 72 de 80 aciertos'],
       ['Papel', '320 g previstos frente a 300 g permitidos'],
       ['Costo', 'S/ 28 previstos frente a S/ 30 permitidos']],
      'Proyectar los recursos y comprobar de nuevo el servicio']}
