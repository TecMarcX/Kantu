"""Apoyos visuales para evaluar decisiones y contrastar sus consecuencias."""
from figures import SVG, A, B, blue, ink, mint, violet, white, red, gray
from etica_secundaria_dos import etica8
from cantidad_secundaria_dos import cantidad8


def etica9(figura):
    _, tipo, *datos = figura.split()
    if tipo in ('balanza', 'voces', 'camino', 'opciones'):
        return etica8(figura)
    if tipo in ('franjas', 'tabla'):
        return cantidad8(figura)
    tipos = ('canales', 'aforo', 'reserva', 'presupuesto', 'duracion',
             'costos', 'intervalos', 'ensayo', 'reloj')
    datos = [dato.replace('_', ' ') for dato in datos]
    pie = datos.pop()
    s = SVG(tipos.index(tipo) % 5)
    s.box(20, 15, 680, 232, white, 20)

    def numero(x, y, v, color, ancho=155):
        s.text(x, y, v, 37, color, w=ancho)

    def banda(x, y, ancho, grosor, color):
        s.box(x, y, ancho, grosor, color, 8)

    def lectura(x, y, v, color=ink, ancho=200):
        s.text(x, y, v, 25, color, w=ancho)

    if tipo == 'canales':
        s.box(195, 28, 330, 61, B[0], 13)
        s.text(360, 68, 'Rectificación', 30, blue)
        for i, canal in enumerate(datos):
            x = 145 + 215*i
            s.arrow(260+100*i, 94, x, 142, A[i], 5)
            s.box(x-98, 153, 196, 69, B[i], 14)
            lectura(x, 197, canal, A[i], 178)
    elif tipo == 'aforo':
        aforo, entradas, salidas = map(int, datos)
        ocupados = entradas - salidas
        assert aforo == 120 and 0 <= ocupados <= aforo
        for i in range(120):
            x, y = 61+20*(i%20), 62+24*(i//20)
            s.dot(x, y, 8, blue if i < ocupados else white, blue, 2)
        lectura(249, 226, f'Capacidad de {aforo} personas', ancho=393)
        for i, (rotulo, v) in enumerate(zip(('Entradas', 'Salidas'), (entradas, salidas))):
            s.box(475, 31+100*i, 204, 91, B[i], 12)
            lectura(577, 63+100*i, rotulo, A[i])
            numero(577, 106+100*i, v, ink)
    elif tipo == 'reserva':
        for i in range(2):
            x = 202+315*i
            s.box(x-142, 34, 284, 190, B[i], 18)
            lectura(x, 81, datos[2*i], A[i], 259)
            valor = int(datos[2*i+1])
            proporcion = valor / max(int(datos[1]), int(datos[3]))
            s.text(x, 151, valor, 59, ink)
            banda(x-115, 178, 230, 22, white)
            banda(x-115, 178, 230*proporcion, 22, A[i])
    elif tipo == 'presupuesto':
        total, apoyos, precio = map(int, datos)
        ancho = 610 * apoyos / total
        s.text(360, 61, f'Presupuesto de S/ {total}', 31, ink)
        banda(55, 82, 610, 64, blue)
        s.box(55, 82, ancho, 64, mint, 8)
        lectura(55+ancho/2, 122, f'S/ {apoyos}', white, ancho-12)
        lectura(360+ancho/2, 122, 'Saldo para paneles', white, 385)
        lectura(55+ancho/2, 192, 'Apoyos', ink, ancho-6)
        lectura(360+ancho/2, 192, f'Cada panel cuesta S/ {precio}', ink, 367)
    elif tipo == 'duracion':
        cantidades = [int(datos[1]), int(datos[3])]
        unidad = 'segundos' if datos[0] == 'Testimonio' else 'minutos'
        s.text(360, 65, 'Duración en '+unidad, 29, ink)
        inicio = 52
        for i, n in enumerate(cantidades):
            w = 616*n/sum(cantidades)
            banda(inicio, 88, w-3, 69, A[i])
            numero(inicio+w/2, 137, n, white)
            lectura(inicio+w/2, 207, datos[2*i], A[i], w-8)
            inicio += w
    elif tipo == 'costos':
        totales = [int(datos[t+1])+int(datos[t+2]) for t in (0, 3)]
        for x, texto, color in ((263, 'Compra', blue), (488, 'Adicional', violet)):
            s.dot(x-80, 51, 10, color)
            lectura(x, 60, texto, color)
        for i in range(2):
            y = 86+76*i
            lectura(121, y+39, datos[i*3], ink, 150)
            x = 218
            for j, color in enumerate((blue, violet)):
                valor = int(datos[i*3+j+1])
                if not valor:
                    continue
                ancho = 450*valor/max(totales)
                banda(x, y, ancho-3, 56, color)
                lectura(x+ancho/2, y+38, valor, white, ancho-6)
                x += ancho
        lectura(120, 60, 'Soles', gray)
    elif tipo == 'intervalos':
        dias = list(map(int, datos[:4]))
        inicial = int(datos[-1])
        escala = 128/max(dias)
        for i, v in enumerate(dias):
            x = 113+113*i
            banda(x-31, 189-v*escala, 62, v*escala, blue)
            lectura(x, 178-v*escala, v, blue)
            lectura(x, 224, 'ABCD'[i])
        y = 189-inicial*escala
        s.line(49, y, 526, y, red, 4)
        lectura(600, y-9, 'Antes', red)
        lectura(600, y+25, f'{inicial} días', red)
    elif tipo == 'ensayo':
        tramo, pausa, cierre = map(int, datos)
        s.text(360, 59, 'Ensayo en minutos', 29, ink)
        x = 60
        for i in range(8):
            v = tramo if i%2 == 0 else cierre if i == 7 else pausa
            color = blue if i%2 == 0 else violet if i == 7 else mint
            banda(x, 84, v*5-3, 69, color)
            lectura(x+v*2.5-1, 127, v, white, v*5-7)
            x += v*5
        assert x == 660
        for x, nombre, color in ((151, 'Música', blue), (366, 'Pausa', mint), (560, 'Cierre', violet)):
            s.dot(x-70, 202, 10, color)
            lectura(x, 211, nombre, color)
    elif tipo == 'reloj':
        for i, texto in enumerate(('Sin acceso', 'Reposición posible')):
            banda(108+252*i, 87, 249, 64, (red, blue)[i])
            lectura(231+252*i, 127, texto, white, 234)
        for i, hora in enumerate(datos):
            x = 108+252*i
            s.line(x, 73, x, 169, ink, 5)
            s.dot(x, 169, 7, ink)
            s.text(x, 208, hora, 30, ink)
        lectura(360, 55, 'Ventanas de tiempo equivalentes', ink, 450)
    s.cap(pie)
    return s.out()
