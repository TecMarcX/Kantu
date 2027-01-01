"""Representaciones de raíces, intervalos, tasas y magnitudes para cuarto de secundaria."""
from math import sqrt, floor
from decimal import Decimal
from fractions import Fraction
from figures import SVG,A,B,blue,mint,violet,ink,gray,white,red
from cantidad_secundaria_dos import numero,dec,literal
from cantidad_secundaria_tres import cantidad9,millares

def cantidad10(fig):
    _,tipo,*v=fig.split()
    nuevos='radical interior intervalo cientifica recorrido rapidez capital renta pagos descompone'.split()
    if tipo not in nuevos:return cantidad9(fig)
    s=SVG(nuevos.index(tipo)%5)
    pie=literal(v.pop())
    def poner(x,y,t,c=ink,tam=23,w=240):
        s.text(x,y,literal(t),tam,c,w=w)
    def rotulo(x,y,w,h,arriba,abajo,i=0):
        s.box(x,y,w,h,white,15)
        poner(x+w/2,y+h*.33,arriba,A[i],22,w-24)
        poner(x+w/2,y+h*.76,abajo,ink,30,w-18)
    def formato(n):
        return millares(n) if n.denominator==1 else dec(n)
    def dinero(n):
        centimos=floor(100*n+Fraction(1,2))
        return 'S/ '+millares(centimos//100)+','+str(centimos%100).zfill(2)
    def punto(x,y,letra,color=blue):
        assert letra in 'ca'
        s.dot(x,y,10,color if letra=='c' else white,color,4)
    if tipo=='radical':
        a,b,centro,etiqueta,nota1,nota2=v
        x1,x2=numero(a),numero(b)
        r=sqrt(numero(centro))
        assert x1<r<x2
        s.box(23,16,674,227,white,15)
        s.line(90,126,630,126,ink,3)
        for t in range(11):
            x=90+t*54
            s.line(x,119,x,135,gray,2)
        for x,t,n in [(90,a,nota1),(630,b,nota2)]:
            poner(x,177,dec(numero(t)),blue,25,122)
            poner(144 if x==90 else 576,223,n,gray,21,226)
        x=90+540*float((r-x1)/(x2-x1))
        s.dot(x,126,9,red,white,2)
        s.arrow(x,79,x,105,red,3)
        poner(max(155,min(565,x)),61,etiqueta,red,26,254)
    elif tipo=='interior':
        a,b,u,t1,t2,t3=v
        izq,der,p=map(numero,[a,b,u])
        assert izq<p<der
        medio=100+520*float((p-izq)/(der-izq))
        s.box(20,20,680,222,white,16)
        s.line(68,130,654,130,gray,3)
        s.line(100,130,620,130,blue,6)
        for x,t in [(100,t1),(620,t3)]:
            punto(x,130,'a')
            poner(x,183,t,blue,26,144)
        punto(medio,130,'c',red)
        poner(max(154,min(566,medio)),65,t2,red,26,243)
        s.line(medio,79,medio,110,red,3)
        poner(360,225,t1+' < '+t2+' < '+t3,ink,23,610)
    elif tipo=='intervalo':
        minimo,maximo=map(numero,v[:2]);filas=v[2:]
        assert len(filas)in (4,8,12)
        s.box(18,14,684,237,white,17)
        marcas=set()
        def posicion(n):return 209+448*float((n-minimo)/(maximo-minimo))
        for i,k in enumerate(range(0,len(filas),4)):
            titulo,a,b,estado=filas[k:k+4]
            x1,x2=map(numero,(a,b))
            assert minimo<=x1<x2<=maximo
            marcas.update([x1,x2])
            y=112+(i-(len(filas)/4-1)/2)*61
            poner(97,y+7,titulo,A[i],21,138)
            s.line(194,y,676,y,B[i],3)
            s.line(posicion(x1),y,posicion(x2),y,A[i],6)
            for x,e in zip((x1,x2),estado,strict=True):punto(posicion(x),y,e,A[i])
        for x in sorted(marcas):
            pos=posicion(x)
            s.line(pos,196,pos,201,gray,2)
            poner(pos,228,dec(x),ink,22,78)
    elif tipo=='cientifica':
        factor,expo=v
        c=numero(factor);n=int(expo)
        assert 1<=c<10 and -12<=n<=12
        texto=f'{Decimal(c.numerator)/Decimal(c.denominator)*10**Decimal(n):.15f}'.rstrip('0').rstrip('.').replace('.',',')
        assert numero(texto)==c*Fraction(10)**n,(fig,texto)
        rotulo(21,20,213,117,'Coeficiente',factor)
        rotulo(252,20,217,117,'Exponente',n,1)
        rotulo(487,20,211,117,'Valor',texto,2)
        s.box(23,150,674,96,white,15)
        s.text(291,213,factor+' × 10',33,blue,w=244,align='end')
        s.text(293,191,literal(n),22,blue,w=50,align='start')
        s.text(349,211,'= '+texto,29,ink,w=318,align='start')
    elif tipo=='descompone':
        total,factor,resto,izq,der,resultado=v
        s.line(360,58,183,117,gray,3)
        s.line(360,58,537,117,gray,3)
        for x,y,t,color in [(360,51,total,ink),(183,122,factor,blue),(537,122,resto,mint)]:
            s.box(x-104,y-29,208,58,color,15)
            poner(x,y+10,t,white,29,185)
        for x,t,c in [(183,izq,blue),(537,der,mint)]:
            poner(x,199,t,c,26,290)
        poner(360,247,resultado,violet,25,599)
    elif tipo=='recorrido':
        extremo1,nombre,extremo2,d1,d2,t1,t2,unidad=v
        a,b=numero(d1),numero(d2)
        assert a>0 and b>0
        x=83+554*float(a/(a+b))
        s.box(20,18,680,230,white,17)
        s.line(83,130,x,130,blue,7)
        s.line(x,130,637,130,mint,7)
        for u,t,c in [(83,extremo1,blue),(x,nombre,violet),(637,extremo2,mint)]:
            s.dot(u,130,11,c,white,3)
            poner(u,174,t,c,22,130)
        for u,w,t,d,c in [(83,x,t1,d1,blue),(x,637,t2,d2,mint)]:
            poner((u+w)/2,63,d+' '+unidad,c,25,w-u-10)
            poner((u+w)/2,101,t,gray,20,w-u-8)
        poner(360,227,'Trayecto total   '+dec(a+b)+' '+unidad,ink,24,549)
    elif tipo=='rapidez':
        ini,fin,tiempo,medida=v
        a,b,t=map(numero,(ini,fin,tiempo))
        assert 0<=min(a,b) and max(a,b)>0 and t>0
        s.box(19,19,682,226,white,15)
        s.line(117,202,656,202,gray,2)
        s.line(117,202,117,39,gray,2)
        p=lambda valor:202-117*float(valor/max(a,b))
        s.line(117,p(a),605,p(b),blue,5)
        for j,k in enumerate([a,b]):
            x=117+488*j
            s.dot(x,p(k),10,A[j],white,2)
            poner(x,p(k)-18,dec(k)+' '+medida,A[j],23,160)
        poner(117,231,'0_s',gray,20,106)
        poner(605,231,tiempo+'_s',gray,20,121)
        poner(364,49,'Velocidad_y_tiempo',ink,22,287)
    elif tipo=='capital':
        base,tasa,plazo,unidad=v
        capital,porciento=numero(base),numero(tasa);n=int(plazo)
        assert capital>0 and 0<porciento<100 and 2<=n<=36
        multiplicador=1+porciento/100
        final=capital*multiplicador**n
        s.box(18,14,684,238,white,16)
        for i,periodo in enumerate([0,1,n]):
            y=56+65*i
            poner(102,y+8,unidad+' '+str(periodo),ink,22,145)
            monto=capital*multiplicador**periodo
            w=310*float(capital/final)
            s.box(191,y-17,w,34,blue,4)
            dif=310*float((monto-capital)/final)
            if dif:s.box(191+w,y-17,max(dif,1),34,mint,1)
            poner(601,y+8,dinero(monto),ink,23,172)
        poner(210,235,'Capital',blue,20)
        poner(460,235,'Interés_capitalizado',mint,20)
    elif tipo=='renta':
        neta,uit=v
        base,unidad=map(numero,(neta,uit))
        assert 0<base and unidad>0
        filas=[]
        for limite,tasa in zip((5,20,35,45,None),(8,14,17,20,30),strict=True):
            parte=base if limite is None else min(base,limite*unidad)-sum(d[0]for d in filas)
            if limite is None:parte-=45*unidad
            if parte<=0:break
            filas.append((parte,tasa))
        assert sum(x[0]for x in filas)==base
        s.box(18,14,684,238,white,15)
        for x,t in [(112,'Tramo'),(301,'Base_parcial'),(487,'Tasa'),(608,'Aporte')]:
            poner(x,45,t,gray,21,162)
        for i,(parte,tasa)in enumerate(filas):
            y=153+(i-(len(filas)-1)/2)*37
            poner(111,y,i+1,A[i],22)
            poner(302,y,dinero(parte),ink,21,212)
            poner(483,y,str(tasa)+' %',A[i],21,110)
            poner(610,y,dinero(parte*tasa/100),ink,21,146)
    elif tipo=='pagos':
        assert len(v)%3==0 and 1<len(v)//3<=5
        s.box(18,14,684,238,white,15)
        for x,t in [(133,'Momento'),(360,'Operación'),(581,'Saldo')]:
            poner(x,49,t,gray,22,206)
        for i in range(len(v)//3):
            y=153+(i-(len(v)//3-1)/2)*37
            for a,t,c in zip((133,360,581),v[3*i:3*i+3],(ink,A[i],ink),strict=True):poner(a,y,t,c,21,208)
    else:raise ValueError(fig)
    s.cap(pie)
    for i,nodo in enumerate(s.it):
        if nodo.startswith('<text') and any(c in nodo for c in '⁰⁴⁵⁶⁷⁸⁹⁻⁺ⁿ√∛∞∪∩≤≥⁻¹²³'):
            s.it[i]=nodo.replace('Helvetica, Arial, sans-serif','DejaVu Sans, Arial, sans-serif')
    return s.out()
