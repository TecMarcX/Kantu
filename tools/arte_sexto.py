"""Imágenes originales para cuatro talleres de creación visual de sexto de primaria."""
from math import sin,cos,pi
from figures import SVG,ink as tinta,blue as azul,mint as verde,red as rojo,white as blanco,gray as gris,violet as violeta,orange as naranja,gold as oro
from tecnologia_quinto import texto
from arte_quinto import forma,etiqueta

lino,piel,ocre,marron,mar,agua,cielo='#f5dfb7','#bb7046','#ca8934','#7c3f25','#156588','#62cbd5','#d9f4f6'
menta,limon,arcilla,papel,noche,tuna,amarillo='#c0e6cc','#afdb59','#b53c31','#fff7de','#222f4d','#9a2255','#ffd462'
puntos=[143,360,577]

def borde(d,x,y,ancho,alto,relleno=lino):
    d.box(x,y,ancho,alto,relleno,7,marron,1.3)
    for i in range(8,ancho-11,15):
        for j in [6,alto-6]:d.line(x+i,y+j,x+i+7,y+j,marron,1.4)
    for j in range(14,alto-12,15):
        for i in [6,ancho-6]:d.line(x+i,y+j,x+i,y+j+6,marron,1.4)

def persona(d,x,y,k,color,accion=0,mira=1):
    def p(a,b):return x+a*k*mira,y+b*k
    for i in [-1,1]:
        d.line(*p(i*10,-32),*p(i*12,-5),noche,k*12)
        d.line(*p(i*12,-4),*p(i*12+6,-4),marron,k*7)
    for a,b,j,h,r in [(-14,-64,-28,-44,-24),(14,-64,30,-47,26)]:
        if accion==1 and a>0:j=36;h=-86;r=38
        if accion==2 and a>0:j=31;h=-55;r=49
        d.line(*p(a,b),*p(j,h),color,10*k)
        fin=-109 if accion==1 and a>0 else (-60 if accion==2 and a>0 else -31)
        d.line(*p(j,h),*p(r,fin),piel,8*k)
        d.dot(*p(r,fin),5*k,piel)
    forma(d,[p(-15,-74),p(15,-74),p(20,-28),p(-20,-28)],color)
    d.line(*p(-14,-36),*p(14,-36),papel,k*3)
    d.dot(*p(0,-89),18*k,piel)
    d.path('M%.2f %.2f Q%.2f %.2f %.2f %.2f L%.2f %.2f Q%.2f %.2f %.2f %.2fZ'%(*p(-18,-81),*p(-33,-118),*p(14,-107),*p(18,-98),*p(-7,-102),*p(-18,-81)),noche)
    d.dot(*p(10,-90),2.6*k,noche)

def libro(d,x,y,k=1):
    for i in [-1,1]:
        forma(d,[(x,y-13*k),(x+32*k*i,y-18*k),(x+32*k*i,y+15*k),(x,y+20*k)],blanco,azul,3*k)
        for j in [-5,3]:d.line(x+8*i*k,y+j*k,x+24*i*k,y+(j-3)*k,mar,1.8*k)

def arbol(d,x,y,k=1):
    d.line(x,y-21*k,x,y+20*k,marron,7*k)
    d.dot(x,y-12*k,19*k,verde)
    d.dot(x-6*k,y-18*k,9*k,limon)

