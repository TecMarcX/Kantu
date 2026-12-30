"""Tiras y tarjetas de fracciones. Original Kantu Perú para cuarto de primaria."""
from manos1 import *
import manos1 as m
from fractions import Fraction as F
from random import Random
def end():finish('Matemática   /   4.º de primaria')
def ruled(y,n=1):
    for k in range(n):line(L,y+26*k,R,y+26*k,MID,.95,(1,3))
def ribbon(x,y,w,h,num,den,col=LEAF,printnum=False,outline=INK,guides=False):
    assert 0<=num<=den
    unit=w/den
    for i in range(den):
        box(x+i*unit,y,unit,h,col if i<num else WHITE)
        if printnum:ct(x+(i+.5)*unit,y+h*.5+5,('1/'+str(den)) if den>1 else '1',15.4,HEAVY,INK,unit-5)
    if guides:
        dashed(x,y,w,h,outline,1.3)
    else:box(x,y,w,h,None,outline,1.4)
    for i in range(1,den):line(x+unit*i,y,x+unit*i,y+h,outline,1.15, (4,3) if guides else ())
def cover():
    newpage('El taller de las fracciones',cover=True)
    text(L,44,'KANTU  /  PERÚ',13,HEAD,JADE)
    rt(R,44,'MATEMÁTICA   /   4.º DE PRIMARIA',11.5,HEAVY,JADE)
    text(L,102,'El taller de las fracciones',34,HEAD,INK,limit=BW)
    text(L,136,'Recorta, alinea y descubre cantidades iguales.',17.2,BOLD,DARK)
    box(L,165,BW,242,MINT,r=24)
    bright_sun(498,210,18)
    mascot(456,298,1.03,flip=True,scarf=ORANGE)
    flower(385,366,1.18)
    flower(501,366,.9,ROSE)
    for k,(num,den,col) in enumerate([(1,2,TURQ),(2,4,SUN),(3,6,PURPLE),(4,8,LAGO)]):
        y=200+k*47
        ribbon(62,y,245,32,num,den,col)
        text(323,y+22,f'{num}/{den}',16.3,HEAVY,INK)
    line(184.5,185,184.5,387,INK,1.25,(3,3))
    for i,(ttl,info) in enumerate([
     ('Un mismo punto de partida','Alinea los bordes de la izquierda. ¿Por qué cuatro dibujos diferentes llegan hasta la misma línea? Explora la página 2.'),
     ('Un juego para recortar','Imprime las páginas 3 y 4 a doble cara, girando por el borde largo. Repite con 7 y 8. Usa tijeras de punta roma con ayuda adulta.'),
     ('Un reto para compartir','Resuelve en papel las páginas 5, 6, 9 y 10. Prueba después el taller de tiras de Kantu. Al final hay soluciones explicadas.')]):
        y=457+i*98
        pathnum(57,y+7,i+1,18,[MINT,SAND,LILAC][i],[JADE,CORAL,VIOLET][i])
        text(90,y,ttl,18,HEAVY,INK)
        para(90,y+23,info,R-90,14.8,19.6,NORMAL,DARK,3)
    text(L,768,'Material original de Kantu Perú   ·   12 páginas para jugar en clase o en casa',13.2,BOLD,JADE,limit=BW)
    end()
def start():
    newpage('¿Cuál es el entero?','Observa',JADE,MINT,'Imagina una cinta de un metro. Todas estas tiras miden lo mismo.')
    heading(165,1,'Una parte, dos nombres')
    ribbon(L,191,BW,36,1,2,TURQ)
    ribbon(L,242,BW,36,2,4,PURPLE)
    para(L,312,'De dos partes iguales se pintó una. Si partimos cada mitad en dos, obtenemos cuatro partes iguales y dos están pintadas. Cubrimos el mismo largo. Por eso 1/2 = 2/4.',BW,15.5,20,NORMAL,INK,3)
    heading(413,2,'¿El denominador dice cuántas partes pinto?')
    ribbon(L,440,320,39,3,8,SUN)
    text(384,458,'3 partes pintadas',14,HEAVY,CORAL)
    text(384,478,'8 partes iguales',14,BOLD,DARK)
    para(L,515,'En 3/8, el 8 indica en cuántas partes iguales se divide la tira. El 3 cuenta cuántas se pintan. ¿Cuántas faltan para llegar a un entero?',BW,15.3,20,NORMAL,INK,3)
    ruled(579)
    heading(620,3,'Pinta tres cuartos en cada tira.')
    ribbon(L,645,BW,34,0,4)
    ribbon(L,693,BW,34,0,8)
    text(L,764,'En octavos, esa misma cantidad se escribe',15.4,BOLD,INK);blank(356,768,126)
    end()
