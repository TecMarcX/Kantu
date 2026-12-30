"""Croquis de práctica y comparaciones territoriales para sexto de primaria."""
from espacio_quinto import SVG,azul,verde,violeta,tinta,blanco,gris,rojo,oro,menta,arena,rosa,lila,agua,cielo,madera,norte,rotulo,arbol,casa,texto,tabla,flechas

def zona(d,x,y,datos,lado=39):
    tonos={'c':menta,'b':arena,'r':agua,'v':lila,'s':rosa}
    for f,fila in enumerate(datos):
        for i,k in enumerate(fila):
            a=x+i*lado;b=y+f*lado
            d.box(a,b,lado,lado,tonos[k],1,gris,1)
            if k=='c':
                for j in (1,2,3):d.line(a+lado*.22,b+lado*.25*j,a+lado*.78,b+lado*.25*j,verde,2)
            if k=='v':casa(d,a+lado*.5,b+lado*.6,lado*.23,violeta)
            if k=='s':d.dot(a+lado*.5,b+lado*.5,lado*.25,rojo)

def doble(d,a,b,etiquetas,lado=41):
    for i,m in enumerate([a,b]):
        x=194+334*i
        zona(d,x-lado*len(m[0])/2,104-lado*len(m)/2,m,lado)
        texto(d,x,229,etiquetas[i],287)

def cerros(d,ciudad=False):
    d.path('M47 192 L130 39 L217 126 L273 75 L347 177 L445 75 L507 148 L580 59 L673 192 V203 H47 Z',menta,verde,3)
    d.path('M150 100 L190 84 L130 39 L104 89 Z',blanco)
    d.path('M331 156 Q290 177 381 185 T430 202 H335 Z',agua,azul,2)
    if ciudad:
        for x in (63,117,181,238,506,562,629):casa(d,x,180,20)
    else:
        for x in (65,185,255,510,634):arbol(d,x,171,19)

def barras(d,datos,unidad=''):
    maximo=max(v for t,v in datos)
    for i,(t,v) in enumerate(datos):
        y=122+63*(i-(len(datos)-1)*.5)
        texto(d,139,y+9,t,187)
        d.box(248,y-20,344*v/maximo,40,(verde,azul,violeta)[i],4)
        texto(d,638,y+9,f'{v}{unidad}',99)
    d.line(248,30,248,217,tinta,3)

