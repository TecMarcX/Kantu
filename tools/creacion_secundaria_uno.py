"""Estudios de dibujo, color, collage, volumen, fotografía y edición para primero de secundaria."""
from math import sin,cos,pi
from figures import SVG,ink as tinta,blue as azul,mint as verde,red as rojo,white as blanco,gray as gris,violet as violeta,orange as naranja,gold as oro
from tecnologia_quinto import texto
from arte_quinto import forma,etiqueta
papel,azulado,arena,cielo,morado='#fff9e7','#d0e9ec','#ffe7ac','#aed6e5','#69408b'
teja,terracota,marino,carbon,carbon_claro='#973b27','#d96a44','#184862','#333e52','#95a2b4'
verde_claro,hoja,amarillo,rosa,uva='#a9d27d','#196151','#f8ca54','#f5a498','#9b3663'
puntos=[140,360,580]

def marco(d,x,fondo=papel):
    d.box(x-100,26,200,176,fondo,9)

def jarra(d,x,cuerpo=blanco,asa=True,hueco=True,borde=carbon,grosor=3):
    if asa:
        d.path(f'M{x+23} 81 C{x+96} 34 {x+106} 141 {x+41} 146 L{x+35} 126 C{x+78} 116 {x+76} 73 {x+28} 99 Z',cuerpo,borde,grosor)
        if not hueco:d.oval(x+49,107,21,32,cuerpo)
    d.path(f'M{x-25} 56 L{x-23} 84 Q{x-82} 125 {x-36} 176 Q{x} 185 {x+36} 176 Q{x+82} 125 {x+23} 84 L{x+25} 56 Z',cuerpo,borde,grosor)
    d.oval(x,56,25+grosor/2,7+grosor/2,borde)
    d.oval(x,56,25-grosor/2,7-grosor/2,cuerpo)

def estudio(d,n):
    for i,x in enumerate(puntos):
        marco(d,x)
        if n==1:
            if i<2:
                d.box(x-53,48,106,134,'none',1,verde,2)
                d.line(x,39,x,192,azul,2)
                for y in [56,84,134,176]:d.line(x-57,y,x+57,y,carbon_claro,1.5)
            if i==1:jarra(d,x,papel,False,borde=teja)
            if i==2:jarra(d,x-9,arena,borde=teja)
        elif n==2:
            jarra(d,x-10,carbon,True,i!=0,borde=carbon)
            if i==1:
                d.oval(x+47,103,6,14,amarillo)
                d.arrow(x+80,54,x+53,85,teja,3)
        elif n==3:
            alto=[6,21,47][i]
            d.oval(x,121,75,alto+4,teja)
            d.oval(x,121,72,alto,papel)
            d.line(x-82,121,x+82,121,carbon_claro,1.8)
            d.line(x,121-alto,x,121+alto,azul,3)

            texto(d,x,185,'Mismo ancho',156,gris,16)
        elif n==4:
            for j in range(7):
                y=47+j*22
                k=[2,1+j*.89,6-j*.75][i]
                d.path(f'M{x-76} {y+5} Q{x-36} {y-13} {x} {y} T{x+76} {y-4}','none',carbon,k)
        elif n==5:
            d.box(x-67,47,134,134,blanco,1)
            paso=[15,8,8][i]
            for j in range(-60,65,paso):
                d.line(x+j,52,x+j,176,carbon,2.2)
                if i==2:d.line(x-62,114+j,x+62,114+j,carbon,2.2)
        else:
            if i==0:jarra(d,x-10,arena,borde=teja)
            if i==1:
                d.oval(x,60,33,8,teja)
                d.oval(x,60,26,5,papel)
                d.oval(x,134,62,52,terracota)
                d.box(x-30,60,60,70,terracota,0)
                d.oval(x+47,98,31,34,teja)
                d.oval(x+47,98,17,19,papel)
                d.oval(x,134,60,52,terracota)
            if i==2:
                d.box(x-68,40,136,146,teja,8)
                d.path(f'M{x-20} 67 L{x+16} 67 L{x+16} 93 Q{x+58} 129 {x+26} 160 L{x-29} 160 Q{x-59} 128 {x-20} 93Z',papel)
                d.oval(x+26,109,24,25,papel)
                d.oval(x+30,107,10,11,teja)

