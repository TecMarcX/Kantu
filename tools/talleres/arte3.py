"""Taller de papel. Originales Kantu. Pares de tarjetas con registro por borde largo."""
from manos1 import *
import manos1 as m

def end():
    finish('Arte y Cultura   /   3.º de primaria')
def ruled(y,n=2):
    for i in range(n):line(L+2,y+i*27,R-2,y+i*27,MID,.8,(1.5,2))
def drawbird(x,y,s=1,turn=False):
    with local(x,y,s):
        if turn:m.c.scale(-1,1)
        poly([(-16,4),(-44,15),(-54,30),(-13,13)],BLUE,INK,1.4)
        poly([(-12,7),(-41,26),(-47,38),(-2,15)],LAGO,INK,1.4)
        poly([(15,-16),(-9,-13,-6,-2,-29,7),(-4,23,22,14,20,-9)],TURQ,INK,1.6)
        poly([(-6,-6),(-29,-41,-50,-40,-50,-40),(-45,-20,-22,7,-5,2)],LEAF,INK,1.5)
        for i in [0,6,12]:line(-39+i,-29+1.35*i,-22+i,-14+1.35*i,JADE,1.1)
        poly([(5,-7),(8,4,14,6,17,0),(20,-4),(15,-10)],ROSE,INK,1.3)
        poly([(19,-16),(53,-12),(19,-11)],INK)
        circ(12,-15,10,JADE,INK,1.4)
        circ(15,-17,3.3,WHITE);circ(16,-17,2.1,INK)
        curve([(5,-17),(8,-23,11,-22,14,-22)],LEAF,1.6)

def panorama(x,y,s=1):
    with local(x,y,s):
        box(0,0,520,260,'#CDEFFD')
        bright_sun(419,48,24)
        for a,b,r in ((54,44,13),(310,45,10),(232,19,7)):
            for i in range(3):oval(a+(i-1)*r*1.4,b if i!=1 else b-r*.45,1.4*r,r*(1.1 if i==1 else .7),WHITE)
        poly([(0,132),(90,69),(145,94),(200,44),(325,110),(383,76),(494,119),(520,100),(520,178),(0,158)],PURPLE)
        poly([(147,94),(200,44),(261,76),(225,70),(219,80),(200,64),(185,84),(178,78)],WHITE)
        poly([(0,99),(167,157),(390,93),(520,139),(520,198),(0,193)],JADE)
        poly([(0,125),(84,137),(135,162),(282,157),(520,144),(520,260),(0,260)],'#94D9AD')
        poly([(258,158),(351,182,88,174,262,206),(350,222,365,219,332,260),(446,260),(471,191,231,205,228,190),(214,178,340,179,268,157)],LAGO)
        for u,v in [(278,175),(221,191),(301,202),(303,214),(369,231),(381,237),(388,249)]:
            line(u,v,u+21,v,'#D7F6FF',1.7)
        for u,v,t in [(36,137,1),(80,141,.85),(352,145,.61),(426,151,.8),(485,138,1.1)]:tree(u,v,t)
        for u,v,t in [(59,152,.96),(105,157,.7),(386,141,.67),(461,158,1)]:home(u,v,t)
        for i in range(5):flower(320+i*23,176+(i%2)*7,.4,SUN if i%2 else ROSE)
        poly([(0,190),(65,163,166,187,199,212),(221,233,256,240,290,260),(0,260)],MOSS)
        for u,v,t in [(158,192,.93),(93,207,.56)]:
            oval(u,v+t*62,t*50,t*9,'#166552')
            mascot(u,v,t,True,ORANGE if t<.7 else TURQ)
        for u,v,t,col in [(27,222,1.55,ROSE),(66,244,.89,SUN),(225,239,1.13,SUN),(490,203,1.5,ROSE),(454,218,1.18,SUN)]:
            flower(u,v,t,col)
        drawbird(431,88,.75);drawbird(63,90,.48)
        box(0,0,520,260,None,MID,.8)

