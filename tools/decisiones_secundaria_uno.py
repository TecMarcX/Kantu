"""Dilemas para primer grado. Los esquemas representan casos ficticios y de lectura."""
from figures import SVG, A, drawicon, ink, white, violet

def etica7(figura):
    _, forma, *frases = figura.split()
    frases = [texto.replace('_', ' ') for texto in frases]
    lienzo = SVG(0 if forma == 'voces' else 1 if forma == 'camino' else 2 if forma == 'balanza' else 4)
    pie = frases.pop()
    if forma == 'voces':
        for indice, (persona, palabras) in enumerate(zip(frases[::2], frases[1::2])):
            x = 20 + 349 * indice
            color = A[indice]
            lienzo.box(x, 19, 329, 135, white, 25)
            lienzo.path(f'M{x+38} 149 l4 27 34 -27 Z', white)
            lienzo.lines(x + 164, 86, '«' + palabras + '»', 292, 110, 29, n=3)
            drawicon(lienzo, x + 53, 209, '🗨️', 52)
            lienzo.text(x + 193, 217, persona, 27, color, w=222)
    elif forma == 'balanza':
        lienzo.path('M360 115 l-69 119 h138 Z', violet)
        lienzo.line(143, 118, 577, 118, ink, 11)
        lienzo.dot(360, 118, 22, white, ink, 8)
        for i, (valor, accion) in enumerate(zip(frases[::2], frases[1::2])):
            x = 148 + i * 424
            lienzo.box(x - 128, 25, 256, 64, A[i], 20)
            lienzo.text(x, 66, valor, 27, white, w=224)
            lienzo.line(x, 118, x, 152, ink, 5)
            lienzo.box(x - 127, 144, 254, 95, white, 22)
            lienzo.lines(x, 193, accion, 222, 76, 28, n=2)
    elif forma == 'camino':
        for i, (etapa, paso) in enumerate(zip(frases[::2], frases[1::2])):
            x = i * 236 + 124
            if i < 2:
                lienzo.arrow(x + 46, 54, x + 190, 54, ink, 5)
            lienzo.dot(x, 54, 33, A[i])
            lienzo.text(x, 66, i + 1, 34, white)
            lienzo.box(x - 105, 99, 210, 147, white, 19)
            lienzo.text(x, 134, etapa, 26, A[i], w=188)
            lienzo.lines(x, 193, paso, 184, 92, 26, n=3)
    elif forma == 'opciones':
        lienzo.box(22, 39, 185, 193, ink, 18)
        drawicon(lienzo, 115, 84, '🔎', 60)
        lienzo.lines(115, 170, frases[0], 160, 87, 24, white, n=3)
        for i in (0, 1):
            y = 77 + 117 * i
            lienzo.arrow(211, 134, 275, y, ink, 5)
            lienzo.box(292, y - 51, 404, 102, white, 17)
            lienzo.text(494, y - 13, frases[2 * i + 1], 25, A[i], w=366)
            lienzo.lines(494, y + 21, frases[2 * i + 2], 377, 49, 23, n=2)
    else:
        raise ValueError(figura)
    lienzo.cap(pie)
    return lienzo.out()