def cerros(d,x,colores,sol=amarillo,blanco_reserva=False):
    a,b,c=colores
    d.box(x-94,36,188,156,a,3)
    d.dot(x+45,72,19,sol)
    forma(d,[(x-94,127),(x-27,62),(x+45,138),(x+94,105),(x+94,191),(x-94,191)],b)
    forma(d,[(x-94,122),(x-17,160),(x+43,115),(x+94,139),(x+94,192),(x-94,192)],c)
    if blanco_reserva:
        forma(d,[(x-53,87),(x-27,62),(x-3,87),(x-23,80),(x-33,89),(x-40,81)],blanco)
        d.path(f'M{x-15} 151 Q{x+28} 162 {x-21} 171 T{x+8} 190','none',blanco,5)

def pintura(d,n):
    for i,x in enumerate(puntos):
        marco(d,x,blanco)
        if n==7:
            for j,c in enumerate([['#25449a','#7189bd','#b3c9e0'],['#902449','#ba708c','#eac9ce'],['#0f6e64','#5ca49a','#bfdfd4']][i]):
                y=45+49*j
                forma(d,[(x-81,y+5),(x+75,y),(x+86,y+24),(x+28,y+33),(x-78,y+30),(x-88,y+13)],c)
        if n==8:
            cerros(d,x,[['#8eb9c0','#8aabb8','#82a1b1'],['#d2e4e2','#7da9b9','#25597b'],['#e9edf0','#a3a9b0','#364350']][i],blanco)
        if n==9:
            paleta=[['#f9b338','#b45828','#783a28'],['#b3dfed','#4878a4','#273e6d'],['#f9b338','#4878a4','#273e6d']][i]
            cerros(d,x,paleta,blanco)
        if n==10:
            d.box(x-90,37,180,150,['#edae21','#be9e59','#928b7e'][i],5)
            d.dot(x,111,52,blanco)
            d.dot(x,111,43,['#edae21','#be9e59','#928b7e'][i])
        if n==11:
            cerros(d,x,[[blanco,azulado,cielo],[cielo,'#7d9eb4',marino],[cielo,'#7d9eb4',marino]][i],blanco,i!=1)
        if n==12:
            d.box(x-85,40,170,144,papel,5)
            if i==0:
                for j,c in enumerate(['#d7e2f1','#bccfe7','#99b9d7','#7ba2c7','#567fac','#365f94']):
                    d.oval(x,112,77-j*7,64-j*6,c)
            elif i==1:
                d.oval(x,112,47,47,'#365f94')
            else:
                for j in range(19):
                    y=59+6*j
                    d.line(x-61+(j%3)*4,y,x+60-j%5*6,y,marino if j%4 else azul,2.5)

def casa(d,x,y,k,c=terracota):
    d.box(x-22*k,y-29*k,44*k,29*k,c,0)
    forma(d,[(x-26*k,y-29*k),(x,y-47*k),(x+26*k,y-29*k)],marino)
    d.box(x-6*k,y-16*k,12*k,16*k,papel,0)