def tela(d,n):
    if n==1:
        for x in puntos:borde(d,x-94,33,188,168)
        for x in [puntos[0],puntos[2]]:
            persona(d,x-47,177,.86,azul,1 if x>200 else 0)
            persona(d,x+52,177,.86,rojo,0,-1)
        libro(d,puntos[1],116,1.9);libro(d,puntos[2],74,.83)
        for x,v in zip(puntos,['Quiénes','Qué proponen','Una acción visible']):etiqueta(d,x,v,197)
        return 'De una idea abstracta a una escena'
    if n==2:
        for x,base in [(190,tuna),(530,papel)]:
            borde(d,x-140,29,280,173,base)
            for a in range(-112,120,32):
                for b in range(49,199,26):d.dot(x+a,b,4,'#b9537b' if x<280 else lino)
            forma(d,[(x-39,76),(x+39,76),(x+51,157),(x-51,157)],tuna)
            for a in [-24,0,24]:
                for b in range(89,148,26):d.dot(x+a,b,4,'#b9537b')
        etiqueta(d,190,'A · Fondo guinda');etiqueta(d,530,'B · Fondo crema')
        return 'La misma pieza cambia de fondo'
    if n==3:
        for x in puntos:borde(d,x-88,28,176,176)
        for i,(x,v) in enumerate(zip(puntos,['A · En espera','B · Pide turno','C · Ofrece el libro'])):
            persona(d,x-14,188,1.24,verde,i)
            if i==2:libro(d,x+48,112,.74)
            etiqueta(d,x,v,197)
        return 'Compara la postura de un mismo personaje'
    if n==4:
        for x in [189,531]:
            borde(d,x-142,30,284,169)
            d.oval(x,121,59,29,ocre)
            libro(d,x,119,.63)
            for i,(a,b) in enumerate([(-99,152),(99,152),(0,92),(0,190)]):
                if x<300 and i==3:continue
                persona(d,x+a, b,.51,[verde,rojo,violeta,azul][i],0,1 if a<50 else -1)
        etiqueta(d,189,'A · Falta una voz');etiqueta(d,531,'B · Cuatro participantes')
        return 'Un lugar para cada intervención'
    if n==5:
        for x in puntos:borde(d,x-91,30,182,173)
        libro(d,102,118,1);arbol(d,182,125,1.1)
        for i in range(3):
            d.box(286+51*i,88,45,59,blanco,4,ocre,2)
            if i!=1:libro(d,308+i*51,118,.53)
            else:arbol(d,308+i*51,126,.71)
        persona(d,528,179,.93,verde,2);persona(d,625,179,.93,azul,2,-1);libro(d,577,124,.89)
        for x,v in zip(puntos,['1 · Propuestas','2 · Tres votos','3 · Acuerdo']):etiqueta(d,x,v,185)
        return 'El motivo elegido reaparece en la última escena'
    if n==6:
        for x,salto in [(192,34),(528,0)]:
            for i in [-1,1]:
                borde(d,x-140 if i<0 else x,28,140,175)
                persona(d,x+i*75,150,.78,violeta if i==1 else verde,2,-i)
                y=141+(salto if i>0 else 0)
                d.line(x+i*118,y,x+i*2,y,ocre,14)
                d.line(x+i*86,y+8,x+i*86,192,marron,6)
        etiqueta(d,192,'A · Desnivel');etiqueta(d,528,'B · Borde continuo')
        return 'Cada equipo prepara una mitad de la mesa'
    if n==7:
        for x in [190,530]:
            borde(d,x-143,28,286,175)
            persona(d,x-75,182,1.12,verde,2)
            persona(d,x+75,182,.68 if x==190 else 1.12,azul,2,-1)
            libro(d,x,112,.83)
        etiqueta(d,190,'Ensayo A');etiqueta(d,530,'Ensayo B')
        return 'Dos representantes comparten una propuesta'

def barca(d,x,y,k=1):
    def p(a,b):return x+a*k,y+b*k
    d.path('M%.2f %.2f Q%.2f %.2f %.2f %.2f Q%.2f %.2f %.2f %.2fZ'%(*p(-60,-4),*p(28,3),*p(62,-45),*p(44,35),*p(-60,13)),amarillo,marron,2*k)
    for i in [0,1]:d.path('M%.2f %.2f Q%.2f %.2f %.2f %.2f'%(*p(-54,3+i*6),*p(15,9+i*12),*p(53,-29+i*11)),'none',ocre,2*k)
    for a,b in [(-38,12),(-12,12),(15,11)]:d.line(*p(a,-3),*p(a+1,b),marron,2*k)

def marino(d,x,desplaza=0,altura=0,sol=0,mueve=0,marca=False):
    d.box(x-94,34,188,153,cielo,7)
    d.dot(x-57+sol,66,17,oro)
    d.box(x-94,126+altura,188,61-altura,agua,0)
    barca(d,x+desplaza,115+altura,.68)
    d.path(f'M{x-94} {137+altura} q23 -8 47 0 t47 0 t47 0 t47 0 V187 H{x-94}Z',mar)
    for i in [-48,20]:
        d.path(f'M{x+i+mueve} 159 q10 7 23 0 t23 0','none',blanco,3)
    if marca:
        for i in [-1,1]:
            d.line(x+i*94,26,x+i*94,44,noche,3)
            d.line(x+i*94,32,x+i*77,32,noche,3)

