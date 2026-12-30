"""Formularios imprimibles y explicaciones propias, sin reproducir cuadernillos ajenos."""
from manos1 import *
import manos1 as m
from pathlib import Path
only='DejaVuLegible'
pdfmetrics.registerFont(ReportFont(only,'/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
def compact(s):
    return s.replace('−','−').replace('\u00a0',' ')
def footer():
    finish(f'Admisión   /   {name}    /   Guía independiente')
def cover_sheet():
    newpage('Hoja para marcar',cover=True)
    text(L,46,'KANTU  /  PERÚ',12.1,HEAD,JADE)
    rt(R,46,'PRÁCTICA    /    '+name.upper(),11,HEAVY,CORAL)
    text(L,94,'Hoja para marcar',34,HEAD,INK)
    text(L,127,'Usa el cuadernillo original de Pronabec. Pinta una opción en cada fila.',15.9,BOLD,INK,limit=BW)
    text(L,150,'Las primeras 30 preguntas son de Matemática. Del 31 al 60, de Lectura.',14,NORMAL,DARK)
    for col in range(3):
        x=L+col*177
        box(x,174,165,29,SAND,r=7)
        ct(x+82.5,193,'Preguntas '+str(1+20*col)+' a '+str(20+20*col),12.8,HEAVY,CORAL)
        for j in range(20):
            n=20*col+j+1
            y=221+j*23.8
            if j%2==0:box(x,y-11.5,165,23,LIGHT,r=5)
            rt(x+28,y+4,str(n),12,HEAVY,DARK)
            for k,c in enumerate('ABCD'):
                q=x+53+k*30
                circ(q,y,8.25,WHITE,MID,.8)
                ct(q,y+3.7,c,9.8,BOLD,MID)
    text(L,717,'Hora de inicio',12,HEAVY,JADE);blank(L+92,718,86)
    text(L+211,717,'Hora de fin',12,HEAVY,JADE);blank(L+288,718,86)
    rt(R,717,'Aciertos      / 60',12,HEAVY,JADE)
    text(L,749,'Explicaciones originales de Kantu basadas en las claves publicadas.',12,BOLD,DARK)
    t='Ver examen de '+name+' en la web de Pronabec'
    text(L,772,t,12.4,HEAVY,BLUE);line(L,774,L+labelwidth(t,12.4,HEAVY),774,BLUE,.6)
    m.c.linkURL(ref['url'],(L,H-776,R,H-754),relative=0,thickness=0)
    footer()
def solution_page(batch,start):
    part='Matemática' if start<=30 else 'Lectura'
    fg,bg=(CORAL,PEACH) if start<=30 else (JADE,MINT)
    newpage(f'Preguntas {start} a {start+2}',part,fg,bg,'Comprueba primero tu razonamiento y después la letra que marcaste.')
    for j,(n,char,title,desc) in enumerate(batch):
        y=151+j*209
        box(L,y,45,35,bg,r=9)
        ct(L+22.5,y+23,n,16,HEAVY,fg)
        text(L+56,y+23,title,16.7,HEAVY,INK,limit=BW-154,minimum=12.5)
        box(R-82,y,82,35,fg,r=8)
        ct(R-41,y+23,'Clave '+char,14,HEAVY,WHITE)
        safe=compact(desc)
        font=NORMAL if all(ord(c) in pdfmetrics.getFont(NORMAL).face.charWidths for c in safe) else only
        if font==only:
            for c in safe:assert ord(c) in pdfmetrics.getFont(font).face.charWidths,(n,c)
        for size,leading in [(15.6,21),(15,20.4),(14.35,19.6),(13.6,18.5),(12.8,17),(12,16.2)]:
            try:
                low=para(L,y+61,safe,BW,size,leading,font,INK,1+int(133/leading))
                break
            except AssertionError:pass
        else:raise ValueError((n,desc))
        assert low<=y+196
        if j<2:separator(y+202)
    footer()
def closing():
    newpage('Mi segunda vuelta','Repaso',BLUE,SKY,'Elige dos preguntas que te costaron. Pueden ser aciertos con dudas.')
    for j,s in enumerate(['Matemática','Lectura']):
        y=157+236*j
        badge(L,y,s,SKY,BLUE,13)
        text(L+145,y+18,'Pregunta',13,HEAVY,INK)
        blank(L+211,y+19,55)
        text(L+300,y+18,'Nuevo intento',13,HEAVY,INK)
        blank(L+399,y+19,110)
        text(L,y+60,('¿Qué dato, unidad o paso cambió tu resultado?' if not j else '¿Qué palabras del texto cambian tu interpretación?'),15.2,BOLD,INK)
        for k in range(2):blank(L,y+89+28*k,BW)
        text(L,y+152,('¿Cómo comprobarías el resultado por otro camino?' if not j else '¿Por qué se descarta otra alternativa que parecía posible?'),15,BOLD,INK)
        for k in range(2):blank(L,y+178+28*k,BW)
    box(L,631,BW,126,LILAC,r=12)
    text(L+16,659,'Para practicar con un asistente de IA',15,HEAVY,VIOLET)
    para(L+16,685,'«Voy a contarte en qué me equivoqué. Espera mi explicación y luego crea otro ejercicio del mismo tipo, con datos nuevos y cuatro alternativas. Primero dame una pista si la pido. Cuando responda, comprueba mi procedimiento y explícame una forma de verificar el resultado».',BW-32,13.6,18,NORMAL,INK,4)
    text(L,781,'Evita compartir datos personales. Verifica lo que diga el asistente.',12.4,BOLD,DARK)
    footer()
def build(f):
    global name,ref
    book=f['doc'][4:]
    path=ROOT/'content/peru/claves'/(book+'.txt')
    if not path.exists():return
    keys=[s.split('|') for s in path.read_text().splitlines() if s.strip()]
    if len(keys)!=60:return
    assert ''.join(row[1] for row in keys)==f['key']
    assert [int(k[0])for k in keys]==list(range(1,61))
    name=f['name']
    ref=next(d for d in json.load(open(ROOT/'content/peru/obras/oceano.json')) if d['id']==f['doc'])
    ident='sol'+book
    title='Solucionario de Kantu · '+name
    out=ASSETS/'cuadernos'/(ident+'.pdf')
    newdoc(out,title);m.c.setSubject('Admisión · Beca 18')
    cover_sheet()
    for n in range(0,60,3):solution_page(keys[n:n+3],n+1)
    closing()
    enddoc(out,ident,title,'Hoja de respuestas y 60 explicaciones propias de Matemática y Lectura. Incluye una hoja para volver a intentar los ejercicios más difíciles. Abre el examen de Pronabec desde el enlace de la primera página.',1,'Beca 18','A')
if __name__=='__main__':
    for d in json.load(open(ROOT/'content/peru/planillas.json')):build(d)