def recortes(d,n):
    for i,x in enumerate(puntos):
        marco(d,x)
        if n==13:
            for j in range(9):
                a=x+(j%3-1)*56
                y=64+j//3*54
                if i==2 and j==4:d.dot(a,y,20,teja)
                else:forma(d,[(a-21,y+18),(a+21,y+18),(a,y-18)],teja if i==1 and j==4 else marino)
        if n==14:
            for j in range(5):
                a=x-73+j*36
                y=117+[0,(2-j)*27,(j-2)*27][i]
                d.box(a-15,y-15,30,30,marino if j!=2 else terracota,3)
        if n==15:
            d.box(x-88,48,176,136,cielo,1)
            forma(d,[(x-88,142),(x-41,81),(x+7,133),(x+40,92),(x+88,138),(x+88,184),(x-88,184)],verde)
            if i==0:d.box(x-88,139,176,45,marino,1)
            else:
                forma(d,[(x-88,145)]+[(x-80+j*10,146-[0,5,2,12,7,1,4][j%7])for j in range(17)]+[(x+88,145),(x+88,184),(x-88,184)],marino)
                if i==2:
                    for j in range(5):d.line(x-72+j*30,163,x-54+j*30,163,cielo,3)
        if n==16:
            if i==0:
                for j in [-1,0,1]:casa(d,x+61*j,143,.95)
            if i==1:
                for j in [-1,0,1]:casa(d,x+40*j,130+j*19,1.29)
            if i==2:
                for j in [-1,0,1]:casa(d,x+j*34,120+j*34,1.12+.43*j,[azul,verde,terracota][j+1])
        if n==17:
            d.box(x-84,37,168,152,marino,0)
            if i==0:
                d.box(x-22,69,44,86,papel,0)
                d.dot(x,69,22,papel)
            if i==1:
                d.box(x-6,65,12,124,papel,0)
                d.dot(x,65,6,papel)
                d.line(x-19,147,x-8,147,oro,3)
                d.line(x+8,147,x+19,147,oro,3)
            if i==2:
                d.box(x-37,85,74,104,papel,0)
                d.dot(x,85,37,papel)
                d.box(x-44,178,88,11,arena,0)
        if n==18:
            for j in [0,1]:
                a=x-87+j*91
                d.box(a,49,83,132,azulado,1)
                alto=126 if j==0 or i!=0 else 92
                forma(d,[(a,alto-11+j*11),(a+83,alto+j*12),(a+83,181),(a,181)],hoja)
                if j==0:casa(d,a+37,115,.94)
                if j==1 and i==2:
                    d.dot(a+52,79,19,terracota)
                    casa(d,a+37,137,.84)

def papelera(d,n):
    for i,x in enumerate(puntos):
        marco(d,x)
        if n==19:
            if i==0:d.box(x-85,81,170,60,terracota,1)
            if i==1:
                for j in range(4):d.box(x-84+j*42,64,41,98,[teja,terracota][j%2],0)
                for j in [-1,0,1]:d.line(x+j*42,63,x+j*42,164,blanco,2)
            if i==2:
                for j in range(4):
                    a=x-79+j*39
                    y=68+(j%2)*26
                    b=y+(1 if j%2==0 else -1)*26
                    forma(d,[(a,y),(a+39,b),(a+39,b+80),(a,y+80)],[terracota,teja][j%2])
        if n==20:
            if i==0:d.box(x-82,71,164,80,verde,2)
            else:
                d.oval(x,162,59,17,verde)
                d.box(x-59,71,118,91,verde,0)
                d.oval(x,71,59,18,hoja)
                d.oval(x,71,53,12,papel)
                if i==1:d.box(x-8,90,19,83,verde_claro,2)
                if i==2:
                    d.oval(x,70,39,9,teja)
                    d.box(x-39,55,78,15,terracota,0)
                    d.oval(x,56,39,11,teja)
                    d.oval(x,56,32,6,papel)
        if n==21:
            numero=[1,2,4][i]
            for j in range(numero):
                a=x+(j-(numero-1)/2)*43
                forma(d,[(a-21,171),(a+1,61),(a+21,171)],teja)
                forma(d,[(a-21,171),(a+1,61),(a+9,94)],oro)
                d.line(a-19,169,a,65,terracota,7)
                d.line(a,65,a+20,169,terracota,7)
                d.line(a-21,171,a+21,171,marino,3)
        if n==22:
            a=[x,x+36,x+36][i]
            d.box(x-[22,22,70][i],164,[44,44,140][i],12,marino,1)
            d.box(x-7,74,14,90,verde,0)
            d.box(min(x,a)-8,69,abs(x-a)+16,15,verde,0)
            d.box(a-44,48,88,50,terracota,3)
            for y in range(105,186,13):d.line(a,y,a,y+5,teja,2)
            d.dot(a,74,5,blanco)
        if n==23:
            if i==0:
                d.box(x-76,48,152,133,azulado,1)
                d.dot(x-34,111,32,teja)
                d.box(x+14,83,46,56,marino,4)
            if i==1:
                d.oval(x-28,165,32,10,teja)
                d.box(x-60,84,64,81,terracota,1)
                d.oval(x-28,84,32,10,teja)
                d.box(x+21,58,46,111,marino,1)
            if i==2:
                d.box(x-28,58,56,111,marino,1)
                d.oval(x,165,32,10,teja)
                d.box(x-32,84,64,81,terracota,1)
                d.oval(x,84,32,10,teja)
        if n==24:
            d.box(x-76,48,152,130,cielo,2)
            d.dot(x,97,23,oro)
            for j in [-1,1]:
                ancho=[63,48,32][i]
                a=x-76 if j==-1 else x+76-ancho
                d.box(a,60,ancho,118,marino,1)
            d.box(x-76,49,152,20,marino,1)
            d.line(x-76,178,x+76,178,teja,5)

