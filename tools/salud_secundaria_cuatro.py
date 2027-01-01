"""Vida saludable en cuarto de secundaria. Gráficos de apoyo para las decisiones de aula."""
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


def pantallas(hoja):
    titulo(hoja, 'Dos registros sobre el mismo reloj')
    for minuto in (0, 20, 35, 50):
        x = 105 + 10 * minuto
        hoja.line(x, 94, x, 195, '#c8d8e1', 2)
        hoja.text(x, 84, '17:' + str(minuto).zfill(2), 20, tinta)
    hoja.box(105, 100, 350, 40, azul, 4)
    hoja.box(305, 148, 300, 40, morado, 4)
    hoja.text(280, 127, 'Televisión · 35 min', 21, blanco)
    hoja.text(455, 175, 'Tableta · 30 min', 21, blanco)
    hoja.line(305, 197, 455, 197, verde, 5)
    hoja.text(380, 225, '15 min en común', 21, verde)
    hoja.cap('35 + 30 − 15 = 50 minutos distintos')


def energia(hoja):
    titulo(hoja, 'Gasto estimado en un reporte inventado')
    for i, (etiqueta, color) in enumerate([('Total · 2400 kcal', azul), ('Movimiento · 480 kcal', verde), ('Caminata · 120 kcal', morado)]):
        hoja.box(64 + 45 * i, 62 + i * 49, 592 - 90 * i, 174 - 56 * i, color, 11)
        hoja.text(360, 95 + i * 49, etiqueta, 22, blanco)
    hoja.cap('Cada detalle ya está dentro del total · sin escala')


def componentes(hoja):
    titulo(hoja, 'INS · dos comparaciones por cada 100 g')
    for i, (nombre, valores, limite) in enumerate([('Energía en kcal', (94, 89), 100), ('Proteína en g', (7.7, 2.8), 10)]):
        x = 215 + i * 238
        hoja.text(x + 96, 94, nombre, 21, tinta)
        for j, valor in enumerate(valores):
            y = 116 + j * 58
            color = (azul, verde)[j]
            if i == 0:
                hoja.text(113, y + 23, ('T 58 · pallar', 'A 53 · quinua')[j], 20, color, w=158)
            hoja.box(x, y, 157, 30, '#e2e9ed', 4)
            hoja.box(x, y, 157 * valor / limite, 30, color, 4)
            hoja.text(x + 189, y + 23, str(valor).replace('.', ','), 21, tinta)
    hoja.cap('Cocidos · escalas de 0 a 100 kcal y de 0 a 10 g')


def alcance(hoja):
    titulo(hoja, 'Modelo de papel · distancia desde el borde')
    hoja.box(72, 113, 384, 75, '#d7f1eb', 4)
    hoja.box(456, 113, 192, 75, '#eee8fc', 4)
    hoja.text(255, 158, 'Zona cómoda del modelo', 22, verde)
    hoja.arrow(562, 151, 458, 151, morado, 4)
    hoja.text(512, 134, '7 cm', 19, morado)
    for cm, nombre, color in [(0, 'Borde', azul), (24, 'Límite', verde), (31, 'Tarjeta', morado)]:
        x = 72 + 16 * cm
        hoja.text(x, 93, nombre, 20, color)
        hoja.line(x, 106, x, 195, color, 4)
        hoja.text(x, 223, f'{cm} cm', 21, color)
    hoja.cap('Se acerca la tarjeta · las medidas son ficticias')


def pasillo(hoja):
    titulo(hoja, 'Chincha · ancho libre del tramo más estrecho')
    hoja.text(360, 85, 'Total del pasillo · 105 cm', 22, tinta)
    hoja.box(99, 102, 425, 60, '#d4eee9', 2)
    hoja.text(313, 140, 'Paso libre · 85 cm', 24, verde)
    hoja.box(524, 102, 100, 60, morado, 2)
    hoja.text(574, 140, '20 cm', 22, blanco)
    hoja.text(593, 214, 'Exhibidor', 20, morado)
    hoja.line(99, 178, 549, 178, azul, 4)
    hoja.line(549, 168, 549, 186, azul, 4)
    hoja.text(306, 218, 'Referencia · 90 cm', 21, azul)
    hoja.cap('Faltan 5 cm · se revisa además el espacio de giro')


