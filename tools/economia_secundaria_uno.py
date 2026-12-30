"""Esquemas para comparar alternativas económicas en primero de secundaria."""
from tecnologia_quinto import SVG,blanco,tinta,gris,azul,verde,violeta,cielo,arena,lila,menta,tabla
colores=[azul,verde,violeta,'#964112','#8a3462']
fondos=[cielo,menta,lila,arena]

def rotulo(d,x,y,mensaje,ancho=210,color=tinta,tamano=22):
    d.text(x,y,mensaje,tamano,color,True,ancho)

def cifra(valor):
    if isinstance(valor,int) and abs(valor)>9999:return f'{valor:,}'.replace(',',' ')
    return str(valor).replace('.',',')

def barras(d,titulo,pares,unidad='',limite=0):
    rotulo(d,360,46,titulo,625,tinta,23)
    mayor=max([v for _,v in pares]+[limite])
    alto=158/len(pares)
    for i,(nombre,valor) in enumerate(pares):
        y=68+(i+.5)*alto
        rotulo(d,125,y+7,nombre,185,tinta,20)
        d.box(233,y-13,315,26,'#eef3f9',3)
        d.box(233,y-13,315*valor/mayor,26,colores[i],3)
        cantidad='S/ '+cifra(valor) if unidad=='S/'else cifra(valor)+' '+unidad
        rotulo(d,622,y+7,cantidad,119,colores[i],20)
    if limite:
        x=233+315*limite/mayor
        d.line(x,63,x,231,'#6b3310',4)
        rotulo(d,x,249,'Límite '+cifra(limite),144,'#6b3310',17)

def reparto(d,titulo,pares,unidad=''):
    total=sum(v for k,v in pares)
    rotulo(d,360,51,titulo,624,tinta,23)
    x=54
    for i,(nombre,v)in enumerate(pares):
        ancho=612*v/total
        d.box(x,75,ancho,51,colores[i],1)
        x+=ancho
        a=48+624*(i+.5)/len(pares)
        campo=624/len(pares)-13
        d.box(a-campo/2,143,campo,90,fondos[i],14)
        rotulo(d,a,178,nombre,campo-14,colores[i],20)
        rotulo(d,a,214,('S/ '+cifra(v))if unidad=='S/'else(cifra(v)+' '+unidad),campo-13,tinta,22)

def pasos(d,grupos):
    for j,(titulo,dato,nota)in enumerate(grupos):
        a=143+217*j
        d.box(a-93,34,186,193,fondos[j],15)
        d.dot(a,63,18,colores[j])
        rotulo(d,a,69,j+1,30,blanco,18)
        rotulo(d,a,110,titulo,163,colores[j],21)
        rotulo(d,a,151,dato,163,tinta,27)
        rotulo(d,a,197,nota,161,gris,18)
        if j<2:d.arrow(a+97,132,a+120,132,gris,3)

def cuadro(d,filas):
    h=min(51,209/len(filas))
    tabla(d,filas,631,44,h,135-len(filas)*h/2)