rows=[(1,SUN),(2,TURQ),(3,PURPLE),(4,LEAF),(5,ROSE),(6,LAGO),(8,SUN),(10,LEAF),(12,PURPLE)]
def pieces(back=False):
    if not back:
        newpage('Tiras para recortar','Anverso',JADE,MINT,'Cada fila mide lo mismo. Separa las piezas por los trazos discontinuos.')
    else:
        newpage('El dorso de cada pieza','Reverso',JADE,MINT,'Imprime por el borde largo. Las palabras quedan detrás de cada parte.')
    for k,(den,col) in enumerate(rows):
        yy=154+k*66
        if not back:ribbon(L,yy,BW,49,den,den,col,True,DARK,True)
        else:
            name={1:'entero',2:'medio',3:'tercio',4:'cuarto',5:'quinto',6:'sexto',8:'octavo',10:'décimo',12:'doceavo'}[den]
            for j in range(den):
                cx=R-(j+.5)*BW/den
                ct(cx,yy+20,name,11 if den<=8 else 10.2,BOLD,DARK,BW/den-4)
                diamond(cx,yy+33,.66,INK,col)
    if back:hint(742,'Si una pieza se pierde, dibújala usando otra del mismo grupo.','Idea')
    else:hint(742,'Guarda cada familia de piezas en un sobre con su nombre.','Orden')
    end()
def align():
    newpage('Descubre otras mitades','Manipula',VIOLET,LILAC,'Pon las piezas sobre las líneas. Alinea siempre el borde de la izquierda.')
    for i,(a,b,c,title) in enumerate([(1,2,4,'¿Cuántos cuartos miden lo mismo que un medio?'),(2,3,6,'¿Cuántos sextos cubren dos tercios?'),(3,5,10,'¿Qué cantidad de décimos cubre tres quintos?')]):
        y=164+184*i
        heading(y,i+1,title)
        ribbon(L,y+25,BW,49,a,b,[TURQ,PURPLE,ROSE][i])
        dashed(L,y+82,BW,49,BORDER,1.15)
        text(L,y+157,f'Completa     {a}/{b}   =',15,BOLD,INK)
        blank(L+147,y+158,44)
        text(L+195,y+157,'/ '+str(c),15,HEAVY,INK)
    hint(738,'Las piezas de abajo deben terminar justo donde acaba el color.','Revisa')
    end()
def larger():
    newpage('El reto de las longitudes','Compara',CORAL,PEACH,'Pinta cada fracción y escribe <, > o = en el recuadro.')
    for k,(a,b,c,d) in enumerate([(1,4,1,6),(3,8,5,8),(2,3,3,6),(3,4,6,8)]):
        y=154+k*133
        pathnum(L+16,y+38,k+1,16,PEACH,CORAL)
        for j,(u,v) in enumerate([(a,b),(c,d)]):
            yy=y+j*48
            text(L+52,yy+23,f'{u}/{v}',18,HEAVY,INK)
            ribbon(L+108,yy,301,33,0,v)
        answer(R-74,y+16,58,47)
        if k<3:separator(y+104)
    text(L,691,'En el primer par, ¿por qué el 6 de abajo no da la parte más larga?',15.2,BOLD,INK,limit=BW)
    ruled(729,2);end()
