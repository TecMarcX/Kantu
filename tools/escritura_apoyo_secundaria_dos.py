"""Apoyos visuales de escritura para segundo de secundaria."""
from tecnologia_quinto import SVG, blanco, tinta, oscuro, azul, verde, violeta, oro, madera, cielo, arena, menta, lila, texto

fondos=(cielo,lila,menta)
tintas=('#235385','#553287','#17574a')


def rotulo(d,x,y,ancho,alto,valor,fondo,color=tinta,tamano=23):
    d.box(x-ancho/2,y-alto/2,ancho,alto,fondo,11)
    d.lines(x,y,valor,ancho-17,alto-7,tamano,color,True,3)


def tres_pasos(d,piezas):
    for i,(titulo,ejemplo) in enumerate(piezas):
        x=139+i*221
        d.box(x-97,29,194,204,fondos[i],15)
        d.dot(x,63,21,tintas[i])
        texto(d,x,71,str(i+1),45,blanco,23)
        texto(d,x,112,titulo,177,tintas[i],21)
        d.lines(x,170,ejemplo,171,101,22,tinta,True,4)
        if i<2:
            d.arrow(x+99,126,x+120,126,oscuro,3)


def pares(d,piezas,invertir=False):
    if invertir:
        comun=piezas[0]
        campos=piezas[1:]
        y=100
    else:
        comun=piezas[2]
        campos=piezas[:2]
        y=25
    for i,(etiqueta,frase) in enumerate(campos):
        x=194+i*332
        d.box(x-154,y,308,140,fondos[i],12)
        texto(d,x,y+34,etiqueta,273,tintas[i],23)
        d.lines(x,y+89,frase,275,92,24,tinta,True,3)
        if invertir:
            d.arrow(x,75,x,98,oscuro,3)
        else:
            d.arrow(x,163,x,185,oscuro,3)
    y=50 if invertir else 213
    d.box(36,y-29,648,58,menta,11)
    texto(d,137,y+7,comun[0],184,oscuro,23)
    d.lines(455,y,comun[1],430,55,22,tinta,True,2)


def filas(d,piezas):
    for i,(etiqueta,frase) in enumerate(piezas):
        y=58+i*74
        d.box(34,y-32,652,64,fondos[i],12)
        d.box(42,y-24,192,48,tintas[i],10)
        texto(d,138,y+7,etiqueta,176,blanco,22)
        d.lines(457,y,frase,422,56,24,tinta,True,2)


def agenda(d,piezas):
    for i,(dia,frase)in enumerate(piezas):
        x=142+i*218
        d.box(x-95,49,190,176,fondos[i],13,tintas[i],2)
        d.box(x-95,40,190,60,tintas[i],11)
        for lado in (-1,1):
            d.box(x+52*lado-8,26,16,29,blanco,7,tintas[i],3)
        texto(d,x,86,dia,167,blanco,23)
        d.lines(x,163,frase,171,106,22,tinta,True,4)
        if i<2:
            d.arrow(x+99,143,x+119,143,oscuro,3)


def equivalencias(d,datos,apoyo):
    for i,(frase,prueba) in enumerate(datos):
        y=62+82*i
        rotulo(d,194,y,311,71,frase,fondos[i],tintas[i],25)
        d.arrow(357,y,401,y,oscuro,4)
        rotulo(d,549,y,269,71,prueba,fondos[i],tinta,24)
    rotulo(d,360,217,646,49,apoyo,menta,oscuro,21)


def canasta(d,x,y,tapa=False,angulo=0):
    d.add(f'<g transform="translate({x} {y}) rotate({angulo})">')
    d.path('M-28 -17h56L19 22h-38Z',arena,madera,3)
    for k in (-15,0,15):
        d.line(k,-14,k*.72,19,madera,2)
    for k in (-8,2,11):
        borde=24-k*.2
        d.line(-borde,k,borde,k,madera,2)
    if tapa:
        d.dot(0,-32,5,madera)
        d.path('M-31 -18Q0 -45 31 -18Z',arena,madera,3)
    d.add('</g>')


