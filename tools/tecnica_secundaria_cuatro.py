"""Planificación, producción y aprendizaje colaborativo de cuarto de secundaria."""
from figures import SVG as Lienzo, blue as azul, mint as verde, violet as morado, white as blanco, ink as tinta
from convivencia_secundaria_dos import _tarjetas as tarjetas, _titulo as titulo, _comparar as comparar, _duraciones as duraciones
from geografia_secundaria_dos import _barras as barras, _fichas as fichas, _tramos as tramos
from geografia_secundaria_tres import matriz


def linea(hoja, nombre, sucesos, pie):
    titulo(hoja, nombre)
    puntos = [360 + (i - (len(sucesos) - 1) / 2) * (624 / len(sucesos)) for i in range(len(sucesos))]
    hoja.line(puntos[0], 121, puntos[-1], 121, '#8ca9c0', 4)
    for x, (fecha, texto), color in zip(puntos, sucesos, (azul, verde, morado)):
        hoja.dot(x, 121, 12, color)
        hoja.text(x, 91, fecha, 23, color, w=186)
        hoja.lines(x, 189, texto, w=196, h=91, sz=22, n=3)
    hoja.cap(pie)


def lotes(hoja):
    titulo(hoja, 'Dos lotes de cuatro cuadernillos · minutos')
    for minuto in (0, 8, 16, 20, 32):
        x = 178 + minuto * 15
        hoja.line(x, 88, x, 204, '#a0b4c9', 2)
        hoja.text(x, 79, str(minuto), 19, tinta)
    for i, nombre in enumerate(('Preparar', 'Revisar')):
        hoja.text(103, 126 + 58 * i, nombre, 22, tinta)
    for i, inicio, fin, numero in ((0, 0, 8, 1), (0, 8, 16, 2), (1, 8, 20, 1), (1, 20, 32, 2)):
        x = 178 + inicio * 15
        y = 94 + i * 58
        ancho = (fin - inicio) * 15 - 2
        hoja.box(x, y, ancho, 47, (azul, verde)[numero - 1], 4)
        hoja.text(x + ancho / 2, y + 30, f'Lote {numero}', 21, blanco)
    hoja.text(360, 230, 'Se revisa el lote 1 mientras se prepara el lote 2', 20, tinta)
    hoja.cap('32 minutos en dos lotes y 40 en uno')


