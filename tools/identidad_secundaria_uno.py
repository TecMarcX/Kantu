"""Esquemas y diálogos originales para Construye su identidad, 1.º de secundaria.

Cada escena es ficticia. Las barras representan solo los datos de esos ejercicios.
"""

from figures import SVG, drawicon as icono, ink as tinta, white as blanco, gray as gris, B as fondos

colores = ("#185595", "#087360", "#604099", "#a33923", "#844813")
escenas = {
    1: (
        "d|Luis~Quiero narrar, pero me preocupa mi voz.|Compañera~¿Probamos un tramo corto y luego eliges?|Seguir participando con apoyo",
        "🎙️ 🎙️ 📚 🤝",
    ),
    2: (
        "p|Puede decidir~Qué guardar y en qué orden|Necesita acordar~Cómo regresar de un local nuevo|El apoyo depende del tipo de decisión",
        "🗓️ 🗓️ 🔎 🤝",
    ),
    3: (
        "t|Escuchar varias propuestas|Agruparlas por tema|Verificar la síntesis con el equipo|Coordinar desde la escucha",
        "🧩 🗣️ 🧩 📝",
    ),
    4: ("f|20 tomas de una escena|1 imagen elegida|¿Qué quedó fuera del encuadre?", "📷 📷 🪞 💭"),
    5: (
        "p|Lo aprendido~Aprovechar retazos al reparar|Lo elegido~Diseñar portadas de cuaderno|Un mismo valor en dos actividades",
        "🧵 👵 🧵 🎨",
    ),
    6: (
        "d|Adriana~¿Cómo funciona este club de lectura?|Integrante~Te cuento y luego eliges si quieres participar.|Una bienvenida que deja decidir",
        "🏫 🚪 👥 🗓️",
    ),
    7: (
        "p|Fotografía~¿Qué líneas y formas se ven?|Voz de la creadora~¿Cómo decidió trabajar su pieza?|Kené en la vida cultural de Lima",
        "🧵 📷 👩\u200d🎨 🏙️",
    ),
    8: (
        "d|Vendedora~Recuerdo cómo armábamos los puestos.|Visitante~Yo recuerdo los saludos en cada pasillo.|Dos voces para una escena imaginada",
        "🎨 🏞️ 🖌️ 📦",
    ),
    9: (
        "t|Imaginar historias en la comunidad|Escribir en lengua originaria|Compartir el libro con otras escuelas|Cuentos de la Amazonía · Madre de Dios",
        "📚 🌳 📝 📖",
    ),
    10: (
        "p|Dato documentado~Poeta, investigador y difusor cultural|Reacción posible~Quisiera investigar relatos de mi barrio|Nicomedes Santa Cruz como referente",
        "📖 📖 🎙️ 🗞️",
    ),
    11: (
        "p|Uso tradicional~Puno, Moquegua y Tacna|También por migración~Arequipa y Lima, entre otras ciudades|Lugares citados por el Ministerio de Cultura",
        "💬 🗺️ 🏙️ 💬",
    ),
    12: (
        "t|Leer una recomendación oficial|Traducirla a un dibujo claro|Comprobar qué se entendió|Aportes de una brigada escolar",
        "🌱 🌧️ 📝 🗣️",
    ),
    13: (
        "t|Se omite un turno|Félix siente cólera|Puede pedir revisar la lista|Emoción y respuesta en un ensayo",
        "💬 🕐 😠 🗣️",
    ),
    14: (
        "p|Predicción~Tal vez olvide la idea|Ensayo~Hago una pausa y pruebo mi tarjeta|Preparar un recurso para retomar el hilo",
        "🗂️ 🎒 💭 🗂️",
    ),
    15: (
        "d|Milagros~Pensé que se reían de mi error.|Compañera~Se cayó mi títere. ¿Quieres una pausa?|Aclarar lo ocurrido y cuidar el trato",
        "🎭 😳 💬 🔄",
    ),
    16: (
        "b|Antes~6|Con libreta~2|Interrupciones|Reuniones de diez minutos · Caso ficticio",
        "🎉 💡 🗣️ ✍️",
    ),
    17: (
        "p|Ahora se siente abrumado~Ofrecer una pausa acordada|Ahora falta información~Revisar fechas y descripciones|El apoyo cambia con el obstáculo",
        "🧱 🧩 😣 📅",
    ),
    18: (
        "d|Alicia~Me alegra la noticia. Me preocupa la hora.|Compañero~Te inquieta llegar a tiempo, ¿entendí bien?|Parafrasear y dar ocasión de corregir",
        "👂 🤔 👂 🗨️",
    ),
    19: (
        "t|Comprobar que el entorno es seguro|Buscar compañía adulta|Acceder a orientación de salud|Apoyos después de una emergencia",
        "🌧️ 🛡️ 🤝 🏥",
    ),
    20: (
        "d|Joel~No quiero probarlo. Me voy al taller.|Amiga~Voy contigo. Busquemos al responsable.|Una negativa y una salida acompañada",
        "🛡️ 💬 ✋ 🤝",
    ),
    21: (
        "t|Permanecer con el equipo responsable|Avisar al adulto acordado|Confirmar un regreso seguro|Si cambia el plan de una celebración",
        "🎉 🏫 📞 🚪",
    ),
    22: (
        "p|El anuncio muestra~Una persona que celebra|Queda por preguntar~¿Qué pasó con las pérdidas?|Ganancias visibles y riesgo omitido",
        "⚽ 📢 💰 🛡️",
    ),
    23: (
        "b|Semana 1~4|Semana 2~1|Noches con retraso|Dos periodos de cinco días de clase",
        "🌙 🎮 🕒 🌙",
    ),
    24: (
        "d|Integrante~Esos retos del club me hacen sentir mal.|Compañera~Te escucho. ¿Buscamos apoyo juntas?|Hablar en privado sin juzgar la apariencia",
        "🍲 🪞 💬 🏥",
    ),
    25: (
        "p|Pertenencia elegida~Puedo disentir y pedir apoyo|Presión peligrosa~Me amenazan si me retiro|Importa cómo actúa el grupo",
        "🏀 🏀 🛑 👥",
    ),
    26: (
        "t|Reconocer el secreto impuesto|No acudir ni entregar datos|Pedir protección adulta inmediata|No hay que probar un delito para pedir ayuda",
        "🛡️ 🎁 🔒 🤝",
    ),
    27: (
        "b|Cada varón~20|Cada mujer~5|Minutos de práctica|Reparto inicial en un equipo ficticio",
        "🧰 ⚙️ 📝 🔄",
    ),
    28: (
        "p|Referentes diversos~¿Qué caminos conozco?|Acceso al taller~¿Dónde puedo probar una actividad?|Visibilidad y oportunidad para elegir",
        "🔭 🔬 🗞️ 🧭",
    ),
    29: (
        "d|Capitán~Necesito un momento después del partido.|Compañero~De acuerdo. Si quieres hablar, aquí estoy.|Validar también permite guardar silencio",
        "🗨️ 😢 👂 🤝",
    ),
    30: (
        "b|Fabiola~40|Hugo~10|Minutos de tareas|Dos tareas cada uno · Ejemplo de un día",
        "🕒 🧹 🕒 📚",
    ),
    31: (
        "b|Mujeres~2|Varones~4|Turnos utilizables|Calendario de práctica con cruces de horario",
        "🏐 🏐 🗓️ 🔍",
    ),
    32: (
        "p|Presencia~¿Quién aparece en la escena?|Participación~¿Quién propone, decide o cuida?|Dos lecturas de una misma imagen",
        "📢 📰 🧑\u200d🔬 🎤",
    ),
    33: (
        "d|Valeria~Hoy me gustaría que me escucharas.|Raúl~Tengo diez minutos. ¿Ahora o al terminar?|Una amistad deja espacio a las dos personas",
        "🤝 🎧 🗨️ 🕒",
    ),
    34: (
        "d|Kiara~Prefiero que continuemos como amigos.|Javier~Gracias por decírmelo. Respeto tu decisión.|Una respuesta que merece respeto",
        "💌 💬 👂 🌱",
    ),
    35: (
        "p|Emoción~Me preocupa perder una amistad|Conducta de control~Exigir que deje su taller|El malestar no justifica vigilar",
        "🔒 💭 📱 🤝",
    ),
    36: (
        "p|Recuerdo privado~Dos amigas guardan la imagen|Exposición pública~Otra finalidad y otra audiencia|El alcance de una autorización",
        "📱 📸 👥 📢",
    ),
    37: (
        "t|Observar el paso atrás|Detener el acercamiento|Saludar con un gesto a distancia|Un saludo puede cambiar cada día",
        "✋ 👣 ✋ 👋",
    ),
    38: (
        "p|Decisión personal~Terminar un vínculo afectivo|Acuerdo escolar~Coordinar las partidas del taller|Separar la relación de la actividad compartida",
        "🌿 💬 🕒 🛡️",
    ),
    39: (
        "t|Averiguar qué servicio existe|Consultar cómo se solicita|Preguntar por la privacidad|Preparar una consulta de salud",
        "🏥 🏥 📝 🔒",
    ),
    40: (
        "t|Contar con un espacio privado|Disponer de agua y jabón para las manos|Retomar o pedir apoyo según necesidad|Cuidarse durante la jornada escolar",
        "🧼 🚪 💧 🤝",
    ),
    41: (
        "p|Pregunta de prevención~¿Dónde recibo orientación?|Decisión propia~Puedo esperar y pedir apoyo|Informarse no crea una obligación",
        "📘 📘 💬 🏥",
    ),
    42: (
        "t|Orientación para comprender|Vacunación para prevenir riesgos específicos|Evaluación para atender una duda personal|Servicios con propósitos diferentes",
        "🩺 📚 🛡️ 🏥",
    ),
    43: (
        "t|Reconocer un pedido indebido|Ponerse a salvo sin enfrentar a nadie|Acudir de inmediato a otro adulto seguro|La obligación de cuidar recae en los adultos",
        "🛡️ 🎁 ⚠️ 🛡️",
    ),
    44: (
        "d|Estudiante~Tengo miedo y necesito ayuda.|Compañera~Te creo. Busquemos a una persona adulta segura.|Escuchar sin pedir detalles",
        "👂 🗨️ 🛡️ 🤝",
    ),
    45: (
        "t|Buscar resguardo inmediato|Activar ayuda adulta o de emergencia|Acceder sin demora a atención de salud|Las ayudas pueden coordinarse a la vez",
        "🏫 🛡️ 🤝 🏥",
    ),
}


