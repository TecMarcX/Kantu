"""Tablas y gráficos de datos para Kantu. Cada clase define las cifras del caso."""
from figures import SVG, blue, gold, gray, ink, mint, red, violet, white, B, A

def _table(s, headers, rows, values, caption):
    widths = [210] + [450 / len(headers)] * len(headers)
    x = [30]
    for w in widths:
        x.append(x[-1] + w)
    h = 233 / (1 + len(rows))
    s.box(30, 14, 660, 233, white, 15)
    s.box(30, 14, 660, h, ink, 13)
    for j in range(1, len(widths)):
        s.line(x[j], 14 + h, x[j], 245, '#c2d8e7', 2)
    for i, row in enumerate([['Grupo'] + headers] + [[label] + vals for label, vals in zip(rows, values)]):
        y = 14 + h * i
        if i > 1:
            s.line(41, y, 679, y, '#c2d8e7', 2)
        for j, v in enumerate(row):
            col = white if i == 0 else (A[(i-1)%4] if j == 0 else (red if v == '?' else ink))
            s.text(x[j] + widths[j]/2, y + h/2 + 8, v, 25, col, True, widths[j]-14)
    s.cap(caption)

def _bars(s, step, values, labels, legend):
    n = len(legend)
    assert n in (1,2) and len(values)==3*n and min(values)>=0 and step>0
    lim = max(1,(max(values)+step-1)//step)
    assert lim<=8
    s.box(15,11,690,240,white,16)
    low,top=212,(74 if n==2 else 43)
    dy=(low-top)/lim
    if n==2:
        for j,lbl in enumerate(legend):
            px=169+j*248
            s.box(px,21,20,20,A[j],3)
            s.text(px+32,39,lbl,22,ink,True,200,'start')
    for k in range(lim+1):
        y=low-k*dy
        s.line(98,y,675,y,'#c2d8e7',1.6)
        s.text(84,y+6,k*step,min(21,dy*.94),gray,True,60,'end')
    for i,title in enumerate(labels):
        x=197+i*190
        bw = 50 if n == 2 else 83
        for j in range(n):
            amount=values[i*n+j]
            y=low-dy*amount/step
            cx=x+((j-.5)*60 if n==2 else 0)
            if amount:
                s.box(cx-bw/2,y,bw,low-y,A[j if n==2 else i],0)
            s.text(cx,y-6,amount,19,ink,True,bw-2)
        s.text(x,240,title,22,ink,True,182)
    s.line(98,low,675,low,ink,2.3)
    s.line(98,top,98,low,ink,2.3)
    s.cap(('Barras dobles' if n==2 else legend[0])+'  ·  Escala de '+str(step)+' en '+str(step))

def _balance(s,values):
    assert len(values) in (3,4) and 1<=max(values)<=10 and min(values)>=0 and sum(values)%len(values)==0
    avg=sum(values)//len(values)
    dx=500/len(values)
    dy=min(37,169/max(values))
    s.box(19,12,682,235,white,17)
    for i,v in enumerate(values):
        x=52+(i+.5)*dx
        for j in range(v):
            s.box(x-37,214-(j+1)*dy+2,74,dy-3,A[i%3],3)
        s.text(x,214-v*dy-5,v,21,ink)
        s.text(x,239,chr(65+i),21,ink)
    level=214-avg*dy
    s.elem('line',x1=43,x2=557,y1=level,y2=level,stroke=red,stroke_width=3.5,stroke_dasharray='8 5')
    s.line(42,214,555,214,gray,2)
    s.box(570,75,111,89,B[3],17)
    s.text(625,107,'Media',23,ink)
    s.text(625,148,avg,38,red)
    s.cap(f'{sum(values)} unidades entre {len(values)} grupos  =  {avg} por grupo')

def datos4(fig):
    """data4 tabla|cruce|barra|doble|media seguido de datos, separados por espacios."""
    _,mode,*a = fig.replace('_','\xa0').split(' ')
    a=[p.replace('\xa0',' ') for p in a]
    s=SVG(0)
    if mode=='tabla':
        assert len(a)==11
        _table(s,a[6:8],a[8:11],[a[0:2],a[2:4],a[4:6]],'Busca el cruce de una fila con una columna')
    elif mode=='cruce':
        assert len(a)==5
        _table(s,a[:2],a[2:],[[row+' + '+col for col in a[:2]] for row in a[2:]],'Tres opciones y dos posibilidades por opción')
    elif mode in ('barra','doble'):
        n=6 if mode=='doble' else 3
        assert len(a)==(12 if mode=='doble' else 8)
        _bars(s,int(a[0]),list(map(int,a[1:n+1])),a[n+1:n+4],a[n+4:])
    elif mode=='media':
        _balance(s,list(map(int,a)))
    else:raise ValueError(fig)
    return s.out()