def trazados(hoja):
    titulo(hoja, 'Hoja de 24 × 20 cm · dos orientaciones uniformes')
    for i, (ancho, alto, tono) in enumerate(((8, 5, azul), (5, 8, verde))):
        x = 116 + i * 320
        hoja.box(x, 59, 168, 140, '#d9dee7', 1)
        for fila in range(20 // alto):
            for columna in range(24 // ancho):
                hoja.box(x + columna * ancho * 7 + 1, 60 + fila * alto * 7, ancho * 7 - 2, alto * 7 - 2, tono, 1)
        hoja.text(x + 84, 228, ('12 de 8 × 5 cm', '8 de 5 × 8 cm')[i], 22, tinta)
    hoja.cap('El gris representa el área que queda libre')


def reverso(hoja):
    titulo(hoja, 'Giro por el borde vertical · misma fila')
    for i, (lado, columna) in enumerate((('Frente', 2), ('Reverso', 5))):
        x = 103 + i * 310
        for fila in range(4):
            for casilla in range(6):
                hoja.box(x + casilla * 34, 88 + fila * 31, 32, 29, '#deebf9', 2)
                if fila == 0:
                    hoja.text(x + casilla * 34 + 16, 79, str(casilla + 1), 19, tinta)
        hoja.dot(x + (columna - 1) * 34 + 16, 102, 11, morado)
        hoja.text(x + 101, 236, lado, 21, tinta)
    hoja.cap('Columna del reverso = 6 + 1 − 2 = 5')


def marcas(hoja):
    titulo(hoja, 'Marcas de impresión · desvío vertical en mm')
    hoja.box(135, 119, 495, 42, '#d7f2de', 2)
    for valor in (-3, -1, 0, 1, 3):
        y = 140 - valor * 21
        hoja.text(102, y + 6, f'{valor:+d}' if valor else '0', 19, tinta)
        hoja.line(135, y, 630, y, tinta if valor == 0 else '#b4c8d5', 2 if valor == 0 else 1)
    for x, y, lado in ((225, 77, 'Izquierda'), (544, 203, 'Derecha')):
        hoja.dot(x, y, 10, morado)
        hoja.text(x, 237, lado, 20, tinta)
    hoja.text(386, 130, 'Zona admitida', 17, tinta)
    hoja.cap('Las dos marcas quedan fuera de la tolerancia')


def tecnica_cuatro(clave):
    n = int(clave)
    hoja = Lienzo((n - 1) % 5)
    hoja.box(19, 12, 682, 235, blanco, 18)
    if n == 1:
        barras(hoja, 'Pucallpa · protectores de papel al cierre', [('Registro previo', 86), ('En biblioteca', 74), ('Disponibles', 65), ('Pedido', 80)], 'Corregir la salida de 12 y separar la reserva de 9')
    elif n == 2:
        matriz(hoja, 'Tumbes · carpetas en el momento de uso', ['Inicio', 'Movimiento', 'Saldo'], [('Martes a las 9', ['30', '+12 − 42', '0']), ('Martes al cierre', ['0', '+35', '35']), ('Miércoles', ['35', '−18 − 12', '5'])], 'El préstamo cubre la brecha de la mañana')
    elif n == 3:
        tramos(hoja, 'Punto de reposición · 32 tiras de papel', [('Jornada 1', 8), ('Jornada 2', 8), ('Jornada 3', 8), ('Reserva', 8)], 'La espera consume 24 tiras y quedan 8 de margen')
    elif n == 4:
        matriz(hoja, 'Chiclayo · seleccionar por tamaño antes que color', ['Unidades', 'Medida en cm', 'Color'], [('Requisito', ['50 o más', '10 × 15', 'Libre']), ('Lote A', ['60', '10 × 16', 'Azul']), ('Lote B', ['55', '10 × 15', 'Blanco'])], 'El lote B cumple sin cambios de formato')
    elif n == 5:
        fichas(hoja, '¿Qué respalda el documento presentado?', [('Oferta', '70 %', 'Fibra reciclada'), ('Documento', 'Gestión', 'Oficina de envío'), ('Falta', 'Evidencia', 'Papel y lote')], 'El alcance de la certificación importa')
    elif n == 6:
        matriz(hoja, 'Muestra textil · una ficha por artículo', ['Composición', 'Destino'], [('T6', ['100 % algodón', 'Sin dato']), ('T8', ['Por verificar', 'Arequipa'])], 'La ficha de T6 no prueba la composición de T8')
    elif n == 7:
        tarjetas(hoja, 'Una prenda yagua en un catálogo de museo', [('📚', 'Ficha', 'Fibra vegetal de aguaje'), ('📝', 'Alcance', 'Describe una pieza'), ('💬', 'Límite', 'No autoriza otros usos')], 'Citar la fuente y respetar saberes colectivos')
    elif n == 8:
        matriz(hoja, 'Distribución de la capacidad disponible', ['Libres', 'Pedido', 'Respaldo'], [('Taller A', ['55', '55', '0']), ('Taller B', ['45', '35', '10']), ('Ambos', ['100', '90', '10'])], 'Las diez plazas de respaldo siguen libres')
    elif n == 9:
        matriz(hoja, 'Dos rutas de igual duración · minutos', ['Preparar', 'En paralelo', 'Revisar'], [('Texto', ['10', '25', '8']), ('Imagen', ['10', '15 + 10', '8']), ('Con demora', ['10', '15 + 14', '8'])], 'El total de 43 minutos sube a 47 al demorarse los créditos')
    elif n == 10:
        linea(hoja, 'Tarapoto · plan alternativo antes de abrir', [('10:15', 'Preparar durante 22 minutos'), ('10:37', 'Revisar 8 minutos y alistar en 5'), ('10:50', 'Reservar 10 minutos de margen')], 'Apertura a las 11 de la mañana')
    elif n == 11:
        matriz(hoja, 'Loreto · dos entregas de láminas', ['Preparar', 'Entregar', 'Guardar'], [('Marzo', ['75', '50', '25']), ('Abril', ['45', '70', '0'])], 'Las 25 láminas de marzo completan abril')
    elif n == 12:
        matriz(hoja, 'Folletos pendientes · límite de ocho al cierre', ['Ingresan', 'Revisan', 'Pendientes'], [('Ronda 1', ['12', '8', '4']), ('Ronda 2', ['12', '8', '8']), ('Ronda 3', ['8', '8', '8'])], 'Diferir cuatro ingresos evita exceder el límite')
    elif n == 13:
        lotes(hoja)
    elif n == 14:
        tramos(hoja, 'Estado de los 40 cuadernillos al terminar', [('Ya listos', 18), ('Revisados', 6), ('Nuevos', 10), ('Pendientes', 6)], 'En 26 minutos se completan 16 más')
    elif n == 15:
        comparar(hoja, 'Un puesto disponible durante 36 minutos', [('Con extras', 6, '6 de 12'), ('Solo lo esencial', 9, '9 de 12')], 12, 'Conservar la atención esencial y reprogramar tres')
    elif n == 16:
        barras(hoja, 'Minutos de trabajo de dos responsables', [('Disponibles', 40), ('Con revisión', 34), ('Con orden', 36), ('Ambos cambios', 46)], 'Las dos contingencias juntas exceden la capacidad en seis', ' min')
    elif n == 17:
        matriz(hoja, 'Junín · medir por diferencia en milímetros', ['Inicio', 'Final', 'Ancho'], [('Lectura 1', ['12', '104', '92']), ('Lectura 2', ['27', '119', '92'])], 'Ambas mediciones caen entre 91 y 93 mm')
    elif n == 18:
        trazados(hoja)
    elif n == 19:
        matriz(hoja, 'Cuadernillo de prueba · orden ya corregido', ['Izquierda', 'Derecha'], [('Exterior', ['8', '1']), ('Reverso', ['2', '7']), ('Interior', ['6', '3']), ('Centro', ['4', '5'])], 'La suma de nueve no comprueba el orden')
    elif n == 20:
        matriz(hoja, 'Panel cuadriculado · dos densidades', ['Por cm', 'Dimensión', 'Cantidad'], [('Columnas', ['3', '12 cm', '36']), ('Filas', ['4', '8 cm', '32'])], 'Usar la referencia adecuada para cada eje')
    elif n == 21:
        reverso(hoja)
    elif n == 22:
        marcas(hoja)
    elif n == 23:
        matriz(hoja, 'Posiciones desde el borde izquierdo en mm', ['Centro 1', 'Centro 2', 'Centro 3'], [('Plantilla', ['30', '70', '110']), ('Ejecución', ['33', '73', '113']), ('Desviación', ['+3', '+3', '+3'])], 'Los espacios de 40 mm ocultan un desplazamiento')
    elif n == 24:
        tramos(hoja, 'Clasificar cada tarjeta una sola vez', [('Solo medida', 8), ('Solo texto', 5), ('Ambos', 4), ('Conformes', 43)], 'Se separan 17 de las 60 tarjetas para revisión')
    elif n == 25:
        matriz(hoja, 'Ejemplar para consultar las páginas 24 a 27', ['Edición', 'Estado', 'Cumple'], [('A1', ['2024', 'Prestado', 'No']), ('A2', ['2024', 'Disponible', 'Sí']), ('B1', ['2026', 'Disponible', 'No'])], 'Solo A2 reúne las condiciones del encargo')
    elif n == 26:
        fichas(hoja, 'Reserva escolar · ayudar a corregir un campo', [('Asientos', '8', 'Dato ingresado'), ('Rango', '1 a 6', 'Indicar el límite'), ('Volver', 'Corregir', 'Guardar lo demás')], 'Un mensaje escrito aclara qué debe cambiar')
    elif n == 27:
        matriz(hoja, 'Orden de los cuatro controles de la maqueta', ['Recorrido inicial', 'Recorrido corregido'], [('Paso 1', ['Taller', 'Taller']), ('Paso 2', ['Confirmar', 'Horario']), ('Paso 3', ['Horario', 'Resumen']), ('Paso 4', ['Resumen', 'Confirmar'])], 'Confirmar después de revisar el resumen')
    elif n == 28:
        tarjetas(hoja, 'Biblioteca · completar la atención en la mesa baja', [('📚', 'Consultar', 'Elegir la obra'), ('📋', 'Registrar', 'Mantener el mismo código'), ('📝', 'Confirmar', 'Cerrar el préstamo')], 'La alternativa permite concluir el trámite')
    elif n == 29:
        matriz(hoja, 'Sala autorizada para 72 personas', ['Ordinarios', 'Accesibles', 'Total'], [('Equipo', ['6', '0', '6']), ('Asistentes', ['62', '4', '66']), ('Sala', ['68', '4', '72'])], 'Los espacios accesibles ya están dentro del total')
    elif n == 30:
        duraciones(hoja, 'Agenda simulada · dos sedes', [(50, 'Tres sesiones'), (15, 'Viaje'), (45, 'Dos sesiones')], ['0', '50', '65', '110'], 'Cinco sesiones de 15 minutos con preparación por sede')
    elif n == 31:
        matriz(hoja, 'Portafichas · turnos con devolución y control', ['Uso en min', 'Control', 'Usos'], [('Turno 1', ['0 a 20', '20 a 25', '6']), ('Turno 2', ['25 a 45', '45 a 50', '6']), ('Turno 3', ['50 a 70', '70 a 75', '6'])], 'En 80 minutos caben 18 usos y quedan 5 minutos')
    elif n == 32:
        fichas(hoja, 'R8 · registro confirmado y constancia pendiente', [('Capacidad', '20', 'Plazas totales'), ('Ocupadas', '19', 'R8 incluida'), ('Libre', '1', 'Sin duplicar R8')], 'Recuperar el comprobante de la misma operación')
    elif n == 33:
        matriz(hoja, 'Seguir 1 500 gramos de papel', ['Masa en g', 'Acumulado en g'], [('Tarjetas', ['1 050', '1 050']), ('Recortes', ['180', '1 230']), ('En proceso', ['240', '1 470']), ('Sin explicar', ['30', '1 500'])], 'No asignar un destino sin evidencia')
    elif n == 34:
        barras(hoja, 'Minam · papel del segundo trimestre de 2026', [('Abril', 225), ('Mayo', 92.5), ('Junio', 100)], 'La suma de estos tres meses es 417,5 kg', ' kg')
    elif n == 35:
        tramos(hoja, 'Estados excluyentes de las 80 fundas', [('Sin retorno', 14), ('Sin revisar', 16), ('En espera', 6), ('Aptas', 44)], 'De 66 devueltas se revisaron 50')
    elif n == 36:
        tramos(hoja, 'Situación final de los 35 portacarteles', [('Ya servían', 20), ('Recuperados', 8), ('Pendientes', 7)], 'Se usaron ocho etiquetas y se guardaron dos')
    elif n == 37:
        matriz(hoja, 'Contenido reciclado por masa del empaque', ['Masa', 'Reciclado', 'Proporción'], [('Funda', ['30 g', '18 g', '60 %']), ('Inserto', ['10 g', '0 g', '0 %']), ('Conjunto', ['40 g', '18 g', '45 %'])], 'Una misma masa reciclada y dos totales distintos')
    elif n == 38:
        comparar(hoja, '¿Qué representan 60 g de cacao acreditado?', [('Del chocolate', 6, '60 de 100 g'), ('Del cacao', 10, '60 de 60 g')], 10, '60 % del producto y 100 % de su cacao')
    elif n == 39:
        barras(hoja, 'Fundas nuevas para 120 entregas de paneles', [('Un solo uso', 120), ('Con retorno', 20)], 'La comparación supone seis usos por funda retornable')
    elif n == 40:
        matriz(hoja, 'Carpetas · emparejar salidas y devoluciones', ['Registro inicial', 'Registro nuevo'], [('Salida', ['C4', 'C4']), ('Retorno', ['Otro código', 'C4']), ('Comparación', ['Incierta', 'Misma carpeta'])], 'Ejemplo de una identificación que permite el seguimiento')
    elif n == 41:
        barras(hoja, 'Plano simulado · ancho libre en cuadros', [('Mínimo', 12), ('Tramo 1', 15), ('Tramo 2', 10), ('Tramo 3', 14)], 'En el tramo 2 faltan dos cuadros para cumplir el mínimo')
    elif n == 42:
        fichas(hoja, 'Cambio de aula · revisar antes de confirmar', [('Asistencia', '24', 'Participantes'), ('Aula B', '16', 'Límite del caso'), ('Propuesta', '12 y 12', 'Requiere permiso')], 'Confirmar lugar, supervisión y aforo por turno')
    elif n == 43:
        matriz(hoja, 'Bloques de trabajo para tareas de tres minutos', ['Bloques en min', 'Tareas enteras'], [('Plan inicial', ['10 + 10 + 10', '3 + 3 + 3 = 9']), ('Alternativa', ['9 + 12 + 9', '3 + 4 + 3 = 10'])], 'La alternativa conserva las dos pausas previstas')
    elif n == 44:
        tramos(hoja, 'Revisión documental de 90 hojas', [('Aptas', 48), ('Privadas', 17), ('Origen incierto', 25)], 'Faltan cuatro hojas aptas para 26 ejercicios')
    elif n == 45:
        tarjetas(hoja, 'Panel de tres vistas para una muestra abierta', [('📝', 'Una vista', 'Dibujo autorizado'), ('🔒', 'Dos fotos', 'Solo para clase'), ('✏️', 'Sustitución', 'Dibujar dos vistas propias')], 'Demostrar el proceso sin exponer datos privados')
    elif n == 46:
        tramos(hoja, 'Agenda en minutos tras la restricción del patio', [('Ordenar', 12), ('Revisar', 8), ('Suspendido', 20)], 'Solo se realizan los 20 minutos de trabajo autorizado')
    elif n == 47:
        linea(hoja, 'Seis rótulos · entregas de una muestra escolar', [('Inicio', 'Priorizar la mesa que abre antes'), ('Minuto 10', 'Entregar dos rótulos completos'), ('Minuto 30', 'Entregar los otros cuatro')], 'Se completa un rótulo verificado cada cinco minutos')
    elif n == 48:
        tramos(hoja, 'Último estado de cada una de las ocho fichas', [('Preparadas', 2), ('Revisadas', 2), ('Autorizadas', 4)], 'Solo las cuatro autorizadas pasan a montaje')
    elif n == 49:
        matriz(hoja, 'Cobertura por función · situación inicial', ['A', 'B', 'C'], [('Códigos', ['Sin pistas', 'Sin pistas', 'Observa']), ('Referencias', ['Observa', 'Sin pistas', 'Con apoyo'])], 'Ordenar referencias requiere preparar un relevo')
    elif n == 50:
        fichas(hoja, '¿Cómo aclarar una ficha que dice 18 × 25?', [('Dimensión', 'Ancho', '18 cm'), ('Dimensión', 'Alto', '25 cm'), ('Prueba', 'Comparar', 'Con el dibujo')], 'Identificar la dimensión y la unidad')
    elif n == 51:
        tarjetas(hoja, 'Ordenar pedidos de calzado por dos criterios', [('💬', 'Preguntar', '¿Qué va primero?'), ('📋', 'Agrupar', 'Separar por modelo'), ('📝', 'Ordenar', 'Tallas en cada grupo')], 'Ensayar otro lote sin la pista inicial')
    elif n == 52:
        matriz(hoja, 'Leer las etiquetas aunque cambie su ubicación', ['Campo inicial', 'Siguiente', 'Saldo'], [('Orden A', ['Pedido 28', 'Entrega 19', '9']), ('Orden B', ['Entrega 19', 'Pedido 28', '9']), ('Prueba', ['Entrega 12', 'Pedido 16', '4'])], 'En cada orden se descuenta lo entregado del pedido')
    elif n == 53:
        matriz(hoja, 'Rondas para orientar y recibir ayuda', ['Practica', 'Orienta', 'Observa'], [('Ronda 1', ['A', 'B', 'C']), ('Ronda 2', ['C', 'A', 'B']), ('Ronda 3', ['B', 'C', 'A'])], 'Cada integrante ejerce cada función una vez')
    elif n == 54:
        linea(hoja, 'Cierre de edición y reglas de excepción', [('10:00', 'Cierre de cambios opcionales'), ('10:05', 'Color por gusto. Espera.'), ('10:08', 'Error de distrito. Revisar.')], 'Confirmar después del turno qué regla se aplicó')
    elif n == 55:
        barras(hoja, 'Tiempo del área de revisión · tareas indivisibles', [('Turno', 35), ('Carga inicial', 42), ('Ceder dos', 36), ('Ceder tres', 33)], 'Trasladar tres correcciones libera nueve minutos', ' min')
    elif n == 56:
        tramos(hoja, 'Plan alternativo para las veinte tarjetas', [('Sala A', 8), ('Sala B', 8), ('Sin revisar', 2), ('Por preparar', 2)], 'Se cumple el mínimo de ocho verificadas por sala')
    else:
        raise ValueError(clave)
    return hoja.out()
