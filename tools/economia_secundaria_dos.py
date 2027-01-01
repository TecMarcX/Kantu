"""Presupuesto, mercado y decisiones financieras en segundo de secundaria."""
from tecnologia_quinto import SVG, blanco, tinta, azul, rojo, verde, violeta, gris, cielo, agua, menta, arena, rosa, lila, madera, oscuro, linea, tabla
from fisica_secundaria_uno import rotulo, tarjeta, grafica


def barras(d, titulo, filas, limite):
    """La longitud parte de cero y conserva las proporciones del ejemplo."""
    rotulo(d, 360, 45, titulo, 630, oscuro, 24)
    paso = 175 / len(filas)
    for i, (etiqueta, valor, cantidad, tono) in enumerate(filas):
        y = 64 + paso * (i + .5)
        alto = min(38, paso * .65)
        d.lines(117, y, etiqueta, 170, paso - 3, 19, tinta, True, 1 if " " not in etiqueta else 2)
        d.box(211, y - alto / 2, 320, alto, '#eaf1f7', 3)
        d.box(211, y - alto / 2, 320 * valor / limite, alto, tono, 3)
        rotulo(d, 611, y + 7, cantidad, 138, tinta, 23)
    d.line(211, 63, 211, 236, oscuro, 3)


def partes(d, titulo, filas, total):
    """Segmentos contiguos con unidad y valores explícitos."""
    rotulo(d, 360, 47, titulo, 622, tinta, 24)
    x = 54
    for i, (nombre, valor, dato, tono) in enumerate(filas):
        ancho = 612 * valor / total
        d.box(x, 71, ancho, 48, tono, 0)
        x += ancho
        paso = 636 / len(filas)
        centro = 42 + (i + .5) * paso
        d.box(centro - paso / 2 + 5, 140, paso - 10, 90, '#edf4f7', 11)
        d.box(centro - 34, 140, 68, 7, tono, 2)
        rotulo(d, centro, 180, nombre, paso - 25, tono, 21)
        rotulo(d, centro, 213, dato, paso - 25, tinta, 24)


def recorrido(d, titulo, etapas, aviso=False):
    rotulo(d, 360, 46, titulo, 625, tinta, 24)
    tonos = [cielo, lila, rosa if aviso else menta]
    colores = [azul, violeta, rojo if aviso else oscuro]
    for i, (nombre, cuerpo) in enumerate(etapas):
        centro = 135 + i * 225
        d.box(centro - 95, 72, 190, 164, tonos[i], 16)
        d.box(centro - 95, 72, 190, 52, colores[i], 13)
        rotulo(d, centro, 105, nombre, 171, blanco, 21)
        d.lines(centro, 179, cuerpo, 163, 88, 23, tinta, True, 3)
        if i < 2:
            d.arrow(centro + 101, 155, centro + 124, 155, oscuro, 4)


def calendario(d, titulo, fechas, aviso=False):
    rotulo(d, 360, 48, titulo, 624, tinta, 25)
    d.line(124, 123, 596, 123, linea, 6)
    for i, (fecha, suceso) in enumerate(fechas):
        x = 124 + i * 236
        color = [azul, violeta, rojo if aviso else oscuro][i]
        rotulo(d, x, 96, fecha, 179, color, 23)
        d.dot(x, 123, 13, color)
        d.dot(x, 123, 5, blanco)
        d.box(x - 98, 153, 196, 76, [cielo, lila, rosa if aviso else menta][i], 12)
        d.lines(x, 189, suceso, 174, 67, 21, tinta, True, 2)


def pares(d, titulo, filas):
    rotulo(d, 360, 47, titulo, 638, tinta, 23)
    for i, (categoria, izq, der, valor) in enumerate(filas):
        y = 110 + 86 * i
        tarjeta(d, 113, y, 157, 61, categoria, [cielo, lila][i])
        rotulo(d, 272, y + 7, izq, 143, tinta, 21)
        d.arrow(350, y, 386, y, oscuro, 4)
        rotulo(d, 465, y + 7, der, 144, tinta, 21)
        tarjeta(d, 613, y, 132, 61, valor, [menta, arena][i])


