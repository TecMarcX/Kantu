"""Esquemas para sustentar decisiones éticas en cuarto de secundaria."""
from figures import SVG, A, B, blue, ink, mint, violet, white, gray, red, gold, drawicon
from etica_secundaria_tres import etica9


def etica10(figura):
    _, tipo, *datos = figura.split()
    tipos = ('argumento', 'barra', 'pasos', 'consulta', 'prueba',
             'archivo', 'acceso',
             'anuncio', 'ruta', 'cupo', 'etapas', 'jurado', 'datos')
    if tipo not in tipos:
        return etica9(figura)
    datos = [v.replace('_', ' ') for v in datos]
    pie = datos.pop()
    s = SVG(tipos.index(tipo) % 5)
    s.box(16, 13, 688, 235, white, 20)
    if tipo == 'argumento':
        assert len(datos) == 6
        for i in range(3):
            y = 26+73*i
            s.box(29, y, 181, 57, A[i], 12)
            s.text(119, y+37, datos[2*i], 24, white, w=167)
            s.arrow(224,y+28,260,y+28,gray,5)
            s.box(275, y, 410, 57, B[i], 12)
            s.lines(480, y+28, datos[2*i+1], 388, 51, 23, ink, n=2)
    elif tipo == 'barra':
        titulo,a,x,b,y = datos
        x,y = int(x),int(y)
        s.text(360,55,titulo,28,ink,w=640)
        escala=max(x,y)
        assert min(x,y)>=0 and escala>0
        for i,(nombre,num) in enumerate([(a,x),(b,y)]):
            h=81+i*76
            s.text(122,h+35,nombre,24,A[i],w=174)
            s.box(229,h,333,49,B[i],14)
            if num:
                s.box(229,h,333*num/escala,49,A[i],min(13,160*num/escala))
            s.text(628,h+36,str(num),31,ink,w=104)
    elif tipo in ('pasos','prueba','etapas'):
        assert len(datos)==6
        iconos={'pasos':['🔎','⚖️','📝'],'prueba':['📋','📊','💡'],'etapas':['📚','💬','🤝']}
        for i in range(3):
            x=26+230*i
            s.box(x,26,207,206,B[i],16)
            drawicon(s,x+103,70,iconos[tipo][i],62)
            s.text(x+103,137,datos[2*i],27,A[i],w=182)
            s.lines(x+103,184,datos[2*i+1],188,79,25,ink,n=3)
    elif tipo == 'consulta':
        grupo,a,x,b,y=datos
        s.dot(358,64,42,B[1])
        drawicon(s,358,65,'💬',62)
        s.line(90,69,303,69,mint,5)
        s.line(413,69,630,69,mint,5)
        for i,(persona,postura) in enumerate(((a,x),(b,y))):
            centro=182+355*i
            s.box(centro-151,38,302,59,A[i],14)
            s.text(centro,77,persona,26,white,w=277)
            s.box(centro-151,112,302,78,B[i],13)
            s.lines(centro,150,postura,284,66,25,ink,n=2)
        s.text(360,230,grupo,26,ink,w=639)
    elif tipo == 'archivo':
        simbolo,etapa1,x,etapa2,y=datos
        s.box(52,31,157,193,B[0],10,blue,4)
        drawicon(s,132,115,simbolo,96)
        for i in range(2):
            s.line(76,175+22*i,185-19*i,175+22*i,blue,5)
        for i,(nombre,dato) in enumerate(((etapa1,x),(etapa2,y))):
            h=29+i*104
            s.box(239,h,430,94,B[i+1],13)
            s.text(454,h+34,nombre,25,A[i+1],w=404)
            s.lines(454,h+67,dato,395,45,24,ink,n=2)
    elif tipo == 'datos':
        titulo, *filas = datos
        assert len(filas)==6
        s.text(359,55,titulo,28,ink,w=622)
        for j in range(3):
            x=35+j*220
            s.box(x,75,208,152,B[j],13)
            s.text(x+104,116,filas[2*j],24,A[j],w=187)
            s.lines(x+104,170,filas[2*j+1],184,80,31,ink,n=2)
    elif tipo == 'anuncio':
        mensaje,*lados=datos
        s.box(47,24,181,215,ink,22)
        s.box(59,42,157,174,B[0],10)
        s.dot(139,228,6,white)
        drawicon(s,138,99,'📢',82)
        s.lines(138,177,mensaje,144,58,22,ink,n=2)
        for j in range(2):
            x,y=251,33+j*105
            s.box(x,y,423,94,B[j+1],15)
            s.text(x+211,y+33,lados[2*j],25,A[j+1],w=387)
            s.lines(x+211,y+65,lados[2*j+1],389,48,24,ink,n=2)
    elif tipo == 'jurado':
        titulo,num,resto,glosa=datos
        num,resto=int(num),int(resto)
        assert 0<num<=12 and 0<=resto<=num
        s.text(358,54,titulo,28,ink,w=653)
        espacio=min(83,633/num)
        for j in range(num):
            x=360+(j-(num-1)/2)*espacio
            color=mint if j<num-resto else gray
            s.box(x-espacio*.3,117,espacio*.6,43,color,13)
            s.dot(x,96,min(21,espacio*.3),color)
            if j>=num-resto:
                s.line(x-15,127,x+15,150,white,6)
                s.line(x+15,127,x-15,150,white,6)
        s.box(72,174,576,59,B[1],12)
        s.lines(360,203,glosa,547,52,26,ink,n=2)
    elif tipo == 'ruta':
        titulo,origen,traba,destino=datos
        s.text(360,49,titulo,26,ink,w=644)
        s.box(45,76,625,79,B[0],15)
        s.box(262,68,201,96,mint,6)
        for u in range(9):
            s.box(276+20*u,82,12,68,white,1)
        s.line(70,116,625,116,ink,5)
        s.arrow(565,116,625,116,ink,5)
        s.dot(89,116,15,white,ink,5)
        s.dot(455,116,24,red,white,3)
        s.line(444,116,466,116,white,6)
        for i,t in enumerate((origen,traba,destino)):
            s.lines(127+232*i,202,t,196,62,22,ink if i!=1 else red,n=2)
    elif tipo == 'acceso':
        lugar,a,b=datos
        s.text(360,51,lugar,27,ink,w=640)
        for i,t in enumerate((a,b)):
            x=40+330*i
            color=red if i==0 else mint
            s.box(x,69,309,157,B[2 if i==0 else 1],12)
            s.line(x+42,108,x+42,196,ink,7)
            s.line(x+42,108,x+263,108,ink,7)
            s.line(x+263,108,x+263,196,ink,7)
            s.arrow(x+81,153,x+219,153,color,8)
            if i==0:
                s.box(x+136,118,32,86,white,5,color,5)
                s.line(x+143,129,x+161,148,color,6)
                s.line(x+143,148,x+161,129,color,6)
            s.text(x+154,95,t,22,color,w=281)
    elif tipo == 'cupo':
        titulo,n,t1,t2=datos
        n=int(n)
        assert 1<=n<=6
        s.text(358,48,titulo,27,ink,w=636)
        for i in range(4):
            for j in range(6):
                x=56+j*61
                y=68+i*41
                color=mint if j<n and i==3 else blue
                if j<n and i==3:
                    s.box(x,y,46,32,white,5,color,4)
                    s.text(x+23,y+25,'✓',24,color,w=37)
                else:
                    s.box(x,y,46,32,B[0],8,color,3)
                    s.line(x+5,y+26,x+41,y+26,color,5)
        for i,t in enumerate((t1,t2)):
            s.box(436,68+85*i,240,71,B[i],12)
            s.lines(556,103+85*i,t,213,59,22,A[i],n=2)
    s.cap(pie)
    return s.out()