def pera(d,x,y,k=1,c=oro):
    d.line(x,y-21*k,x+4*k,y-37*k,teja,4*k)
    d.oval(x+11*k,y-30*k,9*k,4*k,hoja)
    d.oval(x,y-8*k,15*k,17*k,c)
    d.oval(x,y+11*k,22*k,21*k,c)
    d.oval(x-7*k,y-8*k,3*k,7*k,arena)

def fotografia(d,n):
    for i,x in enumerate(puntos):
        marco(d,x,carbon)
        d.box(x-94,32,188,164,blanco,2)
        d.box(x-88,38,176,152,azulado,2)
        if n==25:
            if i==0:
                d.line(x-88,116,x+88,116,marino,4)
                d.oval(x,141,69,17,blanco)
                for j in [-1,0,1]:pera(d,x+j*37,117,.74)
            elif i==1:
                d.oval(x,155,76,21,blanco)
                pera(d,x,112,1.4)
            else:
                d.box(x-86,100,172,89,oro,0)
                d.line(x-7,100,x+12,54,teja,14)
                d.oval(x+29,65,42,13,hoja)
                d.oval(x-10,107,75,27,oro)
        if n==26:
            if i==0:
                for j in range(8):
                    d.line(x-80+j*22,45,x-80+j*22,182,terracota if j%2 else marino,8)
            elif i==1:d.line(x-88,109,x+88,109,marino,7)
            else:d.box(x-88,162,176,27,cielo,0)
            pera(d,x,117,1.55)
        if n==27:
            a=x+[-34,0,34][i]
            d.oval(a,151,46 if i!=1 else 32,11,'#8c9bad')
            d.dot(x+[56,0,-56][i],61,14,amarillo)
            d.dot(x,115,38,teja)
            d.oval(x+[10,0,-10][i],109,26,29,terracota)
            d.oval(x+[17,0,-17][i],98,9,8,papel)
        if n==28:
            if i==0:
                forma(d,[(x-70,47),(x+70,47),(x+49,183),(x-49,183)],papel,marino,3)
            elif i==1:
                forma(d,[(x-40,43),(x+77,63),(x+52,183),(x-65,163)],papel,marino,3)
            else:
                d.box(x-63,50,126,128,papel,1,marino,3)
            pera(d,x,112,1.16)
        if n==29:
            ancho,alto=[(168,112),(112,112),(72,108)][i]
            d.box(x-ancho/2,114-alto/2,ancho,alto,papel,1,marino,2)
            pera(d,x,115,1.14)
            if i==0:
                for j in [-1,1]:pera(d,x+j*70,129,.55,terracota)
        if n==30:
            tam=[5,10,20][i]
            paso=140/tam
            for a in range(tam):
                for b in range(tam):
                    h=(a+.5)/tam
                    v=(b+.5)/tam
                    if (h-.5)**2+(v-.63)**2<.09 or (h-.5)**2+(v-.37)**2<.036:color=oro
                    elif abs(h-.51)<.05 and .06<v<.32:color=teja
                    elif (h-.64)**2+3*(v-.15)**2<.017:color=hoja
                    else:color=blanco
                    d.box(x-70+a*paso,44+b*paso,paso-.65,paso-.65,color,0)

