"""Ejemplos visuales propios para los talleres de creación en primaria."""
from math import cos, sin, pi
from figures import B, SVG, blue, gold, gray, ink, mint, red, violet, white

honey, rust, plum, teal = "#ed9653", "#bd5335", "#593552", "#26afa5"
tint, dark, sky, leaf = "#f8d1a3", "#312636", "#70c5ec", "#487957"


def _tag(s, x, name, width=201):
    s.text(x, 235, name, 24, ink, w=width)


def _poly(s, points, c):
    s.path('M'+' L'.join(f'{x:.1f} {y:.1f}' for x, y in points)+' Z', c)


def _jar(s, x, y, f=1, hole=white, clay=rust):
    # El hueco del asa y el fondo comparten color.
    s.oval(x+46*f, y-7*f, 28*f, 39*f, clay)
    s.oval(x+46*f, y-7*f, 16*f, 26*f, hole)
    s.oval(x, y+14*f, 47*f, 50*f, clay)
    s.box(x-23*f, y-61*f, 46*f, 51*f, clay, 0)
    s.box(x-30*f, y-67*f, 60*f, 10*f, clay, 4)
    s.box(x-30*f, y+56*f, 60*f, 9*f, clay, 4)
    for i in range(3):
        xx=x+24*f*(i-1)
        _poly(s, [(xx,y),(xx+10*f,y+13*f),(xx,y+26*f),(xx-10*f,y+13*f)], gold)
    for dy in (-4, 31):
        s.line(x-42*f, y+dy*f, x+42*f, y+dy*f, tint, 3*f)


def _wave(s, x, y, color, width, cycles, step=25):
    p=f'M{x} {y}'
    for k in range(cycles):
        p+=f' q{step/2} -17 {step} 0 q{step/2} 17 {step} 0'
    s.path(p,'none',color,width)


def _bird(s, x, y, facing):
    s.oval(x, y, 51, 34, mint)
    s.dot(x+31*facing,y-29,27,teal)
    s.dot(x+38*facing,y-32,5,dark)
    _poly(s, [(x+53*facing,y-31),(x+89*facing,y-21),(x+53*facing,y-15)], honey)
    _poly(s, [(x-31*facing,y-15),(x-77*facing,y-36),(x-52*facing,y+16)], mint)
    s.oval(x-10*facing,y,31,16,sky)


def _hill(s, x, y, height, color, cap):
    _poly(s, [(x-123,y),(x-17,y-height*.7),(x+3,y-height),(x+46,y-height*.46),(x+120,y)],color)
    _poly(s, [(x-17,y-height*.7),(x+3,y-height),(x+46,y-height*.46),
              (x+12,y-height*.62),(x+3,y-height*.52)],cap)


def _kite(s, x, y, color):
    _poly(s, [(x-22,y),(x,y-19),(x+22,y),(x,y+29)],color)
    _poly(s, [(x,y-19),(x+22,y),(x,y+29)],gold)
    s.path(f'M{x} {y+29} q-5 12 -17 8 q-11 -4 -13 6','none',ink,2.7)


