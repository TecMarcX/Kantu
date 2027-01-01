"""Modelos para los problemas de cantidad del tercer grado de secundaria."""
from fractions import Fraction
from figures import SVG,A,B,blue,gray,ink,white,red,mint,violet
from cantidad_secundaria_dos import cantidad8,numero,dec,literal

def millares(n):
    return f'{int(n):,}'.replace(',',' ')

def cantidad9(fig):
    _,tipo,*v=fig.split()
    clases='millones periodo ciencia balanza tasas itf tiempo reparto marcas mezcla'.split()
    if tipo not in clases:return cantidad8(fig)
    s=SVG(clases.index(tipo)%5)
    pie=literal(v.pop())
    def letra(x,y,t,c=ink,tam=23,w=250):
        s.text(x,y,literal(t),tam,c,w=w)
    def caja(x,y,w,h,c=white):
        s.box(x,y,w,h,c,12)
    if tipo=='millones':
        cifras,activa=v
        assert cifras.isdigit() and 0<int(cifras)<10**9
        cifras=cifras.zfill(9)
        activa=int(activa)
        for j,grupo in enumerate(['Millones','Millares','Unidades']):
            x=24+226*j
            caja(x,20,218,42,A[j])
            letra(x+109,49,grupo,white,22,191)
        for i,d in enumerate(cifras):
            x=24+226*(i//3)+74*(i%3)
            exponente=8-i
            color=A[i//3]
            caja(x,72,70,100,color if exponente==activa else white)
            letra(x+28,105,'10',white if exponente==activa else color,23,36)
            letra(x+51,93,exponente,white if exponente==activa else color,17,23)
            letra(x+35,156,d,white if exponente==activa else ink,37,55)
        d=int(cifras[8-activa])
        letra(360,228,f'{d} × {millares(10**activa)} = {millares(d*10**activa)}',A[(8-activa)//3],29,634)
    elif tipo=='periodo':
        entero,antes,bloque=v
        if antes=='x':antes=''
        assert bloque.isdigit() and entero.isdigit() and (not antes or antes.isdigit())
        n=3 if len(bloque)<4 else 2
        cifras=entero+','+antes+bloque*n
        m=len(entero)+1
        a=m+len(antes)
        ancho=min(58,604/(len(cifras)+1))
        izquierda=360-ancho*(len(cifras)+1)/2
        for i,d in enumerate(cifras+'…'):
            c=gray if i<m else mint if i<a else blue if ((i-a)//len(bloque))%2==0 else violet
            x=izquierda+i*ancho
            caja(x,48,ancho-3,86)
            letra(x+(ancho-3)/2,105,d,c,37,ancho-7)
        for i in range(n):
            x=izquierda+(a+len(bloque)*i)*ancho
            s.line(x,36,x+len(bloque)*ancho-4,36,blue if i%2==0 else violet,5)
        if antes:
            s.line(izquierda+m*ancho,146,izquierda+a*ancho-4,146,mint,5)
        letra(182,190,'Antes del período',mint,22,290)
        letra(182,231,antes or 'Sin cifras',ink,30,300)
        letra(531,190,'Bloque repetido',blue,22,293)
        letra(531,231,bloque,ink,30,299)
    elif tipo=='ciencia':
        factor,potencia=v
        p=int(potencia)
        valor=numero(factor)*10**p
        assert 1<=numero(factor)<10 and p>=1 and valor.denominator==1
        for i,(a,b) in enumerate([('Coeficiente',factor),('Potencia',millares(10**p)),('Cantidad',millares(valor))]):
            x=21+i*232
            caja(x,27,214,125)
            letra(x+107,67,a,A[i],22,190)
            letra(x+107,118,b,ink,27,194)
        s.text(315,221,f'{factor} × 10',33,blue,True,270,align='end')
        s.text(316,200,p,21,blue,True,41,align='start')
        s.text(373,220,'= '+millares(valor),28,ink,True,312,align='start')
    elif tipo=='balanza':
        total,tara,unidad=v
        t=numero(total)
        e=numero(tara)
        assert t>e>=0
        for i,(n,titulo)in enumerate([(t,'Masa bruta'),(e,'Tara'),(t-e,'Masa neta')]):
            x=36+i*224
            if i<2:
                s.path(f'M{x+31} 31 l9 69 h119 l9 -69 Z',white,A[i],4)
            if i!=1:
                for j in range(3):
                    s.dot(x+65+j*34,77,16,A[2])
                    if j<2:s.dot(x+82+j*34,48,16,A[2])
            s.box(x+8,104,182,14,ink,4)
            caja(x+17,119,164,58)
            letra(x+99,156,dec(n)+' '+unidad,ink,28,152)
            letra(x+99,218,titulo,A[i],24,198)
    elif tipo=='tasas':
        capital,ganancia,plazo,unidad,*intermedio=v
        k,i,p=numero(capital),numero(ganancia),int(plazo)
        assert k>0 and i>0 and 1<=p<=48
        limite=k+i*p
        medio = int(intermedio[0]) if intermedio else max(1,p//2)
        assert 1<=medio<=p
        for j,r in enumerate([0,medio,p]):
            if p==1 and j==1:continue
            y=31+j*68
            letra(92,y+26,unidad+' '+str(r),ink,21,143)
            l=363*float(k/limite)
            extra=363*float((i*r)/limite)
            s.box(172,y,l,38,blue,3)
            if extra:s.box(172+l,y,extra,38,mint,2)
            saldo=k+i*r
            importe=millares(saldo) if saldo.denominator==1 else dec(saldo)
            letra(616,y+26,'S/ '+importe,ink,22,147)
        letra(220,242,'Capital',blue,21)
        letra(462,242,'Interés acumulado',mint,21)
    elif tipo=='itf':
        monto=int(v[0])
        assert len(v)==1 and 0<monto<10**8
        bruto=f'{monto//20000},{(monto%20000)*5:05d}'
        resultado=f'{monto//20000},{(monto%20000)//1000*5:02d}'
        for i,(a,b)in enumerate([('Operación afecta','S/ '+millares(monto)),('Sin ajuste','S/ '+bruto),('Con ajuste','S/ '+resultado)]):
            x=22+i*232
            caja(x,23,210,114)
            letra(x+105,62,a,A[i],21,185)
            letra(x+105,106,b,ink,28,188)
        for i in range(10):
            x=107+i*51
            c=blue if i<5 else mint
            s.box(x,163,46,43,c,8)
            letra(x+23,193,i,white,22,42)
        letra(234,240,'Centésima a 0',blue,20,235)
        letra(489,240,'Centésima a 5',mint,20,235)
    elif tipo=='tiempo':
        inicio,mitad,fin=map(int,v)
        assert inicio<mitad<fin
        def hora(t):
            a,b=divmod(t,1440)
            return f'{b//60:02d}:{b%60:02d}'+(' (+1 día)'if a else '')
        a,b,c=89,89+542*(mitad-inicio)/(fin-inicio),631
        s.line(a,131,b,131,blue,7)
        s.line(b,131,c,131,mint,7)
        for i,(x,n)in enumerate([(a,inicio),(b,mitad),(c,fin)]):
            s.dot(x,131,12,A[i],white,2)
            letra(x,203 if i==1 else 68,hora(n),A[i],23,160)
            s.line(x,150 if i==1 else 86,x,173 if i==1 else 113,A[i],3)
        letra(358,242,str(fin-inicio)+' minutos en total',ink,22,495)
    elif tipo=='reparto':
        titulo,a,b,c=v
        a,b,c=map(int,(a,b,c))
        total=a+b+c
        assert min(a,b,c)>0
        letra(360,57,titulo,ink,27,610)
        x=48
        for j,n in enumerate((a,b,c)):
            ancho=624*n/total
            s.box(x,87,ancho-2,70,A[j],4)
            letra(x+ancho/2,131,n,white,25,ancho-6)
            x+=ancho
        letra(360,222,f'{a} + {b} + {c} = {total}',ink,32,615)
    elif tipo=='mezcla':
        parte,antes,despues=map(int,v)
        assert 0<parte<antes<despues<=30
        ancho=470/despues
        for fila,n in enumerate((antes,despues)):
            y=51+fila*107
            letra(107,y+43,('Antes','Después')[fila],ink,23,143)
            for i in range(n):
                caja_x=197+i*ancho
                s.box(caja_x,y,ancho-2.6,66,blue if i<parte else mint,4)
            letra(197+n*ancho/2,y-10,f'{parte}/{n}',ink,20,161)
        letra(233,255,'Quinua',blue,20)
        letra(522,255,'Kiwicha',mint,20)
    elif tipo=='marcas':
        a,b,p,x,unidad=v
        a,b,x=map(numero,(a,b,x))
        p=int(p)
        assert a<=x<=b and 1<=p<=26 and a<b
        s.line(70,142,650,142,ink,5)
        for i in range(p+1):
            px=70+i*580/p
            s.line(px,124,px,161,ink,3)
            if not i or i==p or p<=5:
                letra(px,199,dec(a+(b-a)*i/p),ink,22,115)
        px=70+580*float((x-a)/(b-a))
        s.dot(px,142,11,blue,white,2)
        s.arrow(px,80,px,120,blue,4)
        letra(max(109,min(611,px)),56,dec(x)+' '+unidad,blue,26,196)
        letra(360,238,f'{p} intervalos iguales',mint,22,445)
    s.cap(pie)
    return s.out()
