"""Veintidós demostraciones propias para talleres visuales de cuarto de primaria."""
from math import cos,sin,pi
from figures import B,SVG,blue,gold,gray,ink,mint,red,violet,white

tile,clay,pink,night,haze,lake,lime,melon,brick='#fdf7eb','#bd5439','#f9b394','#293056','#b3def2','#198a91','#96ce7d','#f28737','#923435'

def poly(s,pts,fill,edge='none',w=0):
    s.path('M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in pts)+' Z',fill,edge,w)

def caption(s,x,sentence,w=280):
    s.text(x,234,sentence,23,ink,True,w)

def orange(s,x,y,r):
    s.dot(x,y,r,melon)
    s.path(f'M{x-r*.7} {y-r*.28} q{r*.07} {-r*.27} {r*.48} {-r*.44}','none','#ffe4a4',r*.12)
    s.path(f'M{x} {y-r*.89} q{r*.24} {-r*.63} {r*.83} {-r*.42} q{-r*.22} {r*.62} {-r*.83} {r*.42}',mint)

def market(s,x,y,f=1,fruit=False):
    s.box(x-120*f,y-80*f,240*f,160*f,tile,12)
    for dx in (-95,95):s.line(x+dx*f,y-48*f,x+dx*f,y+68*f,brick,6*f)
    for j in (-1,0,1):
        for dx,dy in [(-15,33),(15,33),(0,9)]:
            u=x+(dx+62*j)*f;v=y+dy*f
            if not j and fruit:orange(s,u,v,16*f)
            else:s.dot(u,v,16*f,(lime,gold,red)[j+1])
    s.box(x-104*f,y+39*f,208*f,27*f,clay,3)
    for k in range(7):
        u=x+(-105+30*k)*f
        c=lake if k%2==0 else haze
        s.box(u,y-68*f,30*f,30*f,c,0)
        s.oval(u+15*f,y-38*f,15*f,9*f,c)

def sun_hill(s,x,y,f=1,colors=(pink,gold,violet,night),button=False):
    a,b,c,d=colors
    s.box(x-140*f,y-84*f,280*f,164*f,a,7)
    s.dot(x,y-22*f,44*f,b)
    if button:
        for i in (-1,1):
            for j in (-1,1):s.dot(x+i*9*f,y+(-22+j*9)*f,4*f,clay)
    for pts,fill in [([(-140,70),(-140,12),(-60,-33),(15,25),(93,-43),(140,-14),(140,70)],c),([(-140,80),(-140,28),(-98,0),(-17,16),(34,-3),(97,24),(140,4),(140,80)],d)]:
        poly(s,[(x+dx*f,y+dy*f) for dx,dy in pts],fill)
    for i in range(3):s.path(f'M{x-105*f} {y+(25+15*i)*f} q{50*f} {-10*f} {100*f} {3*f} t{103*f} {-4*f}','none',a,2.6*f)

def flower(s,x,y,r,c):
    for n in range(6):
        ang=n*pi/3;s.dot(x+r*.6*cos(ang),y+r*.6*sin(ang),r*.33,c)
    s.dot(x,y,r*.28,gold)

def arte4(code):
    n=int(code)
    s=SVG((n+1)%5)
    s.box(16,12,688,236,white,18)
    box,dot,txt,ov,pa,ln=s.box,s.dot,s.text,s.oval,s.path,s.line
    if n==1:
        market(s,183,113,1.08,True)
        box(385,27,286,173,tile,11)
        orange(s,528,136,57)
        orange(s,444,110,44)
        orange(s,615,92,43)
        caption(s,183,'El puesto completo')
        caption(s,528,'Solo la fruta')
        s.cap('Dos encuadres para un recuerdo de feria')
    elif n==2:
        sun_hill(s,185,113)
        sun_hill(s,535,113,button=True)
        caption(s,185,'El sol entre cerros')
        caption(s,535,'Un botón de oro')
        s.cap('Del paisaje observado a una imagen inventada')
    elif n==3:
        for x,colors,label in [(187,(haze,gold,pink,clay,night),'De día'),(533,(night,tile,violet,ink,gold),'Al anochecer')]:
            a,b,c,d,e=colors
            box(x-145,25,290,172,a,12)
            dot(x-97,68,26,b)
            box(x-133,108,266,89,c,0)
            for k in range(-2,3):
                u=x+48*k
                dot(u,153,18,e)
                box(u-18,153,36,44,e,0)
            box(x+26,65,61,48,c,1)
            box(x+46,79,19,26,e,3)
            poly(s,[(x+16,65),(x+56,30),(x+96,65)],d)
            ln(x-136,108,x+136,108,d,9)
            caption(s,x,label)
        s.cap('La misma plaza construida con dos paletas')
    elif n==4:
        for i,(x,t) in enumerate([(190,'Carga a la izquierda'),(530,'Peso repartido')]):
            box(x-145,27,290,167,haze,8)
            box(x-145,165,290,29,lake,0)
            box(x-122,64,90,100,brick,4)
            for xx in range(x-108,x-37,16):ln(xx,76,xx,150,clay,6)
            for j,(a,b) in enumerate([(23,114),(82,114),(53,61)] if i else [(-14,114),(-74,114),(-44,61)]):
                box(x+a,b,51,49,melon if j<2 else gold,4)
                ln(x+a+6,b+10,x+a+45,b+10,tile,3)
            caption(s,x,t)
        s.cap('Una forma grande frente a varias pequeñas')
    elif n==5:
        box(38,32,644,157,night,15)
        for k in range(23):
            if 7<k<15:continue
            for j in range(3):
                x=76+k*26;y=51+j*47+(k%2)*8
                ln(x,y,x-12,y+22,haze if k%3 else white,5)
        caption(s,156,'Lluvia',170);caption(s,360,'Pausa',170);caption(s,564,'Lluvia',170)
        s.cap('Repetir un trazo y dejar un silencio')
    elif n==6:
        for x,c,lab in [(185,night,'Fondo oscuro'),(535,'#ffefa5','Fondo claro')]:
            box(x-147,29,294,164,c,11)
            dot(x,111,49,melon)
            caption(s,x,lab)
        s.cap('Los dos círculos tienen el mismo naranja')
    elif n==7:
        for i,c in enumerate([gold,night,night]):
            x=140+220*i
            box(x-92,34,184,158,c,14)
            if i==0:
                for j in range(5):ln(x-75,63+26*j,x+75,46+26*j,'#ffeb9d',8)
            if i==2:
                for dx,dy,w in [(-43,-29,17),(26,-18,26),(48,41,14),(-21,29,22)]:
                    for a in (0,pi/4,pi/2,3*pi/4):
                        ln(x+dx-w*cos(a),113+dy-w*sin(a),x+dx+w*cos(a),113+dy+w*sin(a),gold,4)
            caption(s,x,['Base clara','Capa oscura','Trazos de luz'][i],192)
        s.cap('Esgrafiado · Retirar parte de la capa superior')
    elif n==8:
        for i,x in enumerate((181,530)):
            box(x-143,25,286,174,tile,9)
            for side in ([-1,1] if i else [-1]):
                pts=[(x+side*a,111+b) for a,b in [(3,-3),(32,-51),(89,-62),(116,-19),(89,10),(95,49),(64,67),(30,48),(3,10)]]
                poly(s,pts,lake if side==-1 else '#49a6a4')
                ov(x+61*side,86,24,21,gold)
                ov(x+55*side,141,18,12,pink)
            for j in range(12):ln(x,34+13*j,x,40+13*j,gray,2)
            if i:
                ov(x,115,9,51,night)
                ln(x,76,x-15,52,night,3);ln(x,76,x+15,52,night,3)
            caption(s,x,'Pintar una mitad' if not i else 'Abrir y completar')
        s.arrow(337,111,377,111,mint,5)
        s.cap('Estampa por pliegue · Presiona antes de abrir')
    elif n==9:
        for i,x in enumerate((142,359,578)):
            box(x-91,25,182,175,tile,11)
            dot(x,112,5,night)
            for j in range([1,2,4][i]):
                ang=pi*j/2
                pts=[(x+dx*cos(ang)-dy*sin(ang),112+dx*sin(ang)+dy*cos(ang)) for dx,dy in [(11,-10),(11,-71),(66,-71),(66,-50),(33,-50),(33,-10)]]
                poly(s,pts,(clay,lake)[j%2])
            caption(s,x,('Una marca','Dos marcas','Cuatro marcas')[i],195)
        s.cap('Un cuarto de vuelta entre una marca y otra')
    elif n==10:
        cuts=[(-133,15),(-83,-18),(-54,5),(-5,-45),(40,-3),(72,-27),(133,15)]
        for i,x in enumerate((187,533)):
            box(x-133,31,266,163,lake if i else gold,0)
            poly(s,[(x+a,119+b) for a,b in cuts+[ (133,75),(-133,75)]],gold if i else lake)
            caption(s,x,'Una mitad' if not i else 'La otra mitad')
        s.cap('Un rasgado · Dos imágenes de colores invertidos')
    elif n==11:
        for i,x in enumerate((184,533)):
            box(x-136,36,272,160,brick,20)
            box(x-136,29,272,160,pink,20)
            for a in (-84,0,84):
                for b in (-35,35):
                    dot(x+a,109+b,27,brick)
                    dot(x+a,109+b+(-6 if i else 6),26,'#ffe2b0')
                    dot(x+a,109+b+(-3 if i else 3),23,clay if not i else '#f99c74')
            caption(s,x,'Huellas hundidas' if not i else 'Formas salientes')
        s.cap('Dos maneras de cambiar una superficie blanda')
    elif n==12:
        for k,x in enumerate((189,533)):
            pa(f'M{x-37} 49 L{x-37} 76 C{x-125} 88 {x-122} 159 {x} 201 C{x+122} 159 {x+125} 88 {x+37} 76 L{x+37} 49 Z',clay)
            ov(x,49,45,15,pink);ov(x,49,34,9,brick)
            for dx in (-1,1):ov(x+99*dx,122,14,32,brick)
            for y in (109,138):
                pa(f'M{x-92} {y} Q{x} {y+(30 if k else 0)} {x+92} {y}','none',tile,4)
            for j in range(-2,3):
                xx=x+j*32;yy=124+(int(15*(1-(j*32/92)**2)) if k else 0)
                poly(s,[(xx-9,yy),(xx,yy-9),(xx+9,yy),(xx,yy+9)],gold)
            caption(s,x,'Banda recta' if not k else 'Banda curvada')
        s.cap('Vasija imaginaria · Una franja que rodea el cuerpo')
    elif n==13:
        for j,x in enumerate((185,533)):
            ln(x-133,190,x+133,190,gray,3)
            if j:
                poly(s,[(x-110,182),(x-54,55),(x+89,55),(x+124,182)],pink)
                poly(s,[(x-110,182),(x-54,55),(x-16,182)],clay)
                poly(s,[(x-90,169),(x-54,88),(x-33,169)],white)
                for dx in (-5,38):ln(x+dx,72,x+dx+26,166,melon,6)
            else:
                poly(s,[(x-128,182),(x-63,112),(x+127,112),(x+70,182)],pink)
                ln(x-31,182,x+30,112,clay,4)
            caption(s,x,'Hoja extendida' if not j else 'Cubierta con pliegue')
        s.cap('Un techo de papel para un refugio en miniatura')
    elif n==14:
        ln(68,40,651,40,ink,11)
        for j in range(15):
            x=93+j*38
            h=(72,94,130,173,130,94)[j%6]
            box(x-12,43,24,h,(lake,blue,violet)[j%3],4)
            for i in range(2):ln(x-6,51+9*i,x+6,51+9*i,white,2)
        s.cap('Tiras de papel · La altura cambia en oleadas')
    elif n==15:
        for j,x in enumerate((188,529)):
            box(x-88,37,176,36,night,6)
            w=222 if j else 142
            for i in range(8):
                a=x-67+i*16.75;b=x-w/2+w/8*i
                poly(s,[(a,73),(a+16.75,73),(b+w/8,192),(b,192)],clay if i%2==0 else pink)
                if i%2:dot(b+w/16,171,5,night)
            caption(s,x,'Pliegues juntos' if not j else 'Pliegues abiertos')
        s.cap('Prueba de vestuario · La forma se abre al moverse')
    elif n==16:
        for j,x in enumerate((178,531)):
            if j:
                pa(f'M{x-83} 73 C{x-1} 62 {x+97} 32 {x+109} 91 Q{x+132} 160 {x+41} 154 L{x-97} 163 Q{x-138} 118 {x-112} 89 Z',lake)
                ov(x-62,114,38,31,night)
                for k in range(3):ln(x-7+k*20,86,x+4+k*20,143,gold,7)
            else:
                pa(f'M{x-117} 76 Q{x-69} 94 {x-23} 70 L{x+43} 114 Q{x+115} 112 {x+117} 151 L{x-117} 151 Z',lake)
                box(x-121,149,244,18,night,7)
                for k in range(3):ln(x-24+k*19,97+k*8,x+4+k*17,86+k*10,gold,7)
            caption(s,x,'De perfil' if not j else 'Desde arriba')
        s.cap('Un zapato imaginado desde dos puntos de vista')
    elif n==17:
        for j,x in enumerate((114,277,440,603)):
            dy=12 if j%2 else -12
            poly(s,[(x-81,42+dy),(x+81,42-dy),(x+81,191-dy),(x-81,191+dy)],tile if j%2==0 else B[1],gray,2)
            ln(x-58,166,x+58,166,clay,6)
            if j:
                h=(0,37,70,84)[j]
                ln(x,162,x,166-h,mint,7)
                for a in (-1,1):
                    ov(x+a*14,150-h*.42,13,8,lime)
                if j==3:flower(s,x,85,31,red)
            else:ov(x,151,19,9,clay)
            caption(s,x,('Semilla','Brote','Tallo','Flor')[j],149)
        s.cap('Cuatro paneles para un libro sin palabras')
    elif n==18:
        for i,x in enumerate((43,255,467)):
            box(x,33,208,161,(B[0],B[1],B[4])[i],0)
            x2=x+208; a=(160,85,140,90)
            pa(f'M{x} {a[i]} Q{x+108} {(92,190,44)[i]} {x2} {a[i+1]}','none',clay,21)
            for j in (0,1):dot(x+j*208,a[i+j],5,white)
            if i==1:flower(s,x+100,76,31,red)
            if i==0:
                box(x+34,87,46,31,white,0)
                poly(s,[(x+28,87),(x+55,58),(x+86,87)],night)
            if i==2:dot(x+149,146,23,gold)
            caption(s,x+104,'Panel '+str(i+1),188)
        s.cap('Acordar los puntos donde el sendero se une')
    elif n==19:
        for i,x in enumerate((183,534)):
            for k,(a,b) in enumerate([(-60,-25),(60,-25),(-60,43),(60,43)]):
                box(x+a-48,105+b-30,96,60,(lake,violet)[k%2],7)
                if i:
                    if k%2: ln(x+a-30,105+b,x+a+30,105+b,tile,8)
                    else:dot(x+a,105+b,13,tile)
            caption(s,x,'Solo color' if not i else 'Color y señal')
        s.cap('Distinguir dos grupos sin depender solo del color')
    elif n==20:
        for i,x in enumerate((188,531)):
            box(x-138,28,276,166,lime if not i else night,9)
            for a,b,r in [(-76,-39,31),(-77,42,22),(53,-34,38),(76,41,23)]:
                ov(x+a,109+b,r,r*.51,'#70ac65' if not i else lake)
            ov(x-5,115,35,44,gold)
            ov(x,75,15,7,mint)
            caption(s,x,'Primer fondo' if not i else 'Fondo revisado')
        s.cap('Mismo fruto y misma posición · Prueba de contraste')
    elif n==21:
        for i,x in enumerate((142,360,578)):
            box(x-95,35,190,132,night,4)
            if i==0:
                box(x-85,45,170,112,tile,0)
                for k in range(4):ln(x-68,80+k*18,x+66,62+k*18,gray,2)
            elif i==1:
                for j,c in enumerate((pink,gold,violet,night)):box(x-84+42*j,45,42,112,c,0)
            else:sun_hill(s,x,102,.60,button=True)
            dot(x,191,17,lake)
            txt(x,198,i+1,20,white)
            caption(s,x,('Idea','Prueba de color','Obra final')[i],208)
        s.cap('Una muestra que permite seguir el proceso')
    elif n==22:
        sun_hill(s,185,126,1,button=True)
        box(358,33,307,194,tile,11)
        txt(511,74,'Botón de oro',29,night)
        ln(385,91,640,91,pink,3)
        txt(511,125,'Taller del valle',23,gray)
        txt(511,162,'Papel y lápices',23,gray)
        txt(511,201,'¿Dónde cae la tarde?',23,clay,True,270)
        s.cap('La obra y su ficha de sala')
    else:
        raise ValueError(f'Taller visual de cuarto desconocido {code}')
    return s.out()
