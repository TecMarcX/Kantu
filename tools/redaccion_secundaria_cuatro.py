"""Recursos de escritura para el cuarto grado de secundaria."""
from tecnologia_quinto import SVG, blanco, tinta, gris, cielo, lila, menta, texto

tonos=('#24598A','#713E83','#095E50')
fondos=('#E4F2FF','#F3EAFC','#DCFAEA')


def trayectoria(d,partes):
    for i,(nombre,fragmento)in enumerate(partes):
        x=138+222*i
        d.box(x-99,38,198,197,fondos[i],14)
        d.dot(x,45,21,tonos[i])
        texto(d,x,52,i+1,36,blanco,22)
        d.lines(x,96,nombre,182,53,22,tonos[i],True,2)
        d.line(x-52,123,x+52,123,tonos[i],2)
        d.lines(x,178,fragmento,180,98,22,tinta,True,4)
        if i<2:d.arrow(x+101,132,x+119,132,gris,3)


def contraste(d,partes):
    for i,(nombre,fragmento)in enumerate(partes[:2]):
        x=196+328*i
        d.box(x-155,22,310,135,fondos[i],14)
        d.box(x-147,29,294,38,tonos[i],10)
        texto(d,x,55,nombre,278,blanco,22)
        d.lines(x,111,fragmento,287,79,23,tinta,True,3)
        d.line(x,159,x,170,gris,2.5)
        d.line(x,170,361,170,gris,2.5)
    d.arrow(361,170,361,188,gris,3)
    d.box(41,190,638,54,fondos[2],10)
    nombre,fragmento=partes[2]
    d.lines(146,217,nombre,192,50,21,tonos[2],True,2)
    d.line(246,196,246,238,tonos[2],2)
    d.lines(458,217,fragmento,409,50,22,tinta,True,2)


def revision(d,partes):
    for i,(nombre,fragmento)in enumerate(partes):
        y=56+75*i
        d.box(36,y-32,649,65,fondos[i],11)
        d.box(44,y-25,189,51,tonos[i],8)
        d.lines(138,y,nombre,175,50,21,blanco,True,2)
        d.lines(456,y,fragmento,424,59,24,tinta,True,2)


def evidencias(d,partes):
    for i,(nombre,fragmento)in enumerate(partes[:2]):
        y=80+105*i
        d.box(36,y-46,309,92,fondos[i],10)
        d.box(36,y-46,8,92,tonos[i],3)
        texto(d,195,y-18,nombre,277,tonos[i],20)
        d.lines(195,y+14,fragmento,280,55,21,tinta,True,2)
        d.arrow(350,y,387,132+(i*2-1)*18,tonos[i],3)
    nombre,fragmento=partes[2]
    d.box(393,41,286,184,menta,18)
    d.lines(536,83,nombre,257,55,23,tonos[2],True,2)
    d.line(460,113,611,113,tonos[2],2)
    d.lines(536,167,fragmento,262,93,23,tinta,True,3)


def versos(d,partes):
    for i,(nombre,fragmento)in enumerate(partes):
        y=56+76*i
        if i<2:d.line(63,y,63,y+76,gris,2)
        d.dot(63,y,18,tonos[i])
        texto(d,63,y+6,i+1,28,blanco,18)
        d.lines(185,y,nombre,177,58,21,tonos[i],True,2)
        d.box(297,y-33,383,65,fondos[i],9)
        d.lines(488,y,fragmento,361,59,23,tinta,True,2)


def redaccion10(codigo):
    numero=int(codigo)
    titulo,partes,modo=esquemas[numero]
    d=SVG(numero%5)
    d.box(18,12,684,239,blanco,18)
    dibujar={'ruta':trayectoria,'revision':revision,'fuentes':evidencias,'pares':contraste,'verso':versos}[modo]
    dibujar(d,partes)
    d.cap(titulo,tinta)
    return d.out()