def recorrido(d,total,especial,singular,plural):
    paso=593/(total-1)
    for j in range(total):
        x=64+j*paso
        color=azul if j<especial else oscuro
        d.dot(x,89,13,color)
        d.path(f'M{x-20} 139v-15a20 18 0 0 1 40 0v15Z',color)
    x1=64+(especial-1)*paso/2
    x2=64+(total+especial-1)*paso/2
    texto(d,360,50,f'{total} integrantes en total',590,tinta,24)
    for i,(x,cantidad,leyenda) in enumerate(((x1,especial,singular),(x2,total-especial,plural))):
        ancho=(cantidad-1)*paso+52
        d.line(x-ancho/2,153,x+ancho/2,153,azul if not i else oscuro,4)
        d.lines(x,196,leyenda,ancho,77,22,tinta,True,3)


def apoyo8(codigo):
    numero=int(codigo)
    piezas,pie=titulos[numero]
    d=SVG(numero%5)
    d.box(18,12,684,240,blanco,18)
    if numero==1:
        d.box(38,28,644,202,cielo,14)
        d.box(51,40,618,46,blanco,9)
        texto(d,126,70,'Para',123,azul,22)
        texto(d,431,70,'Biblioteca itinerante',454,tinta,23)
        d.box(51,99,618,112,blanco,9)
        texto(d,126,162,'Asunto',126,azul,22)
        d.lines(422,156,'Solicitud de cambio de fecha de devolución de la caja de poesía de segundo',441,100,24,tinta,True,3)
    elif numero in (2,10,19,27,29,30,41):
        pares(d,piezas)
    elif numero in (3,6,14,25,38,42):
        filas(d,piezas)
    elif numero in (4,8,11,12,15,37,40):
        tres_pasos(d,piezas)
    elif numero in (5,9,13,24,26):
        if numero==5:
            equivalencias(d,[('A las dos delegadas','Les entregamos'),('A la directora','Le enviamos')],'El pronombre concuerda con quien recibe el material.')
        elif numero==26:
            texto(d,360,52,'¿Qué necesito averiguar?',602,tinta,26)
            d.box(40,70,311,163,cielo,13)
            d.box(370,70,311,163,lila,13)
            for lado in (-1,1):
                d.path(f'M195 102q{lado*20} -13 {lado*52} -6v60q{-lado*31} -8 {-lado*52} 3Z',azul,blanco,3)
                for y in (112,126,140):
                    d.line(195+lado*11,y,195+lado*38,y-5,blanco,3)
            d.arrow(475,127,571,127,violeta,8)
            texto(d,195,205,'Reconocer la biblioteca',275,tintas[0],23)
            texto(d,525,205,'Seguir la flecha',260,tintas[1],23)
        else:
            pares(d,piezas,True)
    elif numero in (7,18):
        texto(d,360,52,'Dos representaciones' if numero==7 else 'Seis canastos de la maqueta',578,tinta,26)
        for i in range(2):
            x=195+330*i
            d.box(x-154,68,308,163,fondos[i],13)
            if numero==7:
                canasta(d,x,125,not i)
                titulo=('Con tapa • Museo','Sin tapa • Dibujo del aula')[i]
            else:
                cantidad=4 if i==0 else 2
                for k in range(cantidad):
                    canasta(d,x+71*(k-(cantidad-1)/2),124,False,i*90)
                titulo=('Cuatro de pie','Dos de costado')[i]
            texto(d,x,203,titulo,275,tintas[i],22)
    elif numero==16:
        texto(d,360,54,'Cuatro grupos y dos puntos de inicio',599,tinta,26)
        for i in range(4):
            x=112+i*165
            d.box(x-73,79,146,138,cielo if i<3 else arena,12)
            d.dot(x,116,22,tintas[0] if i<3 else madera)
            texto(d,x,124,i+1,38,blanco,23)
            texto(d,x,168,'Patio' if i<3 else 'Cerámica',133,tinta,21)
            if i==3:
                texto(d,x,196,'Jueves',127,madera,18)
    elif numero==17:
        recorrido(d,10,4,'4 llegaron temprano y colocaron los libros','Los otros 6 no colocaron libros')
    elif numero in (20,22,23,36):
        agenda(d,piezas)
    elif numero==21:
        texto(d,360,54,'¿Qué se anotó en la ficha?',590,tinta,25)
        for j,(categoria,dato) in enumerate((('Floración',''),('Recuento ficticio','0'),('Fecha ficticia','8 de mayo'))):
            x=140+220*j
            d.box(x-99,73,198,51,tintas[j],9)
            texto(d,x,106,categoria,177,blanco,21)
            d.box(x-99,128,198,55,blanco,9,tintas[j],2)
            texto(d,x,165,dato,176,tinta,24)
            texto(d,x,220,('Falta el dato','Se anotó cero','Sí hay fecha')[j],195,tinta,21)
    elif numero==28:
        texto(d,360,52,'Cambio posible en la precipitación anual',626,tinta,26)
        d.box(97,90,526,47,menta,10)
        d.line(100,114,620,114,oscuro,5)
        for i in range(-5,6):
            x=360+52*i
            mayor=i%5==0
            d.line(x,105 if not mayor else 92,x,123 if not mayor else 134,oscuro,4)
            if mayor:
                texto(d,x,168,{-5:'−5 %',0:'0 %',5:'+5 %'}[i],124,tinta,23)
        rotulo(d,360,215,642,48,'Proyección hacia 2050, sin pronóstico para un día concreto',cielo,tinta,21)
    elif numero==31:
        equivalencias(d,[('Acerca de la lectura','Sobre la lectura'),('A cerca de 850 escolares','A unos 850 escolares')],'La expresión «se dirigió a» ya incluye la preposición «a».')
    elif numero==32:
        equivalencias(d,[('El entorno de Paracas','El ambiente'),('Hablar en torno al cuidado','Hablar sobre el cuidado')],'«En torno a» también puede significar «alrededor de».')
    elif numero==33:
        texto(d,360,51,'Trece carpetas recibidas',570,tinta,26)
        for j in range(13):
            x=72+j*48
            i=0 if j<4 else 1 if j<10 else 2
            d.box(x-19,86,35,45,fondos[i],3,tintas[i],2)
            d.box(x-19,79,20,11,tintas[i],3)
            texto(d,x-1,116,j+1,31,tintas[i],19)
        for j,(x,largo,nombre) in enumerate(((143,186,'4 entregadas'),(383,279,'6 por entregar'),(598,137,'3 de más'))):
            rotulo(d,x,163,largo,43,nombre,fondos[j],tintas[j],20)
        d.path('M250 192v10h416v-10','none',oscuro,3)
        texto(d,458,231,'Las 9 que quedan en el armario',425,oscuro,21)
    elif numero==34:
        equivalencias(d,[('Un sobretodo gris','Un abrigo gris'),('Sobre todo los botones','Especialmente los botones')],'Una prenda se puede contar. El énfasis no cambia de número.')
    elif numero==35:
        equivalencias(d,[('Una carta a sí mismo','Para él mismo'),('Asimismo, dejó un dibujo.','También dejó un dibujo.')],'El pronombre reflexivo lleva tilde. El enlace añade un hecho.')
    elif numero==39:
        for j,fila in enumerate((('Dato simulado','7 horas','13 horas'),('Temperatura del momento','15 grados','22 grados'),('Mínima del día anterior','12 grados','Sin registro'))):
            for i,celda in enumerate(fila):
                x=(190,428,600)[i]
                ancho=(295,160,165)[i]
                tono=tintas[0] if j==0 else lila if i==0 else menta if j==1 and i==2 else cielo
                rotulo(d,x,62+70*j,ancho,62,celda,tono,blanco if j==0 else tinta,21)
                if j==1 and i==2:
                    d.box(x-ancho/2,101,ancho,62,'none',12,oscuro,4)
    else:
        raise ValueError(codigo)
    d.cap(pie,tinta)
    return d.out()

