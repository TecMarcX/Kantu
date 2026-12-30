"""Mapas de deliberación y propuestas colectivas de primero de secundaria."""
from tecnologia_quinto import SVG,blanco,tinta,gris,azul,verde,violeta,cielo,arena,lila,menta,tabla,texto
colores=[azul,verde,violeta,'#904608']
fondos=[cielo,menta,lila,arena]

def ruta(d,campos):
    for i,(titulo,dato,detalle) in enumerate(campos):
        x=141+219*i
        d.box(x-95,59,190,170,fondos[i],16)
        d.dot(x,56,22,colores[i])
        texto(d,x,63,i+1,38,blanco,21)
        texto(d,x,112,titulo,172,colores[i],22)
        texto(d,x,159,dato,174,tinta,26)
        texto(d,x,201,detalle,175,gris,20)
        if i<2:d.arrow(x+97,147,x+119,147,gris,3)

def barras(d,campos):
    titulo,*filas=campos
    texto(d,360,50,titulo[0],624,tinta,23)
    mayor=max(int(v)for _,v in filas)
    alto=161/len(filas)
    for i,(nombre,valor) in enumerate(filas):
        y=68+(i+.5)*alto
        texto(d,143,y+7,nombre,201,tinta,21)
        d.box(264,y-15,303,30,'#f0f3f8',4)
        d.box(264,y-15,303*int(valor)/mayor,30,colores[i],4)
        texto(d,623,y+7,valor,91,colores[i],23)

def encuentro(d,campos):
    for i,(titulo,detalle) in enumerate(campos[:2]):
        x=193+i*334
        d.box(x-149,32,298,83,fondos[i],14)
        texto(d,x,67,titulo,269,colores[i],23)
        texto(d,x,99,detalle,273,tinta,20)
        d.arrow(x,119,x+(-1)**i*61,153,gris,3)
    titulo,detalle=campos[2]
    d.box(90,158,540,76,lila,12)
    texto(d,360,190,titulo,508,violeta,23)
    texto(d,360,219,detalle,511,tinta,21)

def contraste(d,campos):
    for i,(titulo,dato,detalle) in enumerate(campos):
        x=196+328*i
        d.box(x-150,36,300,193,fondos[i],15)
        d.box(x-132,50,264,46,colores[i],10)
        texto(d,x,81,titulo,241,blanco,23)
        texto(d,x,147,dato,268,tinta,25)
        texto(d,x,198,detalle,267,gris,21)

def part7(codigo):
    numero=int(codigo)
    clase,campos,pie=esquemas[numero]
    d=SVG(numero%5)
    d.box(18,12,684,243,blanco,18)
    if clase=='cuadro':
        alto=min(53,211/len(campos))
        tabla(d,campos,642,39,alto,134-len(campos)*alto/2)
    elif clase=='ruta':ruta(d,campos)
    elif clase=='barras':barras(d,campos)
    elif clase=='encuentro':encuentro(d,campos)
    elif clase=='contraste':contraste(d,campos)
    elif clase=='cruce':
        d.oval(280,130,164,101,cielo)
        d.oval(440,130,164,101,menta)
        d.path('M360 41 A164 101 0 0 0 360 219 A164 101 0 0 0 360 41 Z',lila,lila,1)
        for x,titulo,cantidad,color in [(203,'Solo al 1.º',14,azul),(360,'A ambos',8,violeta),(518,'Solo al 2.º',10,verde)]:
            texto(d,x,111,titulo,129,tinta,22)
            texto(d,x,159,cantidad,108,color,38)
    else:raise ValueError('Tipo de esquema escolar desconocido')
    d.cap(pie,tinta)
    return d.out()