def arte3(code):
    n=int(code)
    s=SVG((n+2)%5)
    s.box(20,14,680,236,white,21)
    bx,dt,tx,ov,pa,ln=s.box,s.dot,s.text,s.oval,s.path,s.line
    if n==1:
        for i,c in enumerate(("#a55936","#c98051","#de9966")):
            x=93+i*114
            bx(x-45,61,90,105,c,17)
            _tag(s,x,chr(65+i))
        s.arrow(397,117,442,117)
        dt(563,88,60,dark)
        for dx in (-49,49):dt(563+dx,111,15,"#c98051")
        bx(544,157,38,40,"#c98051",9)
        pa('M481 207 Q490 166 543 172 Q563 204 583 172 Q635 166 644 207 Z',mint)
        ov(563,102,51,64,"#c98051")
        pa('M507 97 Q492 10 568 32 Q623 34 619 95 Q567 79 546 55 Q541 83 507 97',dark)
        for dx in (-20,20):dt(563+dx,105,5,dark)
        pa('M549 134 Q563 148 579 134','none',plum,4)
        _tag(s,563,'Una elección')
        s.cap('Autorretrato · Prueba tus propias mezclas')
    elif n==2:
        for x,shade in ((185,False),(523,True)):
            if shade:
                ov(x+27,179,116,15,"#d7deec")
            pa(f'M{x-105} 85 Q{x-92} 172 {x-42} 180 H{x+42} Q{x+92} 172 {x+105} 85 Z',honey)
            if shade:
                pa(f'M{x+53} 85 Q{x+40} 155 {x-20} 180 H{x+42} Q{x+92} 172 {x+105} 85 Z',rust)
                pa(f'M{x-78} 107 Q{x-71} 134 {x-55} 144','none',tint,10)
            ov(x,85,105,33,rust)
            ov(x,84,93,23,plum if shade else tint)
            _tag(s,x,'Con luz y sombra' if shade else 'Color plano',288)
        s.cap('La luz llega desde la izquierda')
    elif n==3:
        _jar(s,144,115,1.15)
        bx(88,103,113,49,'none',11,ink,4)
        s.arrow(263,126,351,126)
        bx(375,53,283,132,rust,9)
        for i in range(3):
            x=436+80*i
            _poly(s,[(x,73),(x+32,118),(x,163),(x-32,118)],gold)
        for y in (62,175):ln(383,y,650,y,tint,6)
        _tag(s,148,'Vista completa',235);_tag(s,515,'Detalle ampliado',272)
        s.cap('Encuadre · Elige qué queda dentro')
    elif n==4:
        for i,c in enumerate((white,sky,teal)):
            x=133+223*i
            bx(x-88,24,173,176,c,12)
            _jar(s,x-10,112,1.05,c,rust if i!=1 else white)
            _tag(s,x,('Objeto','Hueco azul','Fondo verde')[i])
        s.cap('El fondo se ve también a través del asa')
    elif n==5:
        for i,c in enumerate((B[4],sky,blue)):
            x=48+222*i
            bx(x,36,178,156,c,15)
            for j in range(3):_wave(s,x+14,77+j*36, '#fffdf3' if i else '#d6bd78',7,3)
            _tag(s,x+89,('Cera clara','Lavado suave','Azul intenso')[i])
        s.cap('Reserva · Las líneas de cera resisten el agua')
    elif n==6:
        for i in range(2):
            x=190+335*i
            bx(x-145,33,290,161,B[0],14)
            for dx,dy in [(-67,5),(-16,-18),(35,6),(70,-12)]:
                for j,c in ([(19,'#c9d8ff'),(12,'#acbff2'),(6,'#8ea9ed'),(0,'#758edb')] if i else [(0,blue)]):
                    dt(x+dx,113+dy,33+j,c)
            _tag(s,x,'Papel húmedo' if i else 'Papel seco',258)
        s.cap('Compara un borde nítido con uno difuso')
    elif n==7:
        for i,step in enumerate((42,28,17)):
            x=48+222*i
            bx(x,34,178,158,B[0],12)
            for j,y in enumerate(range(50,186,step)):
                for xx in range(x+15+(j%2)*6,x+170,step):
                    dt(xx,y,6,blue)
            _tag(s,x+89,('Separados','Más próximos','Muy juntos')[i])
        s.cap('Mismo punto · Cambia la distancia')
    elif n==8:
        for i,x in enumerate((188,528)):
            bx(x-144,25,288,175,B[0],10)
            bx(x-144,111,288,89,sky,7)
            _hill(s,x,111,76,plum,white)
            if i:
                _hill(s,x,111,-76,violet,B[0])
                for j in range(4):
                    k=60+j*24
                    ln(x-k,133+j*16,x-k+40,133+j*16,white,3)
                    ln(x+k-40,133+j*16,x+k,133+j*16,white,3)
            ln(x-144,111,x+144,111,ink,2)
            _tag(s,x,'Tras abrir' if i else 'Antes de doblar')
        s.cap('Doblez horizontal · El pico apunta hacia abajo')
    elif n==9:
        for i in range(3):
            x=135+225*i
            for j in range(1+i*2):
                ov(x,113,92-16*j,80-14*j,(leaf,'#91bc5e','#427961','#bcda68',gold)[j])
            _tag(s,x,('Un óvalo','Centro común','Cinco niveles')[i])
        s.cap('Capas de papel inspiradas en las terrazas de Moray')
    elif n==10:
        grid=['00000000','00033000','40044400','44444440','44444440','40044400','00033000','00000000']
        for i in range(3):
            x=48+222*i
            for j,row in enumerate(grid):
                for k,a in enumerate(row):
                    c=('#fff9e8',rust,mint,'#fab722','#285182')[int(a)]
                    if i==0 and a=='3':c='#fff9e8'
                    if i==2 and (j,k)==(3,5): c='#fff9e8'
                    bx(x+21*k,29+21*j,21,21,c,0,'#b9c3d4',1)
            _tag(s,x+84,('Cuerpo','Aletas','Ojo claro')[i])
        s.cap('Crear · Un pez en ocho filas y ocho columnas')
    elif n==11:
        _bird(s,178,116,1);_bird(s,542,116,-1)
        ln(358,37,358,192,gray,3)
        _tag(s,178,'Dibujo inicial');_tag(s,542,'Impresión')
        s.cap('Una sola transferencia invierte la dirección')
    elif n==12:
        for i,x in enumerate((183,533)):
            bx(x-146,27,292,175,B[0],14)
            for j,dx in enumerate((-78,0,78)):
                _kite(s,x+dx,113+(1-j)*43*i,(mint,violet,rust)[j])
            _tag(s,x,'En diagonal' if i else 'En horizontal')
        s.cap('Las mismas cometas, dos recorridos para la mirada')
    elif n==13:
        for x in (114,606):
            bx(x-79,29,158,175,rust,7)
            bx(x-65,42,130,149,tint,3)
            s.flower(x,116,48)
        bx(207,25,306,185,plum,6)
        bx(217,36,286,164,B[4],3)
        pa('M217 115 L285 69 L360 125 L428 56 L503 119 V200 H217 Z',leaf)
        bx(217,145,286,55,'#b9da82',0)
        for x,c in ((285,blue),(344,rust),(425,violet)):
            bx(x-17,140,35,51,c,10)
            dt(x,130,17,honey)
            ov(x,118,26,7,plum)
            bx(x-12,109,24,10,plum,4)
        _tag(s,114,'Puerta');_tag(s,360,'Escena');_tag(s,606,'Puerta')
        s.cap('Una fiesta imaginada en un marco con dos puertas')
    elif n==14:
        for i in range(3):
            x=136+224*i
            dt(x,113,80,rust)
            dt(x,113,57,tint)
            dt(x,113,33,plum)
            _poly(s,[(x,113),(x-15,25),(x+91,28),(x+90,98)],white)
            if i:
                pa(f'M{x} 113 L{x-13} 35 A80 80 0 0 1 {x+78} 99 Z',teal)
                if i==1:dt(x+32,74,12,white)
                else:
                    for k in (0,1):ln(x+6+k*12,67-k*4,x+42+k*12,91-k*4,white,5)
            _tag(s,x,('Falta una parte','Idea con punto','Idea con líneas')[i])
        s.cap('Dos propuestas inventadas para el mismo hueco')
    elif n==15:
        for j,y in enumerate((85,177)):
            for i,letter in enumerate('AGUA'):
                x=182+i*119
                tx(x,y+(12*sin(i*pi/1.5) if j else 0),letter,74,blue if j else ink)
            if j:_wave(s,144,197,mint,4,9,24)
        s.cap('Letras con movimiento que aún se pueden leer')
    elif n==16:
        for i,x in enumerate((182,538)):
            bx(x-145,29,290,168,B[4],12)
            dt(x+100,84,27,gold)
            if i:
                tx(x-26,94,'FERIA',51,ink)
                tx(x-21,131,'de arte',32,mint)
                tx(x,176,'Viernes · Patio',27,ink)
            else:
                tx(x,55,'Feria de arte',17,honey)
                tx(x,175,'Viernes · Patio',17,honey)
            _tag(s,x,'Ajuste' if i else 'Primer boceto')
        s.cap('Compara desde lejos · ¿Se lee el aviso?')
    else:
        raise ValueError(f"Taller visual de tercer grado desconocido {n}")
    return s.out()