def animacion(d,n):
    if n==8:
        d.box(37,35,305,164,cielo,7)
        d.box(37,152,305,47,agua,0)
        barca(d,192,133,2)
        d.arrow(241,50,286,72,arcilla,4)
        d.box(375,35,305,164,papel,7)
        forma(d,[(409,125),(563,126),(646,54),(610,144),(530,169),(409,162)],oro,marron,3)
        etiqueta(d,190,'Dibujo de estudio');etiqueta(d,530,'Figura de papel')
        return 'Simplificar y conservar la proa levantada'
    if n==9:
        for x,i,v in zip(puntos,[-1,0,1],['1 · Se acerca','2 · Sube','3 · Desciende']):
            marino(d,x,i*42,-33 if not i else 0)
            etiqueta(d,x,v,190)
        return 'Tres momentos clave para imaginar el movimiento'
    if n==10:
        for x,i in zip(puntos,[0,1,2]):
            marino(d,x,(i-1)*36,0,28 if i==1 else 0,0,True)
            etiqueta(d,x,'Toma '+str(i+1),190)
        return 'El sol sirve de referencia para revisar el fondo'
    if n==11:
        for y,letra,datos in [(76,'A',[0,2,4,6,8]),(172,'B',[0,1,2,5,8])]:
            d.box(97,y-27,566,67,cielo,6)
            texto(d,64,y+15,letra,38)
            for i in range(9):
                x=136+i*60
                d.dot(x,y+22,3,mar)
                texto(d,x,y+53,i,42,noche,18)
            for a in datos:barca(d,136+a*60,y+2,.45)
        return 'Cinco posiciones por fila a tiempos iguales'
    if n==12:
        for j in range(8):
            x=76+j*81
            d.box(x-37,50,74,99,cielo,3)
            altura=(j if j<=3 else 7-j)*12
            d.box(x-37,119-altura,74,30+altura,agua,0)
            barca(d,x,112-altura,.49)
            texto(d,x,178,j+1,50,noche,22)
        for i in range(2):
            x=40+324*i
            d.path(f'M{x} 190 v8 h315 v-8','none',verde,3)
            etiqueta(d,x+157,f'Segundo {i+1}')
        return 'Cuatro imágenes por segundo'
    if n==13:
        for x,j in zip(puntos,[-1,0,1]):
            marino(d,x,0,-18 if j==0 else 0,0,15*j)
            etiqueta(d,x,['A · Origen','B · Cambio','C · Nuevo lugar'][j+1],196)
        return 'Sigue el barco y las dos marcas de espuma'
    if n==14:
        for x,i,v in zip(puntos,[-1,0,1],['Posición 1','Posición faltante','Posición 7']):
            d.box(x-93,44,186,132,cielo if i else papel,7,mar,2)
            for j in range(7):
                d.dot(x-72+24*j,148,3.7,mar)
            if i:barca(d,x+72*i,128,.32)
            else:texto(d,x,126,'?',54,arcilla,48)
            etiqueta(d,x,v,193)
        return 'Una posición intermedia para dos avances iguales'

def mango(d,x,y,k=1,tono=oro):
    d.path(f'M{x-21*k} {y+22*k} q{-15*k} {-23*k} 0 {-41*k} c{12*k} {-18*k} {58*k} {-9*k} {48*k} {25*k} q{-7*k} {27*k} {-39*k} {26*k} Z',tono,marron,1.5*k)
    d.path(f'M{x+8*k} {y-26*k} q{24*k} {-23*k} {34*k} {-5*k} q{-26*k} {13*k} {-34*k} {5*k} Z',verde)
    d.line(x+9*k,y-22*k,x+3*k,y-34*k,marron,3*k)

def caja_fruta(d,x,y):
    for j in range(3):mango(d,x+(j-1)*43,y-19,.72,[amarillo,naranja,oro][j])
    for j in range(2):d.box(x-73,y+j*19,146,16,ocre,3)
    for i in [-1,1]:d.line(x+i*58,y+5,x+i*58,y+31,marron,5)

def numero(d,x,y,n):
    d.dot(x,y,16,noche)
    texto(d,x,y+6,n,25,blanco,18)

