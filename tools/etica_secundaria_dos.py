"""Datos y decisiones de los casos de ética escolar de segundo de secundaria."""
from figures import SVG, A, B, blue, mint, gold, violet, red, ink, gray, white, drawicon
from decisiones_secundaria_uno import etica7

def etica8(figura):
    _,tipo,*datos=figura.split()
    if tipo in ('balanza','voces','camino','opciones'):
        return etica7(figura)
    datos=[t.replace('_',' ') for t in datos]
    pie=datos.pop()
    s=SVG(0 if tipo in ('reloj','goteo','muestra') else 1)
    s.box(20,15,680,232,white,18)
    if tipo=='puntos':
        x,y=datos[:2]
        a,b,c,d=map(int,datos[2:])
        for i,t in enumerate((x,y)):
            s.dot(116+333*i,52,11,A[i])
            s.text(262+315*i,60,t,26,A[i],w=235)
        for j,(base,extra) in enumerate(((a,b),(c,d))):
            centro=111+81*j
            s.text(68,centro+10,'AB'[j],30,ink)
            for i in range(10):
                iz=110+47*i
                tono=blue if i<base else mint if i<base+extra else B[0]
                s.box(iz,centro-22,42,44,tono,7)
            s.text(634,centro+10,f'{base+extra}/10',29,ink,w=99)
    elif tipo=='cuentas':
        total,*pagos=map(int,datos)
        s.text(178,56,f'Recibido  S/ {total}',29,blue,w=260)
        s.text(531,56,f'Saldo  S/ {total-sum(pagos)}',29,mint,w=260)
        s.box(55,85,610,38,B[1],7)
        x=55
        for i,monto in enumerate(pagos):
            ancho=610*monto/total
            s.box(x,85,ancho,38,[blue,violet,A[4]][i],4)
            x+=ancho
        s.box(x,85,665-x,38,mint,4)
        for i,(pago,t) in enumerate(zip(pagos,['Papel','Pasajes','Impresiones'])):
            x=150+i*210
            tono=[blue,violet,A[4]][i]
            s.text(x,168,t,26,tono,w=187)
            s.text(x,210,'S/ '+str(pago),31,ink)
    elif tipo=='cupos':
        total,listos,_=map(int,datos)
        tipo_caso={8:('Vacantes','Prioridad','Por sortear'),4:('Turnos','Confirmados','Pendientes'),12:('Minutos','Usados','Por recuperar')}
        unidad,primero,otro=tipo_caso[total]
        s.text(360,59,unidad+' en total  ·  '+str(total),31,ink)
        for i in range(total):
            x=55+610/total*(i+.5)
            tono=blue if i<listos else violet
            s.box(x-610/total*.455,84,610/total*.91,61,tono,9)
            s.text(x,125,i+1,28,white,w=610/total*.78)
        for i,(t,n) in enumerate(((primero,listos),(otro,total-listos))):
            tono=blue if not i else violet
            s.box(55+i*315,170,295,55,tono,14)
            s.text(202+i*315,206,f'{t}  ·  {n}',26,white,w=271)
    elif tipo=='reloj':
        minutos=[int(t.split(':')[1])for t in datos]
        s.line(90,131,628,131,ink,6)
        for i,(hora,nombre,v) in enumerate(zip(datos,('Apertura','Cierre','Primer bus'),minutos)):
            x=90+538*v/30
            s.dot(x,131,14,A[i])
            s.text(x,99,hora,28,ink)
            s.text(x+([18,-4,-13][i]),185,nombre,25,A[i],w=147)
        s.box(445,30,190,39,B[3],10)
        s.text(540,58,f'{minutos[2]-minutos[1]} min tarde',24,ink,w=166)
    elif tipo=='muestra':
        valores=list(map(int,datos))
        s.text(173,53,'Espera en minutos',26,ink,w=253)
        for i,v in enumerate(valores):
            x=102+i*164
            s.box(x,197-10*v,54,10*v,A[i],6)
            s.text(x+27,184-10*v,v,26,A[i])
            s.text(x+27,228,'Equipo '+'ABCD'[i],23,gray,w=141)
        s.line(49,197,671,197,gray,3)
    elif tipo in ('encuesta','reuniones'):
        valores=list(map(int,datos))
        etiquetas=['A favor','En contra','En blanco'] if tipo=='encuesta' else ['Usada','Sin uso','Sin ofrecer']
        s.text(360,57,('Formularios' if tipo=='encuesta' else 'Reuniones')+'  ·  '+str(sum(valores)),31)
        x=54
        for i,v in enumerate(valores):
            ancho=612*v/sum(valores)
            s.box(x,86,ancho-4,62,A[i],9)
            s.text(x+ancho/2,128,v,33,white)
            x+=ancho
            ix=142+i*216
            s.dot(ix-85,194,11,A[i])
            s.text(ix+19,204,etiquetas[i],26,A[i],w=164)
    elif tipo=='goteo':
        ritmo,horas,meta=map(int,datos)
        for i in range(horas):
            x=103+103*i
            s.text(x,54,f'{i+1} h',26,ink)
            s.path(f'M{x} 67 q-27 36 -27 49 a27 27 0 1 0 54 0 q0 -13 -27 -49 Z',blue)
            s.text(x,124,ritmo,25,white)
            s.text(x,183,f'{ritmo*(i+1)} L',25,blue)
        s.text(360,228,f'Meta de ahorro  ·  {meta} litros',25,mint)
    elif tipo=='reparto':
        valores=list(map(int,datos))
        for i,t in enumerate(('Sede fija','Alternancia')):
            y=60+111*i
            s.text(130,y+25,t,25,ink,w=171)
            for j in range(2):
                v=valores[2*i+j]
                x=264
                yy=y+j*42
                s.text(230,yy+8,'AB'[j],24,A[j])
                s.box(x,yy-14,v*3.25,29,A[j],6)
                s.text(x+v*3.25+44,yy+9,v,25,A[j])
    elif tipo=='origen':
        s.box(40,36,236,92,B[0],21)
        s.text(158,91,datos[0],27,blue,w=208)
        for i in (0,1):
            cy=58+i*62
            s.arrow(281,80,377,cy,blue,4)
            s.box(393,cy-25,268,50,B[i],15)
            s.text(527,cy+9,'Compañero '+str(i+1),26,A[i],w=240)
        s.box(40,168,621,55,B[2],15)
        s.text(350,205,datos[2],27,violet,w=600)
    else:raise ValueError(figura)
    s.cap(pie)
    return s.out()