esquemas = {1: ['ruta',
     [['Movilidad', '14:30', 'Última salida'], ['Intervalo', '30 min', 'Sin transporte'], ['Sala', '15:00', 'Recién abre']],
     '¿Qué turno haría compatible la salida y la lectura?'],
 2: ['ruta',
     [['Ubicación', 'Distancia', '¿Quedan lejos?'], ['Capacidad', 'Llenado', '¿Se saturan?'], ['Hábitos', 'Consulta', '¿Qué dificulta su uso?']],
     'Una observación permite estudiar tres explicaciones'],
 3: ['cuadro',
     [['Actor', 'Aporte', 'Pregunta'],
      ['Familias', 'Acceso', '¿Qué hora sirve?'],
      ['Biblioteca', 'Disponibilidad', '¿Hay espacio?'],
      ['Dirección', 'Autorización', '¿Es viable?']],
     'La autorización y la experiencia aportan datos diferentes'],
 4: ['cuadro',
     [['Pedido', 'Apoyos', 'Plazo'], ['Acceso a la muestra', '4', 'Mañana'], ['Color del mural', '30', 'Próximo mes']],
     'El plazo y el derecho afectado orientan la prioridad'],
 5: ['cuadro',
     [['Registro', 'Recreo 1', 'Recreo 2'], ['Asistentes', '60', '60'], ['Puntos disponibles', '3', '2'], ['Espera media', '2 min', '4 min']],
     'Con la misma asistencia, cambian la oferta y la espera'],
 6: ['barras',
     [['Destino de 18 propuestas estudiantiles'], ['Confirmadas', '6'], ['En consulta', '7'], ['Para otra fecha', '5']],
     'La respuesta debe explicar el destino de todas las ideas'],
 7: ['contraste',
     [['La nota informa', 'Una jornada de lectura', 'Cerca de 850 escolares'], ['Faltaría evaluar', 'El aprendizaje', 'Cambios en la comprensión']],
     'El alcance de una actividad y sus resultados se miden aparte'],
 8: ['barras',
     [['Motivos conocidos entre doce ausencias'], ['Transporte', '2'], ['Sin información', '10']],
     'La voz de dos participantes orienta una pregunta al grupo'],
 9: ['cuadro',
     [['Grupo', 'Cantidad', 'Referencia'],
      ['Convocados', '30', 'Sección completa'],
      ['Respondieron', '20', 'Formulario'],
      ['A favor', '16', '20 respuestas']],
     'El 80 % corresponde a quienes respondieron'],
 10: ['ruta',
      [['Nota escolar', '80', 'Toma el registro'], ['Radio', '80', 'Cita la nota'], ['Cartel', '80', 'Resume la radio']],
      'Tres publicaciones remiten al mismo conteo de entrada'],
 11: ['barras',
      [['Participantes de la simulación nacional'], ['Total nacional', '960'], ['Sede central', '280'], ['Demás sedes', '680']],
      'La sede central ya está incluida en el total nacional'],
 12: ['ruta',
      [['Anuncio', 'Previsión', '¿Qué se hará?'], ['Entrega', 'Registro', '¿Qué llegó?'], ['Valoración', 'Criterios', '¿Alcanzó para todos?']],
      'Un anuncio describe lo previsto en la fecha de publicación'],
 13: ['encuentro',
      [['Horario de la exposición', 'Atiende de 9:00 a 11:00'],
       ['Turno de la tarde', 'Ingresa a las 13:00'],
       ['Prueba de una semana', 'Abrir por la tarde y registrar visitas']],
      'Dos registros explican por qué se propone otra franja'],
 14: ['contraste',
      [['Participaron', '60 de 240', '25 % de la matrícula'], ['Prefieren mesas', '45 de 60', '75 % de respuestas']],
      'Cada porcentaje responde una pregunta distinta'],
 15: ['encuentro',
      [['Aporte inicial', 'Audio breve para convocar'],
       ['Observación', 'Consultar los datos por escrito'],
       ['Revisión conjunta', 'Misma fecha, hora y lugar en ambos medios']],
      'Una objeción puede fortalecer la propuesta inicial'],
 16: ['ruta',
      [['Apoyo', '24 de 32', 'Interés artístico'], ['Condición', 'Compra', 'Barrera económica'], ['Ajuste', 'Préstamo', 'Acceso para todos']],
      'Se conserva la actividad y se retira la barrera de pago'],
 17: ['barras',
      [['Distribución propuesta para una sesión de 40 minutos'], ['Leer en voz alta', '12'], ['Lectura personal', '18'], ['Comentarios', '10']],
      'La suma es viable y todavía falta consultar al grupo'],
 18: ['cuadro',
      [['Estado', 'Contenido', 'Seguimiento'],
       ['Acordado', 'Dos talleres', 'Consta en acta'],
       ['Pendiente', 'Ambientes', 'Consulta el jueves'],
       ['Encargo', 'Informe', 'Comité el viernes']],
      'La programación queda abierta hasta verificar los espacios'],
 19: ['cuadro',
      [['Parte de la directiva', 'Cargos'], ['Alcaldía', '1'], ['Tenencia de alcaldía', '1'], ['Regidurías', '3']],
      'Cinco cargos según el manual de la ONPE de 2026'],
 20: ['ruta',
      [['Cuatro mesas', '12 cargos', 'Tres por mesa'], ['Documentos', '4 actas', 'Una por mesa'], ['Comité', '1 resultado', 'Toda la escuela']],
      'Las mesas registran y el comité consolida'],
 21: ['contraste',
      [['Padrón electoral', 'Electorado', '¿Quiénes pueden votar?'], ['Listas inscritas', 'Candidaturas', '¿Quiénes se presentan?']],
      'La habilitación requiere revisar el reglamento aplicable'],
 22: ['cuadro',
      [['Objetivo', 'Tareas', 'Acciones'],
       ['Acceso a lectura', '2', '1'],
       ['Avisos accesibles', '2', '1'],
       ['Otros tres fines', '3', '3'],
       ['Total', '7', '5']],
      'Siete tareas se organizan en cinco acciones generales'],
 23: ['cuadro',
      [['Lista', 'Ronda 1', 'Ronda 2'], ['A', '4 minutos', '4 minutos'], ['B', '4 minutos', '4 minutos'], ['C', '4 minutos', '4 minutos']],
      'Cada lista dispone de ocho minutos entre ambas rondas'],
 24: ['barras',
      [['Actividades previstas y espacios en el calendario'], ['Plan de trabajo', '6'], ['Fechas utilizables', '5'], ['Fechas por resolver', '1']],
      'La directiva necesita coordinar un ajuste antes de anunciarlo'],
 25: ['barras',
      [['Distribución propuesta de los 36 turnos'], ['Base común', '24'], ['Apoyo adicional', '12']],
      'Dos turnos extra para cada una de seis solicitudes'],
 26: ['contraste',
      [['Informe para el colegio', '30 recibidos y 26 entregados', 'Cuatro disponibles'],
       ['Revisión reservada', 'Documentos de respaldo', 'Personal autorizado']],
      'La rendición pública protege los datos personales'],
 27: ['cuadro',
      [['Tarea', 'Medio inicial', 'Otra posibilidad'],
       ['Reconocer', 'Imagen', 'Modelo táctil'],
       ['Comprender', 'Explicación oral', 'Texto accesible'],
       ['Responder', 'Escritura', 'Tablero de símbolos']],
      'Se conserva la tarea y se amplían las formas de participar'],
 28: ['contraste',
      [['El croquis ayuda con', 'Hora y lugar', 'Cuándo y dónde llegar'],
       ['Aún se debe comunicar', 'Propósito y consultas', 'Para qué y cómo participar']],
      'Revisar todos los datos en cada versión de la convocatoria'],
 29: ['barras',
      [['Cupos de la jornada cultural simulada'], ['Capacidad total', '72'], ['Primera oportunidad', '60'], ['Cupos restantes', '12']],
      'La capacidad de cada estación también debe revisarse'],
 30: ['cuadro',
      [['Vía prevista', 'Necesarios', 'Disponibles'], ['Digital', '19', '19'], ['Impresos', '9', '6'], ['Total', '28', '25']],
      'La escuela debe completar tres juegos y verificar el acceso'],
 31: ['barras',
      [['Personas que ubican tres servicios entre veinte'], ['Inicio', '8'], ['Meta mínima', '16']],
      'Se busca un aumento de al menos ocho en el conteo'],
 32: ['cuadro',
      [['Opción', 'Costo y plazo', 'Sin conexión'], ['A', 'S/ 40 en 2 días', 'No'], ['B', 'S/ 54 en 4 días', 'Sí'], ['C', 'S/ 48 en 7 días', 'Sí']],
      'La opción B cumple las tres condiciones del ejemplo'],
 33: ['ruta',
      [['Confirmación', 'Martes', 'Al cerrar el día'], ['Diseño', 'Miércoles', 'Ambientes listos'], ['Prueba', 'Jueves', 'Revisar con docentes']],
      'La presentación del viernes depende de la revisión'],
 34: ['cruce', [], 'Dos talleres · 40 asistencias de 32 personas diferentes'],
 35: ['cuadro',
      [['Turno', 'Antes', 'Después'], ['Mañana', '9 de 20', '17 de 20'], ['Tarde', '12 de 20', '10 de 20'], ['Total', '21 de 40', '27 de 40']],
      'El aumento total de seis oculta una caída de dos en la tarde'],
 36: ['barras',
      [['Ubican los servicios entre 30 participantes'], ['Punto de partida', '15'], ['Resultado', '22'], ['Meta prevista', '24']],
      'El equipo avanzó en siete y quedó a dos de su meta']}