def lapso(hoja):
    titulo(hoja, 'Cronología de la ficha de papel')
    for x, marca, nombre in [(90, '2,0 s', 'Señal'), (306, '2,6 s', 'Inicio'), (630, '3,5 s', 'Llegada')]:
        hoja.text(x, 90, marca, 21, tinta)
        hoja.text(x, 215, nombre, 21, tinta)
        hoja.line(x, 104, x, 182, tinta, 2)
    for x, ancho, texto, color in [(90, 216, 'Reacción · 0,6 s', azul), (306, 324, 'Movimiento · 0,9 s', verde)]:
        hoja.box(x + 2, 116, ancho - 4, 54, color, 4)
        hoja.text(x + ancho / 2, 150, texto, 21, blanco, w=ancho - 8)
    hoja.cap('Duración de la simulación · 1,5 segundos')


def salud_cuatro(clave):
    n = int(clave)
    hoja = Lienzo((n - 1) % 5)
    hoja.box(19, 12, 682, 235, blanco, 18)
    if n == 1:
        comparar(hoja, 'Participación y experiencia del grupo', [('Terminaron', 20, '20 personas'), ('Eligen ritmo', 12, '12 de 20'), ('Con presión', 8, '8 de 20')], 20, 'Las tarjetas revelan lo que el resultado no cuenta')
    elif n == 2:
        comparar(hoja, 'Huánuco · posibilidad de asistir al taller', [('Mañana', 16, '16 de 20'), ('Tarde', 4, '4 de 20')], 20, 'Un horario común puede limitar el acceso')
    elif n == 3:
        tramos(hoja, 'Ejemplo de cobertura · 600 adolescentes', [('Con registro válido', 360), ('Sin registro válido', 240)], 'El indicador solo describe los registros válidos')
    elif n == 4:
        tramos(hoja, 'Tarapoto · reparto de cincuenta minutos', [('Traslado', 15), ('Comida', 20), ('Orden', 5), ('Margen', 10)], 'El margen permite atender un cambio del horario')
    elif n == 5:
        tramos(hoja, 'Ica · minutos restados al descanso posible', [('Noche 1', 45), ('Noche 2', 45), ('Noche 3', 45)], 'De 21:40 a 22:25 · tres retrasos suman 135 min')
    elif n == 6:
        tramos(hoja, 'Piura · veinte minutos de pantalla', [('Lectura del plano', 6), ('Sugerencias automáticas', 14)], 'Una tarjeta puede conservar el propósito')
    elif n == 7:
        pantallas(hoja)
    elif n == 8:
        tarjetas(hoja, 'Observar árboles con acceso seguro', [('🌳', 'Interés', 'Formas de tres copas'), ('🌞', 'Exterior', 'Falta una zona con sombra'), ('🏫', 'Interior', 'Tarjetas en la sala autorizada')], 'La pregunta de observación se conserva')
    elif n == 9:
        matriz(hoja, 'Lima · alternativas en un plano simulado', ['Traslado', 'Condición'], [('Tramo corto', ['6 min', 'Barrera de paso']), ('Otra ruta', ['10 min', 'Paso verificado']), ('Al llegar', ['3 min', 'Margen de 2 min'])], 'La seguridad y el acceso preceden al tiempo')
    elif n == 10:
        tarjetas(hoja, 'Cusco · ideas para un afiche de bienestar', [('🌽', 'Variedad', 'Alimentos del entorno'), ('🚰', 'Agua', 'Acceso seguro para todos'), ('👥', 'Encuentro', 'Movimiento y compañía')], 'La feria comunica hábitos que se complementan')
    elif n == 11:
        matriz(hoja, 'Cajamarca · seis tarjetas de feria', ['Productos', 'Tarjetas'], [('Cereales y afines', ['Maíz y quinua', '3']), ('Menestras', ['Frijol', '1']), ('Tubérculos', ['Papa y olluco', '2'])], 'Cinco alimentos distintos en tres categorías')
    elif n == 12:
        matriz(hoja, 'INS · anemia en adolescentes evaluados', ['Casos', 'Evaluados', 'Proporción'], [('Ica', ['2084', '6785', '30,7 %']), ('Ayacucho', ['7367', '25 604', '28,8 %'])], 'Primer semestre de 2026 · servicios del informe')
    elif n == 13:
        matriz(hoja, 'INS · dos entradas de quinua por 100 g', ['Descripción', 'Agua', 'Energía'], [('A 53', ['Cocida', '79 g', '89 kcal']), ('A 54', ['Quinua', '11,5 g', '351 kcal'])], 'Cada fila identifica una presentación')
    elif n == 14:
        componentes(hoja)
    elif n == 15:
        energia(hoja)
    elif n == 16:
        matriz(hoja, 'Simulador · movimiento dentro del total', ['Movimiento', 'Total', 'Parte'], [('Valle', ['440 kcal', '2200 kcal', '20 %']), ('Bosque', ['500 kcal', '2500 kcal', '20 %'])], 'Las cifras son ficticias y las proporciones coinciden')
    elif n == 17:
        fichas(hoja, 'Una feria sin premios que condicionen el cuidado', [('Circuito', 'Elegir modalidad', 'Participación'), ('Refrigerio', 'Acceso previsto', 'Sin puntaje'), ('Cierre', 'Reconocer apoyo', 'Sin comparar')], 'Alimentarse no depende del desempeño')
    elif n == 18:
        tarjetas(hoja, 'Tumbes · el agua acompaña la jornada', [('📍', 'Ubicación', 'Punto accesible y verificado'), ('🚰', 'Pausa', 'Agua disponible sin penalidad'), ('👥', 'Apoyo', 'Avisar si cambia el acceso')], 'El cuidado se planifica desde la llegada')
    elif n == 19:
        matriz(hoja, 'Junín · tres cambios en una sola semana', ['Cambio del plan', 'Qué revisar'], [('Frecuencia', ['Más sesiones', 'Calendario']), ('Duración', ['Más minutos', 'Exigencia']), ('Descanso', ['Menos pausas', 'Recuperación'])], 'El cansancio persistente requiere atención')
    elif n == 20:
        duraciones(hoja, 'Tacna · intervalo entre dos talleres', [(8, 'Orden'), (12, 'Traslado'), (5, 'Margen')], ['16:20', '16:28', '16:40', '16:45'], 'El margen calculado no garantiza la recuperación')
    elif n == 21:
        linea(hoja, 'Cuando el puntaje genera presión', [('Regla', 'Restar puntos por faltar'), ('Señal', 'Culpa por necesitar descanso'), ('Revisión', 'Permitir pausas y pedir apoyo')], 'Cuidarse también es una decisión de equipo')
    elif n == 22:
        tarjetas(hoja, 'Mareo durante el juego · decisión inmediata', [('🛑', 'Detener', 'Interrumpir la actividad'), ('🗣️', 'Comunicar', 'Avisar al adulto responsable'), ('🤝', 'Acompañar', 'Solicitar apoyo sin presionar')], 'Un punto pendiente puede esperar')
    elif n == 23:
        matriz(hoja, 'Leer una promesa sobre el cansancio', ['Lo observado', 'Lo que falta'], [('Anuncio', ['Parece alerta', 'Revisar promesa']), ('Descanso', ['Tiempo perdido', 'Recuperación'])], 'La sensación de alerta no repone el sueño')
    elif n == 24:
        tramos(hoja, 'Una vitrina de cuarenta comentarios', [('Publicados', 6), ('Fuera del anuncio', 34)], 'La selección comercial impide generalizar')
    elif n == 25:
        tarjetas(hoja, 'Una oferta de fuerza inmediata', [('📢', 'Promesa', 'La apariencia como supuesto aval'), ('🔍', 'Límite', 'La salud no se deduce al mirar'), ('🤝', 'Decisión', 'Rechazar y buscar orientación')], 'La presión deportiva no justifica el riesgo')
    elif n == 26:
        linea(hoja, 'Loreto · una respuesta acompañada', [('Rechazo', 'Decir que no con claridad'), ('Distancia', 'Retirarse de la presión'), ('Apoyo', 'Acudir a un adulto de confianza')], 'La lealtad al equipo respeta la decisión')
    elif n == 27:
        tramos(hoja, 'Puno · treinta respuestas a un caso ficticio', [('Rechazo y orientación', 21), ('Falta algún criterio', 9)], 'El 70 % reconoce ambas decisiones')
    elif n == 28:
        comparar(hoja, 'Percepción de esfuerzo en dos personajes', [('Caso A', 5, '5 · moderada'), ('Caso B', 8, '8 · vigorosa')], 10, 'Son referencias para adaptar, no metas de esfuerzo')
    elif n == 29:
        fichas(hoja, 'Ucayali · elegir qué dato observar', [('Coordinación', 'Orientar la bola', 'Dirección'), ('Fuerza', 'Generar tensión', 'Acción muscular'), ('Resistencia', 'Sostener la tarea', 'Continuidad')], 'Los aciertos de dirección miden una parte')
    elif n == 30:
        matriz(hoja, 'Piura · revisión del plan de mediodía', ['Dato', 'Decisión'], [('Patio', ['Sin sombra', 'Cambiar plan']), ('Brisa', ['Sensación fresca', 'Consultar UV']), ('Sala', ['Otra opción', 'Verificar uso'])], 'El viento no informa la radiación ultravioleta')
    elif n == 31:
        linea(hoja, 'Turnos flexibles durante una práctica', [('Cada 3 min', 'Se anuncia el cambio'), ('Pausa', 'Respetar la recuperación'), ('Revisión', 'Descansar o adaptar el rol')], 'El aviso del reloj no obliga a retomar la tarea')
    elif n == 32:
        linea(hoja, 'Activación para interpretar señales', [('Preparar', 'Reconocer el espacio disponible'), ('General', 'Elegir movimientos suaves'), ('Específica', 'Orientarse según las señales')], 'Preparar el gesto antes de aumentar la demanda')
    elif n == 33:
        lapso(hoja)
    elif n == 34:
        matriz(hoja, 'Una decisión de dirección sobre la mesa', ['Versión inicial', 'Adaptación'], [('Espera', ['Brazo extendido', 'Brazo apoyado']), ('Meta', ['Decidir la zona', 'Decidir la zona'])], 'Se mantiene la decisión y se reduce la carga')
    elif n == 35:
        alcance(hoja)
    elif n == 36:
        duraciones(hoja, 'Cierre flexible · ejemplo de cinco minutos', [(2, 'Bajar demanda'), (2, 'Relajación'), (1, 'Consulta')], ['0', '2', '4', '5'], 'Ante malestar se detiene la tarea y se avisa')
    elif n == 37:
        tarjetas(hoja, 'Ilo · salud bucal y privacidad', [('📋', 'Situación', 'Caso inventado para analizar'), ('💬', 'Explicación', 'Cómo cuidar la higiene bucal'), ('🔒', 'Privacidad', 'Sin imágenes personales')], 'La respuesta explica un hábito de cuidado')
    elif n == 38:
        duraciones(hoja, 'Callao · aseo y preparación del espacio', [(8, 'Turno 1'), (3, 'Ajuste'), (8, 'Turno 2')], ['0', '8', '11', '19'], 'El horario protege los dos turnos de privacidad')
    elif n == 39:
        comparar(hoja, 'Disponibilidad en una sede ficticia', [('Lavamanos', 8, '8 instalados'), ('Con agua', 6, '6 de 8'), ('Agua y jabón', 5, '5 de 8')], 8, 'Cinco puntos reúnen las dos condiciones')
    elif n == 40:
        matriz(hoja, 'Avisos de agua segura por ubicación', ['Patio', 'Sala'], [('8:00', ['Habilitado', 'Habilitada']), ('9:20', ['Interrupción', 'Sin cambio']), ('9:40', ['Pendiente', 'Confirmada'])], 'A las 9:45 se comunica la ubicación vigente')
    elif n == 41:
        comparar(hoja, 'Pucallpa · sala apta para doce personas', [('Turno 1', 10, '10 de 12'), ('Turno 2', 10, '10 de 12')], 12, 'El total incluye a las personas adultas presentes')
    elif n == 42:
        barras(hoja, 'Minam · papel y cartones en la sede central', [('Abril', 189), ('Mayo', 120), ('Junio', 145)], 'Magdalena del Mar · segundo trimestre de 2026', ' kg', 200)
    elif n == 43:
        pasillo(hoja)
    elif n == 44:
        tramos(hoja, 'Sullana · llegada simultánea de 32 personas', [('Sala', 18), ('Espera protegida', 10), ('Sin lugar', 4)], 'Se requieren horarios de llegada separados')
    elif n == 45:
        matriz(hoja, 'Huaral · estado de los refrigerios', ['Conservación', 'Entrega'], [('Sol', ['Sin confirmar', 'En pausa']), ('Río', ['Confirmada', 'Con supervisión'])], 'Una demora exige revisar la información')
    elif n == 46:
        titulo(hoja, 'Huancavelica · árbol de un problema local')
        for i, (rol, dato, color) in enumerate([('Efecto posible', 'Menos ocasiones de compartir', morado), ('Problema local', 'Solo se ocupan 6 de 24 cupos', azul), ('Causa por probar', 'Cruce con la movilidad escolar', verde)]):
            y = 63 + i * 64
            hoja.box(256, y, 424, 44, color, 9)
            hoja.text(146, y + 29, rol, 21, color, w=204)
            hoja.text(468, y + 29, dato, 21, blanco, w=410)
            if i > 0:
                hoja.arrow(468, y, 468, y - 17, tinta, 3)
        hoja.cap('La ocupación no demuestra desinterés')
    elif n == 47:
        matriz(hoja, 'La Libertad · espacios del ejemplo', ['Uso escolar', 'Propuesta'], [('Parque', ['Pendiente', 'Consultar']), ('Sala', ['Habilitada', 'Gestos en silla']), ('Patio', ['Autorizado', 'Ronda de gestos'])], 'Una misma finalidad en lugares distintos')
    elif n == 48:
        fichas(hoja, 'El propósito cambia las reglas', [('Recreativo', 'Disfrutar', 'Sin marcador'), ('Formativo', 'Aprender', 'Comentarios'), ('Competitivo', 'Buscar vencer', 'Resultado')], 'La convocatoria explica qué se valora')
    elif n == 49:
        duraciones(hoja, 'Pasco · ejemplo de activación inclusiva', [(2, 'Opciones'), (6, 'Tareas y pausas'), (2, 'Cierre')], ['0', '2', '8', '10'], 'La orientación combina tarjetas y voz')
    elif n == 50:
        matriz(hoja, 'Cajamarca · ejemplo de responsabilidades', ['Función', 'Acción'], [('Dirección', ['Autorizar', 'Confirmar sede']), ('Docente', ['Supervisar', 'Adaptar tarea']), ('Estudiantes', ['Apoyar', 'Orientar visitas'])], 'Una estación sin supervisión queda en pausa')
    elif n == 51:
        matriz(hoja, 'Arequipa · corregir un aviso reenviado', ['Sede', 'Hora'], [('Audio anterior', ['Patio', '9:00']), ('Mural', ['Salón 2', '10:00']), ('Confirmación', ['Salón 2', '10:00'])], 'El mensaje vigente debe llegar por ambas vías')
    elif n == 52:
        duraciones(hoja, 'Pucallpa · dos talleres en la misma sala', [(25, 'Taller 1'), (10, 'Cambio'), (25, 'Taller 2')], ['15:00', '15:25', '15:35', '16:00'], 'La sala se prepara entre grupos sucesivos')
    elif n == 53:
        tramos(hoja, 'Campaña simulada · 60 personas distintas', [('Solo martes', 25), ('Ambos días', 17), ('Solo jueves', 18)], 'Las 17 personas que repiten suman 34 de 77 visitas')
    elif n == 54:
        matriz(hoja, 'Dos condiciones de una feria saludable', ['Ensayo 1', 'Ensayo 2', 'Cambio'], [('Alternativas', ['6/8 · 75 %', '9/10 · 90 %', 'Sube 15 pp']), ('Lavado', ['8/8 · 100 %', '8/10 · 80 %', 'Baja 20 pp'])], 'El cambio se expresa en puntos porcentuales (pp)')
    else:
        raise ValueError(clave)
    return hoja.out()