def cover_art():
    newpage('Un valle en tu mesa',cover=True)
    text(L,45,'KANTU  /  PERÚ',11.4,HEAD,JADE)
    rt(R,45,'ARTE Y CULTURA    /    TERCERO',11,HEAVY,VIOLET)
    text(L,111,'Un valle en tu mesa',44,HEAD,INK,limit=BW)
    text(L,146,'Un taller de papel para mirar, recortar e inventar historias.',18,BOLD,DARK)
    panorama(CX-260,175)
    text(L,486,'¿Cómo hizo el dibujo para mostrar lo que está lejos?',17,HEAVY,INK,limit=BW)
    para(L,514,'Mira las dos alpacas. Tapa con un papel la que se ve más grande. ¿Qué pasa con el paisaje? Prueba también a tapar las casas. Conserva tu idea para compararla con el ejemplo de la página 12.',BW,15,20,NORMAL,DARK,3)
    box(L,582,BW,164,LILAC,r=16)
    text(L+16,611,'Antes de recortar',17.5,HEAVY,VIOLET)
    for i,msg in enumerate(['Usa hojas A4. Imprime las páginas 3 y 4 juntas a doble cara. Repite con los pares 5 y 6, 7 y 8. Elige giro por el borde largo.','Si imprimes de un solo lado, une los dorsos con sus dibujos por el código de cada tarjeta. Corta con ayuda de un adulto.','También puedes señalar los dibujos en pantalla y usar una hoja aparte.']):
        para(L+18,637+40*i,msg,BW-36,13.6,17.3,NORMAL,INK,2)
    ct(CX,777,'Material e ilustraciones originales de Kantu Perú',12,HEAVY,JADE)
    end()
def plans():
    newpage('Cerca y lejos','Mirar',BLUE,SKY,'Haz un dibujo colocando tres elementos a distinta distancia.')
    for j,(title,body) in enumerate([('Fondo','Un cerro bajo el cielo'),('Plano medio','Una casa delante del cerro'),('Primer plano','Una alpaca tapa parte de la casa')]):
        x=L+j*176
        box(x,151,168,125,SKY,r=8)
        poly([(x+5,236),(x+65,164),(x+163,236)],PURPLE)
        box(x+5,236,158,28,LEAF)
        if j>=1:home(x+102,220,1.73)
        if j==2:mascot(x+57,219,.76,False)
        ct(x+84,302,title,15,HEAVY,BLUE)
        ct(x+84,323,body,11.8,NORMAL,INK,165)
    heading(372,1,'Elige un lugar de tu comunidad. ¿Qué va al fondo?')
    box(L,391,BW,238,WHITE,BORDER,1,4)
    heading(666,2,'¿Qué dibujaste delante? ¿Qué parte quedó oculta?')
    ruled(701,3)
    end()
