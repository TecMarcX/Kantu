"""Decisiones de personajes para estudiar un proyecto de vida en primero de secundaria."""
from tecnologia_quinto import SVG,blanco,tinta,gris,azul,verde,violeta,cielo,lila,menta,tabla,texto
colores=(azul,verde,violeta)
fondos=(cielo,menta,lila)

def simbolo(d,nombre,x,y,color):
    d.dot(x,y,38,blanco)
    if nombre=='brujula':
        d.dot(x,y,28,blanco,color,3)
        d.path(f'M{x+17} {y-20} l-7 26 -26 14 7 -26Z',color)
        d.dot(x,y,4,blanco)
    elif nombre=='meta':
        for radio,tono in [(29,color),(23,blanco),(16,color),(10,blanco),(5,color)]:d.dot(x,y,radio,tono)
    elif nombre=='tiempo':
        d.dot(x,y,28,blanco,color,4)
        d.path(f'M{x} {y-20}v21l14 8','none',color,5)
    elif nombre=='mirar':
        d.dot(x-6,y-6,21,blanco,color,5)
        d.line(x+10,y+10,x+24,y+24,color,8)
        d.path(f'M{x-17} {y-6}l7 8 13 -15','none',color,4)
    elif nombre=='lista':
        d.box(x-21,y-26,42,52,blanco,4,color,3)
        for i in (-14,0,14):
            d.path(f'M{x-15} {y+i}l3 3 5 -7','none',color,3)
            d.line(x-1,y+i,x+14,y+i,color,3)
    elif nombre=='corazon':
        d.path(f'M{x} {y+24} C{x-58} {y-14} {x-16} {y-39} {x} {y-16} C{x+16} {y-39} {x+58} {y-14} {x} {y+24}Z',color)
    elif nombre=='brote':
        d.path(f'M{x} {y+24}v-37','none',color,4)
        d.path(f'M{x} {y-2}q-27 0 -27 -25q26 0 27 25 M{x} {y+10}q2 -30 28 -30q0 28 -28 30Z',color)
        d.line(x-15,y+23,x+15,y+23,color,3)
    elif nombre=='grupo':
        for dx,dy in ((-19,4),(19,4),(0,-6)):
            d.dot(x+dx,y-10+dy,9,color)
            d.path(f'M{x+dx-10} {y+16+dy} v-6 a10 10 0 0 1 20 0 v6Z',color,blanco,2)
    elif nombre=='dialogo':
        d.box(x-26,y-20,52,35,color,11)
        d.path(f'M{x-12} {y+12}v13l14 -13Z',color)
        for i in (-13,0,13):d.dot(x+i,y-2,3,blanco)
    elif nombre=='libro':
        for lado in (-1,1):
            d.path(f'M{x} {y-15}q{lado*12} -9 {lado*27} -4v39q{-lado*14} -6 {-lado*27} 1Z',color,blanco,2)
            for k in (-6,3):d.line(x+7*lado,y+k,x+20*lado,y+k-2,blanco,2)
    elif nombre=='casa':
        d.path(f'M{x-28} {y-3}l28 -23 28 23h-7v24h-42v-24Z',color)
        d.box(x-6,y+4,12,18,blanco,1)
    elif nombre=='vela':
        d.box(x-11,y-4,22,30,color,3)
        d.path(f'M{x} {y-30}q-19 21 0 24q17 -1 0 -24Z','#a44a12')
        for lado in (-1,1):d.line(x+15*lado,y-16,x+21*lado,y-21,color,3)
    elif nombre=='balanza':
        d.line(x,y-25,x,y+24,color,4)
        d.line(x-16,y+24,x+16,y+24,color,4)
        d.line(x-23,y-16,x+23,y-16,color,4)
        for lado in (-1,1):
            centro=x+lado*18
            d.path(f'M{centro} {y-16}l-10 21h20Z','none',color,2)
            d.path(f'M{centro-12} {y+5}a12 10 0 0 0 24 0Z',color)
    elif nombre=='puente':
        d.path(f'M{x-29} {y+2}Q{x} {y-36} {x+29} {y+2}M{x-29} {y+4}h58M{x-22} {y+4}v16M{x+22} {y+4}v16','none',color,4)
        for dx in (-12,0,12):d.line(x+dx,y-11,x+dx,y+4,color,3)
    elif nombre=='gota':
        d.path(f'M{x} {y-28}Q{x-39} {y+22} {x} {y+26}Q{x+39} {y+22} {x} {y-28}Z',color)
        d.path(f'M{x-11} {y+7}q0 6 7 8','none',blanco,4)
    elif nombre=='luz':
        d.dot(x,y-5,18,color)
        d.line(x-8,y+17,x+8,y+17,color,4)
        d.line(x-5,y+24,x+5,y+24,color,4)
        for lado in (-1,1):
            d.line(x+24*lado,y-5,x+29*lado,y-5,color,4)
            d.line(x+17*lado,y-21,x+21*lado,y-25,color,4)
    else:raise ValueError('Símbolo de proyecto desconocido')

