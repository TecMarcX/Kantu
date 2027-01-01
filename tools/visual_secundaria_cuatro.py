"""Estudios gráficos propios para cincuenta y cuatro talleres de cuarto de secundaria."""
from math import pi, cos, sin
from tecnologia_quinto import (
    SVG, blanco, tinta, azul, verde, oro, gris, cielo, agua, menta, arena,
    rosa, lila, madera, linea, texto,
)

papel = '#fff7de'
mar = '#165276'
arcilla = '#b54127'
bosque = '#176853'
sol = '#f6b544'
celeste = '#3d95ad'
piedra = '#a5b3c5'
claro = '#e9eff4'
tierra = '#b86935'
morado = '#76519d'


def grupo(d, propiedad):
    d.add(f'<g transform="{propiedad}">')


def fin(d):
    d.add('</g>')


def rotulo(d, x, y, dato, ancho=150, color=tinta, tamano=20):
    texto(d, x, y, dato, ancho, color, tamano)


def costa(d):
    d.box(16, 30, 168, 112, agua, 0)
    d.path('M16 30 H184 V41 L138 52 L104 81 L80 76 L58 100 L46 142 H16 Z', tierra)
    d.path('M16 30 H184 V35 L132 42 L99 68 L77 60 L52 82 L25 134 H16 Z', arena)


def cumbre(d, tonos):
    cielo_local, fondo, agua_local, nieve = tonos
    d.box(14, 28, 172, 120, cielo_local, 1)
    d.path('M14 91 L46 41 L81 74 L123 34 L186 99 V148 H14 Z', fondo)
    d.path('M26 72 L46 41 L68 62 L50 57 L43 66 L39 60 Z M100 56 L123 34 L151 63 L123 55 L116 62 L115 53 Z', nieve)
    d.path('M14 110 Q44 87 93 100 T186 93 V148 H14 Z', agua_local)


def paisaje(d, n, i):
    if n == 1:
        costa(d)
        if i == 1:
            for j in range(7):
                d.line(16+28*j, 30, 16+28*j, 142, mar, 1.3)
            for j in range(5):
                d.line(16, 30+28*j, 184, 30+28*j, mar, 1.3)
            for x, y in [(80,76), (104,81), (58,100)]:
                d.dot(x, y, 4, arcilla, blanco, 1)
        if i == 2:
            d.path('M53 141 L66 105 L82 86 L105 90 L144 57 L181 47', 'none', blanco, 6)
            for j in range(4):
                d.path(f'M{75+22*j} {132-12*j} q10 -8 18 -1', 'none', mar, 2)
    elif n == 2:
        d.box(4, 24, 192, 132, papel, 3)
        d.box(4, 24, 102, 132, menta, 0)
        for j, (y, inicio) in enumerate([(50,35),(80,48),(130,80)]):
            d.line(6, inicio, 106, y, bosque, 7)
            if i:
                d.dot(106, y, 5, arcilla)
                d.line(113, y+.07*(y-inicio), 141, y+.35*(y-inicio), arcilla, 4)
            if i == 2:
                d.path(f'M106 {y} l35 {.35*(y-inicio)} q26 5 51 -7', 'none', bosque, 6)
        d.line(106, 19, 106, 160, tinta, 1.3)
    elif n == 3:
        cumbre(d, [(cielo, gris, celeste, blanco), (claro, tinta, piedra, claro), (arena, mar, celeste, blanco)][i])
        for j, c in enumerate([(gris,celeste,blanco), (tinta,piedra,claro), (mar,celeste,arena)][i]):
            d.box(50+j*34, 153, 30, 14, c, 2, linea, 1)
    elif n == 4:
        d.box(9, 19, 182, 141, cielo, 3)
        if i:
            for j, c in enumerate(['#cedfeb','#bfcedd','#abbfd1','#9db5ca']):
                d.path(f'M9 {99+j*2} L63 {41+j*3} L105 77 L137 {51+j*3} L191 93 V158 H9 Z', c)
        else:
            d.path('M9 100 L63 41 L105 77 L137 51 L191 93 V158 H9 Z', mar)
        if i != 1:
            d.path('M9 107 Q56 81 191 113 V160 H9 Z', bosque)
            d.path('M72 160 Q169 128 97 101 Q177 126 120 160 Z', arena)
        else:
            d.path('M9 128 Q90 94 190 117 V160 H9 Z', '#7c9bad')
    elif n == 5:
        d.box(15, 16, 170, 145, agua, 5)
        for y in [35,53,71,100,127,143]:
            d.path(f'M18 {y} q30 -5 60 0 t55 0 t45 0', 'none', celeste, 2)
        d.path('M37 161 L109 55 L163 161 Z', [tierra,blanco,mar][i], tinta, 2)
        if i == 0:
            d.path('M57 161 L107 79 L143 161', arena, madera, 4)
        if i == 2:
            for x,y in [(109,82),(88,128),(115,143),(130,122),(72,145)]:
                d.star(x, y, 7)
    elif n == 6:
        d.box(14, 22, 172, 136, menta, 2)
        d.path('M16 64 Q36 121 70 94 T108 85', 'none', azul, 15)
        d.box(14, 22, 95, 136, 'none', 0, tinta, 2)
        if i:
            d.add(f'<path d="M108 85 Q{129 if i==1 else 152} {50 if i==1 else 147} 184 {44 if i==1 else 122}" fill="none" stroke="{mar}" stroke-width="10" stroke-dasharray="9 6"/>')
            d.dot(108, 85, 5, arcilla)