def revista(d,n):
    if n==15:
        for x in puntos:d.box(x-96,32,192,166,papel,8)
        caja_fruta(d,143,120)
        for j in range(3):mango(d,310+49*j,113,.76,[limon,oro,naranja][j])
        texto(d,577,76,'MANGO',154,tuna,35)
        mango(d,578,140,1.23)
        for x,v in zip(puntos,['Observación','Serie de colores','Portada inventada']):etiqueta(d,x,v,198)
        return 'De un puesto de frutas a una minirrevista'
    if n==16:
        for x,i in zip(puntos,range(3)):
            d.box(x-99,57,198,114,papel,8)
            texto(d,x-24,131,'MANG',143,verde,45)
            a=x+64
            if i==0:texto(d,a,131,'O',42,verde,45)
            else:
                mango(d,a,115,.60)
                if i==2:d.oval(a,116,7,11,papel)
            etiqueta(d,x,('A · Letra','B · Fruta','C · Letra y fruta')[i],193)
        return 'Tres maneras de cerrar el título'
    if n==17:
        for i,y in enumerate([78,177]):
            d.box(101,y-44,543,84,papel,9)
            texto(d,63,y+8,'AB'[i],46)
            texto(d,370,y+12,['LA FER IADEL BARRIO','LA FERIA DEL BARRIO'][i],489,noche,37)
        return 'Los espacios también orientan la lectura'
    if n==18:
        for x,j,paginas in [(198,'Cara exterior',[4,1]),(522,'Cara interior',[2,3])]:
            d.box(x-139,34,278,163,papel,5,marron,2)
            for y in range(42,190,14):d.line(x,y,x,y+6,marron,1.8)
            for i,pagina in zip([-1,1],paginas):
                a=x+69*i
                numero(d,a,166,pagina)
                if pagina==1:
                    texto(d,a,72,'MANGO',117,tuna,26)
                    mango(d,a,108,.76)
                elif pagina==4:texto(d,a,102,'Créditos',113,noche,22)
                elif pagina==2:
                    for k in range(3):mango(d,a+34*(k-1),92,.5,[limon,oro,naranja][k])
                else:
                    for k,frase in enumerate(['Tres tonos','en un solo','puesto']):texto(d,a,75+23*k,frase,112,noche,20)
            etiqueta(d,x,j)
        return 'Dobla una hoja para obtener cuatro páginas'
    if n==19:
        for x,i in [(190,0),(530,1)]:
            d.box(x-143,28,286,174,papel,5)
            for j in range(3):mango(d,x-73+j*73,90,.98,[limon,oro,naranja][j])
            for j,v in enumerate([['Mangos','del puesto'],['Los ordenamos','por color']][i]):texto(d,x,156+26*j,v,250,noche,22)
            etiqueta(d,x,'Pie A' if not i else 'Pie B')
        return 'La frase puede revelar una decisión del equipo'
    if n==20:
        for x,i in [(193,0),(527,1)]:
            d.box(x-134,29,268,174,papel,5)
            texto(d,x,70,'MANGO',218,'#efd7b3' if not i else tuna,42)
            mango(d,x,135,1.25)
            etiqueta(d,x,'Copia A' if not i else 'Copia B')
        return 'Compara el contraste del título con el papel'
    if n==21:
        for x in puntos:d.box(x-96,30,192,164,papel,7)
        for x,j,frases in [(143,2,['Tres colores']),(360,3,['Cómo elegimos','el orden']),(577,4,['Créditos','Textos e imagen','Equipo Sol'])]:
            for i,v in enumerate(frases):texto(d,x,74+i*28,v,172,tuna if not i else noche,21)
            numero(d,x,168,j)
        for i in range(3):mango(d,93+i*50,117,.59,[limon,oro,naranja][i])
        for x,v in zip(puntos,['Imagen','Explicación','Autoría']):etiqueta(d,x,v,190)
        return 'Prueba de recorrido antes de compartir la edición'

def pan(d,x,y,k=1):
    d.oval(x,y,k*27,k*15,ocre)
    d.oval(x,y-k*4,k*26,k*11,amarillo)
    for a in [-10,0,10]:d.line(x+(a-3)*k,y+1*k,x+(a+2)*k,y-9*k,marron,k*2)

def caja(d,x,puertas=True,flor=True):
    d.box(x-75,56,150,142,arcilla,4)
    d.box(x-67,63,134,123,mar,1)
    forma(d,[(x-79,57),(x,24),(x+79,57)],arcilla)
    d.dot(x,44,9,amarillo)
    d.line(x-66,125,x+66,125,ocre,7)
    if puertas:
        for i in [-1,1]:
            d.box(x-142 if i<0 else x+76,56,66,142,papel,4,arcilla,4)
            for y in [93,161]:
                if flor:d.flower(x+109*i,y,21)
                else:pan(d,x+109*i,y,.85)

