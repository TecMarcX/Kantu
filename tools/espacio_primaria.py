"""Planos y mapas didácticos de localidades imaginarias para 3.º de primaria."""
from figures import B, SVG, blue, gold, gray, ink, mint, red, violet, white

def espacio3(mode):
    s=SVG(1)
    if mode=='clave':
        s.box(20,15,388,230,white,16)
        s.box(419,15,281,230,white,16)
        s.path('M27 127 Q114 68 186 127 T399 137','none',blue,12)
        for x,y in [(91,169),(480,170)]:
            s.box(x-21,y-21,42,42,mint,4)
        for x,y in [(277,61),(480,110)]:
            s.dot(x,y,19,violet)
        s.path('M450 214 Q465 202 480 214 T510 214','none',blue,9)
        s.text(560,55,'Leyenda',28,mint)
        for y,v in [(110,'Museo'),(170,'Plaza'),(214,'Río')]:
            s.text(532,y+7,v,24,ink,True,150,'start')
        s.cap('Valle Claro  ·  Símbolos del mapa')
    elif mode=='cuadros':
        s.box(20,12,680,237,white,15)
        for i,v in enumerate('ABC'):
            s.text(171+187*i,43,v,25,blue)
            s.text(56,94+60*i,i+1,25,blue)
        for i in range(4):
            s.line(78+187*i,55,78+187*i,235,gray,2)
            s.line(78,55+60*i,639,55+60*i,gray,2)
        for col,row,txt,idx in [(1,0,'Mercado',0),(2,1,'Museo',2),(0,2,'Parque',1)]:
            x,y=171+col*187,85+row*60
            s.box(x-88,y-24,176,48,B[idx],13)
            s.text(x,y+8,txt,24,ink,True,159)
        s.cap('Primero la letra de la columna y luego la fila')
    elif mode=='giro':
        s.box(20,15,380,230,white,18)
        s.box(414,15,286,230,white,18)
        s.line(82,130,332,130,gray,5)
        s.line(210,51,210,213,gray,5)
        s.arrow(210,130,332,130,red,7)
        for x,y,v in [(359,140,'N'),(205,236,'E'),(55,140,'S'),(210,43,'O')]:
            s.text(x,y,v,27,red if v=='N' else ink)
        s.dot(210,130,10,gold,ink,3)
        s.text(555,65,'Plano girado',29,mint,True,252)
        for i,v in enumerate(['Norte a la derecha','Este abajo','Sur a la izquierda','Oeste arriba']):
            s.text(555,108+36*i,v,22,ink,False,246)
        s.cap('La flecha roja señala el norte')
    elif mode=='escala':
        s.box(20,15,680,230,white,16)
        s.text(360,56,'Paseo del Bosque',26,mint)
        s.text(121,98,'Entrada',23,ink)
        s.text(601,98,'Mirador',23,ink)
        for i in range(3):
            x=120+160*i
            s.box(x,113,160,24,blue if i%2==0 else B[0],0,blue,2)
        for i in range(4):s.line(120+160*i,106,120+160*i,145,ink,4)
        for xx in (120,600):s.dot(xx,125,10,gold,ink,3)
        s.line(120,182,280,182,mint,5)
        for xx in (120,280):s.line(xx,171,xx,193,mint,4)
        s.text(200,221,'50 m',23,mint)
        s.text(468,193,'Escala gráfica',25,gray)
        s.cap('Cada tramo mide una barra de la escala')
    elif mode=='clima':
        s.box(20,15,680,230,white,15)
        s.text(357,50,'Climas del valle inventado de Suma',27,ink,True,615)
        s.path('M61 192 L74 107 L163 78 L229 95 L211 148 L271 200 L141 224 Z','#b9ebdc',mint,3)
        s.path('M229 95 L289 72 L410 109 L393 184 L310 215 L271 200 L211 148 Z','#ffe49b','#976013',3)
        s.text(139,160,'A',41,mint)
        s.text(314,160,'B',41,'#875912')
        s.text(551,103,'Leyenda',24,gray)
        s.text(551,153,'A   Húmedo',25,mint)
        s.text(551,203,'B   Seco',25,'#875912')
        s.cap('Datos de práctica  ·  No es un pronóstico')
    else:
        raise ValueError(mode)
    return s.out()

