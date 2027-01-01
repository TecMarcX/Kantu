"""Esquemas para cotejar alternativas, umbrales y flujos de efectivo en tercero."""
from figures import SVG, A, B, ink, white, gray, mint, red


def caja9(figura):
    _, modo, *datos = figura.split()
    datos = [s.replace('_', ' ') for s in datos]
    pie = datos.pop()
    s = SVG(1 if modo in ('margen', 'reparto') else 0)
    s.box(21, 17, 678, 232, white, 20)
    numero = lambda v: float(v.replace('−', '-').replace(',', '.'))
    if modo == 'margen':
        # Una columna a cada lado de la línea de cero, con rótulos con signo.
        titulo, *datos = datos
        rotulos, valores = datos[::2], datos[1::2]
        assert len(rotulos) == len(valores) == 3
        maximo = max(abs(numero(n)) for n in valores)
        s.text(360, 53, titulo, 28, ink, w=620)
        s.line(390, 70, 390, 230, gray, 3)
        for i, (nombre, valor) in enumerate(zip(rotulos, valores)):
            y = 94 + 55*i
            n = numero(valor)
            color = red if n < 0 else mint if n > 0 else ink
            s.text(179, y+9, nombre, 24, ink, w=136, align='end')
            largo = 175*abs(n)/maximo
            if n:
                s.box(390-(largo if n < 0 else 0), y-13, largo, 26, color, 6)
            else:
                s.dot(390, y, 9, ink)
            s.text(676, y+9, valor, 26, color, w=95, align='end')
    elif modo == 'reparto':
        titulo, *datos = datos
        valores = list(map(numero, datos[1::2]))
        assert len(valores) == 3 and min(valores) >= 0
        x = 54
        s.text(360, 59, titulo, 28, ink, w=620)
        for i, (nombre, n) in enumerate(zip(datos[::2], valores)):
            ancho = n*612/sum(valores)
            if ancho:
                s.box(x, 86, ancho, 49, A[i], 1)
            x += ancho
            s.dot(94+204*i, 174, 9, A[i])
            s.text(166+204*i, 183, nombre, 25, ink, w=120)
            s.text(156+204*i, 226, datos[2*i+1], 30, A[i], w=175)
    elif modo == 'registro':
        assert len(datos) == 9
        for i, (clave, cantidad, importe) in enumerate(zip(datos[::3], datos[1::3], datos[2::3])):
            y = 65+i*68
            s.box(43, y-29, 634, 58, B[i], 12)
            s.text(62, y+9, clave, 25, ink, w=175, align='start')
            s.text(369, y+9, cantidad, 26, ink, w=216)
            s.text(655, y+9, importe, 28, A[i], w=155, align='end')
    elif modo == 'pasos':
        assert len(datos) == 6
        s.line(140, 125, 580, 125, gray, 4)
        for i, (momento, valor) in enumerate(zip(datos[::2], datos[1::2])):
            x = 141+219*i
            s.text(x, 76, momento, 26, ink, w=193)
            s.dot(x, 125, 24, A[i])
            s.text(x, 134, i+1, 26, white)
            s.box(x-94, 167, 188, 55, B[i], 10)
            s.text(x, 206, valor, 31, A[i], w=172)
    else:
        raise ValueError(figura)
    s.cap(pie)
    return s.out()