def tono(d, n, i):
    if n == 7:
        d.box(17, 28, 166, 127, [tinta,papel,blanco][i], 5, linea, 2)
        if i == 2:
            d.box(19, 30, 81, 123, tinta, 0)
            d.box(100, 30, 81, 123, papel, 0)
        d.box(49 if i != 2 else 24, 69, 102 if i != 2 else 152, 45, '#b38948', 0)
    elif n == 8:
        d.box(11, 22, 178, 134, papel, 5)
        ancho,radio = [(17,7),(17,7),(8,3.6)][i]
        for j in range(4):
            for k in range(10):
                c = oro if (10*j+k) % (2 if i == 0 else 4)==0 else azul
                d.dot(100+(k-4.5)*ancho, 88+(j-1.5)*ancho, radio, c)
    elif n == 9:
        puntos = [(18,73),(34,45),(62,27),(100,20),(138,27),(166,45),(182,73)]
        for j,(x,y) in enumerate(puntos):
            if j and i:
                d.path(f'M100 151 L{x} {y} L{puntos[j-1][0]} {puntos[j-1][1]} Z', arcilla if i == 2 and j%2==0 else arena)
            d.line(100,151,x,y,madera,2.7)
        d.dot(100,151,6,tierra)
    elif n == 10:
        d.box(10, 27, 180, 123, cielo, 2)
        d.path('M10 106 Q49 38 101 79 Q165 109 190 57 V150 H10 Z', ['#e6ac40','#78542d','#c6b080'][i])
        d.oval(99,128,37,10,mar)
        d.dot(146,51,13,sol)
        rotulo(d, 100, 173, ['Valor 4','Valor 2','Valor 4'][i])
    elif n == 11:
        d.box(20, 14, 160, 149, tinta, 7)
        d.path('M63 158 Q59 138 81 126 L80 111 Q54 94 64 55 Q75 28 104 36 Q134 42 129 72 L142 89 L130 92 L127 110 Q126 121 110 120 L111 134 L150 158 Z', [piedra,blanco,tinta][i])
        d.path('M88 47 Q98 37 116 49 L119 72 Q93 76 101 93 L99 107 Q69 80 88 47', blanco)
        d.path('M107 65 Q117 60 123 70', 'none', tinta, 3)

    elif n == 12:
        for j in range(2):
            y=53+73*j
            c=(bosque,arcilla)[j] if i<2 else gris
            d.box(13,y-29,174,58,claro,8)
            if i and j:
                d.path(f'M46 {y-20} l20 20 l-20 20 l-20 -20 Z',c)
            else:
                d.dot(46,y,19,c)
            rotulo(d,122,y+7,['Foto','Pintura'][j] if i else 'Ruta',96)


def hoja(d, x, y, c):
    d.path(f'M{x-45} {y+47} Q{x-65} {y-46} {x+50} {y-55} Q{x+51} {y+35} {x-45} {y+47} Z', c)
    d.line(x-53,y+54,x+33,y-38,blanco,3)
    for j in range(3):
        d.path(f'M{x-31+j*21} {y-9-j*18} v{30-j*3} h{36-j*3}', 'none', blanco, 2)