def front_back(pg,topic,theme,accent,bg,items,art):
    for verso in [False,True]:
        newpage(topic if not verso else 'Retos de '+theme,('Dorso' if verso else 'Frente')+'  /  '+str(pg)+' y '+str(pg+1),accent,bg,'Lee la consigna y prueba otra idea junto a alguien.' if verso else 'Con ayuda, recorta solo por los bordes de rayas. Usa el dorso.')
        assert m.current==pg+int(verso)
        for j,(name,instruction,question) in enumerate(items):
            i=j//2*2+(1-j%2) if verso else j
            x,y=L+(i%2)*BW/2,148+(i//2)*207
            badge(x+14,y+13,str(pg)+' · '+chr(65+j),bg,accent,11)
            if verso:
                text(x+16,y+61,name,16,HEAVY,accent,limit=BW/2-32)
                y1=para(x+16,y+84,instruction,BW/2-32,13.7,16.1,NORMAL,INK,4)
                y2=para(x+16,y1+26,question,BW/2-32,13.6,16.5,BOLD,accent,3)
                assert y2<=y+195,(j,name,y2-y)
            else:
                art(j,x+BW/4,y+96)
                ct(x+BW/4,y+181,name,16,HEAVY,INK,226)
        cut_grid(L,148,2,3,BW/2,207)
        end()
def color_cards():
    def art(j,x,y):
        colors=[(SUN,ROSE,ORANGE),(LAGO,TURQ,PURPLE),(SKY,'#8DD7EB',BLUE),(INK,WHITE,SUN),(SUN,INK,WHITE),('#315E44',LEAF,'#AFEC6F')][j]
        with local(x,y,1.1):
            box(-85,-47,170,94,colors[0],r=8)
            circ(40,-22,17,colors[2])
            poly([(-85,20),(-35,-26),(2,7),(21,-10),(85,27),(85,42),(-85,42)],colors[1])
            poly([(-85,27),(-44,20,0,48,85,11),(85,43),(-85,43)],colors[2])
    front_back(3,'Cambiar el color','color',CORAL,PEACH,[
      ('Luz de la tarde','Pasa el dedo por el sol, los cerros y el suelo. Aquí hay amarillo, rojo y naranja. Se suelen llamar colores cálidos.','¿Qué hora del día te recuerda?'),
      ('Un valle fresco','El azul, el verde azulado y el violeta pueden sugerir frío. Compara con la tarjeta A.','¿Cambió el dibujo de los cerros o solo su color?'),
      ('Un azul, tres valores','Dibuja tres nubes azules. Usa el mismo lápiz, con trazos suaves en la primera y más juntos en la última.','¿Cuál se ve más oscura?'),
      ('Luz en la noche','El círculo amarillo se distingue del cielo muy oscuro. Dibuja una luna clara sobre un cielo de papel oscuro.','¿Dónde pondrías una estrella para que destaque?'),
      ('Un paisaje al revés','Vuelve a mirar la tarjeta D. Aquí el suelo es blanco y los cerros son oscuros.','¿Qué parte del dibujo miras primero? ¿Por qué?'),
      ('Una familia de verdes','Elige tres objetos verdes. Colócalos desde el más claro hasta el más oscuro. Dibuja una hoja con cada verde.','¿Qué puedes cambiar para que una hoja destaque?')],art)


def plot_cards():
    def art(j,x,y):
        with local(x,y):
            box(-91,-53,182,110,[SKY,MINT,SAND,LILAC,PEACH,SKY][j],r=15)
            if j==0:
                mascot(0,6,.72)
            if j==1:
                drawbird(-9,1,.95);flower(63,19,1.3,ROSE)
            if j==2:
                bright_sun(48,-19,14)
                for i in range(3):
                    u=(i-1)*47
                    box(u-17,20,34,17,ORANGE,INK,1.4,3)
                    fruit(u,10,1,i)
                    diamond(u,28,.5,JADE,SUN)
            if j==3:
                for k in range(3):
                    curve([(-72,0+12*k),(-26,-8,38,42,72,12*k-18)],LAGO,3.1)
                with local(-12,-7,1.23,-18):
                    poly([(-14,-12),(0,-32),(14,-12),(0,14)],SUN,INK,1.4)
                    poly([(-14,-12),(0,-12),(0,14)],ROSE)
                    poly([(14,-12),(0,-12),(0,-32)],JADE)
                    curve([(0,14),(18,23,2,38,25,37)],CORAL)
            if j==4:
                oval(-6,38,69,8,TURQ)
                for i in range(9):
                    u=-56+14*i
                    line(u,8+(i%3)*5,u-3,19+(i%3)*5,BLUE,2.2)
                for u,v,t in [(19,-21,22),(-4,-23,19),(-37,-8,18),(53,-5,14)]:
                    oval(u,v,t*1.3,t,BLUE)
                box(-50,-11,112,16,BLUE,r=6)
            if j==5:
                box(-55,-25,110,73,PEACH,INK,2,6)
                poly([(-68,-13),(0,-42),(68,-13)],CORAL,INK,1.8)
                box(-38,-12,76,51,SAND,INK,1.4)
                for i in range(3):flower(-23+23*i,17,.76,ROSE if i==1 else SUN)
                line(-43,38,43,38,JADE,3)
    front_back(5,'Un cuento entre seis','escena',JADE,MINT,[
      ('Killa, la alpaca','Killa se ha quedado al otro lado del río. Decide qué quiere hacer y representa su manera de pedir ayuda sin hablar.','¿Qué gesto muestra su intención?'),
      ('Un colibrí curioso','Con un dedo, traza en el aire su camino de flor en flor. El colibrí ha descubierto algo que nadie más puede ver.','¿Cómo avisa a Killa?'),
      ('La feria de frutas','Usa tres objetos como puestos de la feria. El grupo necesita pasar entre ellos sin tocarlos.','¿Quién explica el camino y con qué señales?'),
      ('Una cometa se escapa','La cometa sale del cuadro. Mira hacia donde la imaginas. Tu compañero sigue tu mirada y propone qué sucede luego.','¿Cómo cambia la historia con ese giro?'),
      ('Una lluvia repentina','Haz una lluvia suave con gestos de los dedos o con golpecitos sobre una mesa. Deja una pausa y prueba otra vez.','¿Cómo hiciste que el final de la lluvia se note?'),
      ('Un retablo imaginado','La caja pintada tiene espacio para una escena más. Dibuja el último momento de tu historia dentro de un rectángulo.','¿Qué nos cuenta la posición de cada personaje?')],art)
def texture_cards():
    def art(j,x,y):
        with local(x,y):
            box(-85,-53,170,106,SAND,r=8)
            if j==0:
                for r in range(6):
                    for k in range(9):
                        circ(k*18-72,r*16-40,6 if (k+r)%3==0 else 2,VIOLET if k%2 else CORAL)
            if j==1:
                for k in range(7):
                    v=k*14-43
                    curve([(-75,v),(-50,v-24,-25,v+24,0,v),(25,v-24,50,v+24,75,v)],BLUE if k%2 else JADE,3)
            if j==2:
                for k in range(6):
                    v=k*15-38
                    curve([(-72+t*18,v+(6 if t%2 else -6)) for t in range(9)],JADE if k%2 else CORAL,3)
            if j==3:
                for k in range(5):
                    for l in range(3):
                        diamond((k-2)*30,(l-1)*30,1.5,JADE if (k+l)%2 else CORAL,WHITE if l%2 else SUN)
            if j==4:
                for k in range(8):line(-66+19*k,-40,-66+19*k,40,CORAL,9)
                for r in range(4):
                    v=-31+r*20
                    line(-75,v,75,v,BLUE,9)
                    for k in range(r%2,8,2):
                        u=-66+19*k
                        box(u-4.5,v-6,9,12,CORAL)
            if j==5:
                for k in range(4):
                    for i in range(k*3+3):
                        r=k*10+10
                        with local(0,0,1,i*360/(k*3+3)):
                            oval(0,r,3,6,JADE if k%2 else ROSE)
    front_back(7,'Huellas en el papel','textura',VIOLET,LILAC,[
      ('Puntos','Toma una zona de tu hoja para dibujar puntos juntos y otra para separarlos. Mira desde cierta distancia.','¿Cuál parece tener una sombra? Explica la pista.'),
      ('Ondas','Traza un río con dos curvas. Rellénalo con nuevas curvas que parezcan empujarse unas a otras.','¿Cómo cambia el agua al apretar más las ondas?'),
      ('Quiebres','Dibuja una montaña con líneas quebradas. Repite el trazo sin levantar el lápiz, variando la altura de las puntas.','¿Qué parte tiene más movimiento?'),
      ('Rombos','Toma la primera fila como guía. Dibuja una cenefa con dos rombos que se turnen. Cambia un detalle en cada par.','¿Cómo sabrá alguien dónde empieza tu par?'),
      ('Cruces','Sigue una franja roja con la vista. Observa que a veces pasa por encima del azul y otras queda oculta.','¿Dónde se cruzan dos colores? Señala un ejemplo.'),
      ('Vueltas','Haz una marca en el centro del papel. Distribuye pétalos pequeños a su alrededor y pétalos más largos por fuera.','¿Qué te ayudó a mantener la forma redonda?')],art)


def weave():
    newpage('La mitad que falta','Simetría',JADE,MINT,'Completa a la derecha lo que ves a la izquierda, como en un espejo.')
    heading(161,1,'Imagina un doblez en la línea gruesa.')
    t=42
    value=['3000','0300','1030','2103','2103','1030','0300','3000']
    for r,row in enumerate(value):
        for col in range(8):
            x,y=CX+(col-4)*t,189+r*t
            val=int(row[col]) if col<4 else 0
            box(x,y,t,t,[WHITE,SUN,JADE,ROSE][val],BORDER,.8)
            if val:ct(x+t/2,y+t*.62,['','A','B','C'][val],13,HEAVY,WHITE if val==2 else INK)
    line(CX,182,CX,533,INK,2.5)
    for i,word in enumerate(['A   Amarillo','B   Verde','C   Coral']):
        badge(CX-152+116*i,552,word,[SAND,MINT,PEACH][i],[CORAL,JADE,CORAL][i])
    heading(620,2,'Copia la primera fila haciendo solo un traslado.')
    for i in range(8):
        x=CX+(i-4)*t
        box(x,648,t,t,ROSE if i==0 else WHITE,BORDER,.8)
        if i==0:ct(x+t/2,674,'C',13,HEAVY,INK)
    line(CX,645,CX,693,INK,2)
    text(L,724,'Repite los cuatro cuadros de la izquierda en el mismo orden.',14.5,BOLD,INK)
    hint(744,'¿En qué columna va la C en cada caso? Cuenta de izquierda a derecha.','Compara')
    end()
def story():
    newpage('Una historia en tres cuadros','Narrar',VIOLET,LILAC,'Escoge tres tarjetas de la página 5. Ordénalas antes de dibujar.')
    for j,(cap,body) in enumerate([('Al comienzo','¿Qué quiere hacer el personaje? Muestra dónde está.'),('Algo cambia','Agrega una dificultad. ¿Qué gesto muestra la sorpresa?'),('Al final','Dibuja una decisión y algo que sucede por esa decisión.')]):
        top=151+j*191
        box(L,top,285,164,None,MID,1.2,8)
        badge(L+302,top+5,cap,LILAC,VIOLET,13)
        para(L+303,top+59,body,BW-304,14.5,19,BOLD,INK,4)
        text(L+303,top+132,'Palabra o sonido',12,HEAVY,DARK)
        blank(L+303,top+157,BW-303)
    hint(738,'Tapa el texto. ¿Se comprende la historia con solo mirar los dibujos?','Prueba')
    end()
def gallery():
    newpage('Nuestra galería de aula','Exponer',CORAL,PEACH,'Elige un dibujo del taller y busca un detalle que te interese mostrar.')
    heading(163,1,'Prepara una cartela para identificar tu obra.')
    dashed(L,186,BW,214)
    box(L+12,196,4,191,CORAL)
    for y,k in [(225,'Título'),(261,'Firma o símbolo'),(297,'Materiales'),(333,'Quise mostrar'),(369,'Por eso elegí')]:
        text(L+29,y,k,15,HEAVY,INK)
        blank(L+37+labelwidth(k,15,HEAVY),y+2,BW-66-labelwidth(k,15,HEAVY))
    heading(450,2,'Intercambia tu dibujo con otra persona.')
    para(L,485,'Mira su dibujo en silencio. Describe dos cosas que ves. Piensa en lo que te recuerdan. Pregunta si tu interpretación coincide con su intención.',BW,15,20,NORMAL,DARK,3)
    for i,k in enumerate(['Distingo','Me recuerda a','Me gustaría saber']):
        text(L,571+i*45,k,15,BOLD,INK)
        blank(L+13+labelwidth(k,15,BOLD),573+i*45,BW-15-labelwidth(k,15,BOLD))
    hint(729,'Pide permiso para mostrar una obra que hizo otra persona.','Acuerdo')
    end()
def check():
    newpage('Volvamos a mirar','En familia',JADE,MINT,'Compara tus decisiones con estos ejemplos. Hay muchas ideas posibles.')
    for i,(title,body) in enumerate([
        ('1 y 2  /  Una pista de distancia','Las alpacas ocupan mucho más espacio que las casas. El pasto cercano oculta parte de lo que está detrás. En un dibujo, un árbol delante de una casa puede tapar una ventana.'),
        ('3 y 4  /  Un cambio de ambiente','Los cerros mantienen su silueta en A y B. Solo cambia el color. La tarjeta A puede recordar un atardecer. En la D, el amarillo llama la atención sobre el cielo oscuro.'),
        ('5, 6 y 10  /  Un ejemplo de relato','El colibrí busca flores en la feria. Comienza a llover y todas las personas se van a casa. Killa lo guía hasta una flor de su jardín. La cometa también podría iniciar otra aventura.'),
        ('7 y 8  /  La textura se dibuja','La parte con más puntos juntos puede verse más oscura. En el tejido de la tarjeta E, si el rojo pasa por encima del azul en un cruce, en el cruce siguiente pasa por debajo.'),
        ('9  /  Reflejar o trasladar','En el espejo, la C de la primera fila queda en la columna 8. Al trasladar la fila de cuatro casillas, la C queda en la columna 5. Las otras tres casillas quedan sin pintar.'),
        ('11  /  Una cartela posible','«Una feria bajo la lluvia» es un dibujo con lápices de colores. «Quise mostrar que llegó un aguacero. Por eso dibujé las gotas inclinadas y muy juntas».')]):
        y=158+94*i
        text(L,y,title,16,HEAVY,JADE)
        para(L,y+23,body,BW,14,17.5,NORMAL,INK,4)
    line(L,721,R,721,BORDER,1)
    text(L,746,'Orientación curricular · Arte y Cultura · Ciclo IV',13,HEAVY,DARK)
    tx='Minedu · Programa curricular de Educación Primaria, pp. 137 y 143'
    text(L,770,tx,12.9,BOLD,BLUE)
    m.c.linkURL('https://www.gob.pe/institucion/minedu/informes-publicaciones/6790803-programa-curricular-de-educacion-primaria',(L,H-775,L+labelwidth(tx,12.9,BOLD),H-755),relative=0,thickness=0)
    end()
if __name__=='__main__':
    title='Un valle en tu mesa · 3.º'
    key='papel3'
    out=ASSETS/'cuadernos'/(key+'.pdf')
    newdoc(out,title)
    for fn in [cover_art,plans,color_cards,plot_cards,texture_cards,weave,story,gallery,check]:fn()
    assert m.current==12
    enddoc(out,key,title,'Convierte un paisaje en una galería. Incluye 18 tarjetas de color, teatro y textura con retos al dorso. Completa un diseño simétrico, cuenta una historia y presenta tu dibujo.',3,'Arte y Cultura')

