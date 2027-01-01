"""Escenas históricas y modelos para trabajar con fuentes de los siglos XVII a XIX."""
from math import pi, cos, sin
from figures import SVG, A, B, ink, gray, blue, violet, red, gold, white, mint
from cantidad_secundaria_tres import cantidad9
from mundo_secundaria_dos import mundo8


def mundo9(figura):
    _, tipo, *datos = figura.split()
    if tipo in {'tabla', 'franjas'}:
        return cantidad9(figura)
    escenas = ('palacio', 'parlamento', 'orbita', 'telescopio', 'reloj', 'constitucion',
               'taller', 'vapor', 'horno', 'ferrocarril', 'urna', 'periodico', 'carta', 'ciudad', 'registro')
    if tipo not in escenas:
        return mundo8(figura)
    datos = [p.replace('_', ' ') for p in datos]
    assert len(datos) == 5
    s = SVG(escenas.index(tipo) % 5)
    tinta, cobre, piedra, lino = '#512e25', '#ae5838', '#e5af74', '#ffefcb'
    cielo, humo, campo = '#a5e0f4', '#c9d8e2', '#6fa866'
    s.box(17, 14, 328, 232, white, 21)
    for i in range(2):
        y = 14 + 120*i
        s.box(360, y, 340, 112, white, 18)
        s.text(530, y+38, datos[2*i], 25, A[i], w=311)
        s.text(530, y+84, datos[2*i+1], 32, ink, w=313)

    def rueda(x, y, r, color):
        s.dot(x, y, r, white, color, 8)
        for i in range(8):
            angulo = i*pi/4
            s.line(x, y, x+(r-1)*cos(angulo), y+(r-1)*sin(angulo), color, 4)
        s.dot(x, y, r/5, tinta)

    if tipo == 'palacio':
        s.box(32, 28, 298, 202, cielo, 14)
        s.box(32, 187, 298, 43, campo, 9)
        s.path('M144 190 L83 230 H280 L217 190 Z', lino)
        for x, y, w in [(44, 114, 274), (118, 81, 126)]:
            s.box(x, y, w, 194-y, piedra, 1, cobre, 3)
            s.path(f'M{x-4} {y} h{w+8} l-17 -35 h{-w+26}Z', ink)
            s.line(x-2, y+6, x+w+2, y+6, lino, 6)
            for k in range(x+10, x+w-8, 23):
                s.box(k, y+15, 11, 25, tinta, 5)
                s.box(k, y+49, 11, 24, tinta, 4)
        s.path('M119 81 L181 42 L243 81 Z', lino, cobre, 3)
        s.dot(181, 66, 10, gold, cobre, 2)
        s.path('M160 193 V149 A21 21 0 0 1 202 149 V193 Z', tinta)
        for x in (125, 144, 218, 237):
            s.box(x-5, 101, 10, 88, lino, 2)
    elif tipo == 'parlamento':
        s.box(35, 28, 292, 200, lino, 14)
        s.box(51, 42, 260, 172, '#227059', 11)
        for i in range(2):
            for j in range(6):
                x, y = 80+40*j, 68+121*i
                s.box(x-17, y-14, 34, 28, '#174936', 7)
                s.dot(x, y, 9, gold if j%3 == i else white)
        s.box(83, 114, 165, 30, piedra, 5, tinta, 4)
        for x in (99, 133, 167, 201):
            s.box(x, 119, 25, 18, white, 2)
        s.box(265, 102, 35, 54, tinta, 7)
        s.dot(282, 129, 11, gold)
    elif tipo == 'orbita':
        s.box(32, 28, 298, 203, ink, 15)
        for x, y in ((55, 70), (96, 205), (214, 44), (269, 192), (298, 113), (71, 156)):
            s.star(x, y, 8, white)
        for r in (58, 85):
            s.dot(181, 129, r, 'none', cielo, 3)
        s.dot(181, 129, 31, gold, '#ffe794', 6)
        s.dot(251, 81, 20, blue, white, 2)
        s.path('M236 82 L241 68 L256 71 L250 80 L259 86 L247 97Z', mint)
        s.arrow(267, 122, 256, 157, white, 4)
    elif tipo == 'telescopio':
        s.box(32, 28, 298, 202, ink, 14)
        for x, y, r in ((64, 70, 5), (102, 48, 6), (142, 56, 5), (267, 141, 5)):
            s.dot(x, y, r, white)
        s.dot(277, 68, 25, piedra)
        s.path('M257 59 Q277 68 297 58 M258 77 Q277 86 297 76', l=cobre, lw=5)
        for x in (115, 164, 214):
            s.line(164, 134, x, 211, lino, 7)
        s.path('M78 159 L221 83 L236 110 L94 182Z', gold, tinta, 2)
        s.path('M196 90 L231 72 L251 112 L216 130Z', cobre, lino, 3)
        s.line(77, 172, 59, 182, white, 10)
        s.dot(164, 134, 11, cobre, white, 3)
    elif tipo == 'reloj':
        for i, h in enumerate((0, 3)):
            x, y = 105+152*i, 124
            s.dot(x, y, 68, B[i], A[i], 5)
            for j in range(12):
                a = j*pi/6
                s.dot(x+55*cos(a), y+55*sin(a), 3, A[i])
            s.line(x, y, x, y-45, gray, 5)
            s.line(x, y, x+(35 if h else 0), y-(0 if h else 33), A[i], 8)
            s.dot(x, y, 7, ink)
            s.text(x, 226, ('12 h', '15 h')[i], 26, A[i])
    elif tipo == 'constitucion':
        for i in range(2):
            x = 41+140*i
            s.path(f'M{x} 50 q70 -30 140 0 v179 q-70 -28 -140 0Z', cobre, tinta, 5)
            s.path(f'M{x+5} 55 q65 -26 130 0 v158 q-65 -25 -130 0Z', lino)
            for j in range(6):
                y = 84+20*j
                s.path(f'M{x+21} {y} q51 -16 98 0', l=tinta, lw=4)
        s.path('M247 180 L242 226 L254 216 L262 226 L269 180Z', red)
        s.dot(258, 169, 24, red, white, 3)
        s.star(258, 169, 13)
    elif tipo == 'taller':
        s.box(43, 184, 276, 19, tinta, 3)
        for x in (63, 300):
            s.box(x-8, 200, 16, 24, cobre, 2)
        rueda(109, 112, 60, cobre)
        s.line(109, 112, 109, 191, tinta, 10)
        for j in range(5):
            x = 184+28*j
            s.line(x, 46, x, 185, tinta, 5)
            s.box(x-10, 86-6*(j%2), 20, 59, piedra, 8)
            for y in range(91, 135, 10):
                s.line(x-8, y+2, x+8, y-3, lino, 4)
            s.line(109, 112, x, 51, gray, 2)
        s.box(168, 156, 144, 17, cobre, 4)
    elif tipo == 'vapor':
        s.box(37, 207, 288, 16, tinta, 4)
        s.box(139, 93, 43, 117, piedra, 4, cobre, 3)
        s.path('M128 101 L159 57 L194 101Z', cobre)
        s.line(62, 57, 255, 94, cobre, 14)
        s.dot(159, 75, 10, tinta)
        s.line(62, 57, 62, 165, gray, 8)
        s.box(40, 131, 68, 74, blue, 7)
        s.box(47, 145, 54, 47, cielo, 4)
        s.line(48, 157, 100, 157, ink, 8)
        rueda(255, 150, 55, cobre)
        s.line(255, 94, 280, 160, gray, 7)
        s.dot(280, 160, 7, ink)
    elif tipo == 'horno':
        s.box(31, 28, 300, 201, '#233963', 14)
        for j in range(4):
            s.oval(169+30*j, 64-5*j, 25+j*6, 13+2*j, humo)
        s.path('M60 217 L100 157 L130 75 H217 L251 157 L293 217Z', cobre)
        for x, y, w in ((120, 76, 104), (104, 111, 139), (90, 148, 170)):
            s.line(x, y, x+w, y, piedra, 7)
        s.path('M117 217 V184 Q174 108 231 184 V217Z', tinta)
        s.path('M145 216 Q116 193 151 181 L153 197 L176 161 L191 191 L206 179 Q228 203 199 216Z', gold)
        s.path('M157 216 L176 186 L193 216Z', lino)
    elif tipo == 'ferrocarril':
        s.box(33, 28, 296, 201, cielo, 12)
        s.line(45, 207, 319, 207, tinta, 7)
        s.box(64, 117, 216, 60, '#126e65', 17)
        s.box(207, 83, 84, 94, '#146259', 3)
        s.box(219, 94, 60, 38, lino, 7)
        s.box(198, 76, 100, 12, tinta, 4)
        s.path('M89 119 L81 77 L123 77 L114 119Z', ink)
        for i in range(4):
            s.oval(100+31*i, 58-3*i, 19+5*i, 11+2*i, white)
        s.line(55, 165, 299, 165, cobre, 10)
        for x in (97, 171, 248):
            rueda(x, 176, 27, ink)
        s.line(92, 175, 254, 175, piedra, 6)
    elif tipo == 'urna':
        s.path('M78 126 L113 79 H255 L289 126Z', B[0], blue, 4)
        s.box(78, 126, 211, 96, blue, 5)
        s.line(122, 104, 246, 104, ink, 9)
        s.path('M136 104 L119 47 L219 29 L236 104Z', lino, cobre, 4)
        s.path('M156 69 L173 83 L199 51', l=mint, lw=9)
        s.box(114, 148, 137, 51, white, 5)
        s.text(182, 184, 'VOTO', 28, blue)
    elif tipo == 'carta':
        s.box(51, 98, 260, 122, piedra, 7, cobre, 3)
        s.path('M51 98 L181 29 L311 98Z', cobre)
        s.box(84, 56, 194, 143, lino, 4, tinta, 3)
        for j in range(5):
            s.line(106, 75+j*16, 246-34*(j%2), 75+j*16, gray, 4)
        s.path('M51 98 L181 175 L311 98 V220 H51Z', piedra, cobre, 3)
        s.path('M51 220 L181 149 L311 220Z', '#f8c972', cobre, 3)
        s.dot(181, 156, 22, red, white, 3)
        s.star(181, 156, 12, white)
    elif tipo == 'ciudad':
        s.box(33, 26, 296, 206, cielo)
        for i in range(3):
            x = 46+90*i
            s.box(x+12, 52+10*i, 17, 61, tinta, 1)
            s.box(x, 113, 90, 100, cobre if i != 1 else piedra, 0)
            s.path(f'M{x-2} 113 l47 -40 l47 40Z', ink)
            for j in range(3):
                s.box(x+9+27*j, 128, 16, 24, lino, 2)
            s.box(x+33, 171, 25, 42, tinta, 3)
        s.line(40, 215, 321, 215, gray, 9)
    elif tipo == 'registro':
        for i, numero in enumerate((5, 2, 4)):
            x = 94+86*i
            for j in range(numero):
                y = 200-26*j
                s.oval(x, y+7, 38, 17, cobre)
                s.oval(x, y, 38, 17, gold)
                s.oval(x, y, 30, 12, piedra)
                s.oval(x, y, 26, 9, gold)
        s.line(40, 226, 320, 226, tinta, 4)
    elif tipo == 'periodico':
        s.box(47, 41, 276, 190, ink, 9)
        s.box(37, 31, 276, 190, lino, 9, cobre, 3)
        s.text(174, 75, 'MERCURIO', 31, tinta)
        s.line(59, 87, 293, 87, cobre, 5)
        for i in range(3):
            for j in range(7):
                x = 60+81*i
                s.line(x, 106+j*16, x+62-5*((i+j)%3), 106+j*16, tinta, 4)
    s.cap(datos[-1])
    return s.out()
