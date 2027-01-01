"""Comparaciones de caja e inventario de los ejemplos de feria de segundo."""
from figures import SVG,A,B,white,ink,blue,mint,violet,gray

def caja8(figura):
    _,modo,*partes=figura.split()
    partes=[t.replace('_',' ')for t in partes]
    pie=partes.pop()
    s=SVG(1 if modo in ('caja','lote') else 0)
    s.box(21,17,678,232,white,20)
    if modo=='barras':
        nombre,unidad,*partes=partes
        datos=[(x,float(y.replace(',','.')),y)for x,y in zip(partes[::2],partes[1::2])]
        mayor=max(i[1]for i in datos)
        assert len(datos)in(2,3)and mayor>0
        s.text(360,55,nombre+' · '+unidad,27,ink,w=625)
        for i,(rotulo,n,rotulo_n)in enumerate(datos):
            y=74+(i+.5)*163/len(datos)
            s.text(208,y+9,rotulo,26,ink,w=164,align='end')
            s.box(224,y-18,311,36,B[i],7)
            if n:s.box(224,y-18,311*n/mayor,36,A[i],7)
            s.text(555,y+9,rotulo_n,27,A[i],w=120,align='start')
    elif modo=='caja':
        assert len(partes)==6
        for i,(rotulo,valor)in enumerate(zip(partes[::2],partes[1::2])):
            y=65+i*69
            s.box(48,y-28,622,56,B[i],13)
            s.dot(77,y,10,A[i])
            s.text(107,y+10,rotulo,26,ink,w=314,align='start')
            s.text(642,y+10,valor,28,A[i],w=214,align='end')
    elif modo=='lote':
        n,v=map(int,partes[:2])
        a,b=partes[2:]
        assert 0<=v<=n<=50
        cols=min(n,10)
        filas=(n+cols-1)//cols
        largo=min(40,180/filas)
        ancho=min(39,396/cols)
        for i in range(n):
            x=48+(i%cols)*ancho
            y=134+(i//cols-filas/2)*largo
            s.box(x,y,ancho-4,largo-5,blue if i<v else violet,6)
            if i<v:s.path(f'M{x+6} {y+largo*.46}l6 6 13 -13',l=white,lw=3)
        for j,(etiqueta,cantidad)in enumerate([(a,v),(b,n-v)]):
            y=71+j*86
            tono=blue if j==0 else violet
            s.dot(477,y-8,10,tono)
            s.text(501,y,etiqueta,24,ink,align='start',w=160)
            s.text(501,y+40,cantidad,36,tono,align='start')
    elif modo=='etapas':
        assert len(partes)==6
        for i,(paso,dato)in enumerate(zip(partes[::2],partes[1::2])):
            x=142+218*i
            s.box(x-90,53,180,157,B[i],20)
            s.text(x,105,paso,25,ink,w=160)
            s.text(x,166,dato,32,A[i],w=160)
            if i!=2:s.arrow(x+94,132,x+121,132,gray,4)
    else:raise ValueError(figura)
    s.cap(pie)
    return s.out()