def esp6(codigo):
    n=int(codigo)
    d=SVG((n+2)%5)
    d.box(19,12,682,239,blanco,19)
    if n==1:
        d.path('M177 145 L227 91 L313 106 L434 59 L531 176 L382 191 L260 144 Z',arena,madera,3)
        for i,x in enumerate((139,355,571)):
            d.line(x,59,x,202,gris,2)
            texto(d,x,47,792000+6000*i,141)
        rotulo(d,356,144,'SN02',80)
        norte(d,634,33)
        texto(d,356,231,'Este, en metros · croquis sin escala',579)
        titulo='Calipuy · cuadrícula de referencia'
    elif n==2:
        d.path('M51 32 H115 L421 211 H51 Z',agua)
        d.path('M180 69 L269 89 L464 174 L423 211 Z',arena,madera,3)
        d.path('M158 27 L279 77 H423 L512 143 L626 86','none',rojo,5)
        rotulo(d,334,147,'SN03',89)
        rotulo(d,161,187,'Pacífico',136,azul)
        rotulo(d,454,53,'Arequipa',172)
        norte(d,644,24)
        texto(d,482,228,'Croquis sin escala',281,gris,18)
        titulo='Lagunas de Mejía · franja costera'
    elif n==3:
        for y,largo,clave,v in [(59,490,'SN02',1),(148,570,'SN03',.9)]:
            texto(d,87,y+24,clave,97)
            for i in range(5):
                d.box(147+largo*.17*i,y,largo*.17,28,[azul,menta][i%2],0,tinta,2)
            for i in range(6):texto(d,147+largo*.17*i,y+58,f'{i*v:g}'.replace('.',','),64)
        titulo='Barras de referencia en kilómetros'
    elif n==4:
        for j,(ancho,color,t) in enumerate([(618,cielo,'San Martín'),(478,menta,'El Dorado'),(333,arena,'San José de Sisa'),(186,blanco,'Santa Cruz')]):
            y=25+50*j
            d.box(360-ancho/2,y,ancho,206-52*j,color,12,tinta,2)
            texto(d,360,y+33,t,ancho-20)
        titulo='Un centro poblado dentro de un distrito'
    elif n==5:
        d.line(95,122,627,122,gris,5)
        for i,x in enumerate((95,308,627)):
            d.dot(x,122,14,[verde,madera,violeta][i])
            texto(d,x,80,[1999,2009,2024][i],124)
        texto(d,202,169,'10 años',140)
        texto(d,466,169,'15 años',180)
        texto(d,360,224,'Imágenes de setiembre',432,verde)
        titulo='San José de Sisa · tres registros del atlas'
    elif n==6:
        d.box(56,39,304,162,menta,7)
        d.path('M56 39 H147 L186 118 L139 201 H56 Z','#dcf185')
        d.path('M278 201 L254 153 L312 131 L360 136 V201 Z',verde)
        d.path('M76 73 L289 64 L333 159 L171 177 Z','none',tinta,3)
        d.dot(216,115,13,violeta)
        rotulo(d,217,94,'A',42)
        for j,(t,c) in enumerate([('Lluvioso y templado','#dcf185'),('Lluvioso y cálido',menta),('Semiseco y cálido',verde)]):
            d.box(395,54+56*j,37,33,c,6,gris,1)
            texto(d,555,78+56*j,t,223,tinta,20)
        texto(d,213,232,'Sector ficticio',245,gris,18)
        titulo='Leyenda simplificada del atlas de Copal Sacha'
    elif n==7:
        for x,y in [(90,74),(135,113),(171,62),(215,99),(270,72)]:arbol(d,x,y,26)
        d.path('M41 178 Q190 114 307 169 T561 150','none',agua,30)
        rotulo(d,169,189,'Río Nanay',158,azul)
        d.arrow(305,126,380,100,verde,4)
        d.box(386,53,109,92,cielo,9,azul,3)
        rotulo(d,440,109,'Planta',96)
        d.arrow(503,99,548,99,verde,4)
        for x in (571,633):casa(d,x,100,23)
        rotulo(d,600,169,'Iquitos',143)
        titulo='Del bosque a la ciudad · esquema del servicio'
    elif n==8:
        for x in (117,350,578):arbol(d,x,74,52)
        for x in (72,177,277,399,511,641):
            arbol(d,x,161,24)
            for a,b in [(-10,7),(6,11),(14,-3)]:d.dot(x+a,161+b,5,rojo)
        d.line(35,202,687,202,madera,6)
        texto(d,360,232,'Árboles altos y cafetos bajo su cobertura',602)
        titulo='Alto Mayo · una práctica agroforestal'
    elif n==9:
        cerros(d)
        d.oval(350,168,123,30,agua)
        d.line(241,178,355,201,madera,9)
        d.line(355,201,466,180,madera,9)
        rotulo(d,350,172,'Agua almacenada',191)
        texto(d,360,234,'Piedra y arcilla ayudan a retener el agua',568)
        titulo='Carania · modelo de una qocha'
    elif n==10:
        for i,t in enumerate(['San Martín','Loreto','Huánuco','Ucayali']):
            x=159+(i%2)*395;y=59+139*(i//2)
            d.box(x-110,y-24,220,49,[menta,lila,cielo,arena][i],11)
            texto(d,x,y+8,t)
            d.line(x,y+(26 if i<2 else -26),277+162*(i%2),127,gris,3)
        rotulo(d,360,135,'Comité de Gestión',222,verde)
        titulo='Cordillera Azul · participación regional'
    elif n==11:
        d.box(48,143,622,54,agua,12)
        for x in (91,128,167,468,514,579,607):
            d.path(f'M{x-20} 115 L{x} 172 L{x+17} 106 M{x} 172 V91','none',verde,6)
        for x,y in [(204,77),(316,52),(425,94)]:d.path(f'M{x-37} {y} q19 -20 37 6 q18 -26 37 -6','none',tinta,5)
        texto(d,360,232,'Refugio y observación responsable',527)
        titulo='Un humedal en la ruta de las aves'
    elif n==12:
        d.box(54,43,609,166,agua,11)
        for x,y,t in [(132,91,'Asia'),(333,160,'Pachacamac'),(528,86,'Santa')]:
            d.oval(x,y,51,22,arena)
            d.dot(x,y,11,violeta)
            rotulo(d,x,y+40,t,137)
        texto(d,360,239,'Lista ilustrada de tres puntos, sin escala',580,gris,18)
        titulo='Censo de pingüinos en el litoral'
    elif n==13:
        d.path('M45 203 L154 34 L269 147 L342 85 L398 139 L527 35 L677 203 Z','#a7adb6',gris,4)
        d.path('M101 115 L154 34 L228 107 L195 93 L180 113 L148 96 Z M456 95 L527 35 L576 88 L549 82 L528 102 L500 83 Z',cielo,azul,2)
        d.oval(353,163,144,31,agua)
        rotulo(d,353,170,'Laguna Llaca',163,azul)
        texto(d,360,233,'Parque Nacional Huascarán · Áncash',607)
        titulo='Un paisaje con valor educativo'
    elif n==14:
        d.oval(354,128,277,104,arena)
        d.oval(354,128,161,57,menta)
        rotulo(d,355,135,'Parque nacional',208,verde)
        rotulo(d,358,60,'Zona de amortiguamiento',312,madera)
        d.dot(536,120,13,violeta)
        rotulo(d,562,152,'Punto A',102)
        texto(d,360,228,'Modelo de zonas, sin límites reales',494,gris,17)
        titulo='Bahuaja Sonene · distinguir dos espacios'
    elif n==15:
        doble(d,['ccccc','ccccc','cvvcc'],['ccvvc','cvvvc','cvvcc'],['Momento 1','Momento 2'])
        titulo='Valle ficticio · cultivos y viviendas'
    elif n==16:
        tabla(d,[['Tierra','Inicio','Final'],['De regadío','42 ha','30 ha'],['De secano','28 ha','20 ha'],['Urbana','20 ha','40 ha']])
        titulo='Muestra simulada de uso del suelo'
    elif n==17:
        tabla(d,[['Distrito','Suelo agrícola','Pérdida'],['A','100 ha','10 ha'],['B','300 ha','15 ha'],['Total','400 ha','25 ha']])
        titulo='Dos distritos ficticios de una región'
    elif n==18:
        doble(d,['ccccc','vvvvv','vvvvv'],['ccccc','ccccc','ccvvv'],['A · 10 lotes','B · 3 lotes'],39)
        titulo='Dos propuestas para alojar a 30 familias'
    elif n==19:
        d.box(49,33,615,172,cielo,10)
        d.path('M49 145 Q213 79 374 137 T664 91','none',azul,22)
        for x,y in [(161,101),(530,102)]:d.line(x,y-41,x,y+70,madera,17)
        for i in range(4):casa(d,276+56*i,63,17)
        d.dot(276,187,15,violeta,blanco,2)
        rotulo(d,396,185,'Aula ficticia',146)
        texto(d,360,237,'Dos puentes y una ribera urbana',511)
        titulo='Croquis de práctica inspirado en el Rímac'
    elif n==20:
        flechas(d,[('Distrito','Uso del suelo'),('Región','Red de valles'),('País','Alimentación')])
        titulo='Una decisión territorial a distintas escalas'
    elif n==21:
        d.dot(133,85,42,oro)
        d.arrow(195,77,336,180,madera,6)
        d.box(58,195,602,32,menta,6)
        d.box(276,42,333,35,cielo,7)
        texto(d,438,66,'Gases de efecto invernadero',309,tinta,18)
        d.arrow(388,182,415,92,rojo,5)
        d.arrow(470,88,500,182,rojo,5)
        d.arrow(609,183,677,26,rojo,5)
        rotulo(d,179,167,'Luz solar',138,madera)
        titulo='Parte del calor vuelve hacia la superficie'
    elif n==22:
        for i,v in enumerate(['−5 %','0 %','+5 %']):
            x=113+247*i
            if i<2:d.box(x,92,247,37,[cielo,menta][i],0)
            d.line(x,80,x,148,tinta,4)
            texto(d,x,181,v,155)
        texto(d,368,57,'Cambio proyectado de la lluvia anual',582)
        texto(d,360,228,'Periodo 2030 a 2065, centrado en 2050',612)
        titulo='Copal Sacha · intervalo del atlas'
    elif n==23:
        tabla(d,[['Cambio previsto','Desde','Hasta'],['Máxima anual','+2,2 °C','+2,4 °C'],['Mínima anual','+2,0 °C','+2,2 °C']],638,41,58,43)
        titulo='Copal Sacha · cambios hacia mediados de siglo'
    elif n==24:
        for x,t,v in [(180,'Patio A',3),(525,'Patio B',7)]:
            for i in range(10):
                a=x-135+54*(i%5);b=48+57*(i//5)
                d.box(a,b,51,52,menta if i<v else arena,5)
                if i<v:arbol(d,a+25,b+22,13)
                else:d.dot(a+25,b+26,12,oro)
            texto(d,x,203,t,213)
        texto(d,360,235,'Cada espacio admite a 4 estudiantes',516,gris,18)
        titulo='Sombra disponible · datos de práctica'
    elif n==25:
        flechas(d,[('Escuela','Comunica'),('Familias','Previenen'),('Personal adulto','Orienta')])
        titulo='Udima · cuidado del bosque'
    elif n==26:
        tabla(d,[['Sector','Peligro evaluado','Condición'],['Aulas','Lluvias','Techo dañado'],['Patio','Calor','Poca sombra'],['Aula nueva','Calor','Diseño por revisar']],638,41,48,37)
        titulo='Escuela ficticia · revisión con adultos'
    elif n==27:
        tabla(d,[['Fuente','Origen','Uso posible'],['Sol','Renovable','Electricidad'],['Gas natural','No renovable','Calor']],612,54,56,47)
        titulo='Fuente de energía y servicio'
    elif n==28:
        barras(d,[('Semana 1',44),('Semana 2',38),('Semana 3',36)],' m³')
        titulo='Consumo simulado de un local comunal'
    elif n==29:
        tabla(d,[['Uso de hojas','Inicial','Con mejora'],['Hojas nuevas','120','72'],['Hojas reusadas','0','28'],['Total usado','120','100']])
        titulo='Registro de papel de dos ferias similares'
    elif n==30:
        flechas(d,[('Playa','Menos residuos'),('Mercado','Consultar origen'),('Aula','Revisar compras')])
        titulo='Acciones conectadas con el ambiente marino'
    elif n==31:
        tabla(d,[['Ruta','A pie','Espera','En bus'],['A','7 min','12 min','17 min'],['B','9 min','5 min','18 min']],639,40,57,44)
        titulo='Dos rutas de práctica para una familia'
    elif n==32:
        tabla(d,[['Feria','Asistentes','Descartables'],['Primera','100','80'],['Segunda','50','45'],['Tercera','100','55']])
        titulo='Comparar ferias de distinto tamaño'
    else:raise ValueError('Croquis de sexto grado no disponible')
    d.cap(titulo)
    return d.out()
