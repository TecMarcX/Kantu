"""Instrumentos de evaluación, control de procesos e impactos en tercero de secundaria."""
from tecnologia_quinto import (
    SVG, blanco, tinta, azul, rojo, verde, violeta, oscuro, cielo, arena, menta, lila,
    linea, madera, rosa, texto, tabla,
)
from economia_secundaria_dos import barras, partes, pares, calendario
from participacion_secundaria_dos import contraste, secuencia
from participacion_secundaria_tres import acuerdo, cuadrantes, ruta
from fisica_secundaria_uno import tarjeta


def indicador9(codigo):
    n = int(codigo)
    d = SVG((n + 2) % 5)
    d.box(18, 12, 684, 244, blanco, 18)
    bloques = (instrumentos, experiencia, piezas, eficiencia, social, ambiente, economia, mejora)
    pie = bloques[(n - 1) // 6](d, n)
    d.cap(pie, tinta)
    return d.out()


def cuadros(d, encabezado, *filas):
    """Tabla centrada con títulos suficientemente anchos para impresión."""
    alto = min(62, 217 / (len(filas) + 1))
    tabla(d, [encabezado, *filas], 646, 37, alto, 135 - alto * (len(filas) + 1) / 2)


def contadores(d, titulo, tramos):
    """Las casillas se suman de izquierda a derecha dentro de cada grupo."""
    texto(d, 360, 48, titulo, 610, tinta, 24)
    ancho = 616 / sum(cantidad for cantidad, *_ in tramos)
    inicio = 52
    for cantidad, nombre, color in tramos:
        for i in range(cantidad):
            d.box(inicio + i * ancho, 77, ancho - 3, 64, color, 4)
        centro = inicio + cantidad * ancho / 2 - 1
        d.line(centro, 143, centro, 160, color, 3)
        texto(d, centro, 189, cantidad, cantidad * ancho - 6, color, 28)
        texto(d, centro, 220, nombre, cantidad * ancho - 5, tinta, 20)
        inicio += cantidad * ancho


def instrumentos(d, n):
    if n == 1:
        contadores(d, 'Veinte búsquedas en el índice ilustrado',
                   [(13, 'Acierto autónomo', azul), (3, 'Con pista', violeta), (4, 'Otros casos', madera)])
        return 'La meta de 14 logros se compara con los 13 autónomos'
    if n == 2:
        texto(d, 360, 50, 'El código conserva el sentido de cada observación', 620)
        valores = ('1', 'NA', '1', '0', 'SR', '1', '1', '0', 'NA', '1')
        paleta = {'1': azul, '0': violeta, 'SR': madera, 'NA': oscuro}
        for i, valor in enumerate(valores):
            tarjeta(d, 81 + 62 * i, 105, 55, 63, valor, paleta[valor], blanco)
        for i, (clave, rotulo) in enumerate([('1', 'Logro'), ('0', 'Fallo'), ('SR', 'Sin respuesta'), ('NA', 'Sin intento')]):
            x = 125 + i * 157
            texto(d, x, 181, clave, 138, paleta[clave], 26)
            texto(d, x, 221, rotulo, 139, tinta, 21)
        return 'Hay siete resultados conocidos y ocho intentos'
    if n == 3:
        texto(d, 360, 49, 'Primeras doce tarjetas de una lista de cuarenta y ocho', 625)
        for i in range(12):
            x = 71 + i * 52.5
            texto(d, x, 89, i + 1, 40, oscuro, 19)
            resalta = i % 4 == 2
            tarjeta(d, x, 134, 44, 57, 'ABCD'[i % 4], azul if resalta else cielo, blanco if resalta else tinta)
        for x in [176, 386, 596]:
            d.line(x, 166, x, 186, azul, 4)
            texto(d, x, 218, 'Seleccionada', 178, azul, 20)
        return 'Arranque en 3 y saltos de 4 · Siempre aparece C'
    if n == 4:
        partes(d, 'Distribución proporcional de las 30 revisiones',
               [('Norte', 15, '15 de 150', azul), ('Centro', 9, '9 de 90', violeta), ('Sur', 6, '6 de 60', verde)], 30)
        return 'En cada sede se revisa el 10 % de las entregas'
    if n == 5:
        contraste(d, [('Sin intento', '12 perfiles no intentaron descargar'),
                      ('No pudieron abrir', '8 perfiles informan el obstáculo'),
                      ('Abrieron', '20 perfiles pueden valorar la lectura del archivo')])
        return '27 valoraciones implican al menos 7 fuera de su ruta'
    if n == 6:
        partes(d, 'Tres significados de «rápido y bien» en la prueba piloto',
               [('Espera', 3, '3 perfiles', azul), ('Duración', 2, '2 perfiles', violeta), ('Cortesía', 1, '1 perfil', verde)], 6)
        return 'Conviene separar el tiempo de espera del trato recibido'


def experiencia(d, n):
    if n == 7:
        texto(d, 360, 48, 'Respuestas ordenadas de menor a mayor agrado', 612)
        for i, (cantidad, nombre, color) in enumerate([(2, 'Muy bajo', rojo), (4, 'Bajo', madera), (6, 'Neutral', oscuro),
                                                       (10, 'Alto', azul), (8, 'Muy alto', violeta)]):
            x = 112 + 124 * i
            d.box(x - 39, 198 - 11 * cantidad, 78, 11 * cantidad, color, 3)
            texto(d, x, 187 - 11 * cantidad, cantidad, 90, color, 23)
            texto(d, x, 229, nombre, 109, tinta, 20)
        d.line(57, 198, 663, 198, oscuro, 2)
        return '18 valoraciones favorables de 30 · 5 sin opinión aparte'
    if n == 8:
        barras(d, 'Dificultad entre quienes necesitaban cada función',
               [('Horario', 700 / 18, '7 de 18', azul), ('Ilustración', 25, '3 de 12', violeta), ('Acceso', 50, '5 de 10', verde)], 100)
        return 'Más casos en horario y mayor proporción en acceso'
    if n == 9:
        cuadros(d, ('Comentarios', 'Con espera', 'Sin espera', 'Total'),
                ('Con ubicación', 3, 4, 7), ('Sin ubicación', 2, 3, 5), ('Total', 5, 7, 12))
        return 'Tres comentarios mencionan ambos problemas y tres ninguno'
    if n == 10:
        pares(d, 'Cambiar el orden de prueba de los dos mapas',
              [('Primero A', 'A en 80 s', 'B en 60 s', '20 s menos'),
               ('Primero B', 'B en 78 s', 'A en 62 s', '16 s menos')])
        return 'En grupos iguales, A promedia 71 s y B promedia 69 s'
    if n == 11:
        texto(d, 360, 44, 'Claridad inicial y final · Una columna por perfil', 610)
        for j, nombre in enumerate(('Baja', 'Media', 'Alta')):
            y = 191 - j * 54
            texto(d, 95, y + 6, nombre, 115, oscuro, 20)
            d.line(161, y, 667, y, linea, 1)
        for i, (a, b) in enumerate([(0, 1), (1, 1), (2, 1), (0, 2), (2, 2), (1, 2)]):
            x = 202 + 85 * i
            tono = azul if a < b else rojo if a > b else violeta
            d.dot(x - 20, 191 - a * 54, 6, tono)
            d.arrow(x - 20, 191 - a * 54, x + 20, 191 - b * 54, tono, 4)
            texto(d, x, 232, 'P' + str(i + 1), 56, tono, 20)
        return 'Tres mejoran, dos se mantienen y uno retrocede'
    if n == 12:
        cuadros(d, ('Valoración', 'Acierto', 'Error', 'Total'), ('Favorable', 22, 8, 30),
                ('No favorable', 6, 4, 10), ('Total', 28, 12, 40))
        return 'Ocho opiniones favorables corresponden a destinos erróneos'


def regla(d, titulo, inicio, tope, minimo, maximo, y):
    texto(d, 360, 43, titulo, 630, tinta, 23)
    def marca(valor):
        return 82 + (valor - inicio) * 556 / (tope - inicio)
    d.box(marca(minimo), 60, marca(maximo) - marca(minimo), y - 60, menta, 1)
    d.line(64, y, 656, y, oscuro, 3)
    for v in range(inicio, tope + 1):
        x = marca(v)
        d.line(x, y, x, y + 8, oscuro, 2)
        texto(d, x, y + 34, v, 59, tinta, 20)
    return marca


def piezas(d, n):
    if n == 13:
        marca = regla(d, 'Anchos en milímetros · Zona permitida de 118 a 122', 117, 124, 118, 122, 166)
        for v in [117, 118, 119, 120, 122, 124]:
            x = marca(v)
            d.dot(x, 113, 14, azul if 118 <= v <= 122 else rojo, blanco, 2)
        texto(d, 360, 237, 'Cuatro dentro, incluidos los extremos, y dos fuera', 606, oscuro, 20)
        return 'Las dos fallas se desvían en sentidos opuestos'
    if n == 14:
        cuadros(d, ('En mm', 'Lecturas', 'Rango', 'Promedio'),
                ('Escala A', '102, 102, 102', 0, 102), ('Escala B', '99, 100, 101', 2, 100))
        return 'Referencia de 100 mm · A repite, pero se desvía en 2 mm'
    if n == 15:
        marca = regla(d, 'Anchos en milímetros · Se admite de 24 a 26', 22, 27, 24, 26, 205)
        for i, (v, color, verbo) in enumerate([(23, rojo, 'Separar'), (24, madera, 'Revisar'), (25, azul, 'Aceptar')]):
            y = 84 + i * 48
            a, b = marca(v - .5), marca(v + .5)
            d.line(a, y, b, y, color, 6)
            for x in [a, b]:
                d.line(x, y - 9, x, y + 9, color, 3)
            d.dot(marca(v), y, 8, color, blanco, 2)
            texto(d, b + 66, y + 7, verbo, 113, color, 20)
        return 'Cada lectura representa medio milímetro hacia cada lado'
    if n == 16:
        texto(d, 360, 50, 'Una casilla por caja y un punto por defecto', 613)
        for i, cantidad in enumerate((3, 3, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0)):
            x = 71 + i * 52.5
            d.box(x - 23, 80, 46, 91, arena if cantidad else menta, 6)
            for j in range(cantidad):
                d.dot(x, 101 + j * 24, 8, madera)
            texto(d, x, 212, i + 1, 47, tinta, 19)
        return 'Cuatro cajas con fallas y ocho defectos entre doce cajas'
    if n == 17:
        barras(d, 'Frecuencia por tipo de falla · 50 marcas',
               [('Alineación', 24, '48 %', azul), ('Contraste', 16, '32 %', violeta),
                ('Numeración', 8, '16 %', verde), ('Flechas', 2, '4 %', rojo)], 50)
        return 'Dos flechas invertidas impiden completar el recorrido'
    if n == 18:
        pares(d, 'Inspección escolar de dos lotes de 80 separadores',
              [('Lote A', '1 de 10', 'Corregir', 'Sin ampliar'),
               ('Lote B', '3 de 10', 'Ampliar', '70 más')])
        return 'Desde dos hallazgos se revisa el resto de ese lote'


def eficiencia(d, n):
    if n == 19:
        partes(d, 'Cincuenta carpetas antes de las correcciones',
               [('Sin fallas', 41, '41', azul), ('Solo trazo', 4, '4', violeta),
                ('Solo rótulo', 3, '3', verde), ('Ambas', 2, '2', madera)], 50)
        return 'Nueve carpetas con correcciones y once intervenciones'
    if n == 20:
        partes(d, 'Treinta instantes sorteados en una jornada de 120 minutos',
               [('Armado', 15, '15', azul), ('Revisión', 6, '6', violeta), ('Espera', 6, '6', madera), ('Pausa', 3, '3', verde)], 30)
        return 'Espera estimada de 24 minutos · La pausa es otro estado'
    if n == 21:
        pares(d, 'Juegos conformes por hora-persona aportada',
              [('Equipo A', '36 juegos', '6 h-persona', '6 por hora'),
               ('Equipo B', '35 juegos', '5 h-persona', '7 por hora')])
        return 'B entrega un juego menos, pero rinde más por hora-persona'
    if n == 22:
        texto(d, 360, 47, 'Minutos por secuencia · Primer B listo a más tardar en 30', 633)
        for j, orden in enumerate(('ABAB', 'AABB', 'BBAA')):
            y = 85 + j * 54
            texto(d, 89, y + 7, orden, 99, tinta, 20)
            x = 153
            d.box(x, y - 17, 32, 34, oscuro, 3)
            x += 32
            for i, letra in enumerate(orden):
                if i and letra != orden[i - 1]:
                    d.box(x, y - 17, 24, 34, arena, 3)
                    x += 24
                d.box(x, y - 17, 80, 34, azul if letra == 'A' else violeta, 2, blanco, 1)
                texto(d, x + 40, y + 7, letra, 69, blanco, 18)
                x += 80
            texto(d, 633, y + 7, f'{int((x-153)/8)} min', 90, oscuro, 20)
        d.line(393, 60, 393, 220, rojo, 4)
        texto(d, 360, 242, 'Inicio de 4 min · Cada cambio toma 3 min', 618, oscuro, 19)
        return 'Desde B se cumple el plazo con un solo cambio de formato'
    if n == 23:
        cuadros(d, ('Modelo', 'Campos', 'Errores', 'Por cien'), ('A', 100, 8, 8), ('B', 200, 12, 6))
        return 'A tiene menos errores totales y una tasa mayor por campo'
    if n == 24:
        texto(d, 360, 43, 'Fallas por cada cien fichas · Límite de tres', 620)
        for cantidad in range(5):
            y = 188 - 31 * cantidad
            d.line(93, y, 643, y, madera if cantidad == 3 else linea, 3 if cantidad == 3 else 1)
            texto(d, 67, y + 6, cantidad, 35, oscuro, 18)
        puntos = [(136 + 115 * j, 188 - 31 * v, v) for j, v in enumerate((0, 1, 2, 3, 2))]
        for (x, y, _), (a, b, _) in zip(puntos, puntos[1:]):
            d.line(x, y, a, b, azul, 5)
        for semana, (x, y, v) in enumerate(puntos, 1):
            d.dot(x, y, 16, violeta if semana == 4 else azul, blanco, 2)
            texto(d, x, y + 6, v, 25, blanco, 18)
            texto(d, x, 237, f'Sem. {semana}', 95, tinta, 20)
        return 'La semana cuatro completa tres aumentos seguidos'


def social(d, n):
    if n == 25:
        barras(d, 'Opiniones favorables entre quienes respondieron',
               [('En línea', 80, '32 de 40', azul), ('En papel', 40, '8 de 20', violeta),
                ('Ambos', 200/3, '40 de 60', verde)], 100)
        return 'Quedan 20 perfiles sin respuesta entre los 80 previstos'
    if n == 26:
        cuadros(d, ('Sede', 'Peso real', 'Logro', 'Proyección'), ('A', '80 %', '18 de 20', '720 de 800'),
                ('B', '20 %', '10 de 20', '100 de 200'), ('Juntas', '100 %', '28 de 40', '820 de 1000'))
        return '70 % en la muestra · 82 % al aplicar los pesos reales'
    if n == 27:
        partes(d, 'Seguimiento al mes de los cincuenta logros iniciales',
               [('Mantienen', 32, '32 perfiles', azul), ('No logran', 8, '8 perfiles', violeta),
                ('Sin dato', 10, '10 perfiles', madera)], 50)
        return '32 de 40 al volver · El grupo inicial tenía 50 perfiles'
    if n == 28:
        ruta(d, 'Lectores adicionales de un préstamo compartido',
             [('Menciones', '18', '4 repeticiones'), ('Códigos', '14', '3 ya eran directos'), ('Nuevos', '11', 'se suman a 30')])
        return 'El alcance comprobado es de 41 lectores diferentes'
    if n == 29:
        cuadros(d, ('Minutos', 'Usuario', 'Apoyo', 'Equipo', 'Total'), ('Antes', 12, 0, 6, 18),
                ('Ahora', 7, 8, 4, 19))
        return 'El esfuerzo conjunto aumenta en un minuto-persona'
    if n == 30:
        barras(d, 'Plazas utilizadas en sesiones de igual duración',
               [('Antes', 120, '120', azul), ('Lectura actual', 85, '85', violeta),
                ('Orientación', 60, '60', verde), ('Ahora en total', 145, '145', oscuro)], 150)
        return 'Se agregan 60 plazas y se desplazan 35 · Saldo de 25'


def ambiente(d, n):
    if n == 31:
        barras(d, 'Hasta dónde avanzaron los cien sobres',
               [('Entregados', 100, '100', oscuro), ('Devueltos', 80, '80', azul),
                ('Aptos', 70, '70', violeta), ('Otra salida', 56, '56', verde)], 100)
        return '56 % de los iniciales y 80 % de los aptos tienen otro uso'
    if n == 32:
        barras(d, 'Material usado y material estimado para 800 empaques',
               [('Abril · 500', 10, '10 kg', azul), ('Mayo · 800', 12, '12 kg', violeta),
                ('800 a 20 g', 16, '16 kg', madera)], 16)
        return 'El consumo por empaque baja de 20 g a 15 g'
    if n == 33:
        cuadros(d, ('Disponible', 'Masa', 'Destinos', 'Masa'), ('Al inicio', '2 kg', 'Producto', '6,4 kg'),
                ('Ingreso', '8 kg', 'Recuperación', '1,2 kg'), ('—', '—', 'Descarte', '0,4 kg'), ('—', '—', 'Guardado', '1,5 kg'))
        return '10 kg disponibles · 9,5 kg ubicados · 0,5 kg pendientes'
    if n == 34:
        barras(d, 'Ceplan · Papel bond en la sede central durante 2024',
               [('Enero a marzo', 87.5, '87,5 kg', azul), ('Abril a junio', 35, '35 kg', violeta)], 87.5)
        return 'En el segundo trimestre figuran 52,5 kg menos'
    if n == 35:
        contraste(d, [('Fuente', 'INEI · Informe publicado en diciembre de 2026'),
                      ('Periodo', 'Setiembre de 2025 y setiembre de 2026'),
                      ('Indicador', 'Producción de agua potable en 50 empresas')])
        return 'El aumento de 2,7 % no mide el consumo escolar'
    if n == 36:
        pares(d, 'Distancia total y kilómetros por kit entregado',
              [('Antes', '48 km', '60 kits', '0,8 km'),
               ('Ahora', '36 km', '60 kits', '0,6 km')])
        return '25 % menos recorrido del vehículo · Emisiones sin medir'


def economia(d, n):
    if n == 37:
        acuerdo(d, [('5 corregidos', 'S/ 1 adicional por pieza'), ('3 retirados', 'S/ 2 sin recuperar por pieza')],
                'Pérdida atribuida a las fallas de los estuches · S/ 5 + S/ 6 = S/ 11')
        return 'El material aprovechado se descuenta una sola vez'
    if n == 38:
        partes(d, 'Valor de recursos empleados en calidad · Ejercicio',
               [('Prevención', 6, 'S/ 6', azul), ('Evaluación', 8, 'S/ 8', violeta), ('Internas', 9, 'S/ 9', verde),
                ('Externas', 17, 'S/ 17', madera)], 40)
        return 'Las fallas internas y externas reúnen S/ 26 de S/ 40'
    if n == 39:
        contraste(d, [('Viaje exclusivo', '8 perfiles evitan S/ 6 cada uno'),
                      ('Combinado', '5 perfiles evitan S/ 2 adicionales cada uno'),
                      ('Sin acceso', '7 perfiles obtienen una oportunidad de lectura')])
        return 'Se estiman S/ 58 evitados y siete accesos nuevos'
    if n == 40:
        barras(d, 'Participación de los proveedores locales',
               [('Proveedores', 75, '3 de 4', azul), ('Monto en soles', 30, '90 de 300', violeta)], 100)
        return '75 % por cantidad de establecimientos y 30 % por compras'
    if n == 41:
        pares(d, 'Recursos usados por cada nuevo logro observado',
              [('Taller A', 'S/ 60', '10 logros', 'S/ 6'),
               ('Taller B', 'S/ 48', '6 logros', 'S/ 8')])
        return 'A usa más recursos en total y menos por logro nuevo'
    if n == 42:
        ruta(d, 'Las tres ferias de PRODUCE · Escenario con MYPE distintas',
             [('Ventas', 'S/ 498 510', 'importe total'), ('Mínimo', '151', 'empresas distintas'),
              ('Media máxima', 'S/ 3301,39', 'valor aproximado')])
        return 'Falta la cantidad exacta de empresas para conocer la media'


def mejora(d, n):
    if n == 43:
        partes(d, 'Estado de los 42 perfiles en el corte de seguimiento',
               [('Regresaron', 18, '18', azul), ('Sin retorno', 12, '12', violeta),
                ('Recientes', 12, '12', madera)], 42)
        return 'Hay 30 ventanas completas y retorno en 18 de ellas'
    if n == 44:
        cuadros(d, ('Guía', 'Secciones', 'Preferencias', 'Decisión'),
                ('A', '7 de 8', '18 puntos', 'Corregir'),
                ('B', '8 de 8', '15 puntos', 'Avanzar'))
        return 'La regla exige llegar a las ocho secciones con el teclado'
    if n == 45:
        partes(d, 'Cuarenta y siete códigos distintos en las dos fuentes',
               [('Solo botón', 6, '6', madera), ('Ambas', 38, '38', azul),
                ('Solo constancia', 3, '3', violeta)], 47)
        return 'Nueve casos discrepan · 41 cuentan con constancia válida'
    if n == 46:
        acuerdo(d, [('Conexión lenta', '7 abandonos registrados'), ('Conexión estable', '5 abandonos, 4 al anotar la fecha')],
                'Revisar el formato de fecha y la demora de carga en pruebas separadas')
        return 'La conexión lenta no explica todos los recorridos'
    if n == 47:
        calendario(d, 'Cuándo verificar la acción y cuándo medir su efecto',
                   [('Inicio', '6 errores entre 30'), ('Jueves', 'Ejemplo incorporado'), ('Viernes', '3 errores entre 30')], True)
        return 'El máximo acordado era de dos errores en treinta pruebas'
    if n == 48:
        cuadrantes(d, [('Acceso', '21 de 30 frente a una meta de 24'), ('Reutilización', '16 de 20 carpetas recuperadas'),
                       ('Ahorro estimado', 'S/ 48 menos S/ 12 adicionales'), ('Decisión', 'Probar horarios y volver a medir')])
        return 'Los soles ahorrados no reemplazan los accesos pendientes'