def mesa(d,x,y,k=1):
    for i in [-1,1]:d.line(x+i*41*k,y,x+i*41*k,y+27*k,marron,5*k)
    d.line(x-51*k,y,x+51*k,y,ocre,9*k)

def panaderia(d,x):
    persona(d,x-33,121,.48,rojo,2)
    mesa(d,x+7,107,.54)
    pan(d,x+9,99,.57)
    persona(d,x-39,184,.44,rojo,2)
    persona(d,x+40,184,.44,verde,2,-1)
    pan(d,x,160,.67)

def escena(d,n):
    if n==22:
        caja(d,190)
        caja(d,530,True,False)
        panaderia(d,530)
        etiqueta(d,190,'Estudio de la estructura');etiqueta(d,530,'Propuesta del aula')
        return 'Una caja de escenas inspirada en el retablo'
    if n==23:
        caja(d,357,False);panaderia(d,357)
        texto(d,142,77,'1 · Preparar',194)
        d.arrow(233,87,271,87,verde,4)
        texto(d,557,162,'2 · Compartir',200)
        d.arrow(469,171,443,171,verde,4)
        etiqueta(d,357,'¿Qué objeto enlaza los dos momentos?',560)
        return 'La historia de un pan en dos pisos'
    if n==24:
        for x,k,v in zip(puntos,[1.1,.8,.45],['A · 11 cm','B · 8 cm','C · 4,5 cm']):
            d.box(x-82,62,164,140,papel,4,marron,2)
            d.line(x-82,101,x+82,101,mar,4)
            persona(d,x,200,k*.90,rojo,0)
            etiqueta(d,x,v,190)
        return 'La abertura útil debajo de la línea mide 10 cm'
    if n==25:
        for x,j in [(190,0),(530,1)]:
            d.box(x-136,29,272,169,papel,6)
            persona(d,x,179,1.13,verde,2)
            if j:
                forma(d,[(x-24,179),(x+36,179),(x+64,194),(x-51,194)],lino,marron,2)
            else:d.line(x-101,183,x+101,183,marron,3)
        etiqueta(d,190,'A · Solo borde');etiqueta(d,530,'B · Pestaña doblada')
        return 'Una base de papel para sostener al personaje'
    if n==26:
        for x,i in [(191,0),(529,1)]:
            d.box(x-143,34,286,160,cielo,6)
            d.box(x-109,71,107,104,arcilla,2)
            d.path(f'M{x-91} 164 v-37 a34 34 0 0 1 68 0 v37 Z',noche)
            persona(d,x+64 if i else x-53,187,1.34,verde,2,-1)
            pan(d,x-7 if i else x-115,107,.79)
            etiqueta(d,x,'A · En el centro del horno' if not i else 'B · Al costado del horno')
        return 'La vista frontal revela qué detalle se oculta'
    if n==27:
        for x,j in [(182,0),(536,1)]:
            caja(d,x,True,False);panaderia(d,x)
            if not j:
                for i in [-1,1]:
                    d.box(x-72 if i<0 else x,57,72,138,papel,3,arcilla,3)
                    pan(d,x+37*i,126,.85)
                    d.box(x-146 if i<0 else x+74,52,74,152,blanco,0)
            etiqueta(d,x,'1 · Señal exterior' if not j else '2 · Revelar la escena')
        return 'Coordinar una frase y la apertura de las puertas'
    if n==28:
        caja(d,183,True,False);panaderia(d,183)
        d.box(357,30,315,171,papel,9)
        for i,(frase,color) in enumerate([('El pan del barrio',tuna),('Una caja de papel',noche),('Del trabajo a la mesa',noche),('Equipo Semilla',mar)]):
            texto(d,515,69+34*i,frase,285,color,24 if i!=0 else 29)
        etiqueta(d,183,'Obra del aula')
        etiqueta(d,515,'Cartela de muestra')
        return 'Del propósito inicial a la lectura del público'

def ar6(codigo):
    numero_ficha=int(codigo)
    d=SVG((numero_ficha+1)%5)
    d.box(17,12,686,237,blanco,18)
    dibujar=(tela,animacion,revista,escena)[(numero_ficha-1)//7]
    d.cap(dibujar(d,numero_ficha))
    return d.out()