# Nueve parejas distintas. Las tarjetas se muestran mezcladas en el anverso.
pairs=[(1,2,5,10),(1,3,2,6),(2,3,8,12),(1,4,3,12),(3,4,6,8),(2,5,4,10),(3,5,6,10),(1,6,2,12),(5,6,10,12)]
order=[(i,k) for i in range(len(pairs)) for k in (0,1)]
Random(425).shuffle(order)
def memory(back=False):
    newpage('El juego de las parejas' if not back else 'Dorso de las 18 tarjetas','Anverso' if not back else 'Reverso',BLUE,SKY,'Junta una fracción con el dibujo que le corresponde.' if not back else 'Imprime a doble cara por el borde largo. Recorta por el anverso.')
    w=BW/3;h=97.5
    for i,(idx,side) in enumerate(order):
        a,b,c,d=pairs[idx]
        assert F(a,b)==F(c,d)
        x=L+w*(2-i%3 if back else i%3)
        y=150+i//3*h
        cx=x+w*.5
        if back:
            box(x+6,y+5,w-12,h-10,MINT,r=10)
            stitch(cx-54,y+22,7,.90)
            ct(cx,y+56,'Kantu',22,HEAD,JADE)
            stitch(cx-54,y+h-22,7,.90)
        else:
            code=chr(65+i)
            ct(cx,y+21,code,12.8,BOLD,DARK)
            if side:
                ribbon(x+14,y+40,w-28,29,c,d,TURQ)
            else:ct(cx,y+67,f'{a}/{b}',30,HEAD,VIOLET)
    if not back:
        for i in range(7):line(L,150+i*h,R,150+i*h,DARK,1,(4,3))
        for i in range(4):line(L+w*i,150,L+w*i,150+6*h,DARK,1,(4,3))
        text(L,767,'Hay nueve parejas. Sus letras sirven para comprobarlas en la página 12.',14.8,BOLD,INK,limit=BW)
    else:
        text(L,767,'Voltea dos por turno. Si muestran la misma cantidad, guarda la pareja.',14.8,BOLD,INK,limit=BW)
    end()
def sums():
    newpage('Cintas para una feria','Calcula',JADE,MINT,'Imagina que cada tira representa un metro. Dibuja y explica tu cálculo.')
    for i,(a,b,c,op,ttl,body) in enumerate([
      (3,8,2,'+','Banderines','De un rollo se usan 3/8 de metro para los banderines y 2/8 para el cartel. ¿Cuánto se usó en conjunto? Pinta con dos colores.'),
      (5,6,1,'−','Un lazo','Quedan 5/6 de metro. Se corta 1/6 de metro para un lazo. Pinta lo que había y tacha la parte usada. ¿Cuánto queda?'),
      (7,10,3,'−','La cinta que falta','Un diseño necesita 7/10 de metro. El grupo tiene 3/10 de metro. ¿Cuánto más necesita conseguir? Señala la distancia entre ambas marcas.')]):
        y=159+i*204
        heading(y,i+1,ttl)
        para(L,y+28,body,BW,15.6,19.5,NORMAL,INK,3)
        ribbon(L,y+88,BW,37,0,b)
        text(L,y+162,f'{a}/{b}   {op}   {c}/{b}   =',18,BOLD,INK)
        blank(L+147,y+165,104)
        text(L+264,y+162,'de metro',15.8,NORMAL,DARK)
    end()
def collection():
    newpage('Reparte sin cortar','Resuelve',VIOLET,LILAC,'Ahora el entero está formado por varios objetos. Cuenta todos primero.')
    heading(167,1,'Un puesto con doce frutas')
    for i in range(12):fruit(60+43*i,221,.65,0)
    para(L,290,'Se vende 1/3 de las frutas. Dibuja tres grupos con igual cantidad y encierra uno. ¿Cuántas frutas se venden? ¿Cuántas quedan?',BW,15.4,19.5,NORMAL,INK,3)
    ruled(358,2)
    heading(438,2,'Dos puestos, dos cantidades')
    for i,n in enumerate([8,12]):
        text(L,493+i*58,'Puesto '+('A' if not i else 'B'),15.5,HEAVY,JADE)
        for k in range(n):flower(147+k*35,485+i*58,.87,SUN if not i else ROSE)
    para(L,602,'En cada puesto se vende la mitad de las flores. ¿Dónde se venden más flores? ¿Cuántas más? Escribe cómo lo averiguaste.',BW,15.4,19.5,NORMAL,INK,3)
    ruled(676,2)
    hint(739,'Antes de comparar dos mitades, fíjate en el tamaño de cada colección.','Idea')
    end()
