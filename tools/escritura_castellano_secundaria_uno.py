"""Modelos de edición y comparación de textos breves en castellano."""
from tecnologia_quinto import SVG,blanco,tinta,gris,azul,verde,violeta,cielo,lila,menta,tabla,texto
fondos=(cielo,lila,menta)
colores=('#245385','#61388e','#075c4c')

def muestra(d,partes):
    for i,(rotulo,contenido)in enumerate(partes):
        y=57+75*i
        d.box(34,y-32,652,64,fondos[i],10)
        d.box(42,y-24,164,48,colores[i],9)
        texto(d,124,y+7,rotulo,144,blanco,21)
        d.lines(447,y,contenido,441,58,24,tinta,True,2)

def tarjetas(d,partes):
    for i,(rotulo,contenido)in enumerate(partes[:2]):
        x=194+332*i
        d.box(x-153,24,306,137,fondos[i],13)
        texto(d,x,54,rotulo,281,colores[i],22)
        d.lines(x,105,contenido,275,92,23,tinta,True,3)
        d.arrow(x,160,x,181,gris,3)
    d.box(37,185,646,58,menta,10)
    rotulo,contenido=partes[2]
    texto(d,126,220,rotulo,154,colores[2],22)
    d.lines(440,214,contenido,434,57,23,tinta,True,2)

def edicion(d,partes):
    for i,(rotulo,contenido)in enumerate(partes):
        x=137+223*i
        d.box(x-96,29,192,206,fondos[i],12)
        d.dot(x,58,20,colores[i])
        texto(d,x,65,i+1,30,blanco,21)
        texto(d,x,110,rotulo,169,colores[i],23)
        d.lines(x,171,contenido,168,109,21,tinta,True,5)
        if i<2:d.arrow(x+99,131,x+124,131,gris,3)

def escribir7(codigo):
    numero=int(codigo)
    titulo,partes,modo=esquemas[numero]
    d=SVG(numero%5)
    d.box(18,12,684,239,blanco,18)
    {'muestra':muestra,'tarjetas':tarjetas,'edicion':edicion}[modo](d,partes)
    d.cap(titulo,tinta)
    return d.out()
