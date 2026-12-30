"""Textos discontinuos originales para la lectura en tercero de primaria."""
from figures import B, SVG, white, mint, blue, violet, ink, gold, red


def _tabla(s, title, rows):
    s.text(360, 47, title, 30)
    for j, row in enumerate(rows):
        y = 68 + j * 63
        for i, value in enumerate(row):
            x = (24, 245, 470)[i]
            bg = ink if not j else (white if j % 2 else B[1])
            fg = white if not j else (blue if not i else ink)
            s.box(x, y, 220, 59, bg, 8)
            s.text(x + 110, y + 38, value, 25, fg, w=198)


def lect3(code):
    """Las mismas cifras y condiciones aparecen en los pasajes escritos."""
    n = int(code)
    s = SVG(0)
    if n == 17:
        _tabla(s, "Talleres del museo escolar", [
            ["Día", "10 de la mañana", "3 de la tarde"],
            ["Martes", "Arcilla", "Grabado"],
            ["Miércoles", "Grabado", "Tejido"],
            ["Jueves", "Tejido", "Arcilla"]])
    elif n == 18:
        _tabla(s, "Préstamos de libros por semana", [
            ["Tipo de libro", "Semana 1", "Semana 2"],
            ["Cuentos", "12", "9"],
            ["Poemas", "6", "9"],
            ["Historietas", "8", "11"]])
    elif n == 19:
        s.box(21, 17, 678, 309, white, 18)
        s.box(37, 33, 646, 70, mint, 14)
        s.text(360, 80, "¡Dale otra vida al papel!", 38, white)
        s.box(83, 129, 111, 133, B[0], 4, blue, 3)
        s.box(102, 146, 111, 133, white, 4, blue, 3)
        for y in (172, 194, 216):
            s.line(126,y,185,y,blue,4)
        s.flower(188, 253, 38)
        s.text(446, 145, "Viernes · Patio central", 29, violet, w=391)
        s.text(446, 187, "Trae hojas usadas por un lado", 24, ink, w=402)
        s.text(446, 224, "y sin datos personales.", 24)
        s.box(265, 249, 371, 51, B[4], 13)
        s.text(451, 283, "Haremos libretas", 27, ink)
    elif n == 20:
        for j, (title, sub, detail, color) in enumerate((
            ("El mapa perdido", "Aventura", "Un misterio en la feria", blue),
            ("Aves de mi patio", "Guía ilustrada", "Picos y huellas", mint))):
            x = 40 + j*333
            s.box(x, 22, 306, 298, white, 17)
            s.box(x, 22, 306, 60, color, 17)
            s.text(x+153,62,title,29,white,w=273)
            if not j:
                s.path("M120 124 L167 103 L215 123 L256 106 V182 L215 200 L167 180 L120 203 Z",B[0],blue,3)
                s.line(167,103,167,180,blue,2)
                s.line(215,123,215,200,blue,2)
                s.star(235,149,16)
            else:
                s.oval(527,163,56,33,mint)
                s.dot(565,134,29,mint)
                s.dot(573,125,5,ink)
                s.path("M592 127 L620 135 L592 142 Z",gold)
                s.path("M495 150 L449 131 L466 168 Z",mint)
                s.oval(527,166,31,16,"#87d4b5")
                for xx in (513,539):
                    s.line(xx,194,xx,207,ink,3)
                    s.line(xx,207,xx+9,207,ink,3)
            s.text(x+153,250,sub,27,color)
            s.text(x+153,291,detail,23,ink,w=275)
    else:
        raise ValueError(f"No existe la lectura ilustrada {code}")
    return s.out()