def imprenta(d, n, i):
    if n == 13:
        d.path('M14 51 V23 H44 M156 151 H186 V123', 'none', tinta, 4)
        d.path('M25 66 L54 85 Q91 47 127 82 Q131 62 149 62 Q163 60 165 78 L178 82 L165 89 Q137 143 69 117 L28 123 L47 98 Z', mar)
        d.dot(150,73,3,blanco)
        if i:
            grupo(d,'translate(17 0)' if i==1 else 'translate(0 0)')
            d.path('M60 83 Q107 67 128 97 Q75 137 60 83',sol)
            fin(d)
            if i==1:
                d.arrow(145,44,94,44,arcilla,3)
    elif n == 14:
        d.box(13,26,174,128,claro if i==1 else papel,6)
        if i==1:
            grupo(d,'translate(200 0) scale(-1 1)')
        rotulo(d,100,96,'SOL',148,mar,53)
        d.arrow(40,122,157,122,arcilla,5)
        if i==1:
            fin(d)
    elif n == 15:
        d.box(22,16,156,150,papel if i==0 else claro,4)
        hoja(d,102,90,[madera,bosque,'#9ac8b3'][i])
    elif n == 16:
        for j in range(i+1):
            for k in range(3):
                x,y=33+54*k+27*(j%2),47+48*j
                d.path(f'M{x-16} {y-17} h32 v34 h-32 Z',mar if j!=1 else arcilla)
                d.line(x,y-14,x,y+14,blanco,2)
                d.line(x-13,y,x+13,y,blanco,2)
        if i<2:
            d.arrow(33,136,87 if i==0 else 60,136,mar,3)
            rotulo(d,100,166,'8 cm' if i==0 else '4 cm')
    elif n == 17:
        for j in range(1 if not i else 6):
            grupo(d,f'rotate({60*j} 100 89)')
            d.path('M100 82 Q58 49 100 14 Q142 49 100 82 Z',arena,mar,2)
            d.dot(90 if i==2 and j==3 else 110,48,6,arcilla)
            fin(d)
        d.dot(100,89,8,mar)
    elif n == 18:
        for j in range([4,18,2][i]):
            col=[2,6,2][i]
            a=[49,25,57][i]
            x=100+(j%col-(col-1)/2)*a
            y=[57,49,84][i]+(j//col)*a
            d.box(x-a*.44,y-a*.44,a*.88,a*.88,arena if i==0 else menta if i==1 else blanco,3,mar,1.4)
            if i<2:
                d.dot(x,y,a*.22,mar)
        rotulo(d,100,153,['4 pruebas','18 copias','2 espacios'][i])


def pagina(d, x, y, ancho, alto, c=papel):
    d.box(x, y, ancho, alto, c, 4, gris, 1.7)
    for j in range(3):
        d.line(x+ancho*.15,y+alto*(.23+.14*j),x+ancho*(.79 if j!=1 else .62),y+alto*(.23+.14*j),gris,2.6)


def revista(d,n,i):
    if n==19:
        if i==0:
            d.box(28,46,144,28,arena,1,tierra,2)
            d.box(39,76,122,15,papel,1,tierra,2)
            d.box(58,92,84,70,arena,1,tierra,2)
            for x in [78,100,122]:
                d.line(x,100,x,155,tierra,4)
        else:
            c=tierra
            if i==1:
                d.path('M48 141 L99 36 L151 141 M69 106 H133','none',c,15)
                d.path('M35 147 H62 V139 H70 M129 139 H137 V147 H165','none',mar,6)
            else:
                rotulo(d,99,110,'AULA',177,c,53)
                for x in [40,82,123,158]:
                    d.path(f'M{x-9} 117 h13 v-5 h7','none',mar,3)
    elif n==20:
        for j,x in enumerate([(34,116,160),(66,85,136),(56,100,144)][i]):
            rotulo(d,x,109,'AVE'[j],55,mar,66)
        d.line(12,117,187,117,linea,2)
        if i<2:
            d.arrow(82 if not i else 111,44,54 if not i else 148,44,arcilla,3)
    elif n==21:
        d.box(7,30,186,121,papel,3,gris,1.7)
        d.box(90,30,20,121,claro,0)
        for j in range(9):
            d.box(11+j*20,45,20,22,(arena,arcilla)[j%2],3)
        d.line(100,30,100,151,tinta,1)
        if i==1:
            d.box(89,70,22,80,rosa,0,arcilla,1.5)
        else:
            x=100 if not i else 51
            d.box(x-11,91,22,24,mar,1)
            for a in (-1,1):
                d.path(f'M{x+a*34} 125 l{-a*15} -20 h{-a*11}', 'none',tierra,8)
            if i==0:
                d.line(100,70,100,148,gris,6)
    elif n==22:
        for j in range(4):
            x=12+j*44
            d.box(x,31,44,109,arena if j%2 else papel,0,tierra,1)
        d.path('M12 63 Q29 107 56 83 T100 82 Q121 45 144 90 '+('Q168 117 188 63' if i==2 else 'Q168 93 188 111'), 'none',mar,5)
        d.dot(12,63,5,arcilla)
        d.dot(188,63 if i==2 else 111,5,arcilla)
        if i==1:
            d.arrow(174,115,174,64,arcilla,3)
        if i==2:
            d.path('M185 141 Q110 176 15 141','none',bosque,3)
            d.arrow(55,153,15,141,bosque,3)
    elif n==23:
        for j in ([i] if i<2 else [0,1]):
            y=87 if i!=2 else 48+83*j
            d.box(16,y-36,168,72,(cielo,menta)[j],7)
            rotulo(d,100,y-3,[27,35][j],139,mar,33)
            rotulo(d,100,y+23,['Préstamos','Consultas'][j],148,bosque)
    elif n==24:
        for j in range(2):
            x=15+85*j
            d.box(x,29,85,124,[papel,cielo,menta][i],2,gris,2)
            rotulo(d,x+42,104,[(8,1),(6,3),(4,5)][i][j],67,mar,42)
        d.line(100,20,100,157,gris,2)


def volumen(d,n,i):
    if n==25:
        total=8 if i==0 else 9
        if i!=2:
            d.oval(100,88,65,65,papel)
            for j in range(total):
                angulo=2*pi*j/total
                x=100+62*sin(angulo)
                y=88-62*cos(angulo)
                d.dot(x,y,13,mar if j%2==0 else tierra)
                rotulo(d,x,y+6,j+1,21,blanco,16)
            rotulo(d,100,86,'Regreso',95)
            rotulo(d,100,111,'delante' if i==0 else 'detrás',90,mar,18)
        else:
            for j in range(5):
                d.box(23+34*j,30,18,116,arena,1,madera,1)
            for k in range(2):
                d.box(9,59+41*k,177,22,mar,0)
                for j in range(5):
                    if (j+k)%2:
                        d.box(23+34*j,57+41*k,18,26,arena,0)
    elif n==26:
        if i==1:
            d.path('M72 32 L124 50 V135 L72 149 Z',arena,mar,2)
            d.path('M21 91 Q99 128 173 92','none',arcilla,5)
            d.arrow(141,104,173,92,arcilla,5)
        else:
            d.box(26,22,148,136,papel,4,tierra,4)
            if not i:
                for j in range(3):
                    d.path(f'M28 {70+22*j} Q64 {26+22*j} 109 {63+22*j} T172 {62+22*j}','none',[mar,azul,celeste][j],12)
            else:
                d.box(46,40,108,101,claro,2)
                for j in range(3):
                    for x in [32,140]:
                        d.box(x,62+24*j,28,12,[mar,azul,celeste][j],1)
                        d.line(x+13,60+24*j,x+13,76+24*j,tinta,1)
    elif n==27:
        if not i:
            d.box(9,42,182,89,papel,0,tierra,2)
            for j in range(1,6):
                x=9+182*j/6
                d.line(x,42,x,131,linea,2)
        else:
            for j in range(6):
                x=31.75+j*22.75
                y=84 if j%2==0 else 64
                z=148-y
                d.path(f'M{x} {y} L{x+22.75} {z} l21 -35 L{x+21} {y-35} Z',arena if j%2==0 else papel,tierra,1.8)
            for x in [31,155]:
                d.box(x,85,13,44,gris,2)
        if i!=1:
            a,b=[(9,191),(0,0),(32,168)][i]
            d.line(a,139,b,139,mar,2)
            for x in [a,b]:
                d.line(x,134,x,144,mar,2)
            rotulo(d,100,166,'24 cm' if not i else '18 cm')
    elif n==28:
        d.box(11,25,178,120,papel,9,tierra,1.8)
        for j in range(12):
            x,y=34+(j%4)*44,45+(j//4)*41
            if j==5 and i==1:
                d.box(x-14,y-14,28,28,blanco,2,mar,2)
                d.arrow(x,y,x-7,138,arcilla,3)
            else:
                d.flower(x,y,16)
                if i==2 and j==5:
                    d.dot(x,y,7,bosque)
    elif n==29:
        if not i:
            d.box(27,25,45,126,mar,3)
            d.box(128,25,45,126,mar,3)
        else:
            for lado in [1,-1]:
                grupo(d,f'translate({100+(lado*11 if i==2 else 0)} {10*lado if i==2 else 0}) scale({lado*(.69 if i==2 else 1)} 1)')
                d.path('M-81 24 H-21 Q-14 59 -39 74 Q-67 97 -28 147 H-81 Z',mar if lado==1 else bosque)
                fin(d)
    elif n==30:
        if i:
            d.box(15,30,170,119,arena,4,tierra,3)
        if i==1:
            d.box(13,26,174,28,tierra,3)
            rotulo(d,100,93,'28 × 14 × 18',151,mar,21)
            rotulo(d,100,120,'cm interiores',145,mar,18)
        else:
            d.box(31,133,138,11,madera,2)
            for j,(x,h) in enumerate([(53,43),(96,74),(141,30)]):
                d.box(x-14,134-h,28,h,[bosque,morado,azul][j],6)
                d.dot(x,124-h,12,tierra)
            if i==2:
                d.path('M16 150 H183 L197 169 H3 Z',papel,tierra,1.6)


def persona(d, x, y, c=mar):
    d.dot(x,y-17,10,c)
    d.path(f'M{x-17} {y+16} v-6 q0 -13 17 -13 t17 13 v6 Z', c)


def pez(d,x,y,tono,ancho=1,marca=False):
    grupo(d,f'translate({x} {y}) scale({ancho} {abs(ancho)})')
    d.path('M-47 0 L-69 -17 L-64 0 L-69 17 L-47 0 Q6 29 69 0 Q6 -29 -47 0 Z',tono,tinta,2)
    if marca:
        d.line(-42,1,42,1,sol,4)
    d.dot(48,-2,4,tinta)
    fin(d)


def territorio(d,n,i):
    if n==31:
        valor=[557,814,502][i]
        alto=valor*.136
        d.line(34,143,164,143,tinta,2)
        d.box(75,143-alto,50,alto,celeste,0)
        d.path(f'M77 {153-alto} q11 -7 23 0 t23 0', 'none',blanco,3)
        rotulo(d,100,128-alto,str(valor)+' m³',149)
        rotulo(d,100,167,['5,57 cm','8,14 cm','5,02 cm'][i],152,mar)
    elif n==32:
        if i==0:
            persona(d,100,90)
            rotulo(d,100,149,'Una persona')
        else:
            for j in range(i):
                y=87 if i==1 else 47+70*j
                d.box(119,y-26,43,53,arena,0,madera,3)
                d.arrow(78,y,141,y,arcilla,5)
                persona(d,53,y+4)
            rotulo(d,100,169,'Una visita' if i==1 else 'Dos visitas')
    elif n==33:
        d.box(7,22,186,135,cielo,6)
        if i==2:
            for j in range(3):
                pez(d,84+j*15,49+j*40,mar,.77,True)
                if j!=2:
                    d.path(f'M{115+j*15} {50+j*40} C190 {58+j*40} 12 {83+j*40} {68+j*15} {90+j*40}','none',sol,3)
        else:
            pez(d,100,87,piedra if not i else mar,1.18,i==1)
    elif n==34:
        d.box(13,23,174,134,papel,3)
        for x in [57,139]:
            d.line(x,23,x,157,blanco,10)
        for y in [65,114]:
            d.line(13,y,187,y,blanco,10)
        if i==1:
            d.path('M98 157 L98 114 H57 V65 H139 V114','none',mar,4)
        if i==2:
            d.path('M98 157 L98 114 L86 107 L72 121 L57 114 Q39 85 57 65 H139 Q172 94 139 114','none',morado,4)
        for j,(x,y)in enumerate([(57,85),(97,65),(139,114)]):
            d.dot(x,y,14,bosque)
            if i:
                rotulo(d,x,y+6,j+1,22,blanco,16)
        d.path('M81 168 L98 148 L115 168 Z',arcilla)
    elif n==35:
        d.box(14,23,172,129,cielo,4)
        d.box(14,119,172,33,arena,2)
        x=[114,100,56][i]
        d.path(f'M{x-33} 123 V61 H{x+33} V123','none',bosque,9)
        d.path(f'M{x-42} 58 l42 -21 l42 21 Z',tierra)
        if i==0:
            persona(d,114,104)
            d.line(126,105,135,79,mar,7)
            d.box(12,21,176,132,'none',9,mar,10)
        if i==2:
            d.box(95,74,98,53,sol,8,mar,2)
            for j in range(3):
                d.box(102+29*j,82,23,21,cielo,3)
            for rueda in [115,171]:
                d.dot(rueda,130,10,tinta)
    elif n==36:
        d.box(6,45,188,89,papel,7)
        if i==1:
            d.box(64,45,72,89,agua,0)
            rotulo(d,100,96,'12 cm',68,mar,18)
        else:
            for j in range(4):
                pez(d,31+46*j,88,celeste,.298 if not i else -.298,True)
            if i==0:
                d.arrow(47,119,148,119,mar,3)
            else:
                d.arrow(148,119,47,119,mar,3)


def paisaje_doble(d,n,i):
    if n==37:
        d.box(11,14,178,147,cielo,5)
        d.path('M11 89 L48 26 L99 70 L128 49 L189 89 Z',bosque)
        d.box(11,89,178,72,agua,0)
        if i:
            d.path('M11 89 L48 152 L99 108 L128 129 L189 89 Z',mar)
            if i==2:
                for j in range(5):
                    d.path(f'M22 {100+j*10} q30 -5 65 0 t58 0','none',agua,4)
        d.line(12,89,187,89,tinta,2)
    elif n==38:
        for j in range(4):
            x=12+44*j
            if i==1:
                d.path(f'M{x} 54 l22 -17 v80 l-22 17 Z',mar)
                d.path(f'M{x+22} 37 l22 17 v80 l-22 -17 Z',arcilla)
                for k in range(2):
                    rotulo(d,x+11+22*k,92,j+1,18,blanco,17)
            else:
                d.box(x,25,41,122,cielo if not i else arena,0)
                d.box(x,64+12*(j if i else 3-j),41,45-6*(j if i else 3-j),mar if not i else arcilla,0)
                rotulo(d,x+20,55,('A' if not i else 'B')+str(j+1),36)
    elif n==39:
        if not i:
            costa(d)
            grupo(d,'translate(83 75) scale(.388888889) translate(-19 -33)')
        else:
            d.box(19,33,162,108,agua,0)
            d.path('M19 33 V37.2 L73 48.4 L90.9 33 Z',tierra)
        for j in range(4):
            d.path(f'M{43+23*j} {114-9*j} q16 -18 30 -2','none',blanco,4)
        if not i:
            fin(d)
            d.box(83,75,63,42,'none',0,arcilla,3)
        else:
            if i==1:
                for j in range(10):
                    d.line(19+18*j,33,19+18*j,141,mar,1)
                for j in range(7):
                    d.line(19,33+j*18,181,33+j*18,mar,1)
        rotulo(d,100,168,['2400 × 1600','900 × 600','9 × 6 cm'][i])
    elif n==40:
        d.box(9,20,182,140,menta,2)
        for x in [45,137]:
            d.line(x,42,x,103,madera,12)
            d.path(f'M{x} 75 l-26 57 M{x} 75 l29 68','none',madera,6)
            d.oval(x,45,31,24,bosque)
        if i:
            d.box(9,102,182,58,celeste,1)
            d.line(28,128,112,128,agua,2)
        if i==2:
            d.path('M102 21 L90 98 L52 151 M90 98 L147 144 M90 98 L91 155','none',tierra,9)
            d.oval(105,39,33,21,bosque)
    elif n==41:
        for x in [9,108]:
            d.box(x,28,83,122,papel,0,mar,3)
        xx=[60,100,144][i]
        d.line(12,119,xx-20,92,tierra,12)
        d.line(187,122,xx+20,95,sol,12)
        d.box(xx-24,55,48,62,celeste,4,tinta,2)
        d.line(xx-17,58,xx-17,115,blanco,3)
        d.line(xx-9,70,xx+14,70,blanco,4)
    elif n==42:
        if i==0:
            d.path('M32 42 H168 L100 150 Z',mar)
            d.dot(100,129,5,sol)
        else:
            d.path('M44 20 V160 L159 90 Z' if i==1 else 'M44 20 V160 L116 116 V64 Z',mar)
            if i==1:
                d.dot(137,90,5,sol)
                d.path('M130 147 Q165 137 173 103','none',arcilla,4)
                d.arrow(167,123,173,103,arcilla,4)
            else:
                d.path('M116 64 V116 L73 90 Z',arena)
                d.add(f'<path d="M116 60 V120" stroke="{arcilla}" stroke-width="3" stroke-dasharray="6 4"/>')
                d.dot(95,90,4,mar)


def fila(d,x,y,total,activos,ancho,col):
    for j in range(total):
        d.dot(x+ancho*j,y,ancho*.345,col if j<activos else claro,col,1.5)


def muestra(d,n,i):
    if n==43:
        if i==0:
            d.box(72,28,55,73,arena,1,madera,4)
            d.dot(115,70,4,tinta)
        elif i==1:
            d.box(56,39,88,66,mar,4)
            d.box(65,53,70,7,blanco,2)
            d.arrow(99,12,99,52,arcilla,4)
        else:
            for j,tono in enumerate([mar,papel,mar,papel]):
                d.dot(100,65,44-j*11,tono)
            d.arrow(153,22,100,65,arcilla,4)
        a=[7,3,8][i]
        fila(d,28,133,10,a,16,mar)
        rotulo(d,100,165,f'{a} de 10')
    elif n==44:
        if i!=2:
            for x in [34,164]:
                persona(d,x,107,mar if x<100 else arcilla)
            if not i:
                d.box(39,29,55,44,arena,2,tierra,2)
                d.box(104,29,55,44,menta,2,bosque,2)
                d.dot(66,51,13,tierra)
                d.star(131,51,13)
            else:
                d.star(100,50,28)
                d.arrow(47,104,76,71,mar,3)
                d.arrow(152,104,124,71,arcilla,3)
        else:
            pagina(d,44,21,112,140)
            d.star(100,121,22)
    elif n==45:
        a,b=[(4,3),(3,4),(2,5)][i]
        rotulo(d,100,33,'Orientación',169)
        fila(d,44,59,5,a,28,mar)
        rotulo(d,100,100,'Identidad',169)
        fila(d,44,126,5,b,28,bosque)
        rotulo(d,100,164,[11,10,'Bajo el mínimo'][i],162,arcilla)
    elif n==46:
        d.box(15,16,170,133,papel,0,gris,2)
        d.box(62,20,76,30,mar if i==1 else piedra,5)
        d.box(145,59,34,66,mar if i==2 else piedra,5)
        d.box(74,144,52,10,blanco,1)
        d.arrow(98,169,98,131,arcilla,4)
        if i==1:
            d.arrow(98,122,98,57,bosque,4)
        if i==2:
            d.arrow(98,122,139,95,bosque,4)
    elif n==47:
        d.line(13,151,185,151,tinta,2)
        for x,h in [(21,6),(177,10)]:
            d.line(x,151,x,151-10*h,gris,4)
            d.dot(x,151-10*h,5,tinta)
            rotulo(d,x,138-10*h,h,32)
        if i:
            altura = 9 if i==1 else 7
            d.box(93,151-10*altura,12,10*altura,arcilla if i==1 else bosque,0)
            rotulo(d,100,137-10*altura,altura,49)
        d.line(21,91,177,51,mar,3)
        d.dot(99,71,4.5,sol)
        rotulo(d,100,172,'Alturas en cm',164,gris,17)
    elif n==48:
        for j in range(12):
            x=37+42*(j%4)
            y=19+38*(j//4)
            d.box(x-15,y,30,32,[menta,arena,cielo,lila][j%4] if i==0 or j<11 else blanco,4,gris,1.2)
            if i==0 or j<11:
                d.dot(x,y+16,7,mar if j<8 else arcilla)
            else:
                rotulo(d,x,y+24,'?',27,arcilla,22)
        rotulo(d,100,158,['12 tarjetas','8 + 3 = 11','Falta ubicar 1'][i])


def bitacora(d,n,i):
    if n==49:
        if i==1:
            for j in range(3):
                persona(d,49+51*j,82)
                rotulo(d,49+51*j,40,'?',30,arcilla,25)
            rotulo(d,100,143,'¿Qué ocurre?')
        else:
            d.box(16,19,168,144,papel,3,tierra,2)
            d.line(24,126,84,95,mar,13)
            d.line(174,126,121,95,arcilla,13)
            d.box(80,74,41,39,celeste,2)
            d.box(53,70 if not i else 27,94,44,mar,6)
            rotulo(d,100,98 if not i else 55,'Feria',80,blanco)
    elif n==50:
        if i==0:
            pagina(d,37,14,126,154)
            for j in range(4):
                d.box(53+j*24,110,23,35,(mar,arena,arcilla,menta)[j],2)
        elif i==1:
            for j in range(2):
                d.box(26+74*j,42,74,91,(mar,arena)[j],0)
        else:
            cumbre(d,(menta,bosque,arcilla,papel))
    elif n==51:
        if i<2:
            for j in range(2+i):
                fila(d,40,42+34*j,4,3 if i==0 else (3 if j<2 else 2),40,mar if i==0 else bosque)
            rotulo(d,100,157,'6 de 8' if not i else '8 de 12')
        else:
            for j,porcentaje in enumerate([.75,2/3]):
                y=47+66*j
                rotulo(d,100,y-6,('A  75 %','B  66,7 %')[j],148)
                d.box(19,y,162,20,claro,2)
                d.box(19,y,162*porcentaje,20,(mar,bosque)[j],2)
    elif n==52:
        if i==1:
            for j,a in enumerate([4,2,1]):
                fila(d,38,42+j*43,4,a,41,(mar,arcilla,gris)[j])
        else:
            d.box(16,28,168,119,arena,4)
            d.box(36,64,59,82,mar,2)
            d.dot(83,102,4,sol)
            if not i:
                d.path('M94 146 L159 53 L184 136 L184 146 Z',tinta)
            else:
                for j,c in enumerate(['#efc897','#d9ac80','#c58f6a']):
                    d.oval(131,126,40-8*j,17-4*j,c)
            rotulo(d,65,55,'?',41,mar,25)
    elif n==53:
        if not i:
            d.box(10,26,180,124,papel,5)
            pagina(d,21,34,53,40)
            d.dot(154,108,26,agua,mar,3)
            persona(d,154,115)
            d.box(40,95,70,46,mar,3)
            d.box(64,74,22,32,mar,2)
        else:
            d.box(40,104,120,43,arena,2,madera,2)
            d.line(76,117,124,117,tinta,4)
            d.box(46,16 if i==1 else 43,108,42,mar,2)
            d.box(81,55 if i==1 else 83,38,32,mar,2)
            if i==1:
                d.arrow(141,60,141,96,arcilla,3)
    elif n==54:
        d.box(24,20,152,136,papel,3,tierra,2)
        d.box(44,38,112,55,mar,3)
        d.path('M59 52 h17 v14 h24 v13 h-41 Z',blanco)
        if i:
            d.line(111,55,134,55,arena,3)
            d.line(111,67,144,67,arena,3)
            rotulo(d,100,131,'Con apoyo' if i==1 else '¿Sin guía?',127,mar)
        else:
            rotulo(d,100,133,'?',46,arcilla,36)


def visual10(codigo):
    numero = int(codigo)
    rotulos, pie = titulos[numero]
    ilustrar = (paisaje, tono, imprenta, revista, volumen, territorio, paisaje_doble, muestra, bitacora)[(numero-1)//6]
    dibujo = SVG(numero % 5)
    for i, nombre in enumerate(rotulos):
        x = 25+226*i
        dibujo.box(x, 13, 218, 239, blanco, 14)
        grupo(dibujo, f'translate({x+9} 20)')
        ilustrar(dibujo, numero, i)
        fin(dibujo)
        dibujo.box(x+8, 203, 202, 41, (cielo, menta, arena)[i], 10)
        rotulo(dibujo, x+109, 231, nombre, 184, (mar, bosque, madera)[i], 22)
    dibujo.box(25, 263, 670, 62, blanco, 18)
    dibujo.lines(360, 294, pie, 635, 59, 23, tinta, True, 2)
    return dibujo.out()

titulos = {1: (['Referencia', 'Retícula', 'Aguada'], 'De la costa observada al trazo libre'),
 2: (['Encuadre', 'Enlace', 'Extensión'], 'El borde entra en el dibujo sin un salto'),
 3: (['Paisaje', 'Valores', 'Paleta'], 'Tres valores para distinguir la orilla'),
 4: (['Seco', 'Húmedo', 'Combinación'], 'Profundidad por nitidez selectiva'),
 5: (['Proa', 'Reserva', 'Abertura'], 'Una silueta y el hueco que deja'),
 6: (['Evidencia', 'Conjetura', 'Variante'], 'Dos futuros posibles para una orilla'),
 7: (['Oscuro', 'Claro', 'Revelación'], 'Dos ventanas sobre una misma tira'),
 8: (['Separación', 'Proporción', 'Distancia'], 'Color de cerca y de lejos'),
 9: (['Origen', 'Intervalos', 'Relieve'], 'Siete límites en un abanico abierto'),
 10: (['Origen', 'Ensayo A', 'Ensayo B'], 'Cambiar intensidad y conservar claridad'),
 11: (['Estudio', 'Umbral bajo', 'Umbral alto'], 'Un perfil construido con masas de luz'),
 12: (['Color', 'Forma y texto', 'Prueba en gris'], 'Dos talleres reconocibles sin color'),
 13: (['Cuerpo', 'Desfase', 'Registro'], 'Dos pasadas para construir un ave'),
 14: (['Meta', 'Matriz', 'Prueba'], 'Imprimir una letra y una dirección'),
 15: (['Matriz', 'Huella inicial', 'Huella residual'], 'Una carga deja dos intensidades'),
 16: (['Paso', 'Media unidad', 'Ritmo'], 'Un desplazamiento cambia el recorrido visual'),
 17: (['Módulo', 'Rotación', 'Excepción'], 'Una marca revela el sentido de cada giro'),
 18: (['Pruebas', 'Edición', 'Reserva'], 'Una edición de dieciocho y seis hojas previstas'),
 19: (['Detalle', 'Ensayo', 'Familia'], 'Del sillar al remate de una letra'),
 20: (['Separación', 'Exceso', 'Ajuste'], 'Una palabra entre el vacío y el contacto'),
 21: (['Riesgo', 'Reserva', 'Solución'], 'El mercado continúa a través de dos páginas'),
 22: (['Inicio', 'Transición', 'Retorno'], 'El último panel se conecta con el primero'),
 23: (['Préstamos', 'Consultas', 'Formato vertical'], 'Dos servicios que deben seguir identificados'),
 24: (['Exterior', 'Interior', 'Centro'], 'Dos hojas dobladas para ocho páginas'),
 25: (['Ocho soportes', 'Nueve soportes', 'Comprobación'], 'La primera columna revela la regla'),
 26: (['Anverso', 'Giro', 'Reverso'], 'Dos caras con dos preguntas'),
 27: (['Superficie', 'Pliegues', 'Cobertura'], 'Más relieve puede reducir la cobertura'),
 28: (['Conjunto', 'Retiro', 'Reposición'], 'Una flor se cambia sin desmontar el jardín'),
 29: (['Perfiles', 'Frente', 'Costado'], 'Un recipiente hecho de espacio libre'),
 30: (['Escena', 'Cierre', 'Apertura'], 'La caja protege y luego presenta'),
 31: (['Abril', 'Mayo', 'Junio'], 'Tres cintas y una sola escala'),
 32: (['Usuario', 'Visita', 'Regreso'], 'Una persona puede volver a entrar'),
 33: (['Silueta', 'Banda', 'Metáfora'], 'De un rasgo observado a una línea compartida'),
 34: (['Lugares', 'Relato', 'Emoción'], 'El orden de lectura puede cruzar el plano'),
 35: (['Desde el bus', 'Punto común', 'Desde el patio'], 'Una entrada vista desde dos lugares'),
 36: (['Izquierda', 'Pausa', 'Derecha'], 'Dos corrientes llegan a una pausa central'),
 37: (['Original', 'Reflejo', 'Intervención'], 'La cima izquierda conserva su lado'),
 38: (['Serie A', 'Alternancia', 'Serie B'], 'Una hoja que cambia al mirarla de lado'),
 39: (['Original', 'Detalle', 'Impresión'], 'La impresión depende del recorte disponible'),
 40: (['Fondo', 'Agua', 'Frente'], 'Un cauce entre dos grupos de raíces'),
 41: (['Emisor', 'Cruce', 'Recepción'], 'Una entrega que atraviesa el marco'),
 42: (['Estado inicial', 'Giro', 'Pliegue'], 'Antes de doblar hay que orientar'),
 43: (['Ingreso', 'Devolución', 'Meta'], 'Del lugar confuso a una tarea comprobable'),
 44: (['Opciones', 'Acuerdo', 'Edición'], 'Una invitación que todavía puede cambiar la obra'),
 45: (['Río', 'Plaza', 'Torre'], 'Seleccionar qué idea pasa a una segunda prueba'),
 46: (['Origen', 'Frente', 'Derecha'], 'La descripción debe orientar desde la entrada'),
 47: (['Perfil', 'Obstáculo', 'Ensayo'], 'Una barrera en mitad de la visual'),
 48: (['Uso', 'Cierre', 'Entrega'], 'El relevo empieza antes de la nueva ronda'),
 49: (['Abril', 'Hallazgo', 'Mayo'], 'Dos versiones y una razón para cambiar'),
 50: (['Origen', 'Hallazgo', 'Aporte'], 'Una fuente, una observación y una transformación'),
 51: (['Versión A', 'Versión B', 'Comparación'], 'Aciertos y proporciones cuentan historias distintas'),
 52: (['Intención', 'Recepción', 'Revisión'], 'Aprendizaje propio y respuesta del público'),
 53: (['Revisión', 'Selección', 'Salida'], 'Dos vistas bastan para mostrar el encaje'),
 54: (['Origen', 'Revisión', 'Continuidad'], 'Una carpeta que deja abierta otra investigación')}