esquemas = {1: ('Los nombres de las partes orientan la mirada',
     [['Entrada', 'Depósito de papel'], ['Salida', 'Bandeja de pliegos impresos'], ['Guía', 'Sigue el cambio del papel en la máquina.']],
     'pares'),
 2: ('Dos razones para un mismo fin',
     [['Antes de clases', 'Atender a quienes salen temprano'],
      ['Durante el recreo', 'Llegadas a distintas horas'],
      ['Pendiente', 'Comparar el acceso en ambos horarios.']],
     'fuentes'),
 3: ('Dos fechas, dos funciones',
     [['Pieza', 'Postal de José María Arguedas'], ['Estimación', 'Hacia setiembre de 1962'], ['Edición', 'Publicada en un libro en 1996']],
     'revision'),
 4: ('Una diferencia que se puede corregir',
     [['Orden', '12 cuadernos de 100 hojas'], ['Recepción', '3 de los 12 tienen 60 hojas'], ['Pedido', 'Cambiar esas tres unidades']],
     'ruta'),
 5: ('Una cifra modifica el titular',
     [['Publicado', 'Abril, 60 préstamos'], ['Registro', 'Abril, 36 préstamos'], ['Rectificación', 'De 30 a 36 hubo un aumento del 20 %.']],
     'fuentes'),
 6: ('Un sitio dentro de un paisaje',
     [['Sitio', 'Huaca El Oro'], ['Entorno', 'Sector La Merced, Bosque de Pómac'], ['Lectura', 'Observar cómo se distinguen los contornos.']],
     'pares'),
 7: ('Una pregunta con límites claros',
     [['Decisión', 'Abrir la sala en dos recreos'], ['Condición', 'Cubrir el turno de apoyo'], ['Revisión', 'Observar el acceso durante un mes.']],
     'ruta'),
 8: ('La prueba necesita una idea de enlace',
     [['Dato', '16 de 20 consultas son de ubicación'],
      ['Enlace', 'Un plano anticipa esa orientación.'],
      ['Decisión', 'Ensayar el plano y comparar las consultas.']],
     'fuentes'),
 9: ('La objeción cambia el horario propuesto',
     [['Acuerdo', 'Mantener el taller de debate'],
      ['Dificultad', 'Se cruza con el laboratorio.'],
      ['Respuesta', 'Comprobar el turno libre del miércoles.']],
     'pares'),
 10: ('Conservar una ventaja y precisar el límite',
      [['Ventaja', 'Bajó el gasto de impresión.'],
       ['Límite', 'Dos aulas perdieron la conexión.'],
       ['Tesis', 'Conservar también ejemplares en préstamo.']],
      'revision'),
 11: ('La excepción pone a prueba el alcance',
      [['Afirmación', 'Toda feria gratuita es accesible.'],
       ['Excepción', 'Una feria coincide con las clases.'],
       ['Ajuste', 'El horario también condiciona el acceso.']],
      'fuentes'),
 12: ('El espacio admite una tercera opción',
      [['Servicio', 'Dos avisos permanentes'],
       ['Literatura', 'Una selección por semana'],
       ['Rotación', 'El cuarto espacio alterna por calendario.']],
      'pares'),
 13: ('Dos máximos de noviembre de 2026',
      [['San Borja', '58,3 el día 26'], ['San Juan de Lurigancho', '37,5 el día 7'], ['Unidad común', 'Microgramos de PM10 por metro cúbico.']],
      'fuentes'),
 14: ('La misma asistencia responde a dos preguntas',
      [['Entre inscritos', '30 de 40, el 75 %'],
       ['En toda el aula', '30 de 60, el 50 %'],
       ['Aclaración', 'Los dos porcentajes tienen bases distintas.']],
      'pares'),
 15: ('La cifra no identifica por sí sola una causa',
      [['Registro', 'Los préstamos pasaron de 42 a 60.'],
       ['Coincidencias', 'Lluvias y campaña de lectura'],
       ['Pendiente', 'Comparar jornadas en condiciones semejantes.']],
      'revision'),
 16: ('Tres términos para tres cantidades',
      [['Aforo', '40 personas a la vez'], ['Turnos', 'Tres sesiones separadas'], ['Asistencia', '105 ingresos en el registro acumulado.']],
      'pares'),
 17: ('Rastrear la cifra hasta su origen',
      [['Fuente', 'Un comunicado sobre vacantes'],
       ['Difusión', 'Dos portales reproducen el aviso.'],
       ['Falta', 'Un registro de asistencia efectiva']],
      'ruta'),
 18: ('Cada decisión necesita un responsable',
      [['Asociación', 'Propone una visita guiada.'],
       ['Editorial', 'Ofrece grabar el recorrido.'],
       ['Comisión', 'Elige la visita para facilitar preguntas.']],
      'revision'),
 19: ('El anuncio cambia el curso de la escena',
      [['Fondo', 'Hacía cola y llovía.'], ['Irrupción', 'Una voz anunció el cambio.'], ['Efecto', 'La fila dio media vuelta.']],
      'pares'),
 20: ('La entrada funciona como referencia',
      [['Ocho', 'La brigada colocó las sillas.'], ['Nueve', 'El público ingresó.'], ['Desde las nueve', 'Ya había colocado las sillas.']],
      'ruta'),
 21: ('Una promesa sigue siendo una promesa',
      [['Lunes', 'Mañana entregaremos el catálogo.'],
       ['Estilo indirecto', 'Anunció que lo entregarían el martes.'],
       ['Jueves', 'Falta confirmar la entrega.']],
      'revision'),
 22: ('Una forma verbal admite dos lecturas',
      [['Estimación', 'Serán las seis ahora.'],
       ['Tiempo posterior', 'Mañana serán las pruebas.'],
       ['Clave', 'La situación indica qué se está afirmando.']],
      'pares'),
 23: ('La guía diferencia rutina y previsión',
      [['Cada viernes', 'Cuando finaliza el recorrido…'],
       ['Mañana', 'Cuando finalice la visita…'],
       ['Pista', 'La visita de mañana sigue pendiente.']],
      'pares'),
 24: ('Evaluar una alternativa al pasado',
      [['Hecho', 'Se usó una mesa.'], ['Condición', 'Si hubiéramos abierto otra…'], ['Consecuencia', 'La espera podría haberse reducido.']],
      'revision'),
 25: ('El plural cumple dos funciones',
      [['Pasiva refleja', 'Se colocaron las fotografías.'],
       ['Impersonal', 'Se felicitó a las autoras.'],
       ['Comprobación', 'Ubicar el sujeto antes de elegir el verbo.']],
      'pares'),
 26: ('El sujeto indica quién debe entregar',
      [['Por equipo', 'Cuatro fichas comunes'],
       ['Por integrante', 'Doce reflexiones individuales'],
       ['Comprobación', 'Cuatro más doce son dieciséis textos.']],
      'revision'),
 27: ('El plural no siempre manda en el verbo',
      [['Tiempo', 'Hace tres años abrió la biblioteca.'],
       ['Existencia', 'Ha habido cinco campañas.'],
       ['Acción', 'Los estudiantes han organizado dos.']],
      'pares'),
 28: ('Cada forma verbal ubica una fase',
      [['Inicio', 'Empezó a ensayar en abril.'],
       ['Pausa y regreso', 'Dejó de ensayar y luego volvió.'],
       ['Continuidad', 'En julio seguía preparando la obra.']],
      'ruta'),
 29: ('Dos preguntas para un mismo nexo',
      [['Motivo del hecho', 'Se trasladó porque llovía.'],
       ['Indicio', 'Oigo aplausos desde el pasillo.'],
       ['Inferencia', 'Debe de haber empezado, porque oigo aplausos.']],
      'pares'),
 30: ('El acento de voz permanece, cambia la palabra',
      [['Verbo', 'Entrega el libro.'], ['Con pronombres', 'Entrégaselo a la encargada.'], ['En negativo', 'No se lo entregues.']],
      'revision'),
 31: ('Una porción y un archivo separado',
      [['Grupo', 'Se consultó a parte del público.'], ['Documento', 'Las notas se guardaron aparte.'], ['Prueba', 'A una parte y por separado']],
      'pares'),
 32: ('El enlace añade y el pronombre remite',
      [['Adición', 'Asimismo, conserva las cartas.'], ['Destinataria', 'Se escribe a sí misma.'], ['Plural', 'Ellas se escriben a sí mismas.']],
      'pares'),
 33: ('El exceso se devuelve y el resto se guarda',
      [['Pedido', '20 ejemplares'], ['Exceso', 'Llegaron dos libros de más.'], ['Resto', 'Los demás van al estante.']],
      'revision'),
 34: ('El contexto decide si se unen las palabras',
      [['Prioridad', 'Recuerda sobre todo los botones.'], ['Prenda', 'El sobretodo gris del abuelo'], ['Comprobación', 'En especial o abrigo']],
      'pares'),
 35: ('La condición queda a la vista',
      [['Inicio', 'El préstamo de mapas'], ['Omisión', '[…] sustituye el inciso sobre abril.'], ['Condición', 'Solo para uso en la sala']],
      'revision'),
 36: ('Dos maneras de presentar los mismos requisitos',
      [['Integrada', 'Solicita una ficha y un resumen.'],
       ['Anunciada', 'Solicita dos textos: ficha y resumen.'],
       ['Revisión', 'La cantidad coincide con la lista.']],
      'pares'),
 37: ('Una conversación sostiene otro sentido',
      [['Lo dicho', '¿Vengo a regar la maceta?'], ['El gesto', 'La mano sigue en el borde.'], ['Lo sugerido', 'Elena busca un próximo encuentro.']],
      'pares'),
 38: ('Lo imposible conserva sus propias reglas',
      [['Condición', 'Palabras dichas antes del amanecer'],
       ['Conflicto', 'Inés olvida la clave al mediodía.'],
       ['Salida', 'Regresa la voz de la madrugada.']],
      'ruta'),
 39: ('Un sonido abre y cierra el recuerdo',
      [['Apertura', 'La puerta vuelve a chirriar.'],
       ['Infancia', 'La abuela enseña a llevar la libreta.'],
       ['Retorno', 'Julia abre una página y escribe la fecha.']],
      'revision'),
 40: ('Dos voces ante una sola función',
      [['En escena', 'Ve el telón trabado.'], ['Última fila', 'Oye dos golpes y espera.'], ['En común', 'La función empieza con retraso.']],
      'pares'),
 41: ('El objeto compartido evita una explicación',
      [['Vínculo', 'Dos hermanas y un puesto de libros'],
       ['Novedad', 'El lunes volverá a abrir.'],
       ['Petición', 'Recuperar el letrero de la primera feria']],
      'ruta'),
 42: ('De la imagen al tiempo narrado',
      [['Objeto', 'Una puerta de retablo'], ['Cambio', 'Al cerrarla se oyen tres golpes.'], ['Ficción', 'Una niña pregunta por la lluvia.']],
      'verso'),
 43: ('Un lugar puede reunir muchas voces',
      [['Pista', 'Las familias están en las gradas.'],
       ['Metonimia', 'La tribuna aplaudió.'],
       ['Lectura', 'Las personas reunidas celebran el momento.']],
      'pares'),
 44: ('Los enlaces cambian el pulso de la frase',
      [['Sin enlaces', 'Bajan, giran, avanzan, vuelven.'],
       ['Con enlaces', 'Bajan y giran y avanzan y vuelven.'],
       ['Prueba', 'Comparar las dos lecturas en voz alta.']],
      'verso'),
 45: ('El contexto sostiene el oxímoron',
      [['Exterior', 'Las bancas están vacías.'], ['Tensión', 'Silencio ruidoso'], ['Memoria', 'Alguien vuelve a llamar al hablante.']],
      'revision'),
 46: ('La descripción se convierte en un llamado',
      [['Destinatario', 'Mantaro,'], ['Pregunta', '¿De qué cerro traes las nubes?'], ['Petición', 'Cuéntame el camino de una gota.']],
      'verso'),
 47: ('Una palabra abre el verso siguiente',
      [['Primer final', 'La lana se vuelve hilo.'], ['Enlace', 'Hilo que se hace manta.'], ['Nuevo comienzo', 'Manta que viaja en el primer bus.']],
      'verso'),
 48: ('La forma acompaña el vaciamiento',
      [['Línea extensa', 'Cajas, bancos, sogas, balanzas.'], ['Línea breve', 'Se van los últimos pasos.'], ['Estrofa final', 'Una huella.']],
      'verso'),
 49: ('Cómo trabaja la llave',
      [['Regreso', 'Todavía gira tras dos décadas.'],
       ['Mudanza', 'Pasa a manos del dueño.'],
       ['Criterio común', '¿Qué parte de la historia se sugiere?']],
      'pares'),
 50: ('Tres momentos de una ficción',
      [['Espera', 'Aguardaba un paquete.'], ['Señal', 'Reconocí el nudo doble.'], ['Cambio', 'Aprendí a tejer.']],
      'ruta'),
 51: ('Alcance de la corrección',
      [['Registro', '40 préstamos de libros.'],
       ['Observación', '¿Son 40 lectores distintos?'],
       ['Nueva redacción', 'Se registraron 40 préstamos.']],
      'fuentes'),
 52: ('Un pie con tres funciones',
      [['Identificar', 'Mural de Josué Sánchez.'],
       ['Invitar', '¿Cómo recorres las escenas?'],
       ['Acreditar', 'Ficha de la Casa de la Literatura Peruana.']],
      'revision'),
 53: ('Revisión de un informe',
      [['Problema', 'La letra de A es pequeña.'], ['Comparación', '6 de 15 con A y 13 de 15 con B.'], ['Decisión', 'Imprimir B para este grupo.']],
      'ruta'),
 54: ('Dos necesidades, un adelanto',
      [['Orientar', 'Mostrar el hallazgo de Rita.'],
       ['Sorprender', 'Reservar la explicación.'],
       ['Versión de panel', 'Una escena y una pregunta abierta.']],
      'fuentes')}