def _simbolo(lienzo, x, y, signo, tamano):
    if not icono(lienzo, x, y, signo, tamano):
        raise ValueError(f"El símbolo {signo} no está disponible en el material local")


def _personaje(lienzo, x, y, turno, tono):
    """Miradas enfrentadas y expresiones acordes a la situación."""
    piel = (("#f5c39f", "#f0ac76"), ("#d69c76", "#a96144"), ("#98603e", "#77452e"))[tono % 3]
    cabello = ("#3d3033", "#53372f", "#2e2e39")[(tono + 1) % 3]
    lienzo.dot(x, y, 44, fondos[turno])
    lienzo.path(f"M{x-34} {y+36} q 34 -40 68 0 q -34 16 -68 0 Z", colores[turno])
    lienzo.box(x - 9, y + 8, 18, 19, piel[1], 4)
    lienzo.oval(x, y - 7, 27, 29, cabello)
    lienzo.oval(x, y - 3, 24, 25, piel[0])
    lienzo.path(f"M{x-24} {y-9} q 0 -25 24 -23 q 25 0 25 24 q -16 -1 -20 -13 q -11 13 -29 12 Z", cabello)
    if tono % 2 == 0:
        for j, h in enumerate([3, 0, 3, 0, 4]):
            lienzo.dot(x - 19 + 9.5 * j, y - 28 + h, 7.8, cabello)
    for desplazamiento in (-10, 10):
        lienzo.dot(x + desplazamiento + (2 if turno == 0 else -2), y - 1, 2.6, "#362e2b")
    numero = tono - turno
    curva = (
        -4
        if turno == 0 and numero in (15, 24, 29, 44)
        else (0 if numero in (1, 18, 20, 24, 29, 33, 34, 44) else 3)
    )
    lienzo.path(f"M{x-6} {y+10} q6 {curva} 12 0", "none", "#532820", 2)