titulos = {1: ([('Gestión', 'Solicitud de cambio de fecha'), ('Operación', 'Devolución de la caja'), ('Identificación', 'Poesía de segundo')],
     'Tres piezas de un asunto que se puede buscar'),
 2: ([('Objetivo', 'Qué se espera lograr'), ('Taller', 'Qué actividad se propone'), ('Revisión', '¿La actividad ayuda a cumplir la meta?')],
     'Un envío simulado con una pregunta precisa'),
 3: ([('Fuente', 'Solo funciones anunciadas'), ('Turno', 'Viernes a las seis de la tarde'), ('Duda', '¿Habrá audiodescripción?')],
     'Una consulta precisa para el personal de atención'),
 4: ([('Inicio', 'Catálogo escolar'), ('Acción', 'Elegir «Cuentos»'), ('Resultado', 'Se abre «Deportes»')],
     'La incidencia descrita en una maqueta escolar'),
 5: ([('Las delegadas', 'Les entregamos el cronograma'),
      ('La directora', 'Le enviamos los planos'),
      ('Prueba', 'Cambiar solo la cantidad enviada')],
     'La flecha une el pronombre con quien recibe'),
 6: ([('Obra', 'El dibujo del tren'), ('Lugar', 'Cartelera del aula'), ('Periodo', 'Del 3 al 9 de junio')],
     'Qué cubre la autorización del ejercicio'),
 7: ([('Nombre común', 'Dos canastas'), ('Fuente', 'La que tiene tapa figura en el museo'), ('Invención', 'La que no tiene tapa es del aula')],
     'Una canasta documentada y otra imaginada'),
 8: ([('Antecedente', 'Las dos mediadoras'), ('Relación', 'Preparamos el relato con ellas'), ('Enlace', 'Con quienes preparamos el relato')],
     'Cómo enlazar los apuntes sobre las mediadoras'),
 9: ([('Dato', 'Barómetro y presión atmosférica'),
      ('Herramienta', 'Con la que medimos la presión'),
      ('Instrumento', 'Con el que medimos la presión')],
     'Una definición con dos formas de enlace'),
 10: ([('Dos cambios', 'Color de los carteles y turnos'), ('Duda', '¿A qué se refiere «esto»?'), ('Precisión', 'La separación de los turnos')],
      'Qué hecho recupera el demostrativo'),
 11: ([('Lista', 'Junco, totora y caña'), ('Grupo', 'Estos materiales vegetales'), ('Propiedad', 'Son flexibles')],
      'Cómo retomar un conjunto de materiales'),
 12: ([('Rosa', 'Dibujó un mate'), ('Cambio', 'El sujeto se vuelve a nombrar'), ('Elena', 'Explicó cómo se hace el burilado')],
      'Quién hizo cada cosa durante la visita'),
 13: ([('Tema', 'Apoyos durante una visita'), ('Por una parte', 'Orientación al ingresar'), ('Por otra', 'Audiodescripción en la función')],
      'Un mismo servicio en dos momentos'),
 14: ([('Horario', 'Su selección es necesaria'), ('Sin horario', 'El turno queda pendiente'), ('Dibujo', 'Se puede omitir')],
      'El efecto de omitir cada dato'),
 15: ([('Acción vigente', 'Conservar el borrador'), ('Límite', 'Hasta que se apruebe la versión'), ('Paso posterior', 'Archivar una copia')],
      'El borrador durante la revisión'),
 16: ([('Conjunto', 'Cuatro grupos del museo'), ('Regla', 'Tres comienzan en el patio'), ('Excepción', 'El jueves se inicia en cerámica')],
      'Una regla general y un inicio diferente'),
 17: ([('Total', 'Diez integrantes del club'), ('Rasgo', 'Cuatro llegaron temprano'), ('Acción', 'Esos cuatro colocaron los libros')],
      'Cómo seleccionar a quienes colocaron los libros'),
 18: ([('Criterio', 'Posición de cada canasto'), ('Un grupo', 'Cuatro están de pie'), ('El otro', 'Dos descansan de costado')],
      'Cómo distribuir seis canastos de una maqueta'),
 19: ([('Atlas', 'Cerro Chiputur, La Libertad'),
       ('MINAM', 'Reserva Nacional de Lachay'),
       ('Coincidencia', 'La especie, sin identificar al individuo')],
      'Dos imágenes del zorro de Sechura'),
 20: ([('Página 4', 'Setiembre de 1999'), ('Página 16', 'Setiembre de 2024'), ('Intervalo', '25 años entre ambos registros')],
      'Las imágenes del distrito de San José de Sisa'),
 21: ([('Formato', 'Incluye la fase de maduración'),
       ('Casilla vacía', 'Falta el dato observado'),
       ('Para fechar', 'Se requiere una anotación con fecha')],
      'Qué permite afirmar una ficha del cacao'),
 22: ([('Lunes', 'Se proponen las tres'), ('Miércoles', 'Se aprueban las cuatro'), ('Jueves', 'Se copia la propuesta inicial')],
      'Una propuesta, una decisión y una copia'),
 23: ([('Martes', 'La autora dice «mañana»'),
       ('Miércoles', 'Día previsto para llevar los cuentos'),
       ('Viernes', 'Se redacta la nota sobre el anuncio')],
      'El día de la entrevista y el día de lectura'),
 24: ([('Finalidad', 'Orientar a quienes llegan'),
       ('Mesa del patio', 'Orden fijo para evitar extravíos'),
       ('Mesa del aula', 'Inicio libre para reducir colas')],
      'Necesidades y recorridos en una muestra'),
 25: ([('Párrafo inicial', 'Niveles y muros visibles'),
       ('Puente', '¿Cómo se aprovecha el agua?'),
       ('Párrafo siguiente', 'Uso eficiente según AGRO RURAL')],
      'De los andenes de Písac al manejo del agua'),
 26: ([('Dibujo', 'Libro que identifica el servicio'), ('Flecha', 'Dirección hacia la sala'), ('Prueba', '¿Dónde busco cómo llegar?')],
      'Dos entradas a la guía de la biblioteca'),
 27: ([('Chaclacayo', 'Creación de cortometrajes'), ('Cercado de Lima', 'Lectura en voz alta'), ('Cierre', 'Diversas maneras de expresarse')],
      'Dos experiencias preparan una conclusión'),
 28: ([('Medida', 'Precipitación anual'), ('Cambio proyectado', 'Entre −5 % y +5 %'), ('Periodo', 'Hacia mediados de siglo')],
      'Cómo escribir el intervalo de Copal Sacha'),
 29: ([('Lectura', 'Mejorar el contraste del texto'),
       ('Teclado', 'Permitir seleccionar el botón'),
       ('Revisión', 'Probar cada cambio por separado')],
      'Cada barrera con una respuesta comprobable'),
 30: ([('Martes', 'Edición revisará los rótulos'), ('Miércoles', 'Logística distribuirá las copias'), ('Control', 'Responsable, verbo y material')],
      'Del nombre de la tarea a la acción prevista'),
 31: ([('Tema', 'Un texto acerca de la lectura'), ('Destinatarios', 'Dirigido a cerca de 850 escolares'), ('Prueba', 'Sobre o aproximadamente')],
      'Cómo distinguir tema y cantidad'),
 32: ([('Ambiente', 'El entorno de la reserva'), ('Asunto', 'En torno a su conservación'), ('Espacio', 'En torno a la mesa de trabajo')],
      'Dos escrituras en el boletín de Paracas'),
 33: ([('Recibidas', 'Trece en total'), ('Las demás', '13 − 4 entregadas = 9 guardadas'), ('De más', '13 − 10 necesarias = 3 sobrantes')],
      'Dos cuentas para trece carpetas'),
 34: ([('Prenda', 'Un sobretodo antiguo'), ('Énfasis', 'Sobre todo los botones'), ('Prueba', 'Abrigo o especialmente')],
      'Una reseña del vestuario teatral'),
 35: ([('Destinatario', 'El mismo personaje'), ('Expresión reflexiva', 'Se escribe a sí mismo'), ('Adición', 'Asimismo, deja un dibujo')],
      'Quién recibe la carta y qué más sucede'),
 36: ([('Martes 6', 'Recién llegó la caja'), ('Preparación', 'Aún no se prestan ejemplares'), ('Viernes 9', 'Recién empieza el préstamo')],
      'Llegada y préstamo en el aviso del martes'),
 37: ([('Viñeta', '«Recogemos néctar»'), ('Quién habla', 'Una abeja en nombre del grupo'), ('Panel', 'Las abejas recogen néctar')],
      'De la voz de la abeja a la voz del panel'),
 38: ([('Tarea', 'Reconocer las marcas del rostro'),
       ('Descripción', 'Zonas claras sobre pelaje oscuro'),
       ('Contexto', 'La alimentación va en otro párrafo')],
      'Qué dato necesita quien consulta sin imagen'),
 39: ([('Fila', 'Temperatura del momento'), ('Columna', '13 horas'), ('Cruce', '22 grados, dato simulado')],
      'Dos coordenadas para el dato de práctica'),
 40: ([('Borrador', '«Hace mucho calor»'), ('Duda', '¿Una sola tarde basta?'), ('Revisión', 'Más de lo habitual por varios días seguidos')],
      'Cómo mejorar una definición con una prueba'),
 41: ([('Se retira', 'La repetición del lugar'),
       ('Se conserva', 'La ficha de turno obligatoria'),
       ('Se comprueba', '¿Dónde ingreso y qué presento?')],
      'Dos sugerencias frente al propósito del aviso'),
 42: ([('Dato del MINAM', 'Laguna Llaca, 4474 m de altitud'),
       ('Tarea del aula', 'Comparar el color del agua y del relieve'),
       ('Prueba', '¿Qué mide la cifra y qué hago?')],
      'Una página de atlas para lectores de primero')}
