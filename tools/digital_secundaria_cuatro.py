"""Tablas, gráficos y decisiones que se pueden contrastar con las fichas de cuarto."""
from figures import SVG, white as blanco, ink as tinta, gray as gris, A as colores, B as fondos

def digital10(ficha):
    tipo,_,seleccion=ficha['fig'].split()[1].partition('-')
    esquema=ficha['diagram']
    partes=esquema['items']
    cabecera=ficha['table']['headers']
    filas=ficha['table']['rows']
    dibujo=SVG(0)
    texto=dibujo.text
    linea=dibujo.line
    caja=dibujo.box

    def panel():
        for i,campo in enumerate(partes):
            y=17+79*i
            caja(435,y,267,73,blanco,13)
            caja(447,y+13,6,47,colores[i],3)
            texto(574,y+26,campo['label'],20,colores[i],True,223)
            dibujo.lines(574,y+49,campo['detail'],224,34,20,tinta,True,2)

    def tabla():
        ancho=388/len(cabecera)
        alto=217/(len(filas)+1)
        caja(16,16,406,237,blanco,15)
        for j,fila in enumerate([cabecera]+filas):
            for i,valor in enumerate(fila):
                x=26+i*ancho
                y=27+j*alto
                destacado=str(j) in seleccion
                fondo=tinta if not j else fondos[1]if destacado else fondos[0]if i==0 else '#f2f6f9'
                caja(x,y,ancho-3,alto-3,fondo,5)
                color=blanco if not j else colores[1]if destacado else tinta
                texto(x+(ancho-3)/2,y+alto/2+5,valor,20,color,True,ancho-8)
        panel()

    def grafico():
        caja(16,16,406,237,blanco,15)
        series=len(cabecera)-1
        paso=344/len(filas)
        medida=min(49,(paso-9)/series)
        datos=[[float(t.replace(',','.'))for t in fila[1:]]for fila in filas]
        tope=max(max(fila)for fila in datos)or 1
        for i,nombre in enumerate(cabecera[1:]):
            x=219+(i-(series-1)/2)*177
            texto(x,47,nombre,21,colores[i],True,166)
        linea(42,196,396,196,gris,2)
        anterior=[None]*series
        for i,fila in enumerate(datos):
            base=219+paso*(i-(len(filas)-1)/2)
            texto(base,225,filas[i][0],20,tinta,True,paso-4)
            for j,v in enumerate(fila):
                cima=196-v*109/tope
                x=base+medida*(j-(series-1)/2)
                if tipo=='linea':
                    x=base
                    if anterior[j]:linea(*anterior[j],x,cima,colores[j],4)
                    dibujo.dot(x,cima,6,colores[j])
                    anterior[j]=(x,cima)
                elif v>0:caja(x-medida/2+2,cima,medida-4,196-cima,colores[j],3)
                texto(x,cima-10,filas[i][j+1],19,colores[j],True,medida if series>1 else paso-5)
        panel()

    def decision():
        caja(16,16,406,237,blanco,15)
        texto(219,45,cabecera[0],21,tinta,True,342)
        linea(219,91,219,137,gris,3)
        linea(121,137,317,137,gris,3)
        dibujo.path('M75 86 L219 51 L363 86 L219 121 Z',fondos[2],colores[2],3)
        texto(219,93,filas[0][0],20,colores[2],True,212)
        for j in [0,1]:
            centro=121+196*j
            dibujo.arrow(centro,137,centro,170,gris,3)
            texto(centro+37,162,cabecera[j+1],18,colores[j],True,66)
            caja(centro-91,174,182,60,fondos[j],10)
            dibujo.lines(centro,203,filas[0][j+1],169,51,20,tinta,True,2)
        panel()

    if tipo in ('barras','linea'):grafico()
    elif tipo=='decide':decision()
    elif tipo=='tabla':tabla()
    else:raise ValueError(ficha['id']+' sin modelo de gráfico')
    dibujo.cap(esquema['title'])
    return dibujo.out()