def caminos(d, filas):
    tabla(d, filas, 640, 40, 48, 38)


def eco8(codigo):
    n = int(codigo)
    d = SVG(n % 5)
    d.box(18, 12, 684, 244, blanco, 18)
    if n == 1:
        partes(d, 'Servicio anual de biblioteca móvil', [('Inicio', 3200, 'S/ 3 200', azul), ('Operación', 5400, 'S/ 5 400', violeta)], 8600)
        pie = 'S/ 8 600 de costo frente a S/ 8 000 disponibles'
    elif n == 2:
        calendario(d, 'Proyecto para 2027 · Hitos previstos en 2026', [('Enero', 'Programación y formulación'), ('Agosto', 'Remisión de proyectos'), ('Noviembre', 'Aprobación prevista')])
        pie = 'Entre agosto y noviembre transcurren tres meses'
    elif n == 3:
        partes(d, 'Fondo simulado de S/ 10 000', [('Impuestos', 7000, 'S/ 7 000', azul), ('Otras fuentes', 3000, 'S/ 3 000', violeta)], 10000)
        pie = 'Los recursos se reúnen para financiar servicios'
    elif n == 4:
        partes(d, 'Proyecto 2027 · Origen de los recursos', [('Impuestos', 73.7, '73,7 %', azul), ('Endeudamiento', 9.2, '9,2 %', violeta), ('Otros rubros', 17.1, '17,1 %', oscuro)], 100)
        pie = 'El resto de las fuentes suma 26,3 %'
    elif n == 5:
        barras(d, 'Proyecto 2027 · Millones de soles', [('Endeudamiento', 24436, '24 436', azul), ('Servicio de deuda', 31221, '31 221', violeta)], 33000)
        pie = 'Ingreso previsto y gasto previsto son conceptos distintos'
    elif n == 6:
        recorrido(d, 'Variación del presupuesto en millones de soles', [('Base 2026', '257 561'), ('Aumento', '+ 8 945'), ('Proyecto 2027', '266 506')])
        pie = '8 945 ÷ 257 561 × 100 ≈ 3,5 %'
    elif n == 7:
        partes(d, 'Sector Educación · Proyecto 2027 en millones de soles', [('Corriente', 15454, '15 454', azul), ('Capital', 2725, '2 725', violeta)], 18179)
        pie = 'El capital representa cerca del 15 % del sector'
    elif n == 8:
        caminos(d, [('Miles de soles', 'A', 'B', 'Total'), ('Inicial', 60, 40, 100), ('Traslado', 55, 45, 100), ('Ampliación', 55, 53, 108)])
        pie = 'Solo la incorporación de S/ 8 000 eleva el total'
    elif n == 9:
        partes(d, 'Octubre de 2026 · PIM en millones de soles', [('Ejecutado', 216371, '216 371', azul), ('Saldo', 74764, '74 764', violeta)], 291135)
        pie = 'El avance de 74,3 % usa el presupuesto modificado'
    elif n == 10:
        pares(d, 'Dos preguntas sobre la biblioteca', [('Entregas', '80 libros', '120 libros', '+50 %'), ('Uso', '40 %', '50 %', '+10 puntos')])
        pie = 'Un aumento de 50 % y un avance de diez puntos'
    elif n == 11:
        caminos(d, [('Alternativa', 'Costo', 'Personas', 'Incluye B'), ('A + B', 'S/ 9 000', 135, 'Sí'), ('A + C', 'S/ 8 000', 155, 'No'), ('B + C', 'S/ 7 000', 110, 'Sí')])
        pie = 'El filtro obligatorio cambia la prioridad'
    elif n == 12:
        pares(d, 'Un mismo monto sobre dos bases ficticias', [('Subconjunto', '480 ÷ 800', '0,60', '60 %'), ('Total', '480 ÷ 1 000', '0,48', '48 %')])
        pie = 'Revisa el denominador antes de citar un porcentaje'
    elif n == 13:
        pares(d, 'Demanda conjunta de dos grupos', [('S/ 3 por kg', '18 + 12', '30 kg', 'Inicial'), ('S/ 4 por kg', '13 + 9', '22 kg', '−8 kg')])
        pie = 'A cada precio se suman los kilos de ambos grupos'
    elif n == 14:
        grafica(d, [18, 20, 22], [0, 20, 40, 60, 80], [([(18, 46), (20, 60), (22, 72)], azul, 'A'), ([(18, 34), (20, 45), (22, 59)], violeta, 'B')], 'Precio por caja en soles', 'Cajas ofrecidas')
        pie = 'A · Antes del alza del flete     B · Después del alza'
    elif n == 15:
        grafica(d, [30, 45, 60], [0, 4, 8, 10, 12], [([(30, 8), (45, 10), (60, 12)], azul, 'O'), ([(30, 12), (45, 10), (60, 8)], violeta, 'D')], 'Cantidad de unidades', 'Precio en soles')
        pie = 'Oferta y demanda coinciden en 45 unidades a S/ 10'
    elif n == 16:
        for i, cantidad in enumerate((6, 3)):
            y = 76 + 93 * i
            rotulo(d, 114, y + 7, ('Antes', 'Después')[i], 150, tinta)
            for j in range(10):
                x = 203 + j * 48
                d.box(x - 20, y - 23, 40, 46, azul if j < cantidad else violeta, 9)
                rotulo(d, x, y + 7, 'P' if j < cantidad else 'A', 27, blanco, 20)
        rotulo(d, 360, 235, 'P · Papa                  A · Arroz', 560, oscuro, 23)
        pie = 'Diez almuerzos en cada fila y tres sustituciones'
    elif n == 17:
        pares(d, 'Precios mayoristas por kg · Diciembre de 2026', [('Canchán', 'S/ 5,40', 'S/ 5,58', '+S/ 0,18'), ('Única', 'S/ 5,43', 'S/ 5,43', 'S/ 0,00')])
        pie = 'Del 28 al 29 · El cambio depende de la variedad'
    elif n == 18:
        pares(d, 'Papa · Del 28 al 29 de diciembre de 2026', [('Ingreso total', '779 t', '2 093 t', '+1 314 t'), ('Yungay por kg', 'S/ 4,25', 'S/ 4,28', '+S/ 0,03')])
        pie = 'Un volumen total y el precio de una variedad'
    elif n == 19:
        barras(d, 'Saldos tras atender las prioridades', [('Solo lo seguro', 160, 'S/ 160', azul), ('Meta de ahorro', 240, 'S/ 240', oscuro), ('Con encargos', 460, 'S/ 460', violeta)], 500)
        pie = 'Sin encargos faltarían S/ 80 para cubrir la meta'
    elif n == 20:
        grafica(d, [0, 2, 5, 12, 20], [-200, 0, 200, 400, 600, 800], [([(0, 100), (2, 100), (2, 700), (5, 700), (5, -150), (12, -150), (12, 350), (20, 350), (20, 150)], azul, '')], 'Día del mes', 'Saldo previsto en soles')
        d.dot(227, 192.6, 7, rojo)
        pie = 'Día 5 · El faltante temporal llega a S/ 150'
    elif n == 21:
        pares(d, 'Meta de S/ 540 · Ya se reunieron S/ 120', [('Seis aportes', 'S/ 420', '÷ 6', 'S/ 70'), ('Cinco aportes', 'S/ 420', '÷ 5', 'S/ 84')])
        pie = 'Menos fechas de aporte elevan cada provisión'
    elif n == 22:
        rotulo(d, 360, 49, 'El traslado de S/ 200 permanece dentro del hogar', 630)
        for x, titulo, formula, saldo, color in [(185, 'Persona A', '900 − 200 − 400', 'S/ 300', cielo), (535, 'Persona B', '500 + 200 − 350', 'S/ 350', menta)]:
            d.box(x - 129, 74, 258, 155, color, 14)
            rotulo(d, x, 110, titulo, 207)
            rotulo(d, x, 158, formula, 228, oscuro, 22)
            rotulo(d, x, 204, saldo, 206, tinta, 27)
        d.arrow(323, 149, 397, 149, violeta, 5)
        pie = 'S/ 300 + S/ 350 = S/ 650 en el hogar'
    elif n == 23:
        recorrido(d, 'Del saldo planeado al saldo real', [('Plan', 'S/ 300'), ('Diferencias', '−S/ 50 de ingresos y S/ 80 de gasto extra'), ('Real', 'S/ 170')], True)
        pie = 'Ambos cambios reducen el saldo en S/ 130'
    elif n == 24:
        grafica(d, [1, 2, 3], [0, 150, 300, 450, 600], [([(1, 150), (2, 150), (3, 150)], rojo, 'Mín.'), ([(1, 500), (2, 250), (3, 270)], violeta, ''), ([(1, 320), (2, 70), (3, 270)], azul, '')], 'Mes', 'Saldo al cierre en soles')
        pie = 'Azul · Compra en el mes 1     Violeta · En el mes 3'
    elif n == 25:
        barras(d, 'Parte del precio cubierta con ahorro propio', [('Abril', 60, '60 %', azul), ('Julio', 55, '55 %', violeta)], 100)
        pie = 'El saldo aumentó y la cobertura bajó cinco puntos'
    elif n == 26:
        barras(d, 'Rendimiento de S/ 1 200 en un año completo', [('TREA de 3 %', 36, 'S/ 36', azul), ('TREA de 4 %', 48, 'S/ 48', violeta)], 50)
        pie = 'La diferencia entre rendimientos es S/ 12'
    elif n == 27:
        barras(d, 'INEI · Población adulta con cuenta, tercer trimestre', [('País 2025', 61.6, '61,6 %', azul), ('País 2026', 65.7, '65,7 %', azul), ('Urbano 2026', 69.6, '69,6 %', violeta), ('Rural 2026', 45.3, '45,3 %', violeta)], 100)
        pie = 'El periodo y la población definen cada comparación'
    elif n == 28:
        partes(d, '¿A qué equivalen los S/ 330 de material conservado?', [('Cuidado', 48, 'S/ 48', azul), ('Instalación', 240, 'S/ 240', violeta), ('Beneficio', 42, 'S/ 42', oscuro)], 330)
        pie = 'Estimación del taller al cabo de seis meses'
    elif n == 29:
        pares(d, 'Resultado de dos desenlaces posibles', [('Cumplimiento', 'S/ 550', '− S/ 500', '+S/ 50'), ('Pago parcial', 'S/ 300', '− S/ 500', '−S/ 200')])
        pie = 'El mismo aporte puede tener resultados diferentes'
    elif n == 30:
        barras(d, 'Monto disponible al vencer la segunda cuota', [('Mes 2', 260, 'S/ 260', azul), ('Con saldo previo', 290, 'S/ 290', violeta), ('Cuota', 320, 'S/ 320', rojo)], 320)
        pie = 'Aun con los S/ 30 previos, faltan S/ 30'
    elif n == 31:
        partes(d, 'Ocho sesiones ofrecidas en vivo', [('En vivo', 6, '6 sesiones', azul), ('Solo grabadas', 2, '2 sesiones', violeta)], 8)
        pie = 'El expediente debe identificar el cambio de modalidad'
    elif n == 32:
        pares(d, 'Visita para tres personas sin foto opcional', [('Oferta A', '32 + 6', 'S/ 38 × 3', 'S/ 114'), ('Oferta B', '36', 'S/ 36 × 3', 'S/ 108')])
        pie = 'La gestión obligatoria forma parte del precio'
    elif n == 33:
        rotulo(d, 360, 47, 'Reparación por fallas de costura · Seis meses', 626)
        for i in range(6):
            x = 110 + 100 * i
            tarjeta(d, x, 113, 88, 63, f'Mes {i + 1}', lila if i == 3 else cielo)
        d.arrow(410, 201, 410, 153, violeta, 5)
        rotulo(d, 410, 231, 'Falla reportada', 241, violeta)
        pie = 'El cuarto mes está dentro del plazo anunciado'
    elif n == 34:
        recorrido(d, 'Alerta ficticia de dos lotes escolares', [('Alcance', '90 + 60 = 150 unidades'), ('Información', '12 reportes recibidos'), ('Resultado', 'Evaluación pendiente')])
        pie = 'Reportes recibidos y fallas confirmadas son datos distintos'
    elif n == 35:
        recorrido(d, 'Acceso a un taller de lectura', [('Barrera', 'Letra difícil de leer'), ('Adaptación', 'Formato ampliado'), ('Mismo reto', 'Interpretar el relato')])
        pie = 'Ajustar la presentación permite participar'
    elif n == 36:
        partes(d, 'Factura de S/ 74 por telefonía', [('Plan reconocido', 55, 'S/ 55', azul), ('Cobro cuestionado', 19, 'S/ 19', violeta)], 74)
        pie = 'El reclamo por facturación se dirige a la operadora'
    elif n == 37:
        recorrido(d, 'Licencia de comercio y captación de depósitos', [('Actividad', 'Recibir ahorros para prestar'), ('Documento', 'Solo licencia comercial'), ('Prevención', 'Falta verificar el permiso ante la SBS')], True)
        pie = '25 familias × S/ 400 = S/ 10 000 expuestos'
    elif n == 38:
        barras(d, 'Personas acumuladas por etapa · Solo hay 60', [('Etapa 1', 5, '5', azul), ('Etapa 2', 15, '15', azul), ('Etapa 3', 35, '35', azul), ('Etapa 4', 75, '75', rojo)], 75)
        d.line(467, 61, 467, 238, oscuro, 3)
        pie = 'La cuarta etapa requeriría quince personas más'
    elif n == 39:
        partes(d, 'Qué ocurriría con los S/ 280 en el caso ficticio', [('Adelanto perdido', 90, 'S/ 90', rojo), ('Dinero restante', 190, 'S/ 190', azul)], 280)
        pie = 'El supuesto crédito aún no es dinero disponible'
    elif n == 40:
        calendario(d, 'La fecha del pago y el periodo del reporte', [('30 de abril', 'Saldo registrado de S/ 240'), ('4 de mayo', 'Pago posterior al cierre'), ('Revisión', 'Consultar el nuevo periodo')])
        pie = 'Una operación desconocida sí requiere atención inmediata'
    elif n == 41:
        recorrido(d, 'Fondo colectivo simulado · Verificar ante la SMV', [('Por persona', 'S/ 350 por mes'), ('Doce personas', 'S/ 4 200 al mes'), ('Tres meses', 'S/ 12 600 en aportes')])
        pie = 'La suma de aportes no garantiza una entrega inmediata'
    elif n == 42:
        pares(d, 'Cobros de una convocatoria ficticia', [('Ya pagados', '4 personas', '× S/ 60', 'S/ 240'), ('Rechazados', '6 personas', '× S/ 60', 'S/ 360')])
        pie = 'La pérdida directa incluye solo los pagos realizados'
    else:
        raise ValueError('No se reconoce el esquema de economía')
    d.cap(pie, tinta)
    return d.out()