def _conversacion(lienzo, numero, parlamentos):
    for j, linea in enumerate(parlamentos):
        nombre, frase = linea.split("~")
        x = 81 if j == 0 else 639
        centro = 394 if j == 0 else 326
        inicio = centro - 247
        y = 72 + 119 * j
        _personaje(lienzo, x, y, j, numero + j)
        fondo = fondos[j]
        lienzo.box(inicio, y - 51, 494, 102, fondo, 21)
        lienzo.path(("M151 62 L127 79 L160 83Z" if not j else "M567 177 L593 194 L565 204Z"), fondo)
        lienzo.text(inicio + 24, y - 20, nombre, 20, colores[j], True, 434, "start")
        lienzo.lines(centro, y + 14, frase, 444, 58, 22, tinta, True, 2)


def _comparacion(lienzo, numero, partes, simbolos):
    eleccion = {
        7: (0, 1),
        10: (0, 2),
        11: (0, 1),
        14: (1, 2),
        17: (1, 2),
        22: (0, 1),
        25: (0, 1),
        28: (0, 2),
        32: (0, 2),
        35: (0, 1),
        38: (0, 1),
        41: (2, 1),
    }
    pareja = eleccion.get(numero, (0, 2))
    for j, cadena in enumerate(partes):
        titulo, desc = cadena.split("~")
        x = 192 + 336 * j
        indice = (j + numero % 3) % 3
        lienzo.box(x - 156, 21, 312, 220, fondos[indice], 16)
        lienzo.dot(x, 76, 41, blanco)
        _simbolo(lienzo, x, 76, simbolos[pareja[j]], 59)
        lienzo.text(x, 150, titulo, 24, colores[indice], True, 288)
        lienzo.lines(x, 194, desc, 277, 76, 22, tinta, False, 3)