def espacio4(mode):
    """Croquis ficticios de cuarto grado y comparación de cambios territoriales."""
    s=SVG(1)
    s.box(16,12,688,237,white,16)
    if mode=='ruta':
        for r in range(4):
            x=70+132*r
            s.line(x,57,x,236,gray,2)
            s.line(70,57+r*60,598,57+r*60,gray,2)
            s.text(x+66,46,'ABCD'[r],24,blue)
            if r<3:s.text(44,96+60*r,r+1,24,blue)
        s.line(598,57,598,236,gray,2)
        for i,j,v,k in [(0,2,'Plaza',0),(2,0,'Museo',1),(2,1,'Feria',2),(3,2,'Parque',3)]:
            x=136+132*i;y=87+60*j
            s.box(x-59,y-23,118,46,B[k],10)
            s.text(x,y+8,v,23,ink,True,112)
        s.text(653,74,'N',26,red)
        s.arrow(653,163,653,92,red,6)
        s.cap('Barrio del Sol · Un paso por casilla vecina')
    elif mode=='paso':
        s.line(435,23,435,237,gray,2)
        s.path('M24 147 Q104 92 187 136 T425 115','none',blue,14)
        s.path('M72 63 L205 63 L205 200 L353 200','none',gray,8)
        s.box(188,120,34,51,gold,3,ink,2)
        s.dot(72,63,15,violet)
        s.text(120,106,'Posta',21,violet)
        s.box(338,185,30,30,mint,4)
        s.text(356,178,'Plaza',21,mint)
        s.text(566,47,'Leyenda',25,ink)
        s.path('M458 82 Q473 70 485 82 T511 82','none',blue,8)
        s.line(460,123,510,123,gray,8)
        s.box(469,146,31,37,gold,3,ink,2)
        for y,v in [(90,'Río'),(131,'Camino'),(172,'Puente')]:
            s.text(526,y,v,22,ink,True,153,'start')
        s.text(557,227,'Norte',22,red)
        s.arrow(642,230,642,195,red,4)
        s.cap('Valle Verde · Paso de una orilla a otra')
    elif mode=='tramos':
        s.text(370,46,'Dos caminos entre las mismas plazas',25,ink)
        for y,qty,v,c in [(86,3,'A',mint),(151,5,'B',blue)]:
            s.text(77,y+8,v,28,c)
            for j in range(qty):
                x=120+103*j
                s.box(x,y-15,103,30,c if j%2==0 else white,0,c,3)
            for x in (120,120+103*qty):s.dot(x,y,9,gold,ink,2)
        s.line(120,208,223,208,ink,5)
        for x in (120,223):s.line(x,195,x,221,ink,4)
        s.text(405,217,'Escala de cada tramo · 80 m',24,ink,True,330)
        s.cap('Caminos extendidos para comparar longitudes')
    elif mode=='cambio':
        for n,(txt,cells) in enumerate([('Año 1',{0,1,2,3,4,7}),('Año 2',{0,1,3,7})]):
            x=57+346*n
            s.text(x+130,48,txt,25,ink)
            for j in range(12):
                u=x+(j%4)*67;v=64+(j//4)*58
                s.box(u,v,61,50,B[1] if j in cells else '#e9eef5',6,mint if j in cells else gray,2)
                if j in cells:
                    s.line(u+31,v+18,u+31,v+41,ink,4)
                    s.dot(u+31,v+18,13,mint)
                else:s.text(u+31,v+33,'P',23,gray)
        s.cap('Árbol · Jardín      P · Piso pavimentado')
    elif mode=='pasillo':
        s.box(40,39,188,140,B[0],13,blue,3)
        s.box(495,39,184,140,B[1],13,mint,3)
        s.text(134,112,'Aula',29,blue)
        s.text(588,111,'Patio',29,mint)
        s.text(358,59,'Pasillo',24,gray)
        s.line(228,81,495,81,gray,5)
        s.line(228,145,495,145,gray,5)
        s.box(328,89,67,48,gold,6,ink,2)
        s.text(361,120,'Caja',21,ink)
        s.text(360,221,'Escuela imaginaria · Revisión previa',25,ink)
        s.cap('Modelo de práctica · No indica una evacuación')
    else:
        raise ValueError(mode)
    return s.out()