def ficha(d,x,y,k,clase):
    d.box(x-41*k,y-50*k,82*k,100*k,blanco,4,marino,2)
    if clase==0:
        d.line(x-22*k,y-27*k,x+22*k,y-27*k,gris,4)
        for j in range(4):d.line(x-27*k,y+(-9+13*j)*k,x+(27 if j!=3 else 5)*k,y+(-9+13*j)*k,carbon_claro,3)
    elif clase==1:
        d.line(x-26*k,y-31*k,x+26*k,y-31*k,marino,3)
        forma(d,[(x-33*k,y+24*k),(x-12*k,y-15*k),(x+21*k,y+24*k)],verde)
        d.dot(x+15*k,y-4*k,12*k,terracota)
        d.line(x-25*k,y+34*k,x+25*k,y+34*k,marino,2.5)
    else:
        d.path(f'M{x-24*k} {y-19*k} Q{x+26*k} {y-49*k} {x+24*k} {y+3*k} T{x-24*k} {y+24*k}','none',azul,3)
        d.line(x-23*k,y+36*k,x+23*k,y+36*k,carbon_claro,3)

def carpeta(d,n):
    for i,x in enumerate(puntos):
        marco(d,x)
        if n==31:
            if i==0:
                ficha(d,x,113,1.32,0)
                d.dot(x+43,81,18,marino)
                texto(d,x+43,87,'?',25,blanco,21)
            elif i==1:
                d.line(x-68,168,x-68,77,marino,6)
                d.line(x+68,168,x+68,77,marino,6)
                d.box(x-87,54,174,84,blanco,5,marino,3)
                texto(d,x,104,'PAPEL',149,marino,27)
            else:
                d.box(x-71,122,142,55,verde,5)
                ficha(d,x,89,.72,0)
                d.arrow(x-64,66,x-64,117,verde,3)
        if n==32:
            if i==0:ficha(d,x,115,1.28,1)
            if i==1:
                d.dot(x-26,113,32,terracota)
                forma(d,[(x+4,149),(x+54,70),(x+70,149)],verde)
            if i==2:
                d.box(x-53,64,106,114,verde,3)
                d.dot(x,100,24,amarillo)
                d.box(x-33,112,66,40,papel,3)
                d.line(x-19,124,x+19,124,teja,3)
        if n==33:
            d.box(x-75,44,150,143,blanco,3,marino,2)
            if i==0:
                d.box(x-60,60,120,40,hoja,1)
                d.box(x-42,109,84,53,arena,2)
            if i==1:
                d.box(x-60,58,52,112,arena,1)
                d.box(x+5,58,56,112,hoja,1)
            if i==2:
                d.box(x-60,58,120,86,arena,1)
                d.box(x-60,152,120,18,hoja,1)
        if n==34:
            d.box(x-74,50,148,127,[arena,marino,marino][i],5)
            d.box(x-45,128,90,34,verde_claro,3)
            d.arrow(x,63,x,115,[amarillo,amarillo,blanco][i],[5,5,10][i])
            if i==2:texto(d,x,152,'PAPEL',78,marino,18)
        if n==35:
            for j in range(5):
                a=x-68+34*j
                d.dot(a,100,14,hoja if j<[2,4,5][i] else carbon_claro)
                texto(d,a,106,'+'if j<[2,4,5][i] else '?',21,blanco,17)
            texto(d,x,153,str([2,4,5][i])+' de 5',144,tinta,26)
        if n==36:
            if i==0:
                ficha(d,x-25,99,1,0)
                ficha(d,x+25,129,1,2)
            if i==1:
                ficha(d,x-27,113,.9,2)
                ficha(d,x+39,113,.9,1)
            if i==2:
                d.box(x-71,55,142,127,teja,7)
                ficha(d,x,112,1,1)
                d.box(x-77,142,154,45,terracota,6)
                texto(d,x,172,'PROCESO',129,blanco,22)