def _secuencia(lienzo, numero, pasos, simbolos):
    if numero in (12, 19, 21, 26, 40, 42, 43, 45):
        for j, (paso, dibujo) in enumerate(zip(pasos, simbolos)):
            y = 56 + j * 76
            if j < 2:
                lienzo.line(66, y, 66, y + 76, "#bacfdb", 5)
            lienzo.box(106, y - 32, 573, 64, fondos[j], 11)
            lienzo.dot(66, y, 22, colores[j])
            lienzo.text(66, y + 7, j + 1, 22, blanco)
            _simbolo(lienzo, 144, y, dibujo, 44)
            lienzo.text(185, y + 8, paso, 23, tinta, True, 473, "start")
    else:
        for j, (paso, dibujo) in enumerate(zip(pasos, simbolos)):
            x = 137 + j * 223
            lienzo.dot(x, 83, 53, fondos[j])
            _simbolo(lienzo, x, 82, dibujo, 68)
            if j:
                lienzo.arrow(x - 153, 84, x - 70, 84, gris, 4)
            lienzo.lines(x, 188, paso, 196, 91, 23, colores[j], True, 3)


def _barras(lienzo, numero, datos):
    titulo = datos[-1]
    pares = [(rotulo, int(valor)) for rotulo, valor in (item.split("~") for item in datos[:2])]
    intervalo = {16: 1, 23: 1, 27: 5, 30: 10, 31: 1}[numero]
    tope = 5 if numero == 23 else max(v for _, v in pares)
    escala = 405 / tope
    lienzo.text(360, 42, titulo, 23)
    for valor in range(0, tope + 1, intervalo):
        x = 199 + escala * valor
        lienzo.line(x, 63, x, 199, gris if not valor else "#cfdee7", 2)
        lienzo.text(x, 229, valor, 19, gris)
    for j, (nombre, valor) in enumerate(pares):
        y = 97 + 68 * j
        lienzo.text(179, y + 8, nombre, 22, colores[j], True, 149, "end")
        lienzo.box(199, y - 20, escala * valor, 40, colores[j], 1)
        lienzo.text(229 + escala * valor, y + 8, valor, 22, colores[j])


def _seleccion(lienzo, datos):
    for j in range(20):
        x, y = 41 + (j % 5) * 60, 27 + (j // 5) * 41
        elegido = j == 7
        lienzo.box(
            x,
            y,
            51,
            34,
            ("#bbe0fb" if elegido else "#e1e8f0"),
            5,
            (colores[2] if elegido else gris),
            (4 if elegido else 1),
        )
        lienzo.dot(x + 35, y + 10, 6, ("#f49017" if elegido else "#a4b2c3"))
        lienzo.path(f"M{x+3} {y+31} l 14 -21 13 13 5 -4 13 12 Z", (colores[1] if elegido else "#8193a4"))
    lienzo.arrow(351, 109, 434, 109, colores[2], 5)
    lienzo.box(455, 28, 206, 154, "#bbe0fb", 11, colores[2], 4)
    lienzo.dot(596, 72, 26, "#f49017")
    lienzo.path("M466 170 L523 74 L576 133 L596 115 L650 170 Z", colores[1])
    for x, rotulo in [(185, datos[0]), (554, datos[1])]:
        lienzo.text(x, 224, rotulo, 22, colores[2], True, 292)


def identidad7(clave):
    numero = int(clave)
    contenido, simbolos = escenas[numero]
    tipo, *datos, pie = contenido.split("|")
    lienzo = SVG((numero - 1) // 6 % 5)
    lienzo.box(18, 10, 684, 241, blanco, 16)
    iconos = simbolos.split()[1:]
    if tipo == "d":
        _conversacion(lienzo, numero, datos)
    elif tipo == "p":
        _comparacion(lienzo, numero, datos, iconos)
    elif tipo == "t":
        _secuencia(lienzo, numero, datos, iconos)
    elif tipo == "b":
        _barras(lienzo, numero, datos)
    elif tipo == "f":
        _seleccion(lienzo, datos)
    else:
        raise ValueError("Esquema sin definir")
    lienzo.cap(pie)
    return lienzo.out()
