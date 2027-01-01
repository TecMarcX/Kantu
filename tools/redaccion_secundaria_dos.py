"""Decisiones de estilo y revisión de textos de segundo de secundaria."""
from tecnologia_quinto import SVG,blanco,tinta,gris,cielo,lila,menta,texto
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

def redaccion8(codigo):
    numero=int(codigo)
    titulo,partes,modo=esquemas[numero]
    d=SVG(numero%5)
    d.box(18,12,684,239,blanco,18)
    {'muestra':muestra,'tarjetas':tarjetas,'edicion':edicion}[modo](d,partes)
    d.cap(titulo,tinta)
    return d.out()
esquemas = {1: ('Una cartela para la puerta de retablo', [['Título', 'Nacimiento'], ['Autoría', 'Claudio Jiménez'], ['Procedencia', 'Ayacucho']], 'muestra'),
 2: ('Un plazo inicial y una ampliación condicionada',
     [['Préstamo', 'Siete días'], ['Renovación', 'Otros siete días, una vez'], ['Condición', 'Que no exista una reserva']],
     'tarjetas'),
 3: ('Requisitos y criterio de un concurso escolar',
     [['Extensión', 'Hasta 100 palabras de cuerpo'], ['Soporte', 'Papel o archivo'], ['Calidad', 'Un desenlace justificado']],
     'edicion'),
 4: ('Una corrección con ubicación precisa',
     [['Localizar', 'Boletín 4, página 3, abril'], ['Donde dice', '63 préstamos'], ['Debe decir', '36 préstamos']],
     'muestra'),
 5: ('Una carta dirigida al consejo y abierta a lectores',
     [['Quién escribe', 'El club lector'], ['Qué propone', 'Dos lecturas en el patio'], ['Qué solicita', 'Confirmar espacio y condiciones']],
     'muestra'),
 6: ('Dos registros para un mismo aviso',
     [['Familias', 'Les comunicamos el cambio.'], ['Estudiante', 'Devuelve tu libro.'], ['Datos fijos', 'Viernes 14, nueve de la mañana, aula 2']],
     'tarjetas'),
 7: ('Tres decisiones para un pie de foto',
     [['Observo', 'Una taricaya sobre un tronco'],
      ['Consulto', 'La publicación explica la escena.'],
      ['Acredito', 'Fotografía de Gino Tuesta, Sernanp']],
     'muestra'),
 8: ('Cómo se redacta una entrada de glosario',
     [['Término', 'Confluencia'], ['Rasgo', 'Se unen dos corrientes de agua.'], ['Ejemplo', 'Manu y Alto Madre de Dios']],
     'muestra'),
 9: ('Del recuento a una afirmación delimitada',
     [['Grupo', '24 participantes'], ['Elección', '18 eligieron relatos'], ['Alcance', '75 % de ese taller']],
     'edicion'),
 10: ('Dos prendas descritas en la página 53',
      [['Cushma', 'Algodón bordado y retazos'], ['Traje femenino', 'Algodón bordado y retazos'], ['Detalle del traje', 'Blusa y falda envolvente']],
      'tarjetas'),
 11: ('Qué se observó y qué falta comprobar',
      [['Registro', 'Ocho lectores y tres lectores'], ['Hipótesis', 'La sombra podría influir.'], ['Dato pendiente', 'Cantidad de asientos']],
      'edicion'),
 12: ('Una postura del equipo del periódico',
      [['Tesis', 'Separar los turnos'], ['Razón', 'Se interrumpieron dos lecturas.'], ['Prueba', 'Ensayar el horario una semana']],
      'edicion'),
 13: ('Qué relación debe percibir quien lee',
      [['Coincidencia', 'Ocurre al mismo tiempo.'],
       ['Contraste', 'En cambio, el otro grupo pinta.'],
       ['Control', 'Verificar el horario y el propósito']],
      'tarjetas'),
 14: ('Dos aportes con el mismo nivel de importancia',
      [['Primer miembro', 'Tanto en el montaje'],
       ['Segundo miembro', 'como en la difusión'],
       ['Verificación', 'Participaron en ambas actividades.']],
      'muestra'),
 15: ('Dos reglas distintas para la misma feria',
      [['Entrega', 'Se aceptan ambos trabajos.'], ['Votación', 'Solo una categoría.'], ['Control', '¿Qué pasa si marco las dos?']],
      'tarjetas'),
 16: ('Recuperar una acción que se repite',
      [['Con verbo', 'La sala B recibió nueve grupos.'],
       ['Con elipsis', 'La sala A recibió doce grupos y la B, nueve.'],
       ['Control', 'La sala B también recibió grupos.']],
      'tarjetas'),
 17: ('La palabra siguiente decide la concordancia',
      [['Antecedente', 'Una sala'], ['Sustantivo', 'Los ventanales'], ['Enlace', 'Una sala cuyos ventanales dan al patio']],
      'edicion'),
 18: ('Una lista que cumple lo anunciado',
      [['Anuncio', 'Tres acciones'], ['Comprobación', 'Contar cambios distintos'], ['Edición', 'Usar verbos paralelos']],
      'tarjetas'),
 19: ('El número de los objetos cambia el verbo',
      [['Un ejemplar', 'Se recibe un libro.'], ['Varios ejemplares', 'Se reciben libros.'], ['Prueba', 'Los libros se reciben en la entrada.']],
      'tarjetas'),
 20: ('Dos construcciones con la palabra «se»',
      [['Personas', 'Se orienta a los visitantes.'], ['Objetos', 'Se distribuyen mapas.'], ['Decisión', 'Localizar el sujeto, si lo hay.']],
      'tarjetas'),
 21: ('Una preposición que pide la expresión',
      [['Con un nombre', 'Me di cuenta del error.'],
       ['Con «eso»', 'Me di cuenta de eso.'],
       ['Con una oración', 'Me di cuenta de que faltaba el título.']],
      'tarjetas'),
 22: ('Dos formas de comunicar el mismo hecho',
      [['Con verbo', 'Afirmó que habría una feria.'],
       ['Con nombre', 'Dio la noticia de que habría una feria.'],
       ['Control', '¿Qué expresión introduce el dato?']],
      'tarjetas'),
 23: ('El lugar del ordinal cambia su forma',
      [['Antes de «taller»', 'El tercer taller'], ['Antes de «etapa»', 'La tercera etapa'], ['Sin el nombre', 'El de dibujo fue el tercero.']],
      'tarjetas'),
 24: ('Dos pruebas para revisar «medio»',
      [['Cantidad', 'Media página equivale a la mitad.'],
       ['Grado', 'Medio abiertas equivale a algo abiertas.'],
       ['Clave', 'Identifica qué palabra modifica.']],
      'tarjetas'),
 25: ('Una acción y dos enlaces en una solicitud',
      [['Verbo dar', 'Que nos dé diez minutos.'],
       ['Preposición', 'Al inicio de la reunión.'],
       ['Control', '«Dé» puede sustituirse por «conceda».']],
      'tarjetas'),
 26: ('Tres usos en una nota de revisión',
      [['Saber', 'Sé cómo revisar el texto.'], ['Ser', 'Sé claro al escribir.'], ['Con otro verbo', 'Se revisan las pruebas.']],
      'tarjetas'),
 27: ('El artículo también puede acompañar un nombre omitido',
      [['Artículo', 'El encargado recibió el lote.'], ['Pronombre', 'Él ordenó los libros.'], ['Nombre omitido', 'Separó el de la tapa roja.']],
      'tarjetas'),
 28: ('Confirmar una actividad y dejar abierto el lugar',
      [['Afirmación', 'Sí, habrá feria.'], ['Condición', 'Si llueve, cambiaremos de sala.'], ['Duda', 'No sabemos si usaremos el patio.']],
      'tarjetas'),
 29: ('Dos sustituciones para comprobar una tilde',
      [['Todavía', 'Aún falta la portada.'], ['Incluso', 'Revisamos aun los márgenes.'], ['Prueba', 'Conservar el sentido al sustituir.']],
      'tarjetas'),
 30: ('El sentido permite decidir entre «más» y «mas»',
      [['Cantidad', 'Queríamos más tiempo.'], ['Contraste', 'Quisimos leer, mas cerraron.'], ['Registro cercano', 'Quisimos leer, pero cerraron.']],
      'tarjetas'),
 31: ('Una palabra para corregir y dos para condicionar',
      [['Corrección', 'No es la azul, sino la verde.'],
       ['Condición', 'Si no aparece, consulta el índice.'],
       ['Prueba', 'En caso de que no aparezca']],
      'tarjetas'),
 32: ('¿Se añade una acción o se indica su calidad?',
      [['Adición', 'También ilustró el cuento.'],
       ['Grado', 'Lo hizo tan bien que nos sorprendió.'],
       ['Prueba', '«También» equivale aquí a «además».']],
      'tarjetas'),
 33: ('El contexto resuelve una duda entre b y v',
      [['Con b', 'Grabar un relato'], ['Con v', 'Gravar un producto'], ['Familias', 'Grabación y gravamen']],
      'tarjetas'),
 34: ('La vocal tónica en cuatro hiatos',
      [['Cerrada al inicio', 'Rí-o y guí-a'], ['Cerrada al final', 'Pa-ís y ba-úl'], ['Contraste', 'En «viaje» la i es átona.']],
      'tarjetas'),
 35: ('Una coma transforma la lectura de una frase',
      [['Afirmación', 'Rosa revisa las fichas.'], ['Petición', 'Rosa, revisa las fichas.'], ['Llamada final', 'Revisa las fichas, Rosa.']],
      'tarjetas'),
 36: ('Formas de cerrar o dejar abierta una lista',
      [['Lista cerrada', 'Cuentos, reseñas y poemas'],
       ['Lista abierta', 'Cuentos, reseñas, poemas, etcétera'],
       ['Revisión', 'Una sola señal de continuidad']],
      'muestra'),
 37: ('Cómo funciona la comparación de la guía',
      [['En el plano', 'Lugar y ubicación'], ['En el índice', 'Sección y página'], ['En el folleto', 'Aves del valle, página 18']],
      'tarjetas'),
 38: ('El remiendo enlaza dos tiempos del cuento',
      [['Escena', 'Mara abre la caja.'], ['Recuerdo', 'El abuelo cosió la estrella.'], ['Regreso', 'Mara sale con la cometa.']],
      'edicion'),
 39: ('Tres versos y una imagen que se completa',
      [['Verso 1', 'La lluvia dejó'], ['Verso 2', 'un espejo en la cancha.'], ['Verso 3', 'Nadie se atreve a pisar el cielo.']],
      'muestra'),
 40: ('Dos escenas para mostrar un contraste',
      [['Recreo', 'Pide un lápiz con un hilo de voz.'],
       ['Función', 'Su voz alcanza la última fila.'],
       ['Relación', 'Una voz con intensidades opuestas']],
      'tarjetas'),
 41: ('La doble lectura de «La devolución»',
      [['Al empezar', 'Ana devuelve el libro.'], ['Señal', 'Asoma una esquina blanca.'], ['Al terminar', 'La foto vuelve a su dueña.']],
      'edicion'),
 42: ('Orden de lectura de la versión revisada',
      [['Cara 1', 'Portada de la publicación'], ['Caras 2 y 3', 'Relato y luego comentario'], ['Cara 4', 'Créditos del equipo']],
      'edicion')}