def eco7(codigo):
    n=int(codigo)
    d=SVG(1)
    d.box(18,12,684,244,blanco,18)
    if n==1:
        barras(d,'Horas de sala para tres talleres',[('Solicitadas',6),('Disponibles',4)],'h')
        pie='Dos horas de sala quedan sin cubrir'
    elif n==2:
        pasos(d,[('Primera','S/ 50','Reparación'),('Segunda','S/ 45','Atlas'),('Tercera','S/ 35','Juego')])
        pie='Al reparar la mochila se deja pasar el atlas'
    elif n==3:
        barras(d,'Horas que requiere cada combinación',[('A · 4 bancos',12),('B · 2 y 3',12),('C · 3 y 2',13)],'h',12)
        pie='Bancos y repisas · A y B caben en doce horas'
    elif n==4:
        reparto(d,'S/ 25 actuales del hogar',[('Indispensable',12),('Libre',13)],'S/')
        pie='Para la movilidad de S/ 16 faltan S/ 3'
    elif n==5:
        cuadro(d,[['Grupo','Pedido','Igual','Prioridad'],['A','3','2','3'],['B','3','2','3'],['C','2','2','1'],['D','2','2','1']])
        pie='Ambos repartos usan 8 de los 10 turnos pedidos'
    elif n==6:
        barras(d,'Bolsas aptas por hora de trabajo',[('Taller A',4),('Taller B',4.5)])
        pie='48 entre 12 horas y 36 entre 8 horas'
    elif n==7:
        reparto(d,'Compras del taller · S/ 1200',[('Lana',240),('Máquina',960)],'S/')
        pie='El equipo duradero representa el 80 %'
    elif n==8:
        reparto(d,'Aporte de cada etapa a la venta final de S/ 150',[('Producción',80),('Molino',40),('Tienda',30)],'S/')
        pie='Cada etapa incorpora valor una sola vez'
    elif n==9:
        cuadro(d,[['Cuadernos','Alquiler','Material','Por unidad'],['10','S/ 60','S/ 40','S/ 10'],['20','S/ 60','S/ 80','S/ 7']])
        pie='El mismo pago fijo se reparte entre más unidades'
    elif n==10:
        for i in range(5):
            x=84+131*i
            d.line(x,39,x,205,'#c9d6df',2)
            rotulo(d,x,228,5*i,65,tinta,17)
            y=205-40*i
            d.line(84,y,608,y,'#c9d6df',2)
            rotulo(d,55,y+6,40*i,42,tinta,15)
        d.line(84,205,608,45,azul,5)
        d.line(84,160,608,60,verde,5)
        d.dot(477,85,8,violeta)
        rotulo(d,356,35,'Ingresos',151,azul,18)
        rotulo(d,519,35,'Costos',136,verde,18)
        rotulo(d,103,34,'S/',53,tinta,17)
        rotulo(d,537,141,'S/ 120',125,violeta,21)
        rotulo(d,352,248,'Libretas vendidas',260,tinta,17)
        pie='El ingreso iguala al costo en 15 ventas'
    elif n==11:
        cuadro(d,[['Cuenta','Inicio','Salida','Queda'],['Canastas','100','95','5'],['Soles','950','500','450']])
        pie='Las cantidades físicas se distinguen de los pagos'
    elif n==12:
        cuadro(d,[['Alternativa','Parte 1','Parte 2','Total'],['Interna','S/ 90','S/ 40','S/ 130'],['Externa','S/ 115','S/ 20','S/ 135']])
        pie='Se compara el mismo catálogo con revisión'
    elif n==13:
        barras(d,'Días de atención en periodos de 30 jornadas',[('Periodo 1',24),('Periodo 2',28)],'días',30)
        pie='El mercado atendió cuatro días adicionales'
    elif n==14:
        barras(d,'Ventas de un puesto ficticio de Gamarra',[('Previstas',3000),('Efectivas',2500)],'S/')
        pie='Hay S/ 500 de diferencia con la previsión'
    elif n==15:
        reparto(d,'Arroz en cáscara · participación en octubre de 2026',[('Tres departamentos',60.2),('Resto del Perú',39.8)],'%')
        pie='INEI · el total nacional fue de 176 325 toneladas'
    elif n==16:
        barras(d,'INEI · empresas de julio a setiembre de 2026',[('Altas',90628),('Bajas',51815),('Saldo',38813)])
        pie='El saldo compara movimientos del trimestre'
    elif n==17:
        cuadro(d,[['Base','Periodo','Variación'],['Octubre 2026','Un mes','1,08 %'],['Diciembre 2025','Del año','6,01 %'],['Noviembre 2025','Doce meses','6,27 %']])
        pie='IPC de Lima Metropolitana · noviembre de 2026'
    elif n==18:
        barras(d,'Costo de la misma canasta con S/ 18 disponibles',[('Antes',17),('Ahora',19)],'S/',18)
        pie='Antes sobraba S/ 1. Ahora falta S/ 1'
    elif n==19:
        reparto(d,'Puno · agosto de 2026, en millones de soles',[('Moneda nacional',2822),('Moneda extranjera',644)])
        pie='BCRPData · 3466 millones de soles en total'
    elif n==20:
        pasos(d,[('Depósito','S/ 500','Debe la entidad'),('Préstamo','S/ 300','Recibe el taller'),('Pago a capital','S/ 90','Debe S/ 210')])
        pie='Los dos contratos generan obligaciones distintas'
    else:
        pie=segunda_parte(d,n)
    d.cap(pie,tinta)
    return d.out()