def challenge():
    newpage('La pista de los ocho pasos','Investiga',BLUE,SKY,'Construye una recta numérica con fracciones entre cero y uno.')
    heading(166,1,'Lee las marcas.')
    x=L+17;w=BW-34
    line(x,252,x+w,252,INK,2)
    for i in range(9):
        cx=x+i*w/8
        line(cx,244,cx,260,INK,1.8)
        if i in (0,8):ct(cx,284,i//8,16,HEAVY,INK)
        if i in (2,4,6):
            circ(cx,252,5,JADE)
            ct(cx,229,{2:'A',4:'B',6:'C'}[i],17,HEAVY,JADE)
    para(L,331,'Escribe la fracción de cada punto en octavos y luego en cuartos. Para B, busca un tercer nombre usando dos partes iguales.',BW,15.8,21,NORMAL,INK,3)
    for i,k in enumerate('ABC'):
        y=416+i*47
        text(L,y,k,16,HEAVY,BLUE)
        for j,den in enumerate(([8,4,2] if k=='B' else [8,4])):
            xx=L+40+j*153
            if j:text(xx-34,y,'=',18,BOLD,DARK)
            blank(xx,y+3,64)
            text(xx+68,y,'/ '+str(den),17,HEAVY,INK)
    heading(581,2,'Una rana salta de marca en marca.')
    para(L,615,'La rana empieza en A. Salta tres octavos hacia la derecha y luego un octavo hacia la izquierda. ¿En qué letra está ahora? Dibuja sus saltos en la recta y comprueba con las piezas.',BW,15.8,20,NORMAL,INK,4)
    ruled(716,3)
    end()
def solution():
    newpage('Pistas para comprobar','Soluciones',JADE,MINT,'Si te salió distinto, vuelve a probar con las piezas y explica el cambio.')
    matches=[]
    for i,(a,b,c,d) in enumerate(pairs):
        ix,iy=[chr(65+order.index((i,j))) for j in range(2)]
        matches.append(ix+' con '+iy)
    for y,ttl,body in [
     (162,'2   /   Una tira, dos formas','Faltan 5/8 porque 3 + 5 = 8. Tres de cuatro partes iguales ocupan el mismo tramo que seis de ocho. Al partir cada cuarto en dos, el largo total se mantiene.'),
     (254,'5   /   Alinea','Un medio se cubre con 2 cuartos, 2 tercios con 4 sextos y 3 quintos con 6 décimos. Al partir en dos cada pieza, se necesita el doble de piezas para cubrir el mismo tramo.'),
     (348,'6   /   Compara','1/4 > 1/6. Entre más personas se reparte lo mismo por igual, menos recibe cada una. Además 3/8 < 5/8, 2/3 > 3/6 porque 2/3 = 4/6, y 3/4 = 6/8.'),
     (437,'7   /   Las parejas','Verifica cada dibujo contando las partes pintadas. Las nueve parejas son '+', '.join(matches)+'. Los doceavos son un desafío adicional.'),
     (524,'9   /   Mide en metros','Se usaron 3/8 + 2/8 = 5/8. Para el lazo, 5/6 − 1/6 = 4/6. Faltan 7/10 − 3/10 = 4/10. Como se cuentan partes del mismo tamaño, el denominador se mantiene.'),
     (608,'10   /   Cantidades','Al dividir 12 frutas en 3 grupos se venden 4 y quedan 8. En A se venden 4 flores y en B, 6. Se venden 2 más en B. La mitad de una colección mayor contiene más flores.'),
     (698,'11   /   La recta','A vale 2/8 = 1/4. B vale 4/8 = 2/4 = 1/2. C vale 6/8 = 3/4. Los saltos llevan a B porque 2/8 + 3/8 − 1/8 = 4/8.')]:
        text(L,y,ttl,15.3,HEAVY,JADE)
        para(L,y+21,body,BW,13.4,16.4,NORMAL,INK,4)
    tx='Minedu   ·   Programa curricular de primaria   ·   pp. 238 y 239   ·   Cantidad'
    text(L,776,tx,12.2,BOLD,BLUE)
    m.c.linkURL('https://www.gob.pe/institucion/minedu/informes-publicaciones/6790803-programa-curricular-de-educacion-primaria',(L,H-780,L+labelwidth(tx,12.2,BOLD),H-761),relative=0,thickness=0)
    end()
if __name__=='__main__':
    key='fracciones4'
    title='El taller de las fracciones · 4.º'
    out=ASSETS/'cuadernos'/(key+'.pdf')
    newdoc(out,title)
    cover();start();pieces();pieces(True);align();larger();memory();memory(True);sums();collection();challenge();solution()
    assert m.current==12
    enddoc(out,key,title,'Compara trozos de cinta, reparte frutas y juega con nueve parejas. Tiras y tarjetas para imprimir a doble cara por el borde largo. Incluye problemas, recta numérica y respuestas explicadas.',4)
