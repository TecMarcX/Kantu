"""Gráficos de inversión, efectivo y rendimiento de proyectos de cuarto de secundaria."""
from figures import SVG, A, B, blue, gray, ink, mint, red, white
from caja_secundaria_tres import caja9


def caja10(figura):
    _, modo, *datos = figura.split()
    if modo in ('margen', 'reparto', 'registro', 'pasos'):
        return caja9(figura)
    datos = [x.replace('_', ' ') for x in datos]
    pie = datos.pop()
    s = SVG(len(modo) % 5)
    s.box(16, 13, 688, 235, white, 17)

    def numero(t):
        return float(t.replace(',', '.').replace('−', '-'))

    if modo == 'tabla':
        assert len(datos) == 9
        for j, etiqueta in enumerate(datos):
            fila, col = divmod(j, 3)
            x, y = 31+221*col, 28+69*fila
            s.box(x, y, 215, 60, A[col] if not fila else B[col], 12)
            s.lines(x+107, y+30, etiqueta, 192, 55, 25, white if not fila else ink, n=2)
    elif modo == 'partida':
        concepto, a, b, c, d, e, f = datos
        s.text(360, 53, concepto, 27, ink, w=623)
        for i,(nombre,valor) in enumerate(((a,b),(c,d),(e,f))):
            x = 36+220*i
            s.box(x, 77, 206, 149, B[i], 16)
            s.lines(x+103, 116, nombre, 180, 68, 25, A[i], n=2)
            s.lines(x+103, 184, valor, 185, 58, 30, ink, n=2)
    elif modo == 'dos':
        titulo, a, x, b, y = datos
        valores = [numero(x),numero(y)]
        assert min(valores) >= 0 and max(valores) > 0
        s.text(360, 55, titulo, 28, ink, w=627)
        for i, (nombre,valor) in enumerate(((a,x),(b,y))):
            h = 80+i*78
            s.lines(126, h+24, nombre, 180, 58, 24, ink, n=2)
            s.box(233,h,316,49,B[i],10)
            ancho = 316*valores[i]/max(valores)
            if ancho > 0:
                s.box(233,h,ancho,49,A[i],min(10,ancho/2))
            s.text(620,h+34,valor,29,ink,w=130)
    elif modo == 'proceso':
        inicio, operacion, recurso, igual, resultado = datos
        for j,valor in enumerate((inicio,recurso,resultado)):
            x = 30+j*235
            s.box(x,55,191,147,B[j],13)
            s.text(x+95,139,valor,33,ink,w=171)
            if j<2:
                s.text(x+213,140,(operacion,igual)[j],34,A[j],w=39)
    elif modo == 'tiempo':
        titulo,*filas = datos
        n=len(filas)//2
        assert len(filas)==2*n and n in (3,4,5)
        s.text(360,52,titulo,27,ink,w=608)
        ancho=632/n
        s.arrow(34,135,682,135,gray,5)
        for i in range(n):
            x=41+ancho*(i+.5)
            s.lines(x,93,filas[i*2],ancho-15,53,24,ink,n=2)
            s.dot(x,135,14,A[i%3],white,3)
            s.box(x-ancho*.468,163,ancho*.936,66,B[i%3],11)
            s.lines(x,196,filas[i*2+1],ancho-21,59,27,ink,n=2)
    elif modo == 'serie':
        titulo,*filas=datos
        valores=[numero(v)for v in filas[1::2]]
        n=len(valores)
        assert len(filas)==2*n and 3<=n<=6 and max(valores)>min(valores)
        s.text(360,47,titulo,26,ink,w=624)
        menor,mayor=min([0]+valores),max([0]+valores)
        y=lambda v:181-92*(v-menor)/(mayor-menor)
        puntos=[(89+542*i/(n-1),y(v)) for i,v in enumerate(valores)]
        s.line(57,y(0),660,y(0),gray,2)
        for j in range(n-1):
            s.line(*puntos[j],*puntos[j+1],blue,5)
        for j,(x,alto) in enumerate(puntos):
            color=red if valores[j]<0 else mint
            s.dot(x,alto,10,color,white,2)
            s.text(x,alto-17,filas[2*j+1],22,color,w=97)
            s.text(x,226,filas[2*j],22,ink,w=109)
    else:
        raise ValueError(figura)
    s.cap(pie)
    return s.out()
