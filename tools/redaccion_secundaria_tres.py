"""Recursos de escritura para el tercer grado de secundaria."""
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


def redaccion9(codigo):
    numero=int(codigo)
    titulo,partes,modo=esquemas[numero]
    d=SVG(numero%5)
    d.box(18,12,684,239,blanco,18)
    dibujar={'ruta':trayectoria,'revision':revision,'fuentes':evidencias,'pares':contraste,'verso':versos}[modo]
    dibujar(d,partes)
    d.cap(titulo,tinta)
    return d.out()
esquemas = {1: ('Tres decisiones del prólogo',
     [['Selección', 'Un oficio por mirada'], ['Orden', 'Del amanecer al cierre'], ['Invitación', 'Comparar lo que ve cada voz']],
     'ruta'),
 2: ('Del registro al resumen informativo',
     [['Objetivo', 'Ubicar un cuento'], ['Prueba', 'Seis búsquedas por índice'], ['Resultado', 'Medianas de 5 y 3 minutos']],
     'revision'),
 3: ('Dos destinos para la misma historia',
     [['Público', 'La llave aparece en un libro'], ['Edición', 'Mila confundió dos llaves'], ['Criterio', 'Decidir si se necesita el final']],
     'pares'),
 4: ('Un rasgo conduce de una parada a otra',
     [['Página 5', 'Borde cuadrado del colador'], ['Puente', '¿Cómo influye la forma en el uso?'], ['Página 6', 'Contorno circular de la red']],
     'ruta'),
 5: ('Pasar de un elogio a una escena concreta',
     [['Borrador', 'La mejor del país'], ['Evidencia', 'Ordena y cuenta las hojas'], ['Perfil', 'Rosa revisa antes de coser']],
     'revision'),
 6: ('Conservar en palabras la función del dibujo',
     [['Señal visible', 'Una flecha apunta al jardín'], ['Dato útil', 'Hay una entrada lateral'], ['Referencia', 'A la derecha mirando la puerta']],
     'pares'),
 7: ('De dónde procede cada afirmación',
     [['Obra', 'Primitivo Evanán, Llegada a Lima'], ['Ficha', 'La inquietud del recién llegado'], ['Lector', '¿Qué detalle la sugiere?']],
     'fuentes'),
 8: ('Dos numeraciones para un mismo contenido',
     [['Visor', 'Página digital 21'], ['Libro', 'Páginas impresas 40 y 41'], ['Ubicación', 'Laguna Llaca, Huascarán']],
     'pares'),
 9: ('Una noticia releída en diciembre',
     [['Fuente', 'Serfor, 23 de abril de 2026'], ['Hecho informado', 'Liberación de Chaska'], ['Anuncio', 'Seguimiento satelital']],
     'revision'),
 10: ('Un hilo temático para la semblanza',
      [['Ficha', 'Mantas de colores en la infancia'], ['Obra', 'El mural de Josué Sánchez'], ['Lectura', 'Seguir un color entre escenas']],
      'fuentes'),
 11: ('Del inicio del censo a la pregunta pendiente',
      [['Confirmado', 'Se informó del inicio del censo'], ['Pendiente', 'Recuento de ejemplares'], ['Seguimiento', 'Buscar un periodo comparable']],
      'ruta'),
 12: ('La conclusión y su respaldo se encuentran',
      [['Cuerpo', '28 préstamos en tres días'], ['Remisión', 'Anexo B'], ['Comprobación', '8 + 11 + 9 = 28']],
      'revision'),
 13: ('Una cadena que explica el servicio',
      [['Inicio', 'La biblioteca envía maletas'], ['Enlace', 'Las maletas llevan tarjetas'], ['Desarrollo', 'Las tarjetas indican el plazo']],
      'ruta'),
 14: ('Un nombre común para tres piezas distintas',
      [['Ejemplos', 'Red, cesta y colador'], ['Problema', '«Canastas» deja piezas fuera'], ['Revisión', 'Piezas de cestería']],
      'fuentes'),
 15: ('Nombrar lo ocurrido sin anticipar un juicio',
      [['Dato', 'Una sesión pasa a dos'], ['Juicio dudoso', 'Este éxito'], ['Referencia', 'Esta ampliación']],
      'revision'),
 16: ('Dos formas distintas de aclarar',
      [['Reformular', 'Es decir, no se cobra'], ['Ejemplificar', 'Por ejemplo, cuentos de viajes'], ['Prueba', '¿Es equivalente o es un caso?']],
      'pares'),
 17: ('Una lluvia, dos vínculos distintos',
      [['Hecho', 'La plaza se mojó'], ['Efecto', 'Por eso cambiaron de lugar'], ['Concesión', 'Aunque llovió, se leyó']],
      'ruta'),
 18: ('Jerarquía de un dosier escolar',
      [['Conjunto', 'El archivo fotográfico'], ['Apartado', 'Imágenes de la colección'], ['Subapartado', 'Postales de la plaza']],
      'revision'),
 19: ('Las comas cambian el alcance del aviso',
      [['Sin comas', 'Los equipos que cumplieron pasan'],
       ['Con comas', 'Los equipos, que cumplieron, pasan'],
       ['Decisión', '¿Se selecciona o se explica?']],
      'pares'),
 20: ('Antes de unir, recupera el enlace',
      [['Origen', 'Participamos en las campañas'], ['Sustitución', 'En las que'], ['Resultado', 'Campañas en las que participamos']],
      'ruta'),
 21: ('El destinatario determina el número',
      [['Objeto', 'Un proyector'], ['Destinatarias', 'Varias delegadas'], ['Redacción', 'Les prestamos un proyector']],
      'revision'),
 22: ('Dos pronombres con tareas diferentes',
      [['Destinatario', 'Se mantiene «se»'], ['Contenido', 'Un mapa o tres fichas'], ['Combinación', 'Se lo di o se las di']],
      'pares'),
 23: ('Dos maneras de presentar una característica',
      [['Requisito', 'Busco una novela que tenga…'], ['Dato', 'La novela elegida tiene…'], ['Control', '¿Se identificó el ejemplar?']],
      'pares'),
 24: ('Un momento compartido y otro posterior',
      [['Abril', 'El equipo abrió las cajas'], ['Al mismo tiempo', 'Revisó los códigos'], ['Noviembre', 'Inauguró el local']],
      'ruta'),
 25: ('La función decide entre «mi» y «mí»', [['Relación', 'Mi personaje'], ['Persona', 'Para mí'], ['Contraste', 'Para mi abuela']], 'pares'),
 26: ('Distinguir al destinatario de la bebida',
      [['Pronombre', 'Te preparo una taza'], ['Sustantivo', 'Una taza de té'], ['Plural', 'Distintas clases de tés']],
      'pares'),
 27: ('Dos exclamaciones con funciones diferentes',
      [['Reacción', '¡Qué intensa fue!'], ['Deseo', '¡Que vuelva la compañía!'], ['Prueba', '¿Se destaca algo o se desea?']],
      'revision'),
 28: ('Identidad buscada y persona identificada',
      [['Pregunta', '¿Quién firmó?'], ['Forma indirecta', 'Investigamos quién firmó'], ['Relativo', 'Quien entregó fue la delegada']],
      'ruta'),
 29: ('El antecedente del lugar orienta la revisión',
      [['Consulta', 'Averigua dónde queda'], ['Descripción', 'La sala donde está'], ['Sustitución', 'La sala en la que está']],
      'pares'),
 30: ('Preguntar por una cantidad o abarcarla toda',
      [['Borrador', 'Queremos saber cuantas hojas…'], ['Pregunta', '¿Cuántas hojas llegaron?'], ['Totalidad', 'Usaremos cuanto recibimos']],
      'revision'),
 31: ('Primero se delimita la base', [['Una palabra', 'Exalumna'], ['Cargo compuesto', 'Ex directora técnica'], ['Una sigla', 'Anti-XYZ']], 'ruta'),
 32: ('Presentar el nombre antes de abreviar',
      [['Nombre', 'Biblioteca Nacional del Perú'], ['Sigla', 'BNP'], ['Plural escrito', 'Tres ONG, sin añadir una ese']],
      'revision'),
 33: ('El punto no cumple siempre la misma tarea',
      [['Abreviatura', 'Consulta la pág. 22'], ['Símbolo', 'Una caída de 50 m de altura'], ['Cierre', 'La caída mide 50 m.']],
      'pares'),
 34: ('Una pausa, dos posibles continuaciones',
      [['Vacilación', 'Quería decirte…'], ['Continuidad', '… que encontré la foto.'], ['Reinicio', 'No sé… Mañana te escribo.']],
      'ruta'),
 35: ('La prueba de quitar la aclaración',
      [['Dato adicional', 'Año de la serie, 2024'],
       ['Sin inciso', 'La serie reúne cinco grabados'],
       ['Con inciso', 'La serie (2024) reúne cinco grabados']],
      'revision'),
 36: ('Los signos dependen de quién pregunta',
      [['Cita completa', 'La duda fue «¿Qué pasó?».'],
       ['Expresión citada', '¿Qué significa «archivo»?'],
       ['Control', 'Ubicar la voz que pregunta']],
      'pares'),
 37: ('Del color observado a una metáfora propia',
      [['Día', 'Franjas amarillas'], ['Noche', 'Sectores oscuros'], ['Creación', 'Una costura y un hilo sobre el cerro']],
      'fuentes'),
 38: ('Un retrato que se lee en los detalles',
      [['Objeto', 'Una caja dividida'], ['Imagen', 'El archivo de los botones'], ['Decisión', 'Descoser y volver a coser']],
      'verso'),
 39: ('Dos niveles de información sostienen la expectativa',
      [['Lector', 'La nota cayó detrás del reloj'], ['Rita', 'Aún revisa los libros'], ['Tensión', 'Queda un minuto para cerrar']],
      'pares'),
 40: ('La escena crece con cada verso',
      [['Primer plano', 'Una gota toca la lata'], ['Techo', 'La lluvia repica'], ['Calle', 'Todo el espacio tiembla']],
      'verso'),
 41: ('Una cualidad visual aplicada al sonido',
      [['Vista', 'Neblina gris'], ['Oído', 'Un silbato lejano'], ['Imagen', 'Un silbido gris en el muelle']],
      'verso'),
 42: ('El cambio de orden cambia la mirada',
      [['A guarda B', 'Yo guardo la plaza'], ['B guarda A', 'La plaza guarda mis pasos'], ['Efecto', 'El recuerdo deja una huella']],
      'verso'),
 43: ('Una promesa que el proyecto sí puede cumplir',
      [['Riesgo', 'Nunca volverás a equivocarte'], ['Lema', 'Una historia, dos miradas'], ['Acción', 'Lee en pareja y comparte una idea']],
      'revision'),
 44: ('El humor de una excepción desmedida',
      [['Expectativa', 'Una sola aceituna'], ['Cierre', 'Una docena si es buena'], ['Interpretación', 'La excepción desarma la regla']],
      'fuentes'),
 45: ('El título abre y la bajada precisa',
      [['Título', 'Libros que viajan'], ['Bajada', '60 libros en 4 semanas'], ['Límite', 'Una prueba temporal']],
      'pares'),
 46: ('Un mismo libro, dos usos posibles',
      [['Dato', '180 páginas y cuatro voces'], ['Una tarde', 'Probar con un capítulo'], ['Taller', 'Comparar dos narradores']],
      'ruta'),
 47: ('Cómo poner a prueba la claridad de una regla',
      [['Regla', 'Se puede asistir sin registro'], ['Caso', 'Ana llega sin inscripción'], ['Prueba', '¿Qué puede hacer según el aviso?']],
      'revision'),
 48: ('Una decisión de edición con evidencia',
      [['Borrador', 'Allí después'],
       ['Nueva versión', 'En la biblioteca tras el recreo'],
       ['Comprobación', 'Dos lectores ubicaron lugar y momento']],
      'fuentes')}
