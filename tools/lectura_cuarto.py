"""Seis textos discontinuos de práctica para lectura en cuarto de primaria."""
from figures import B, SVG, white, mint, blue, violet, ink, gold, red, gray


def _table(s, headers, rows, y=69):
    for j,row in enumerate([headers,*rows]):
        for i,word in enumerate(row):
            x=27+223*i
            v=y+j*61
            s.box(x,v,218,57,ink if not j else white,9)
            s.text(x+109,v+37,word,25,white if not j else blue if i==0 else ink,w=202)


def lect4(key):
    n=int(key)
    s=SVG((n-19)%5)
    if n==19:
        s.box(23,16,674,312,white,20)
        s.text(360,59,'Exploradores del patio',35,blue)
        s.text(360,99,'ÍNDICE',24,gray)
        for i,(title,page) in enumerate((('Huellas en el suelo',4),('Un bebedero para aves',10),('Plumas de muchos colores',17),('Pequeño diccionario',22))):
            y=145+i*51
            s.text(65,y,title,26,ink,w=431,align='start')
            s.line(487,y-8,587,y-8,gray,2)
            s.text(635,y,page,27,mint)
    elif n==20:
        s.text(360,55,'Punto de atención de la feria',33,ink)
        for j,(place,words,way) in enumerate((('Mesa A','Atención en quechua y castellano',-1),('Mesa B','Atención en aimara y castellano',1))):
            x=29+332*j
            col=(blue,mint)[j]
            s.box(x,82,328,232,white,20)
            s.box(x+15,96,298,54,col,15)
            s.text(x+164,133,place,30,white)
            s.lines(x+164,205,words,280,92,26,ink,True,3)
            s.arrow(x+164-way*48,276,x+164+way*48,276,col,7)
    elif n==21:
        s.box(22,17,676,310,white,20)
        s.text(360,62,'Taller de barro',32,ink)
        s.box(50,85,620,62,ink,11)
        s.text(360,128,'CAMBIO DE SEDE',39,white)
        s.text(169,205,'Patio',33,gray)
        s.line(117,193,220,193,red,5)
        s.arrow(253,195,354,195,blue)
        s.text(512,206,'Salón Azul',34,blue,w=243)
        s.line(399,215,626,215,blue,4)
        s.text(360,273,'Sábado, de 10 a 11 de la mañana',26,ink)
        s.text(360,307,'La hora se mantiene',23,mint)
    elif n==22:
        s.text(360,43,'Feria de oficios · Plano del patio',30)
        for i,(label,bg) in enumerate((('Tejidos',blue),('Canastas',violet),('Mates',mint),('Retablos',ink))):
            x=49+360*(i%2)
            y=66+113*(i//2)
            s.box(x,y,262,87,white,15)
            s.box(x+15,y+14,40,58,bg,9)
            s.text(x+35,y+52,str(i+1),25,white)
            s.text(x+155,y+52,label,27,bg,w=175)
        s.arrow(360,279,360,208,red,6)
        s.text(360,317,'Entrada',28,ink)
    elif n==23:
        s.text(360,44,'Radio escolar · Programa de la mañana',29,ink)
        _table(s,['Día','Recreo 1','Recreo 2'],[['Lunes','Entrevista','Cuento'],['Martes','Cuento','Acertijos']],60)
        s.box(30,254,660,68,white,12)
        s.lines(360,288,'Solo esta semana, los dos programas del martes intercambian sus turnos.',612,61,24,blue,True,2)
    elif n==24:
        s.text(360,47,'Sondeo de cuarto grado',32)
        s.text(360,86,'¿Qué tema prefieres para el mural?',24,gray)
        for j,(label,v,c) in enumerate((('Aves',8,blue),('Ríos',7,mint),('Frutas',5,violet))):
            y=115+j*52
            s.text(112,y+27,label,24,ink,w=132)
            for k in range(v):
                s.box(204+k*49,y+3,40,30,c,7)
            s.text(640,y+27,v,26,c)
        s.text(360,301,'20 votos · Cada recuadro vale un voto',24,ink)
    else:
        raise ValueError(key)
    return s.out()