def creacion7(codigo):
    n=int(codigo)
    d=SVG(n%5)
    d.box(16,12,688,237,blanco,15)
    [estudio,pintura,recortes,papelera,fotografia,carpeta][(n-1)//6](d,n)
    rotulos,pie=titulos[n]
    for x,valor in zip(puntos,rotulos):etiqueta(d,x,valor,193)
    d.cap(pie,tinta)
    return d.out()

titulos = {1: (['Límites', 'Eje y perfil', 'Con asa'], 'Del encaje al contorno de una jarra'),
 2: (['Cerrado', 'Observación', 'Reserva'], 'El hueco también tiene un contorno'),
 3: (['Vista rasante', 'Intermedia', 'Más elevada'], 'Un mismo ancho y tres aperturas'),
 4: (['Uniforme', 'Aumenta', 'Disminuye'], 'La trayectoria se mantiene y el grosor cambia'),
 5: (['Separada', 'Cercana', 'Cruzada'], 'Más marcas y menos papel visible'),
 6: (['Observación', 'Simplificación', 'Símbolo'], 'Una señal conserva rasgos de la jarra'),
 7: (['Azul', 'Carmín', 'Verde'], 'Tres colores con tres grados de dilución'),
 8: (['Poco contraste', 'Más contraste', 'Solo grises'], 'El valor separa las capas del paisaje'),
 9: (['Cálida', 'Fría', 'Combinada'], 'La forma se conserva y la paleta cambia'),
 10: (['Más vivo', 'Intermedio', 'Apagado'], 'Tres intensidades aproximadas del amarillo'),
 11: (['Planeamiento', 'Sin reserva', 'Con reserva'], 'El blanco se decide antes de la aguada'),
 12: (['Difuso', 'Definido', 'Entrecortado'], 'Una mancha puede tener bordes muy distintos'),
 13: (['Repetición', 'Cambia el color', 'Cambia la forma'], 'La excepción modifica la lectura del conjunto'),
 14: (['Horizontal', 'Subida', 'Bajada'], 'La alineación sugiere un camino'),
 15: (['Recto', 'Rasgado', 'Con reflejos'], 'El borde también describe la orilla'),
 16: (['En fila', 'Superpuestas', 'Por planos'], 'Tres viviendas y dos pistas de distancia'),
 17: (['Aislado', 'Estrecho', 'Amplio'], 'El vacío puede conectarse con el suelo'),
 18: (['Salto', 'Continuidad', 'Conjunto'], 'Dos paneles comparten una misma ladera'),
 19: (['Extendida', 'Tres marcas', 'Alternancia'], 'Una tira y tres dobleces forman cuatro caras'),
 20: (['Tira plana', 'Solape', 'Dos paredes'], 'La curva crea un exterior y un interior'),
 21: (['Un módulo', 'Dos módulos', 'Cuatro módulos'], 'Una unidad puede organizar un conjunto'),
 22: (['Centrado', 'Desplazado', 'Base amplia'], 'El apoyo se prueba además de dibujarse'),
 23: (['Planta', 'Frente', 'Costado'], 'Tres vistas y una sola disposición'),
 24: (['Abertura mínima', 'Intermedia', 'Amplia'], 'El marco regula cuánto deja ver'),
 25: (['Conjunto', 'Acercamiento', 'Detalle'], 'Tres planos para preguntas diferentes'),
 26: (['Muy activo', 'Línea central', 'Base baja'], 'También se compone el espacio del fondo'),
 27: (['Luz derecha', 'Luz superior', 'Luz izquierda'], 'La sombra cambia al mover la luz'),
 28: (['Convergencia', 'Giro', 'De frente'], 'Un giro y una deformación requieren ajustes distintos'),
 29: (['Horizontal', 'Cuadrado', 'Vertical'], 'El recorte cambia lo visible sin estirar la fruta'),
 30: (['5 por 5', '10 por 10', '20 por 20'], 'La misma figura en tres cuadrículas'),
 31: (['Necesidad', 'Soporte', 'Acción'], 'De la necesidad a una acción verificable'),
 32: (['Fuente', 'Análisis', 'Propuesta'], 'Una referencia se estudia y se transforma'),
 33: (['Texto arriba', 'En paralelo', 'Imagen amplia'], 'El tamaño de los bloques orienta la lectura'),
 34: (['A · Fondo claro', 'B · Fondo oscuro', 'C · Varios cambios'], 'Comparar versiones para identificar un cambio'),
 35: (['Versión A', 'Versión B', 'Versión C'], 'Resultados ficticios de tres pruebas de lectura'),
 36: (['Origen', 'Comparación', 'Muestra'], 'El portafolio muestra qué cambió y por qué')}