esquemas = {1: ('El trato cambia y la propuesta se conserva',
     [['Compañero', '¿Te parece bien el viernes?'],
      ['Profesora', '¿Le parece bien el viernes?'],
      ['Propósito', 'Proponer un cambio y esperar respuesta.']],
     'tarjetas'),
 2: ('Un mensaje puede contener dos voces',
     [['Borrador', 'Decidimos usar dibujos.'],
      ['Comprobar', 'Solo la delegada propone el diseño.'],
      ['Revisión', 'Por mi parte, sugiero usar dibujos.']],
     'muestra'),
 3: ('Una respuesta útil para organizar turnos',
     [['Agradecer', 'Gracias por invitarnos.'], ['Precisar', 'El lunes no podremos.'], ['Proponer', '¿Queda turno el jueves?']],
     'edicion'),
 4: ('Un agradecimiento explica lo que cambió',
     [['Borrador', 'Gracias por todo.'],
      ['Detalle', 'La guía explicó el código de colores.'],
      ['Revisión', 'Con esa clave encontramos los cuentos.']],
     'muestra'),
 5: ('La rectificación separa el dato anterior y el nuevo',
     [['Donde dice', 'Sala 4'], ['Debe decir', 'Sala 6'], ['Se mantiene', 'Inicio a las diez de la mañana.']],
     'tarjetas'),
 6: ('Cada material necesita una respuesta clara',
     [['Borrador', 'Sí, todavía no.'], ['Confirmado', 'Ya tenemos la cartulina.'], ['Pendiente', 'El martes confirmaremos lo de los plumones.']],
     'muestra'),
 7: ('Un lugar fijo y una hoja que circula',
     [['En el módulo', 'Recojan aquí sus entradas.'],
      ['En la agenda', 'Recojan sus entradas en el módulo.'],
      ['Referencia', 'Al costado de la biblioteca.']],
     'tarjetas'),
 8: ('Contar las fechas incluye ambos extremos',
     [['Borrador', 'Dos días, del 20 al 22.'], ['Comprobación', '20, 21 y 22 de febrero.'], ['Revisión', 'Tres días de festival anunciados.']],
     'muestra'),
 9: ('Una expresión para cada extremo del plazo',
     [['Inicio', 'Lunes a las nueve'], ['Recepción', 'Se reciben fichas.'], ['Límite', 'Miércoles a las dos de la tarde']],
     'edicion'),
 10: ('El mismo préstamo contado por dos personas',
      [['Carmen', 'Le presté un cuento a Óscar.'], ['Óscar', 'Carmen me prestó un cuento.'], ['Regreso', 'Óscar le devuelve el cuento a Carmen.']],
      'tarjetas'),
 11: ('El verbo depende del punto de referencia',
      [['Quien escribe', 'Estoy en el aula.'], ['Hacia aquí', 'Traigan los pinceles al aula.'], ['A otro lugar', 'Lleven los carteles al patio.']],
      'muestra'),
 12: ('El contexto decide qué significa «cancha»',
      [['Deporte', 'La cancha de vóley está libre.'],
       ['Merienda', 'La cancha es de maíz tostado.'],
       ['Experiencia', 'Tiene cancha para narrar partidos.']],
      'tarjetas'),
 13: ('La coma ocupa el lugar de una acción repetida',
      [['Borrador', 'Rosa dibuja muros y José dibuja terrazas.'],
       ['Revisión', 'Rosa dibuja muros y José, terrazas.'],
       ['Prueba', 'José dibuja terrazas.']],
      'muestra'),
 14: ('Un demostrativo puede necesitar un nombre',
      [['Objetos', 'Jarras con flores'], ['Duda', '¿A qué alude «estas»?'], ['Precisión', 'Estas flores tienen varios pétalos.']],
      'edicion'),
 15: ('«Donde» conecta un lugar con una idea',
      [['Borrador', 'Esta es la sala. En la sala hay mapas.'],
       ['Enlace', '«Donde» recupera «en la sala».'],
       ['Revisión', 'Esta es la sala donde hay mapas.']],
      'muestra'),
 16: ('Dos participantes y una propuesta por persona',
      [['Asistencia', 'Ambas delegadas asistieron.'],
       ['Distribución', 'Presentaron sendas propuestas.'],
       ['Reformulación', 'Cada una presentó una propuesta.']],
      'tarjetas'),
 17: ('Las parejas se reconocen en el mismo orden',
      [['Temas', 'Cacao y pesca.'], ['Lugares', 'Yanesha y Pacaya Samiria.'], ['Verificación', 'Cacao con Yanesha. Pesca con Pacaya Samiria.']],
      'muestra'),
 18: ('Un nombre permite seguir toda la serie',
      [['La primera', 'Entregar el mapa'], ['La segunda', 'Leer un cuento'], ['La última', 'Comentar la lectura']],
      'edicion'),
 19: ('Dos acciones pueden compartir parte del tiempo',
      [['Grupo A', 'Ordena de nueve a diez.'],
       ['Grupo B', 'Ensaya de nueve y media a diez y media.'],
       ['Coincidencia', 'De nueve y media a diez.']],
      'tarjetas'),
 20: ('La primera acción nombrada puede ocurrir al final',
      [['Consigna', 'Antes de unir las hojas, revisa el orden.'], ['Paso 1', 'Revisar el orden.'], ['Paso 2', 'Unir las hojas.']],
      'muestra'),
 21: ('La condición permite decidir entre dos opciones',
      [['Con permiso', 'Usaremos el patio.'], ['Sin confirmar', 'Trabajaremos en el aula.'], ['Momento', 'Revisar la confirmación al mediodía.']],
      'tarjetas'),
 22: ('El propósito aclara quién hará la tarea',
      [['Misma persona', 'Copio para revisar mis turnos.'],
       ['Otro grupo', 'Copio para que revisen sus turnos.'],
       ['Precisión', 'Nombra al grupo si puede haber dudas.']],
      'tarjetas'),
 23: ('Una palabra corrige y dos plantean una condición',
      [['Borrador', 'No será hoy, si no mañana.'], ['Corrección', 'No será hoy, sino mañana.'], ['Condición', 'Si no llueve, iremos al patio.']],
      'muestra'),
 24: ('Aclarar una idea y dar un ejemplo',
      [['Idea', 'Reducir los residuos.'], ['Aclaración', 'Es decir, producir menos desechos.'], ['Ejemplo', 'Imprimir solo las hojas necesarias.']],
      'muestra'),
 25: ('Dos maneras de escribir el mismo inventario',
      [['Con anuncio', 'Usamos dos útiles: regla y lápiz.'],
       ['Sin anuncio', 'Usamos regla y lápiz.'],
       ['Revisión', 'La lista mantiene ambos elementos.']],
      'tarjetas'),
 26: ('Una referencia breve conserva la tilde y el punto',
      [['Borrador', 'Está en la pag17.'], ['Palabra', 'Está en la página 17.'], ['Abreviatura', 'Está en la pág. 17.']],
      'muestra'),
 27: ('Tres grafías y tres funciones en una nota',
      [['Acción', 'Ha traído los cuentos.'], ['Destino', 'A la sala de lectura.'], ['Reacción', '¡Ah! Ya los veo.']],
      'edicion'),
 28: ('El verbo permanece en el anuncio principal',
      [['Borrador', 'Tarma (Junín presentará) un taller.'],
       ['Precisión', 'Solo se aclara la región.'],
       ['Revisión', 'Tarma (Junín) presentará un taller.']],
      'muestra'),
 29: ('La hora de una cita y la duración de una tarea',
      [['Momento', 'Nos vemos al mediodía.'], ['Duración', 'Ensayamos medio día.'], ['Para precisar', 'Indicar el inicio y el final.']],
      'tarjetas'),
 30: ('Dos pruebas para revisar un anuncio',
      [['Mirar', 'Vamos a ver los dibujos.'], ['Anunciar', 'Va a haber una charla.'], ['Versión breve', 'Habrá una charla.']],
      'muestra'),
 31: ('Una imagen y una noticia aportan datos distintos',
      [['Imagen', 'Se ven pingüinos entre rocas.'],
       ['Noticia', 'Se anunció un censo nacional.'],
       ['Límite', 'La foto no da el resultado del censo.']],
      'tarjetas'),
 32: ('Dos destinatarios explican el cambio de mensaje',
      [['Especialistas', 'Rehabilitaron y liberaron a Chaska.'],
       ['Visitantes', 'Mantengan una distancia prudente.'],
       ['Clave', 'Distinguir quién actúa en cada texto.']],
      'tarjetas'),
 33: ('Una propuesta distingue fuentes y opiniones',
      [['Opción digital', 'Consultar textos disponibles.'],
       ['Mediación', 'Conversar sobre una lectura.'],
       ['Propuesta', 'Combinar consulta y conversación.']],
      'tarjetas'),
 34: ('Una actividad local no representa toda la lista',
      [['Borrador', 'Todas las escuelas filmaron cortos.'],
       ['Programa', 'Participaron cinco instituciones.'],
       ['Caso', 'Se documenta un ejemplo en Chaclacayo.']],
      'muestra'),
 35: ('Una revisión se guía por preguntas del público',
      [['Tarjeta A', 'Aporta el nombre del programa.'],
       ['Tarjeta B', 'Aporta la fecha y la hora.'],
       ['Falta', 'Explicar cómo se organiza el ingreso.']],
      'tarjetas'),
 36: ('Dos lectores y un mismo punto de encuentro',
      [['Datos', 'Nueve de la mañana, entrada del patio.'],
       ['Informe', 'Primero B recibirá al grupo.'],
       ['Guía', 'Esperen en la entrada del patio.']],
      'edicion')}
