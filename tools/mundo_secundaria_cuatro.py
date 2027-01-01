"""Objetos y documentos para interpretar la historia mundial entre 1850 y 1919."""
from math import cos, sin, pi
from figures import SVG, A, B, ink, gray, blue, violet, red, gold, white, mint
from mundo_secundaria_tres import mundo9


def mundo10(figura):
    _, tipo, *datos = figura.split()
    escenas = ('planta', 'foco', 'linea', 'cable', 'canal', 'relojmundial',
               'boleto', 'turno', 'peticion', 'arcoferia', 'observa', 'hoja',
               'asamblea', 'rutas', 'fronteras', 'caucho', 'seda', 'viaje',
               'cadenas', 'tarjeta', 'anuncio', 'paz', 'acuerdo', 'diario', 'buque', 'calendarios')
    if tipo not in escenas:
        return mundo9(figura)
    datos = [e.replace('_', ' ') for e in datos]
    assert len(datos) == 5
    s = SVG(escenas.index(tipo) % 5)
    tinta, cobre, piedra, lino = '#512e25', '#ae5838', '#e5af74', '#ffefcb'
    cielo, humo, campo = '#a5e0f4', '#c9d8e2', '#6fa866'
    s.box(17, 14, 328, 232, white, 21)
    for i in range(2):
        y = 14 + 120*i
        s.box(360, y, 340, 112, white, 18)
        s.text(530, y+38, datos[2*i], 25, A[i], w=313)
        s.text(530, y+84, datos[2*i+1], 32, ink, w=313)

    def trazar(puntos, color=tinta, grosor=4):
        for inicio, fin in zip(puntos,puntos[1:]):
            s.line(*inicio,*fin,color,grosor)

    def reloj(x,y,r,hora,minutos):
        s.dot(x,y,r,white,ink,6)
        for i in range(12):
            a=pi*i/6
            s.line(x+(r-12)*cos(a),y+(r-12)*sin(a),x+(r-5)*cos(a),y+(r-5)*sin(a),gray,3)
        for i,radio,c in [(hora%12+minutos/60,r*.5,blue),(minutos/5,r*.72,red)]:
            a=pi*i/6
            s.line(x,y,x+radio*sin(a),y-radio*cos(a),c,6)
        s.dot(x,y,6,ink)

    if tipo == 'planta':
        s.box(29,27,304,205,cielo,15)
        for x in [201,267]:
            s.box(x,58,36,113,cobre,3,tinta,3)
            s.box(x-4,53,44,14,tinta,3)
            for i in [0,1,2]:
                s.dot(x+10-18*i,46-4*i,11+i*2,humo)
        for x in [45,137,229]:
            s.path(f'M{x} 218 V143 L{x+91} 94 V218 Z',piedra,tinta,4)
            s.box(x+17,155,56,43,ink,3)
            s.line(x+45,156,x+45,197,lino,3)
            s.line(x+17,176,x+73,176,lino,3)
    elif tipo == 'foco':
        s.dot(180,103,64,lino,gold,6)
        for i in [0,1,2,4,5,6]:
            a=pi*(-3+i)/6
            s.line(180+79*sin(a),103-79*cos(a),180+102*sin(a),103-89*cos(a),gold,5)
        trazar([(159,165),(144,91),(167,111),(180,86),(193,111),(216,91),(201,165)],cobre,5)
        s.box(151,158,59,53,gray,14)
        for i in range(3):
            s.line(151,164+14*i,210,164+14*i,ink,6)
        s.box(168,209,24,13,ink,5)
    elif tipo == 'linea':
        s.box(39,136,283,48,ink,22)
        for i in range(8):
            s.dot(61+i*34,160,11,humo)
        for x in [75,178,282]:
            s.line(x,187,x,218,gray,10)
            s.box(x-25,91,50,41,piedra,7,cobre,4)
        for x in [178,282]:
            s.box(x-13,76,26,15,blue,3)
        s.dot(282,64,10,mint)
        for x in [112,215]:
            s.arrow(x,60,x+35,60,mint,4)

    elif tipo == 'cable':
        s.box(30,26,300,205,cielo,12)
        s.box(30,121,300,110,blue,11)
        for x in (66,289):
            s.box(x-35,100,70,35,piedra,7)
            s.box(x-21,67,42,38,white,1)
            s.path(f'M{x-27} 67 l27 -26 l27 26Z',cobre)
            s.box(x-6,81,12,20,ink,0)
        s.path('M65 104 C109 115 81 201 176 201 S245 111 289 104','none',ink,9)
        s.path('M65 104 C109 115 81 201 176 201 S245 111 289 104','none',gold,4)
    elif tipo == 'canal':
        s.box(30,26,300,205,campo,17)
        s.box(30,26,300,55,blue,15)
        s.box(30,178,300,53,blue,15)
        trazar([(144,69),(144,106),(200,137),(200,187)],blue,46)
        s.arrow(144,52,144,110,white,5)
        s.arrow(200,145,200,203,white,5)
        for x,y in [(69,205),(234,52)]:
            s.path(f'M{x} {y} h59 l-12 18 h-34 Z',tinta)
            s.box(x+15,y-19,32,17,lino,1,cobre,3)
    elif tipo == 'relojmundial':
        reloj(103,118,64,9,0)
        reloj(259,118,64,14,0)
        s.text(104,219,'09 h',26,ink)
        s.text(258,219,'14 h',26,ink)
    elif tipo == 'boleto':
        s.box(36,51,292,159,lino,18,cobre,5)
        for x in [36,328]:s.dot(x,131,16,white)
        for y in range(69,199,17):s.line(244,y,244,y+7,cobre,3)
        s.text(147,99,'PASAJE',29,tinta,w=158)
        s.dot(89,143,13,blue)
        s.dot(201,143,13,mint)
        s.arrow(111,143,184,143,tinta,4)
        s.line(80,183,211,183,cobre,4)
        for x in range(262,308,12):s.line(x,91,x,166,tinta,4)
    elif tipo == 'turno':
        reloj(183,101,68,8,0)
        for i in range(8):
            s.box(49+34*i,195,27,25,A[i//4],5)
    elif tipo == 'peticion':
        s.box(75,29,212,205,lino,12,cobre,4)
        s.text(181,73,'Petición',28,tinta,w=159)
        for i in range(4):
            s.line(99,94+14*i,257-i%2*28,94+14*i,gray,4)
        for i in range(3):
            for j in range(2):
                x=96+i*56
                y=173+j*29
                s.path(f'M{x} {y} q14 -31 17 -2 l9 -5 l5 6 l11 -9','none',blue,3)
    elif tipo == 'arcoferia':
        s.box(30,25,302,209,cielo,16)
        s.box(30,209,302,25,campo,5)
        for a in [1,-1]:
            pts=[(181,38),(181+19*a,128),(181+40*a,183),(181+88*a,215)]
            trazar(pts,tinta,10)
            trazar([(181,53),(181+25*a,185),(181+42*a,216)],cobre,6)
        for ancho,y in [(23,110),(43,154),(70,183)]:s.box(181-ancho,y,2*ancho,10,tinta,1)
        s.path('M124 216 Q181 154 238 216','none',tinta,9)
    elif tipo == 'observa':
        s.box(94,207,190,16,ink,5)
        s.path('M221 85 Q325 132 223 207','none',blue,19)
        s.dot(222,93,23,white,ink,7)
        s.box(173,47,36,79,mint,4,ink,5)
        s.box(166,30,48,18,ink,3)
        s.box(182,128,18,25,ink,2)
        s.box(118,173,153,13,ink,6)
        s.box(142,163,84,8,cielo,3,blue,2)
    elif tipo == 'hoja':
        s.box(70,28,220,200,lino,10,cobre,5)
        s.text(180,64,'Crónica',28,tinta,w=170)
        s.line(94,79,269,79,cobre,3)
        s.box(94,96,76,58,cielo,3)
        s.path('M94 152 L132 110 L170 152Z',campo)
        for i in range(9):
            y=99+i*13
            if i>=5:s.line(95,y,165-9*(i%3),y,ink,4)
            s.line(186,y,267-8*(i%3),y,ink,4)
    elif tipo == 'asamblea':
        s.path('M28 66 Q173 32 332 66 L332 225 L28 225 Z',lino,piedra,3)
        for i in range(5):
            x=61+i*60
            s.box(x-13,60,26,42,white,8,cobre,3)
            s.line(x,62,x,101,cobre,2)
        for angulo,n in ((146,11),(105,9),(64,7)):
            for j in range(n):
                a=pi*(.08+.84*j/(n-1))
                x,y=181+angulo*cos(a),108+.8*angulo*sin(a)
                s.box(x-11,y,22,21,A[j%5],6)
                s.dot(x,y-6,8,tinta if j%2==0 else cobre,white,2)
        s.box(142,91,78,34,cobre,4)
        s.line(135,92,226,92,tinta,6)
        s.dot(181,80,10,tinta)
    elif tipo == 'fronteras':
        s.box(34,31,295,198,B[0],13)
        s.path('M38 68 L124 46 L163 52 L194 96 L174 142 L98 173 L37 141 Z',B[1],mint,3)
        s.path('M163 52 L227 36 L318 59 L309 151 L232 139 L194 96 Z',B[2],violet,3)
        s.path('M98 173 L174 142 L194 96 L232 139 L309 151 L287 215 L124 213 Z',lino,cobre,3)
        for j in range(6):
            s.line(66+41*j,95+10*j,82+41*j,99+10*j,tinta,4)
        for x,y,c in [(66,95,mint),(148,115,blue),(230,135,violet),(288,149,cobre)]:
            s.dot(x,y,9,c,white,3)
        s.text(178,194,'Croquis hipotético',17,ink,w=170)
    elif tipo == 'rutas':
        s.box(28,29,306,201,cielo,16)
        s.path('M28 65 L82 38 L154 44 L145 70 L92 85 L104 120 L81 173 L71 225 L46 209 L64 160 L45 135 Z',campo)
        s.path('M227 51 L292 43 L334 58 L334 206 L306 215 L280 155 L259 122 L208 119 L188 83 Z',campo)
        s.path('M268 130 L216 147 L190 195 L222 224 L264 195 L257 177 Z',campo)
        for curva in ['M83 79 Q158 128 216 82','M72 151 Q146 184 216 82',
                      'M216 82 Q124 217 218 206','M218 206 Q303 221 299 143']:
            s.path(curva,'none',blue,4)
        for x,y in [(83,79),(72,151),(216,82),(218,206),(299,143)]:
            s.dot(x,y,8,tinta,white,3)
        s.text(159,62,'Rutas',19,ink,w=88)
    elif tipo == 'caucho':
        s.box(27,25,309,209,cielo,15)
        s.path('M32 170 Q107 132 180 156 T330 144 L330 221 L32 221 Z',campo)
        for x,y in [(254,127),(292,139),(225,161)]:
            s.line(x,y-52,x,y+21,tinta,11)
            s.dot(x,y-63,35,mint,campo,4)
        s.path('M71 228 L96 30 L169 30 L194 228 Z',piedra,cobre,4)
        for k in range(3):
            trazar([(92,57+21*k),(140,83+21*k),(170,63+21*k)],cobre,6)
        s.line(140,125,140,153,white,4)
        s.dot(140,154,4,white)
        s.path('M107 155 Q140 188 174 155 L162 190 Q140 201 117 190 Z',ink,tinta,3)
        s.box(105,154,70,10,white,6,ink,3)
        s.text(252,204,'Látex',21,white,w=109)
    elif tipo == 'seda':
        s.box(31,25,299,206,lino,15)
        for x,y,a in [(70,74,blue),(130,74,mint),(197,74,red)]:
            s.box(x-18,y,37,77,a,7)
            for j in range(7):
                s.line(x-15,y+10+9*j,x+14,y+5+9*j,white,2)
            for t in [y-9,y+73]:
                s.box(x-24,t,48,13,cobre,4)
        s.path('M210 125 Q250 149 260 105 T305 88 L288 171 Q266 207 246 201 Q200 181 110 210 L132 173 Q226 170 210 125 Z',B[2],violet,3)
        s.path('M238 158 Q258 194 276 136 M225 163 Q239 165 239 190','none',violet,3)
        for x in [61,93]:
            s.box(x-12,170,26,43,white,13,piedra,3)
    elif tipo == 'viaje':
        s.box(32,26,296,204,B[0],14)
        s.box(55,81,246,126,cobre,20,tinta,4)
        s.path('M137 82 L137 57 Q137 44 158 44 L202 44 Q222 44 222 58 L222 82','none',tinta,10)
        for x in [90,240]:
            s.box(x,82,20,122,piedra,3,tinta,3)
            s.box(x-6,130,32,23,gold,7,tinta,3)
        s.box(126,110,95,61,lino,5)
        s.box(135,118,27,37,B[0],3,mint,2)
        for j in range(3):s.line(171,123+12*j,210,123+12*j,tinta,3)
    elif tipo == 'cadenas':
        s.box(32,27,298,205,lino,14)
        for i,(x,y) in enumerate([(76,83),(174,70),(279,85),(263,170),(124,177)]):
            s.dot(x,y,31,B[i],A[i],4)
            s.text(x,y+8,str(i+1),25,ink)
        for origen,fin in [((109,80),(139,76)),((209,74),(243,81)),((273,120),(269,135)),((229,171),(160,175))]:
            s.arrow(*origen,*fin,tinta,4)
        s.path('M122 144 L99 108','none',tinta,4)
        s.text(74,175,'¿?',28,ink)
    elif tipo == 'tarjeta':
        s.box(27,42,307,173,lino,7,cobre,4)
        s.line(175,56,175,198,tinta,2)
        s.box(238,56,77,54,cielo,2,tinta,2)
        s.path('M244 103 L273 66 L286 87 L296 76 L309 103 Z',mint)
        s.dot(237,92,21,'none',tinta,3)
        for j in range(3):
            s.line(190,78+j*10,260,91+j*10,tinta,2)
            s.line(197,135+j*21,313,135+21*j,tinta,3)
        s.text(101,88,'Postal',24,tinta,w=110)
        for i in range(4):
            s.line(50,112+21*i,148 if i<3 else 98,112+21*i,tinta,3)
    elif tipo == 'anuncio':
        s.box(63,29,235,207,lino,4,tinta,4)
        s.box(74,40,213,47,blue,2)
        s.text(181,73,'Aviso',30,white)
        s.box(81,101,64,62,cielo,3)
        s.dot(111,130,25,white)
        s.line(111,112,111,147,mint,9)
        s.line(94,130,128,130,mint,9)
        for j in range(4):s.line(161,107+17*j,272,107+17*j,tinta,3)
        for j in range(3):s.line(84,180+18*j,275 if j<2 else 224,180+18*j,tinta,4)
    elif tipo == 'diario':
        s.box(44,39,269,199,ink,7)
        s.box(36,26,268,199,lino,6,tinta,3)
        s.text(170,72,'DIARIO',37,tinta,w=195)
        s.line(55,85,286,85,tinta,4)
        for i,t in enumerate(('Cable','Opinión')):
            x=54+i*129
            s.text(x+53,112,t,21,tinta,w=106)
            for j in range(6):
                s.line(x,127+15*j,x+(75 if j==5 else 103),127+15*j,tinta,3)
    elif tipo == 'buque':
        s.box(31,29,300,201,cielo,15)
        for i in range(2):
            x=111+60*i
            s.box(x,68,29,52,cobre,2,tinta,3)
            s.box(x-3,62,35,19,ink,3)
            s.path(f'M{x+13} 51 Q{x-2} 32 {x-43} 42','none',gray,5)
        s.box(85,112,192,38,white,5,ink,3)
        for i in range(7):s.box(96+i*25,122,12,15,blue,2)
        s.path('M47 149 L212 149 L311 139 L278 197 L76 197 Z',ink)
        for i in range(7):s.dot(100+i*27,172,6,gold)
        for i in range(2):
            s.path('M46 %s q22 -16 45 0 t45 0 t45 0 t45 0 t45 0 t45 0'%(200+i*17),'none',blue,6)
    elif tipo == 'paz':
        s.box(31,27,299,205,B[1],21)
        reloj(181,128,87,11,0)
        for a in [-1,1]:
            x=181+a*87
            s.path(f'M{x} 219 q{a*57} -27 {a*39} -112','none',mint,5)
            for j in range(3):
                xx=x+a*(25+7*j)
                for c in [-1,1]:
                    s.line(xx,190-25*j,xx+c*12,174-25*j,mint,9)
    elif tipo == 'acuerdo':
        s.box(42,48,238,176,piedra,7,cobre,4)
        s.box(55,32,237,179,lino,9,tinta,3)
        s.text(173,71,'Tratado',27,tinta,w=186)
        for i in range(4):
            s.line(79,91+i*17,263 if i<3 else 182,91+i*17,tinta,3)
        s.path('M79 182 Q106 136 116 169 T151 173 L179 172','none',blue,4)
        s.path('M233 182 L220 230 L247 215 L269 230 L260 182 Z',cobre)
        s.dot(247,176,29,red,tinta,4)
        s.dot(247,176,19,red,gold,3)
    elif tipo == 'calendarios':
        for i,(mes,dia) in enumerate((('Feb.',23),('Mar.',8))):
            x=30+165*i
            s.box(x,53,133,150,lino,13,tinta,3)
            s.box(x,49,133,65,A[i],12)
            s.text(x+67,95,mes,27,white)
            s.text(x+67,178,str(dia),50,tinta)
            for j in [28,105]:
                s.line(x+j,31,x+j,62,tinta,8)
        s.text(180,232,'1917',21,gray)
    s.cap(datos[-1])
    return s.out()