def segunda_parte(d,n):
    if n==21:
        cuadro(d,[['Mes','Zapatos','Libros','Aporte'],['1','S/ 25','S/ 5','S/ 30'],['2','S/ 25','S/ 5','S/ 30'],['3','S/ 0','S/ 30','S/ 30'],['Total','S/ 50','S/ 40','S/ 90']])
        return 'Los zapatos se pagan al cierre del mes 2'
    if n==22:
        barras(d,'Reservas del hogar y pago del día 8',[('Disponibles hoy',70),('Pago necesario',105),('Total reservado',160)],'S/')
        return 'Faltan S/ 35 hasta que se liberen los S/ 90'
    if n==23:
        barras(d,'Aporte adicional acumulado en el taller',[('Mes 2',120),('Mes 4',240),('Mes 6',360)],'S/',360)
        return 'Se recuperan S/ 60 al mes si se cumplen las ventas'
    if n==24:
        reparto(d,'Valor de los recursos usados al asistir al curso',[('Pasajes pagados',18),('Ingreso descartado',40)],'S/')
        return 'Solo S/ 18 salen de la caja para asistir'
    if n==25:
        cuadro(d,[['Cajas','Ingreso','Costo','Resultado'],['8','S/ 120','S/ 180','−S/ 60'],['12','S/ 180','S/ 180','S/ 0'],['16','S/ 240','S/ 180','+S/ 60']])
        return 'El resultado depende de cuántas cajas se vendan'
    if n==26:
        cuadro(d,[['Plan','Cuotas','Adicional','Pago total'],['A','6 × S/ 56','S/ 0','S/ 336'],['B','8 × S/ 44','S/ 8','S/ 360']])
        return 'Por S/ 300 de capital se pagan S/ 36 o S/ 60 más'
    if n==27:
        reparto(d,'Ejemplo · S/ 130 000 de un titular en una entidad',[('Cubierto por el FSD',125100),('Exceso',4900)],'S/')
        return 'Límite de diciembre de 2026 a febrero de 2027'
    if n==28:
        rotulo(d,360,48,'Simulación · ocho de diez talleres venden más',617,tinta,23)
        for i in range(10):
            d.box(58+i*61,73,54,55,verde if i<8 else '#e3e7f2',8)
            rotulo(d,85+i*61,108,i+1,42,blanco if i<8 else tinta,20)
        rotulo(d,360,165,'Ventas mensuales de uno de esos ocho talleres',612,tinta,22)
        rotulo(d,205,214,'S/ 1000',148,azul,28)
        d.arrow(292,205,383,205,gris,3)
        rotulo(d,478,214,'S/ 1050',152,verde,28)
        return 'El 80 % vende más · un taller vende 5 % más'
    return tercera_parte(d,n)

def tercera_parte(d,n):
    if n==29:
        reparto(d,'Finalidad de las siete llamadas simuladas',[('Solo entregas',2),('Venta directa',3),('Ambos fines',2)])
        return 'Cinco de las siete incluyen ofertas comerciales'
    if n==30:
        barras(d,'Precios para la misma mochila',[('Referencia',120),('Semana pasada',80),('Promoción',72),('Otra tienda hoy',69)],'S/')
        return 'Respecto de S/ 80, pagar S/ 72 supone 10 % menos'
    if n==31:
        cuadro(d,[['Artículo','Precio','Rebaja','Por pagar'],['Estuche','S/ 20','50 %','S/ 10'],['Libro','S/ 60','10 %','S/ 54'],['Regla','S/ 20','0 %','S/ 20'],['Total','S/ 100','16 %','S/ 84']])
        return 'El descuento máximo solo se aplica al estuche'
    if n==32:
        cuadro(d,[['Plan','Datos','Cuota','¿Cubre 6 GB?'],['A','8 GB','S/ 24','Sí'],['B','15 GB','S/ 30','Sí'],['C','4 GB','S/ 16','No']])
        return 'La menor cuota entre A y B es S/ 24'
    if n==33:
        barras(d,'Compromiso y valor del vale en la simulación',[('Seis cuotas',90),('Vale máximo',40),('Gasto adicional',50)],'S/')
        return 'Al dar al vale todo su valor, aún se pagan S/ 50 más'
    if n==34:
        cuadro(d,[['Alternativa','Desembolso','Uso','Al mes'],['Reparar','S/ 72','12 meses','S/ 6'],['Comprar','S/ 180','30 meses','S/ 6'],['Reparar','S/ 72','8 meses','S/ 9']])
        return 'Cambiar la duración modifica el costo mensual'
    if n==35:
        reparto(d,'Verificación de un requisito para doce puestos',[('Acreditado',7),('Incumplido',2),('Por revisar',3)])
        return 'En tres puestos falta completar la verificación'
    if n==36:
        pasos(d,[('Pedidos','18','Tres anulados'),('Ventas','15','Una por pedido'),('Comprobantes','13','Dos por ubicar')])
        return 'Hay dos ventas con documentos por verificar'
    if n==37:
        barras(d,'Empleo a través del MTPE · agosto a diciembre de 2026',[('Ica',15662),('Lima Metropolitana',12317),('Piura',5602),('Áncash',5576),('Demás zonas',9208)])
        return '48 365 colocaciones informadas el 23 de diciembre'
    if n==38:
        pasos(d,[('Pedido','12','Cuadernos'),('Entrega','9','Cuadernos'),('Faltante','3','Motiva reclamo')])
        return 'La queja aborda el trato en la atención'
    if n==39:
        reparto(d,'Total que saldría si se aceptara el segundo pedido',[('Ya se entregó',60),('Nuevo pedido',45)],'S/')
        return 'La SMV advierte que no pide esos pagos'
    if n==40:
        reparto(d,'Debate escolar simulado · 25 participantes',[('En contra',16),('A favor',6),('Piden información',3)])
        return 'La votación describe opiniones sobre la propuesta'
    raise ValueError('Código de figura económica no reconocido')