def proyecto7(codigo):
    numero=int(codigo)
    titulo,partes,datos=esquemas[numero]
    d=SVG(numero%5)
    d.box(18,12,684,239,blanco,18)
    if datos:
        alto=min(57,211/len(datos))
        tabla(d,datos,644,38,alto,132-len(datos)*alto/2)
    else:
        for i,(rotulo,detalle,marca) in enumerate(partes):
            x=138+222*i
            d.box(x-96,30,192,204,fondos[i],13)
            simbolo(d,marca,x,81,colores[i])
            texto(d,x,148,rotulo,176,colores[i],24)
            d.lines(x,191,detalle,173,64,21,tinta,True,3)
            if i<2:d.arrow(x+99,132,x+123,132,gris,3)
    d.cap(titulo,tinta)
    return d.out()
esquemas = {1: ('Un horizonte admite diferentes caminos',
     [['Horizonte', 'Compartir la lectura', 'brujula'],
      ['Meta', 'Dos encuentros en quince días', 'meta'],
      ['Primer paso', 'Proponer dos cuentos', 'lista']],
     []),
 2: ('Una capacidad frente a dos necesidades',
     [['Observar', 'Distinguir lo pendiente', 'mirar'],
      ['Consultar', 'Revisar quién puede ayudar', 'dialogo'],
      ['Discernir', 'Elegir con razones', 'brujula']],
     [['Equipo', 'Tarea pendiente', 'Quién puede'], ['Panel', 'Confirmar dato', 'Docente'], ['Bienvenida', 'Explicar el plano', 'Claudia']]),
 3: ('Una habilidad puede crecer con la práctica',
     [['Capacidad', 'Escuchar propuestas', 'brote'],
      ['Ensayo', 'Resumir idea y motivo', 'tiempo'],
      ['Servicio', 'Representar otras voces', 'grupo']],
     []),
 4: ('Tres aportes para orientar a una visitante',
     [['Proponer', 'Mapa, guía y preguntas', 'dialogo'],
      ['Conectar', 'Usar las mismas referencias', 'puente'],
      ['Ensayar', 'Seguir la ruta completa', 'grupo']],
     []),
 5: ('Cumplir un hábito y valorar su utilidad',
     [['Propósito', 'Ayudar a explicar', 'meta'], ['Frecuencia', 'Una vez por semana', 'tiempo'], ['Revisión', '¿Hubo ejemplo propio?', 'mirar']],
     [['Práctica ficticia', 'Ocasiones'], ['Pregunta lista', '4 de 4'], ['Explicación propia', '3 de 4'], ['Solo «sí»', '1 de 4']]),
 6: ('Acompañar deja lugar a una elección',
     [['Escuchar', 'Preguntar por la duda', 'dialogo'],
      ['Informar', 'Explicar los límites', 'mirar'],
      ['Elegir', 'Comparar tareas seguras', 'brujula']],
     []),
 7: ('Tres pistas en una misma contemplación',
     [['Interioridad', '¿Qué da sentido a la vida?', 'mirar'],
      ['Oración', 'Gratitud dirigida a Dios', 'vela'],
      ['Cuidado', 'Pensar en quienes vendrán', 'grupo']],
     []),
 8: ('Una intención y dos formas de acompañar',
     [['Preocupación', 'Una ausencia prolongada', 'corazon'],
      ['Intercesión', 'La comunidad pide por otro', 'vela'],
      ['Apoyo escolar', 'Una lectura breve', 'libro']],
     []),
 9: ('Tres propósitos en una misma intervención',
     [['Gratitud', 'Reconocer un bien', 'corazon'],
      ['Petición', 'Expresar una necesidad', 'dialogo'],
      ['Alabanza', 'Reconocer quién es Dios', 'vela']],
     [['Forma', 'Foco en el relato'], ['Alabanza', 'Bondad de Dios'], ['Acción de gracias', 'Reconciliación'], ['Petición', 'Paciencia']]),
 10: ('Volver a una enseñanza tras una distracción',
      [['Enseñanza', 'Misericordia', 'libro'], ['Pregunta', '¿Cómo tratar un error?', 'mirar'], ['Respuesta', 'Corregir sin humillar', 'luz']],
      []),
 11: ('Una asamblea con tareas complementarias',
      [['Reunirse', 'Compartir una celebración', 'grupo'], ['Lectura', 'Proclamar y escuchar', 'libro'], ['Acceso', 'Facilitar apoyos', 'puente']],
      []),
 12: ('Un deseo común admite propuestas distintas',
      [['Intención', 'Trabajar por la paz', 'vela'],
       ['Diferencia', 'Dos usos del patio', 'dialogo'],
       ['Acuerdo', 'Comparar alternativas', 'puente']],
      [['Acta', 'Lo que se conoce'], ['Fin compartido', 'Recreo tranquilo'], ['Medio', 'En discusión'], ['Próximo paso', 'Comparar planos']]),
 13: ('El acuerdo visto desde ambos lados',
      [['Presión', 'Todos quieren entrar', 'grupo'],
       ['Conciencia', '¿De quién es el turno?', 'balanza'],
       ['Alternativa', 'Proponer un intercambio', 'dialogo']],
      []),
 14: ('Una misma intención permite cambiar de medio',
      [['Acción', 'Confirmar por otro', 'lista'],
       ['Intención', 'Evitar una oportunidad perdida', 'meta'],
       ['Circunstancia', 'El plazo termina hoy', 'mirar']],
      [['Pregunta', 'Caso inicial'],
       ['¿Qué elige hacer?', 'Confirmar por otro'],
       ['¿Para qué?', 'Conservar el cupo'],
       ['¿En qué condición?', 'El plazo vence hoy']]),
 15: ('Una prueba a tiempo orienta la decisión',
      [['Muestra', 'Preparar dos carteles', 'mirar'],
       ['Contraste', 'Probar su lectura', 'balanza'],
       ['Mejora', 'Corregir antes de repetir', 'lista']],
      [['Etapa', 'Minutos'], ['Preparar muestras', '4'], ['Probar señales', '6'], ['Completar carteles', '8'], ['Margen', '2']]),
 16: ('La firmeza puede incluir pedir compañía',
      [['Hecho', 'Falta reconocer al otro equipo', 'mirar'],
       ['Solicitud', 'Pedir una rectificación', 'dialogo'],
       ['Apoyo', 'Acudir al docente', 'puente']],
      []),
 17: ('La medida se decide según el propósito',
      [['Deseo', 'Añadir adornos', 'corazon'], ['Equilibrio', 'Reservar lo esencial', 'balanza'], ['Acuerdo', 'Guardar lo innecesario', 'grupo']],
      [['Destino', 'Hojas'], ['Disponibles', '18'], ['Reserva básica', '12'], ['Por decidir', '6']]),
 18: ('Ocho minutos pueden rendir distinto',
      [['Compromiso', 'Ocho minutos para jugar', 'balanza'],
       ['Acceso', 'Dos minutos de traslado', 'mirar'],
       ['Ajuste', 'Separar la transición', 'puente']],
      [['Equipo', 'Traslado', 'Práctica'], ['A', '2 min', '6 min'], ['B', '0 min', '8 min']]),
 19: ('La conversación puede retomarse con cuidado',
      [['Familia', 'Dos necesidades legítimas', 'casa'],
       ['Pausa', 'Atender la llamada prevista', 'tiempo'],
       ['Retorno', 'Recuperar la pregunta', 'dialogo']],
      []),
 20: ('Dos generaciones diseñan una nueva ruta',
      [['Memoria', 'Leer al aire libre', 'libro'],
       ['Conversación', '¿Qué debe conservarse?', 'dialogo'],
       ['Propuesta', 'Patio plano y con sombra', 'brote']],
      []),
 21: ('El trabajo de organizar también cuenta',
      [['Observar', 'Identificar la preparación', 'mirar'],
       ['Registrar', 'Sumar los tiempos', 'lista'],
       ['Acordar', 'Repartir la coordinación', 'balanza']],
      [['Persona', 'Organiza', 'Ordena'], ['Adulta A', '12 min', '8 min'], ['Adulta B', '0 min', '8 min']]),
 22: ('Una mesa compartida y una respuesta libre',
      [['Encuentro', 'La familia se reúne', 'casa'],
       ['Oración', 'Participación voluntaria', 'vela'],
       ['Acogida', 'Sin exigir explicaciones', 'dialogo']],
      []),
 23: ('Una práctica cercana y una tarea colectiva',
      [['Agua', 'Conservar la fuente', 'gota'], ['Hogar', 'Evitar uso innecesario', 'casa'], ['Comunidad', 'Coordinar la conservación', 'puente']],
      []),
 24: ('Reconocer el trabajo y evitar repeticiones',
      [['Gratitud', 'Valorar lo recibido', 'corazon'],
       ['Aportes', 'Dos listas de seis', 'grupo'],
       ['Coordinación', 'Ocho artículos distintos', 'lista']],
      [['Registro ficticio', 'Cantidad'], ['Entradas totales', '12'], ['Repeticiones', '4'], ['Artículos distintos', '8']]),
 25: ('Abrir la convocatoria antes de llenar cupos',
      [['Círculo actual', 'Siete plazas ocupadas', 'grupo'],
       ['Barrera', 'Queda una de ocho', 'puente'],
       ['Apertura', 'Aviso común a tiempo', 'brote']],
      []),
 26: ('Ayuda que permite conservar la iniciativa',
      [['Estudiantes', 'Proponer categorías', 'luz'], ['Dirección', 'Autorizar el espacio', 'puente'], ['Comisión', 'Probar y revisar', 'lista']],
      [['Decisión', 'Responsable'], ['Definir temas', 'Comisión'], ['Autorizar lugar', 'Dirección'], ['Revisar borrador', 'Ambas partes']]),
 27: ('Una revista reconoce tareas diferentes',
      [['Obra', 'Un relato ilustrado', 'libro'], ['Revisión', 'Identificar aportes', 'mirar'], ['Créditos', 'Asignar cada tarea', 'lista']],
      [['Seudónimo', 'Aporte'], ['Río', 'Texto'], ['Sol', 'Ilustraciones'], ['Nube', 'Revisión']]),
 28: ('Cuidar puede requerir un límite claro',
      [['Petición', 'Detener el apodo', 'dialogo'], ['Cuidado', 'Evitar otra ofensa', 'corazon'], ['Protección', 'Pedir apoyo adulto', 'puente']],
      []),
 29: ('El ahorro incluye las hojas de las señales',
      [['Proyecto', 'Orientar en la feria', 'brote'],
       ['Recuento', 'Cuatro señales y dieciséis copias', 'mirar'],
       ['Balance', 'Cuarenta hojas evitadas', 'lista']],
      [['Uso previsto', 'Hojas'], ['Plan inicial', '60'], ['Señales', '4'], ['Copias a pedido', '16'], ['Ahorro', '40']]),
 30: ('Un bien compartido requiere acceso posible',
      [['Recurso', 'Un rincón de lectura', 'libro'],
       ['Condición', 'Horarios compatibles', 'balanza'],
       ['Propósito', 'Acceso de ambas secciones', 'grupo']],
      [['Sección', 'Puede asistir', 'Propuesta'], ['A', 'Lun. y mié.', 'Lunes'], ['B', 'Mar. y jue.', 'Jueves']]),
 31: ('Leer una prioridad en un cambio de agenda',
      [['Medida', 'Postergar la asamblea', 'tiempo'],
       ['Razón', 'Disponer de tiempo', 'mirar'],
       ['Prioridad', 'Acompañar a comunidades', 'corazon']],
      []),
 32: ('Un hecho permite argumentar una interpretación',
      [['Hecho', 'Entrega de agua', 'mirar'], ['Actor', 'Prelatura y Cáritas', 'grupo'], ['Lectura ética', 'Cercanía solidaria', 'corazon']],
      []),
 33: ('Dos experiencias y una comparación cuidadosa',
      [['Acogida', 'Recibir a familias', 'casa'], ['Lectura', 'Facilitar expresión', 'libro'], ['Relación', 'Aportes complementarios', 'puente']],
      [['Registro', 'Qué respalda'],
       ['Arzobispado', 'Acogida a familias'],
       ['Biblioteca Nacional', 'Lectura y expresión'],
       ['Alianza entre ambas', 'Sin confirmar']]),
 34: ('Distinguir escasez de una asignación incorrecta',
      [['Diagnóstico', 'Quince tarjetas disponibles', 'mirar'],
       ['Respuesta', 'Mover cuatro de A a B', 'puente'],
       ['Prevención', 'Confirmar cada pedido', 'brote']],
      [['Equipo', 'Necesita', 'Recibe'], ['A', '6', '10'], ['B', '9', '5'], ['Total', '15', '15']]),
 35: ('Lo que se produce y el cambio que se busca',
      [['Meta', 'Orientar a quien llega', 'meta'], ['Producto', 'Guía con símbolos', 'lista'], ['Resultado', 'Tres aciertos más', 'mirar']],
      [['Ronda', 'Intentos', 'Aciertos'], ['Inicial', '8', '4'], ['Con ajuste', '8', '7']]),
 36: ('La evidencia puede cambiar el camino',
      [['Horizonte', 'Acoger a quien empieza', 'brujula'],
       ['Prueba', 'Dos preferencias de lectura', 'grupo'],
       ['Ajuste', 'Ofrecer ambas modalidades', 'mirar']],
      [])}
