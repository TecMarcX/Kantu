"""Cuaderno original Kantu Perú. Preparar con .venv/bin/python tools/talleres/manos1.py."""
from pathlib import Path
from math import pi, sin, cos, atan2, degrees, hypot
from contextlib import contextmanager
from io import BytesIO
import json
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont as ReportFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.ttLib import TTFont
ROOT = Path(__file__).resolve().parents[2]
ASSETS = ROOT / 'out/assets'
CONTENT = ROOT / 'content/peru/talleres'
FONTS = ROOT / 'web/fonts'
W,H = A4
L, R, CX = 36, W-36, W/2
BW = R-L
INK, JADE, CORAL, VIOLET, BLUE = '#183844','#07685C','#B1442C','#65489E','#215F97'
DARK, MID, BORDER, WHITE = '#3D5E69','#538088','#97B7BA','#FFFFFF'
SUN, GOLD, PEACH, ROSE, LEAF, MOSS = '#FFC54C','#DB8B16','#FFE8D6','#F48367','#72CC98','#277E68'
MINT, SKY, LIGHT, SAND, LILAC = '#E1F6EF','#E9F4FB','#F5FAF9','#FFF3DA','#F2ECFB'
LAGO, TURQ, ORANGE, PURPLE = '#73BADF','#38BFAE','#F09943','#A899E5'
NORMAL,BOLD,HEAVY,HEAD='NRegular','NBold','NBlack','Jakarta'
def fonts():
    for name,fn,w in [(NORMAL,'nunito',560),(BOLD,'nunito',800),(HEAVY,'nunito',950),(HEAD,'plusjakartasans',800)]:
        if name in pdfmetrics.getRegisteredFontNames():
            continue
        f=TTFont(FONTS/(fn+'.ttf'))
        instantiateVariableFont(f,{'wght':w},inplace=True)
        for rec in f['name'].names:
            if rec.nameID in (1,4,6):rec.string=('Kantu'+name).encode(rec.getEncoding())
        mem=BytesIO(); f.save(mem); mem.seek(0)
        pdfmetrics.registerFont(ReportFont(name,mem))
fonts()
COLORS={}
def color(code):
    if code not in COLORS: COLORS[code]=HexColor(code)
    return COLORS[code]
def pen(fill=None,stroke=None,lw=1):
    if fill: c.setFillColor(color(fill))
    if stroke:
        c.setStrokeColor(color(stroke)); c.setLineWidth(lw)
    return dict(fill=int(bool(fill)),stroke=int(bool(stroke)))
def box(x,y,w,h,fill=None,stroke=None,lw=1,r=0):
    style=pen(fill,stroke,lw)
    if r: c.roundRect(x,y,w,h,min(r,w/2,h/2),**style)
    else: c.rect(x,y,w,h,**style)
def circ(x,y,r,fill=None,stroke=None,lw=1):
    c.circle(x,y,r,**pen(fill,stroke,lw))
def oval(x,y,rx,ry,fill=None,stroke=None,lw=1):
    c.ellipse(x-rx,y-ry,x+rx,y+ry,**pen(fill,stroke,lw))
def line(x1,y1,x2,y2,stroke=INK,lw=1.5,dash=()):
    pen(None,stroke,lw)
    if dash: c.setDash(dash)
    c.line(x1,y1,x2,y2)
    if dash: c.setDash()
def poly(points,fill=None,stroke=None,lw=1.3,close=True):
    p=c.beginPath();p.moveTo(*points[0])
    for pt in points[1:]:
        if len(pt)==6:p.curveTo(*pt)
        else:p.lineTo(*pt)
    if close:p.close()
    c.drawPath(p,**pen(fill,stroke,lw))
def curve(pts,stroke=INK,lw=1.4):
    poly(pts,None,stroke,lw,False)
def arrow(x1,y1,x2,y2,stroke=INK,lw=2.8,tip=6):
    line(x1,y1,x2,y2,stroke,lw)
    a=atan2(y2-y1,x2-x1)
    for t in (-.72,.72):
        line(x2-tip*cos(a+t),y2-tip*sin(a+t),x2,y2,stroke,lw)
def labelwidth(s,size=16,font=NORMAL):
    return pdfmetrics.stringWidth(str(s),font,size)
def text(x,y,s,size=16,font=NORMAL,col=INK,align='l',limit=None,minimum=None):
    s=str(s)
    if limit:
        req=labelwidth(s,size,font)
        if req>limit:
            new=size*limit/req
            assert new>=(minimum or size*.88), (current,s,size,new)
            size=new
    for ch in s:
        assert ord(ch) in pdfmetrics.getFont(font).face.charWidths,(s,ch,font)
    c.saveState();c.translate(x,y);c.scale(1,-1);c.setFont(font,size);c.setFillColor(color(col))
    {'l':c.drawString,'c':c.drawCentredString,'r':c.drawRightString}[align](0,0,s)
    c.restoreState()
def ct(x,y,s,size=16,font=BOLD,col=INK,limit=None):
    text(x,y,s,size,font,col,'c',limit)
def rt(x,y,s,size=16,font=BOLD,col=INK,limit=None):
    text(x,y,s,size,font,col,'r',limit)
def para(x,baseline,msg,width,size=16,leading=21,font=NORMAL,col=INK,max_lines=10):
    lines=[]
    for sentence in msg.split('\n'):
        t=''
        for w in sentence.split(' '):
            p=(t+' '+w).strip()
            if t and labelwidth(p,size,font)>width:
                lines.append(t);t=w
            else:t=p
        lines.append(t)
    assert len(lines)<=max_lines,(current,msg,len(lines))
    for i,t in enumerate(lines):
        text(x,baseline+i*leading,t,size,font,col,limit=width)
    return baseline+(len(lines)-1)*leading
@contextmanager
def local(x,y,s=1,angle=0):
    c.saveState(); c.translate(x,y);c.scale(s,s)
    if angle:c.rotate(angle)
    try: yield
    finally: c.restoreState()
def dashed(x,y,w,h,stroke=DARK,lw=1.3,r=0):
    c.setDash([4,4]);box(x,y,w,h,None,stroke,lw,r);c.setDash()
def answer(x,y,w=48,h=41):
    box(x,y,w,h,WHITE,MID,1.45,7)
def blank(x,y,w):
    line(x,y,x+w,y,MID,1.35)
def separator(y):
    line(L,y,R,y,BORDER,.85,() if current in [13,14,15] else (2,4))
def heading(y,num,s,lim=None):
    circ(L+13,y-6,13,accent);ct(L+13,y-.5,num,15,HEAVY,WHITE)
    text(L+36,y,s,17.5,BOLD,INK,limit=lim or BW-36)
def badge(x,y,s,bg=MINT,fg=JADE,size=12):
    w=labelwidth(s,size,HEAVY)+23
    box(x,y,w,24,bg,r=12)
    ct(x+w/2,y+16.5,s,size,HEAVY,fg)
    return w
def hint(y,s,tag='Pista'):
    box(L,y,BW,43,shade,r=11);w=labelwidth(tag,14,HEAVY)
    text(L+13,y+27,tag,14,HEAVY,accent)
    text(L+24+w,y+27,s,14,NORMAL,INK,limit=BW-w-36)
def diamond(x,y,s=1,fg=CORAL,bg=SUN):
    with local(x,y,s):
        poly([(0,-9),(9,0),(0,9),(-9,0)],fg)
        poly([(0,-4),(4,0),(0,4),(-4,0)],bg)
def stitch(x,y,n=8,s=1):
    with local(x,y,s):
        for i in range(n):
            a,b=[(JADE,TURQ),(CORAL,SUN),(VIOLET,LILAC),(GOLD,WHITE)][i%4]
            diamond(i*20,y=0,s=1,fg=a,bg=b)
def bright_sun(x,y,r=20):
    with local(x,y,r/20):
        for i in range(12):
            a=2*pi*i/12
            line(24*cos(a),24*sin(a),29*cos(a),29*sin(a),GOLD,2.6)
        circ(0,0,19,SUN,GOLD,1.4)
        for i in (-7,7):oval(i,-1,1.6,2.2,INK)
        curve([(-4,5),(-2,9,2,9,4,5)],INK,1.7)
def mascot(x,y,s=1,flip=False,scarf=TURQ,motif=1):
    """Killa, una alpaca con manta tejida. Extensión aprox. 126 por 146 puntos."""
    with local(x,y,s):
        if flip:c.scale(-1,1)
        fleece='#FFF7E9';br=INK
        # Patas y pezuñas.
        for i,t in [(-32,49),(27,49),(-19,56),(41,56)]:
            box(i-5,26,10,t-17,'#F1C7A3' if t==49 else fleece,br,2,5)
            box(i-5,t,10,9,br,r=4)
        # Cola corta y cuerpo lanudo.
        poly([(-46,6),(-65,-15,-73,12,-51,17)],fleece,br,2)
        poly([(-48,5),(-50,-7,-40,-14,-31,-12),(-22,-22,-8,-17,-4,-12),
              (7,-17,20,-17,24,-10),(25,-23),(24,-52),(50,-53),(52,5),
              (62,13,54,26,51,26),(55,38,45,45,36,43),
              (34,53,16,51,13,46),(6,52,-7,50,-11,45),(-22,50,-35,46,-36,40),
              (-53,42,-59,31,-54,24),(-65,18,-58,7,-48,5)],fleece,br,2.15)
        # Manta con ribete y motivo de rombos.
        for i in range(6):
            line(-37+10*i,21,-37+10*i,27,br,1.8)
            circ(-37+10*i,27,2.5,CORAL if i%2 else JADE)
        box(-42,-12,60,35,scarf,br,2,6)
        box(-41,-5,58,21,JADE)
        for i in range(3):diamond(-31+19*i,5.5,.88,SUN if i%2 else PEACH,CORAL)
        # Orejas, mechón rizado, cara.
        for i,sg in [(23,-1),(49,1)]:
            with local(i,-62,1,sg*17):
                oval(0,-8,6.7,16,fleece,br,2.1);oval(0,-8,3,10,'#F7A38B')
        poly([(16,-51),(11,-63,17,-72,25,-69),(29,-79,41,-76,43,-71),
              (51,-76,60,-65,55,-58),(62,-43,58,-29,45,-27),
              (37,-23,23,-25,18,-34),(13,-38,13,-47,16,-51)],fleece,br,2.15)
        for i in [22,52]:
            oval(i,-46,2.6,3.7,INK);circ(i+.7,-47.6,.7,WHITE)
            oval(i-1,-39.8,4,2.4,'#FBAB94')
        oval(37,-39,10,8,'#F2D1AB')
        poly([(33,-42),(41,-42),(37,-38)],INK,INK,1.2)
        curve([(30,-37),(31,-34,35,-34,37,-38),(39,-34,43,-34,44,-37)],br,1.5)
        curve([(24,-60),(28,-57,31,-58,33,-62),(36,-58,41,-58,44,-62)],'#B78962',1.4)
        # Bufanda.
        box(22,-26,33,9,CORAL,br,1.7,4)
        poly([(43,-17),(50,-19),(55,-4),(46,-1)],SUN,br,1.6)
        if motif==2:diamond(-12,6,1,WHITE,JADE)
def flower(x,y,s=1,shade=SUN):
    with local(x,y,s):
        line(0,-1,0,15,JADE,2)
        poly([(0,11),(1,2,11,4,12,4),(10,11,4,12,0,11)],LEAF,JADE,1)
        for i in range(5):
            a=i*2*pi/5-pi/2
            circ(8*cos(a),-6+8*sin(a),6.2,shade,INK,1.2)
        circ(0,-6,5.3,PEACH,INK,1.2)
def pot(x,y,s=1):
    with local(x,y,s):
        poly([(-15,-8),(15,-8),(10,13),(-10,13)],'#FFBC91',INK,1.5)
        box(-18,-12,36,7,ROSE,INK,1.5,2)
        diamond(0,4,.65,JADE,WHITE)
def fruit(x,y,s=1,kind=0):
    with local(x,y,s):
        if kind==0: # Mandarina
            line(0,-5,2,-14,JADE,2)
            poly([(0,-9),(2,-17,10,-14,11,-14),(10,-9,6,-6,0,-9)],LEAF,JADE,1.1)
            oval(0,1,12,10.7,SUN,INK,1.35)
            curve([(-8,0),(-8,-3,-6,-5,-4,-5)],WHITE,1.75)
            circ(6,5,1,ORANGE);circ(8,2,.8,ORANGE)
        elif kind==1: # Manzana
            line(0,-5,3,-14,INK,2)
            poly([(1,-9),(-5,-17,-8,-13,-10,-13),(-8,-8,-5,-7,1,-9)],LEAF,JADE,1.1)
            poly([(0,-8),(-13,-15,-17,-1,-8,10),(-4,14,-1,11,0,11),(5,15,10,9,11,5),(15,-5,10,-14,0,-8)],ROSE,INK,1.4)
            curve([(-8,1),(-9,-2,-7,-5,-5,-5)],WHITE,1.7)
        elif kind==2: # Pera
            line(0,-6,-1,-14,INK,1.6)
            poly([(0,-9),(2,-17,10,-14,11,-14),(10,-9,6,-6,0,-9)],LEAF,JADE,1.1)
            poly([(-5,-6),(-4,-12,4,-13,5,-6),(7,0,13,1,10,8),(7,14,-7,14,-10,8),(-13,2,-7,0,-5,-6)],LEAF,INK,1.35)
            curve([(-6,6),(-8,3,-5,1,-4,0)],WHITE,1.75)
def basket(x,y,s=1):
    with local(x,y,s):
        curve([(-25,0),(-23,-30,23,-30,25,0)],INK,2.4)
        poly([(-33,-2),(33,-2),(25,22),(-25,22)],'#F5C98B',INK,1.7)
        for i in range(-2,3):line(i*11,0,i*9,20,GOLD,1.6)
        line(-28,10,28,10,GOLD,1.6)
        box(-35,-5,70,8,ORANGE,INK,1.5,3)
def shape(x,y,kind='circle',s=1,col=None,outline=INK):
    with local(x,y,s):
        if kind=='circle':circ(0,0,14,col or SUN,outline,1.6)
        if kind=='square':box(-13,-13,26,26,col or TURQ,outline,1.6)
        if kind=='tri':poly([(-16,13),(0,-15),(16,13)],col or ROSE,outline,1.6)
        if kind=='diamond':poly([(-15,0),(0,-15),(15,0),(0,15)],col or PURPLE,outline,1.6)
        if kind=='leaf':poly([(-11,11),(-14,-4,-7,-13,13,-13),(13,7,6,14,-11,11)],col or LEAF,outline,1.5);line(-11,11,6,-6,outline,1.45)
def coin(x,y,n,s=1):
    with local(x,y,s):
        circ(0,0,20,{1:'#E1EFF4',2:SAND,5:PEACH}[n],INK,1.5)
        circ(0,0,16,None,MID if n==1 else GOLD,1)
        ct(0,5,'S/ '+str(n),13,HEAVY,INK)
def scissors(x,y,s=1):
    with local(x,y,s):
        for v in (-1,1):
            circ(-8,5*v,3.25,WHITE,INK,1.5)
            line(-5,4*v,11,-5*v,INK,1.6)
        circ(1,0,1.5,WHITE,INK,1.3)
def pathnum(x,y,v,r=19,fill=MINT,stroke=JADE):
    if v==None:answer(x-r,y-r,2*r,2*r)
    else:
        circ(x,y,r,fill,stroke,1.15)
        ct(x,y+6.5,v,19,HEAVY,INK)
def formula(mid,cy,parts,size=26,gap=11,blankw=42,blankh=38):
    ww=[blankw if p==None else labelwidth(str(p),size,HEAVY) for p in parts]
    x=mid-(sum(ww)+gap*(len(parts)-1))/2
    for p,w in zip(parts,ww):
        if p==None:answer(x,cy-blankh/2,w,blankh)
        else:text(x,cy+size*.34,p,size,HEAVY,INK if p not in ('+','−','=') else accent)
        x+=w+gap
def strip(x,y,unit=38,n=10,h=38):
    box(x,y,unit*n,h,SAND,INK,1.25)
    for i in range(1,n):line(x+unit*i,y,x+unit*i,y+h,INK,1)
    for i in range(n):diamond(x+unit*(i+.5),y+h/2,.83,JADE if i%2==0 else CORAL,WHITE)
def frame(x,y,count=0,size=39,marks=None):
    marks=marks or {}
    for i in range(10):
        row,col=divmod(i,5); xx=x+size*col;yy=y+size*row
        if i<count:
            if marks.get(i)=='cross':
                circ(xx+size/2,yy+size/2,size*.34,PEACH,CORAL,1.4)
                line(xx+7,yy+7,xx+size-7,yy+size-7,INK,1.8)
            elif marks.get(i)=='ring':
                circ(xx+size/2,yy+size/2,size*.32,WHITE,CORAL,2)
            else:
                circ(xx+size/2,yy+size/2,size*.33,LEAF if i<5 else TURQ,JADE,1.4)
    for i in range(1,5):line(x+i*size,y,x+i*size,y+size*2,MID,1.05)
    line(x,y+size,x+size*5,y+size,MID,1)
    box(x,y,size*5,size*2,None,INK,1.7)
def star(x,y,s=1,fill=SUN):
    pts=[(x+(11 if i%2==0 else 5.7)*s*cos(i*pi/5-pi/2),y+(11 if i%2==0 else 5.7)*s*sin(i*pi/5-pi/2)) for i in range(10)]
    poly(pts,fill,INK,1.2)
def home(x,y,s=1):
    with local(x,y,s):
        box(-14,-3,28,18,SAND,INK,1.5)
        poly([(-18,-3),(0,-17),(18,-3)],ROSE,INK,1.6)
        box(-4,4,8,11,TURQ,INK,1.2)
        box(-11,1,5,5,SKY,INK,1.1)
def tree(x,y,s=1):
    with local(x,y,s):
        box(-3,-3,6,20,ORANGE,INK,1.4)
        poly([(-10,5),(-21,4,-16,-8,-10,-9),(-10,-22,9,-21,10,-9),(20,-6,19,6,8,6),(6,11,-5,11,-10,5)],LEAF,INK,1.5)
        line(0,-5,0,11,JADE,1.7);line(-7,-3,0,3,JADE,1.5);line(0,1,6,-5,JADE,1.5)
def book(x,y,s=1):
    with local(x,y,s):
        for sign in (-1,1):
            poly([(0,-9),(sign*7,-14,sign*12,-13,sign*17,-10),(sign*17,12),(sign*10,10,sign*6,10,0,14)],SKY,INK,1.5)
            for j in (-4,1,6):line(sign*4,j,sign*12,j-1,BLUE,1.15)
def bus(x,y,s=1):
    with local(x,y,s):
        box(-19,-12,38,22,SUN,INK,1.6,6)
        box(-15,-8,11,10,SKY,INK,1.2,2);box(0,-8,14,10,SKY,INK,1.2,2)
        for i in (-10,10):circ(i,10,5,INK);circ(i,10,2,WHITE)
def ball(x,y,s=1):
    with local(x,y,s):
        circ(0,0,15,SKY,INK,1.5)
        poly([(-13,-7),(-6,-5,6,7,10,11),(16,6,16,-6,9,-12),(-1,-10,-11,-7,-13,-7)],TURQ,INK,1.2)
        curve([(-13,7),(-10,-6,-2,-13,9,-12)],INK,1.3)
        curve([(-7,13),(-1,3,-3,-6,-9,-12)],INK,1.3)
def cube(x,y,s=1):
    with local(x,y,s):
        box(-15,-7,21,21,SAND,INK,1.5)
        poly([(-15,-7),(-6,-15),(15,-15),(6,-7)],SUN,INK,1.4)
        poly([(6,-7),(15,-15),(15,6),(6,14)],ORANGE,INK,1.4)
def cylinder(x,y,s=1):
    with local(x,y,s):
        poly([(-12,-11),(-12,11),(-10,18,10,18,12,11),(12,-11)],'#F6BBAC',INK,1.5)
        oval(0,-11,12,5,PEACH,INK,1.5)
        line(-11,7,11,7,CORAL,1.3)
def glass(x,y,s=1):
    with local(x,y,s):
        poly([(-10,-12),(10,-12),(7,12),(-7,12)],WHITE,INK,1.3)
        poly([(-8,-6),(8,-6),(6,10),(-6,10)],LAGO)
def bottle(x,y,s=1):
    with local(x,y,s):
        poly([(-6,-25),(-6,-11),(-14,0,-13,1,-13,5),(-13,23),(-13,31,13,31,13,23),(13,5),(13,1,14,0,6,-11),(6,-25)],SKY,INK,1.7)
        box(-8,-29,16,7,JADE,INK,1.4,2);box(-12,4,24,14,TURQ)
def jug(x,y,s=1):
    with local(x,y,s):
        curve([(13,-14),(39,-23,38,13,16,11)],INK,5);curve([(13,-14),(39,-23,38,13,16,11)],LAGO,2)
        poly([(-27,-23),(-15,-10),(-27,27,-18,27,0,27),(21,27,26,22,15,-12),(18,-23)],SKY,INK,1.6)
        poly([(-14,-4),(-19,15,-25,25,0,25),(19,25,22,22,15,-4)],LAGO)
def clock(x,y,hour=None,r=55):
    with local(x,y,r/55):
        circ(0,0,55,SKY,INK,2);circ(0,0,50,WHITE,MID,1)
        for i in range(1,13):
            a=i*pi/6
            ct(40*sin(a),-40*cos(a)+4.3,i,12.7,HEAVY)
        if hour:
            a=hour*pi/6
            arrow(0,0,22*sin(a),-22*cos(a),INK,4,5)
            arrow(0,0,0,-30,CORAL,2.7,5)
        circ(0,0,3.4,INK)
def pencil(x,y,w,h=30):
    poly([(x,y-h/2),(x+w-32,y-h/2),(x+w,y),(x+w-32,y+h/2),(x,y+h/2)],SAND,INK,1.5)
    box(x,y-h/2,w-32,h,SUN,INK,1.5)
    box(x,y-h/2,20,h,ROSE,INK,1.5)
    box(x+20,y-h/2,10,h,SKY,INK,1.3)
    box(x+30,y-h*.2,w-62,h*.4,ORANGE)
    poly([(x+w-10,y-4.5),(x+w,y),(x+w-10,y+4.5)],INK)
def sliced_bar(x,y,w,h,sl=5):
    box(x,y,w,h,LIGHT,MID,1.1,r=3)
    for z in range(1,sl):line(x+z*w/sl,y,x+z*w/sl,y+h,MID,1.1)
def newdoc(out,title):
    global c,current,toc,accent,shade
    current=0;toc=[];accent=JADE;shade=MINT
    out.parent.mkdir(parents=True,exist_ok=True)
    c=Canvas(str(out),pagesize=A4,pageCompression=1,invariant=1)
    c.setTitle(title);c.setAuthor('Kantu Perú');c.setSubject('Primaria · Cuaderno de actividades')
    c.setCreator('Kantu Perú')
def newpage(title,area='',fg=JADE,bg=MINT,subtitle='',cover=False):
    global current,accent,shade
    current+=1;toc.append([1,title,current]);accent,shade=fg,bg
    c.bookmarkPage('p'+str(current));c.addOutlineEntry(title,'p'+str(current),0)
    c.saveState();c.translate(0,H);c.scale(1,-1);c.setLineCap(1);c.setLineJoin(1)
    if cover:return
    text(L,45,'KANTU  /  PERÚ',11.4,HEAD,JADE)
    w=labelwidth(area.upper(),11,HEAVY)+26
    box(R-w,27,w,24,bg,r=10)
    ct(R-w/2,43,area.upper(),11,HEAVY,fg)
    stitch(CX-39,39,6,.75)
    text(L,89,title,30,HEAD,INK,limit=BW)
    if subtitle:text(L,119,subtitle,15.9,NORMAL,DARK,limit=BW)
def finish(grade='Matemática    /    1.º de primaria'):
    line(L,793,R,793,BORDER,.85)
    text(L,811,grade,10.7,BOLD,DARK)
    rt(R-34,811,'Kantu Perú',10.7,BOLD,DARK)
    circ(R-12,807,11,accent);ct(R-12,811,current,11.2,HEAVY,WHITE)
    c.restoreState();c.showPage()
def enddoc(out,key,title,intro,grade=1,subject='Matemática',zone='C'):
    c.save()
    assert out.stat().st_size>15000
    CONTENT.mkdir(parents=True,exist_ok=True)
    obj=dict(id=key,title=title,zone=zone,path='cuadernos/'+key+'.pdf',intro=intro,pages=current,toc=toc,grade=grade,subject=subject)
    index=CONTENT/(key+'.json')
    index.with_suffix('.new').write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    index.with_suffix('.new').replace(index)
    print(out.relative_to(ROOT),current,'páginas,',out.stat().st_size,'bytes')

def cover():
    newpage('Vamos a jugar con Killa',cover=True)
    text(L,49,'KANTU  /  PERÚ',12.6,HEAD,JADE)
    rt(R,49,'1.º DE PRIMARIA',12.6,HEAD,JADE)
    line(L,64,R,64,BORDER,1)
    text(L,122,'Matemática',47,HEAD,INK)
    text(L,178,'con las manos',47,HEAD,JADE)
    bright_sun(490,130,34)
    text(L,215,'Cuenta, recorta y juega con Killa, la alpaca.',18.2,BOLD,DARK,limit=BW)
    # Escena de valle, nevados y andenes.
    box(L,239,BW,243,SKY,r=19)
    c.saveState(); clip=c.beginPath();clip.roundRect(L,239,BW,243,19);c.clipPath(clip,stroke=0)
    for x,y,s in [(83,284,.84),(327,274,.62),(515,299,.65)]:
        with local(x,y,s):
            for px,py,rr in [(-17,0,9),(-5,-5,16),(12,0,11)]:circ(px,py,rr,WHITE)
            box(-23,-1,43,10,WHITE)
    for x,y,s,fill in [(60,313,.75,'#77B1C2'),(173,257,1.07,'#74A2B6'),(292,290,.93,'#8CB8C7'),(510,284,.86,'#7AA8BC')]:
        with local(x,y,s):
            poly([(-125,147),(-14,11),(-3,-2,3,-2,14,11),(125,147)],fill)
            poly([(-42,45),(-14,11),(-3,-2,3,-2,14,11),(42,45),(26,38),(11,57),(-4,40),(-18,51),(-23,36)],WHITE)
    poly([(30,345),(151,343,238,366,335,404),(536,428),(598,493),(20,493)],'#CDE698')
    poly([(30,366),(157,361,239,388,336,419),(565,455),(580,493),(20,493)],'#8CC990')
    poly([(30,386),(147,379,236,406,334,437),(584,493),(20,493)],'#52A982')
    poly([(582,330),(449,341,324,373,225,429),(96,490),(584,490)],'#B7DFB6')
    poly([(582,363),(434,366,356,395,250,451),(103,490),(584,490)],'#7ECC9C')
    poly([(10,435),(177,386,377,488,590,407),(600,510),(20,510)],'#F4E9C8')
    oval(412,462,92,10,'#DCCBA1')
    mascot(410,375,1.36,True,CORAL)
    for j in range(3):
        flower(106+j*62,439+(-1)**j*5,1.1+0.12*j,[SUN,ROSE,SUN][j])
    for j in [58,153,267,301,522]:
        y=463-(j%13)
        curve([(j-6,y-8),(j-2,y-7,j,y-4,j,y)],MOSS,2)
        curve([(j+6,y-8),(j+2,y-7,j,y-4,j,y)],MOSS,2)
    c.restoreState()
    text(L,516,'¿Cuántas flores ves? Escríbelo aquí.',17.4,BOLD,INK)
    answer(R-58,491,56,39)
    text(L,570,'Mi nombre',17,HEAVY,JADE)
    blank(142,573,R-142)
    text(L,612,'Antes de empezar',19,HEAD,INK)
    for i,(n,a,b) in enumerate([('1','Prepara','Usa lápiz y colores. Pide a alguien mayor que lea contigo.'),('2','Juega','En las páginas 2 a 12 hay retos. Puedes hacer uno por día.'),('3','Recorta','Imprime a una sola cara. Las piezas están en las páginas 13 a 15.')]):
        yy=645+38*i
        circ(L+11,yy-5,10.5,JADE);ct(L+11,yy-.3,n,12.5,HEAVY,WHITE)
        text(L+31,yy,a,14.1,HEAVY,JADE)
        text(133,yy,b,14.2,NORMAL,INK,limit=R-133,minimum=12.3)
    box(L,738,BW,39,MINT,r=9);scissors(L+21,757,.92)
    text(L+42,762,'Recorta con ayuda de un adulto. Las pistas están en la página 16.',14,BOLD,INK,limit=BW-50)
    finish()

def page02():
    newpage('Una flor para cada maceta','Contamos',JADE,MINT,'Une con una línea. Toca cada dibujo una sola vez al contar.')
    heading(162,1,'Dale una flor a cada maceta. Rodea la que sobra.')
    for j in range(5):flower(92+103*j,213,1.52,[SUN,ROSE,SUN,ROSE,SUN][j])
    for j in range(4):pot(136+108*j,314,1.42)
    separator(356)
    heading(389,2,'¿Cuántas mandarinas hay en cada plato?')
    for j,n in enumerate([0,3,5,8]):
        x=100+j*131.5
        oval(x,470,59,50,LIGHT,MID,1.1);oval(x,470,52,42,WHITE,BORDER,.9)
        for i in range(n):
            if n==3:
                a,b=[(-16,-12),(16,-12),(0,13)][i]
            elif n==5:a,b=[(-23,-15),(3,-15),(26,3),(-14,13),(9,17)][i]
            else:a,b=[(-20,-22),(0,-22),(20,-22),(-30,0),(-10,0),(10,0),(30,0),(0,22)][i]
            fruit(x+a,470+b,.79 if n==8 else .91)
        answer(x-24,532)
    separator(595)
    heading(630,3,'Empieza en la flecha. Rodea la tercera alpaca.')
    arrow(43,702,83,702,JADE,3.5,10)
    for i in range(5):
        mascot(131+95*i,705,.56,True,[TURQ,ROSE,SUN,LAGO,PURPLE][i])
    ct(CX,772,'Señala la primera y la quinta. ¿Cuál está en el medio?',15.3,BOLD,DARK)
    finish()

def page03():
    newpage('Números vecinos','Contamos',JADE,MINT,'Primero ordena las tarjetas del 0 al 10 de la página 14.')
    heading(160,1,'Cuenta del 0 al 10. Completa el camino.')
    for i in range(10):line(59+47.7*i,214,59+47.7*(i+1),214,MID,2.2)
    for i in range(11):pathnum(59+47.7*i,214,None if i in (2,6,9) else i,18.5)
    ct(CX,272,'¿Qué número viene justo antes del 7? ¿Y después?',16,BOLD,DARK)
    separator(294)
    heading(326,2,'Ordena estos números de menor a mayor.')
    for j,n in enumerate((9,3,6)):
        box(50+j*60,356,49,49,SAND,GOLD,1.1,8)
        ct(74.5+j*60,389,n,25,HEAVY)
    arrow(246,380,293,380,JADE,3.2,10)
    for j in range(3):
        answer(321+j*85,356,54,49)
        if j<2:ct(390+j*85,387,'<',23,HEAVY,JADE)
    separator(435)
    heading(468,3,'Compara las filas. Escribe el signo que falta.')
    for j,(symbol,n) in enumerate([('<','menor que'),('=','igual a'),('>','mayor que')]):
        x=L+j*(BW+10)/3;ww=(BW-20)/3
        box(x,490,ww,44,shade,r=10)
        text(x+13,519,symbol,24,HEAVY,accent)
        text(x+43,518,n,15,BOLD,INK)
    for i,(a,b) in enumerate([(4,6),(5,5),(7,3)]):
        y=579+i*76
        for j in range(a):shape(75+j*(25 if i!=1 else 27),y,'circle',.67)
        for j in range(b):shape(378+j*(25 if i!=1 else 34),y,'circle',.67)
        answer(CX-24,y-22,48,44)
        if i<2:line(47,y+37,R-11,y+37,BORDER,.75,(2,4))
    ct(CX,778,'Última fila. ¿Cuántos puntos más hay a la izquierda?',14.7,BOLD,JADE)
    finish()

def page04():
    newpage('Diez y un poco más','Contamos',JADE,MINT,'Cada tablero tiene dos filas de cinco. Llénalo con las fichas de la página 13.')
    heading(158,1,'Diez fichas forman una decena. Cuenta las demás.')
    for j in range(2):frame(59+268*j,187,[10,3][j],42)
    ct(CX,239,'+',27,HEAVY,JADE)
    formula(CX,309,[10,'+',3,'=',13],23,13)
    separator(345)
    heading(379,2,'Pon diez fichas a la izquierda y seis a la derecha.')
    for j in range(2):frame(59+268*j,402,0,42)
    ct(CX,454,'+',27,HEAVY,JADE)
    formula(CX,523,[10,'+',6,'=',None],23,13)
    separator(558)
    heading(593,3,'Hay 19 fichas. Dibuja una más. ¿Cuántas hay ahora?')
    for j in range(2):frame(59+268*j,616,[10,9][j],42)
    ct(CX,668,'+',27,HEAVY,JADE)
    formula(CX,743,[19,'+',1,'=',None],23,12)
    finish()

def page05():
    newpage('Juntos y separados','Juntamos',CORAL,PEACH,'Mueve las fichas de la página 13. También puedes hacer puntitos.')
    heading(159,1,'Completa cada tablero hasta llegar a diez.')
    for j,n in enumerate([6,8]):
        x=61+264*j
        frame(x,189,n,42)
        formula(x+105,314,[6,'+',None,'=',10] if not j else [None,'+',8,'=',10],23,10)
    separator(346)
    heading(381,2,'Reparte siete fichas entre las dos mantas.')
    for j in range(2):
        xx=53+264*j
        box(xx,405,226,101,LIGHT,MID,1.2,7)
        stitch(xx+12,417,13,.836);stitch(xx+12,494,13,.836)
    ct(CX,543,'Pon dos en la primera. Luego intenta otro reparto.',15.8,BOLD,DARK)
    formula(CX,582,[2,'+',None,'=',7],23,12)
    separator(616)
    heading(651,3,'Prueba dos repartos con grupos iguales.')
    line(CX,676,CX,773,BORDER,1.1)
    ct(165,692,'El doble de cuatro',15.8,HEAVY,CORAL)
    ct(165,715,'Cuatro en cada manta.',14.5,NORMAL,INK)
    formula(165,752,[4,'+',4,'=',None],21,9)
    ct(430,692,'La mitad de diez',15.8,HEAVY,CORAL)
    ct(430,715,'Reparte diez por igual.',14.5,NORMAL,INK)
    formula(430,752,[None,'+',None,'=',10],21,9)
    finish()

def arcjump(x1,x2,y,r,stroke=JADE):
    sign=1 if x2>x1 else -1
    curve([(x1,y),(x1+sign*4,y-r,x2-sign*4,y-r,x2,y)],stroke,2.4)
    arrow(x2-sign*4,y-10,x2,y,stroke,2.25,6)
def page06():
    newpage('Saltos que pasan por diez','Sumamos y restamos',CORAL,PEACH,'Sigue cada flecha con el dedo. El 10 es una buena parada.')
    for j,(n,start,d1,d2,end,msg) in enumerate([(1,8,2,3,13,'Killa tiene 8 tunas. Recibe 5 más.'),(2,14,-4,-2,8,'Killa tiene 14 tunas. Regala 6.')]):
        y=161+223*j
        heading(y,n,msg)
        for h in range(8):line(64+h*58,y+94,122+h*58,y+94,MID,2)
        for i in range(7,16):
            x=64+(i-7)*58
            pathnum(x,y+94,i,16.8,SAND if i==10 else LIGHT,GOLD if i==10 else MID)
        p=[64+(q-7)*58 for q in [start,10,end]]
        for k,(a,b) in enumerate(zip(p,p[1:])):
            arcjump(a,b,y+72,43,[CORAL,JADE][k])
            v=[d1,d2][k]
            ct((a+b)*.5,y+32,'+'+str(v) if v>0 else '−'+str(-v),16.5,HEAVY,[CORAL,JADE][k])
        marker='+' if d1>0 else '−'
        formula(168,y+153,[start,marker,abs(d1),'=',10],21,8)
        formula(424,y+153,[10,marker,abs(d2),'=',None],21,8)
        separator(y+187)
    heading(607,3,'Dibuja tus saltos. ¿Qué pasa cuando usas el cero?')
    for h in range(8):line(64+h*58,679,122+h*58,679,MID,1.8)
    for i in range(7,16):pathnum(64+(i-7)*58,679,i,16.8,SAND if i==10 else LIGHT,GOLD if i==10 else MID)
    formula(111,745,[7,'+',5,'=',None],20,7)
    formula(CX,745,[12,'−',0,'=',None],20,7)
    formula(480,745,[12,'+',0,'=',None],20,7)
    finish()

def page07():
    newpage('La feria de Huancayo','Compramos',CORAL,PEACH,'Usa los soles de juego de la página 13. Estos precios son inventados.')
    for j,(fn,name,price) in enumerate([(0,'Mandarina',2),(1,'Manzana',3),(2,'Pera',5)]):
        x=L+j*(BW+12)/3;w=(BW-24)/3
        box(x,146,w,155,[SAND,PEACH,MINT][j],r=13)
        fruit(x+w/2,200,2.68,fn)
        ct(x+w/2,257,name,16.5,BOLD)
        ct(x+w/2,286,'S/ '+str(price),20,HEAVY,CORAL)
    heading(343,1,'Compra una manzana. Dibuja cómo pagarías justo.')
    box(L,364,BW,80,WHITE,MID,1.2,8)
    heading(485,2,'Compra una mandarina y una pera. ¿Cuánto gastas?')
    formula(CX,533,[2,'+',5,'=',None],23,12)
    separator(576)
    heading(611,3,'Pagas esa compra con S/ 10. ¿Qué vuelto te dan?')
    coin(76,670,5,1.05);coin(127,670,5,1.05)
    formula(381,671,[10,'−',None,'=',None],23,11)
    text(L,745,'Comprueba',16,HEAVY,CORAL)
    text(L+111,745,'Gasto más vuelto',15.5,NORMAL,INK)
    formula(433,740,[None,'+',None,'=',10],21,9)
    finish()

def page08():
    newpage('Tejemos patrones','Patrones y equivalencias',VIOLET,LILAC,'Busca la parte que se repite y dila en voz alta.')
    heading(159,1,'Dibuja lo que sigue en cada cinta.')
    for j,seq in enumerate([['circle','tri']*3,['square','square','diamond']*2]):
        y=213+j*73
        box(L,y-31,BW,62,shade,r=6)
        for i in range(8):
            x=73+i*64
            if i<6:shape(x,y,seq[i],1.15)
            else:answer(x-22,y-22,44,44)
    separator(340)
    heading(374,2,'Avanza de dos en dos. Luego retrocede de uno en uno.')
    for j,nums in enumerate([[0,2,4,None,8,None,12],[10,9,8,None,None,5,4]]):
        y=427+j*72
        for i in range(6):arrow(86+77*i,y,113+77*i,y,accent,1.8,6)
        for i,n in enumerate(nums):pathnum(66+77*i,y,n,20,LIGHT,accent)
    separator(545)
    heading(580,3,'Haz que los dos lados pesen igual.')
    text(L,607,'Todos los cubos pesan lo mismo. Dibuja los que faltan.',15.2,NORMAL,DARK)
    # Dos platillos al mismo nivel. La bolsa del dibujo es solo un espacio para completar.
    poly([(CX,655),(CX-22,709),(CX+22,709)],LILAC,INK,1.6)
    line(60,677,R-24,677,INK,3)
    circ(CX,677,6,PURPLE,INK,1.6)
    for i in range(7):cube(79+28*i,664,.76)
    for i in range(3):cube(355+28*i,664,.76)
    dashed(428,640,108,34,accent,1.1,4)
    formula(CX,752,[7,'=',3,'+',None],23,13)
    finish()

def mapstep(x,y,cmd):
    a,b={'R':(1,0),'L':(-1,0),'U':(0,-1),'D':(0,1)}[cmd]
    arrow(x-a*8,y-b*8,x+a*8,y+b*8,BLUE,2.65,7)
def page09():
    newpage('Un paseo por la plaza','Espacio y formas',BLUE,SKY,'Cada flecha avanza una casilla. Empieza en Killa las dos veces.')
    heading(159,1,'¿Adónde llegas? Dibuja las rutas en el plano.')
    xx=L+4;yy=185;u=61
    for row in range(4):
        for col in range(5):
            box(xx+col*u,yy+row*u,u,u,SKY if (row+col)%2 else WHITE,MID,.82)
    for col,row,fn,s in [(0,3,mascot,.33),(2,1,book,1.25),(2,0,tree,1.22),(2,2,home,1.17),(4,0,bus,1.18),(4,3,flower,1.2)]:
        fn(xx+u*(col+.5),yy+u*(row+.5),s)
    for j,(label,cmd) in enumerate([('Ruta A','RRUU'),('Ruta B','UUURRRR')]):
        base=214+j*118
        text(372,base,label,16,HEAVY,BLUE)
        for i,q in enumerate(cmd):mapstep(381+i*26,base+32,q)
        blank(372,base+81,177)
    ct(CX,468,'¿Qué está entre el árbol de arriba y la casa de abajo?',16.5,BOLD,INK)
    separator(494)
    heading(528,2,'Cuenta los lados rectos y las esquinas.')
    for j,kind in enumerate(['tri','square','circle']):
        x=123+174*j
        shape(x,576,kind,1.82)
        text(x-70,638,'Lados',14.4,BOLD,DARK);answer(x+17,611,43,36)
        text(x-70,685,'Esquinas',14.4,BOLD,DARK);answer(x+17,658,43,36)
    box(L,719,BW,57,SKY,r=9)
    text(L+13,742,'Usa las piezas de la página 15.',15.1,HEAVY,BLUE)
    text(L+13,764,'Forma un cuadrado con dos triángulos. Gíralo y mira sus lados.',14.1,NORMAL,INK,limit=BW-26)
    finish()

def page10():
    newpage('¿Cuánto mide?','Medidas',BLUE,SKY,'Busca la tira de la página 15. Cada casilla de la tira vale un paso.')
    heading(161,1,'Alinea la tira con la marca de inicio. Mide y escribe.')
    text(59,197,'Inicio',13.4,HEAVY,BLUE)
    line(64,207,64,352,BLUE,1.4,(3,3))
    pencil(64,233,240,31)
    # La longitud recta de la cinta incluye los dos extremos.
    box(64,317,360,29,PEACH,CORAL,1.5,2)
    line(72,324,416,324,CORAL,1.4)
    line(72,339,416,339,CORAL,1.4)
    for b in (233,331):
        answer(444,b-20,42,40)
        text(495,b+5,'pasos',14.7,BOLD,DARK)
    text(L,389,'¿Cuántos pasos más mide la cinta?',16.5,BOLD,INK)
    answer(444,364,42,40)
    separator(423)
    heading(455,2,'Cada envase se llena con los vasos que ves a su lado.')
    text(L,479,'Los vasos son iguales. Rodea el envase de mayor capacidad.',14.6,NORMAL,DARK)
    for j,n in enumerate([5,3]):
        x=77+j*268
        (jug if j==0 else bottle)(x,523,.95)
        for i in range(n):glass(x+52+i*29,523,.97)
    ct(CX,582,'¿Cuántos vasos de diferencia hay? Dilo en voz alta.',15,BOLD,DARK)
    separator(604)
    heading(633,3,'La balanza baja del lado más pesado. Rodéalo.')
    poly([(CX,694),(CX-24,764),(CX+24,764)],SKY,INK,1.6)
    line(130,684,449,736,INK,3)
    circ(CX,711.3,6,LAGO,INK,1.8)
    # Platos y objetos.
    line(76,677,183,677,BLUE,2.6);line(130,684,130,677,INK,2)
    line(395,732,502,732,BLUE,2.6);line(449,736,449,732,INK,2)
    with local(130,654,.96,12):
        poly([(-36,9),(-11,-15,9,-20,37,-7),(22,10,-4,23,-36,9)],LEAF,INK,1.6)
        line(-38,10,26,-5,JADE,1.5)
    poly([(424,730),(428,709),(444,696),(461,699),(478,716),(475,730)],'#A6B8C8',INK,1.5)
    curve([(436,715),(445,704),(455,706)],WHITE,1.8)
    ct(130,705,'Hoja',15,BOLD);ct(448,759,'Piedra',15,BOLD)
    finish()

def page11():
    newpage('El día de Killa','Tiempo y formas',BLUE,SKY,'Lee los días con alguien de tu familia. Hoy es el día con la estrella.')
    heading(161,1,'Señala ayer y mañana. ¿Qué días son?')
    for i,day in enumerate(['lunes','martes','miércoles','jueves','viernes','sábado','domingo']):
        x=L+i*BW/7
        box(x,184,BW/7,65,SAND if i==3 else LIGHT,MID,.9)
        ct(x+BW/14,207,day,13.4,BOLD,INK,limit=BW/7-6)
        if i==3:star(x+BW/14,228,1.13)
    text(48,291,'Ayer',15.5,HEAVY,BLUE);blank(95,295,166)
    text(301,291,'Mañana',15.5,HEAVY,BLUE);blank(380,295,168)
    separator(319)
    heading(357,2,'Lee los dos relojes. Dibuja las agujas del último.')
    for j,h in enumerate([7,11,None]):
        x=126+172*j
        clock(x,446,h,63)
        if h:
            answer(x-48,523,48,40)
            text(x+6,550,'en punto',13.5,BOLD,INK)
        else:ct(x,547,'Las 4 en punto',15.3,HEAVY,BLUE)
    ct(CX,597,'En las horas en punto, la aguja larga señala el 12.',14.8,BOLD,DARK)
    separator(621)
    heading(655,3,'Rodea la bola. Marca con una X la lata.')
    for i,fn in enumerate([cube,ball,cylinder]):fn(128+170*i,711,1.9)
    ct(CX,776,'Sigue con tu dedo un borde recto de la caja y una curva de la lata.',14.3,BOLD,DARK,limit=BW)
    finish()

def page12():
    newpage('La fruta favorita','Datos y azar',VIOLET,LILAC,'En el aula, cada estudiante eligió una fruta. Cada dibujo vale un voto.')
    heading(158,1,'Haz una marca por voto. Escribe el total de cada fila.')
    votes=[1,0,1,2,1,0,0,1,2,1,0,1]
    for i,v in enumerate(votes):fruit(59+i*43.4,208,1.19,v)
    ct(100,254,'Fruta',14.2,HEAVY,accent);ct(286,254,'Marcas',14.2,HEAVY,accent);ct(506,254,'Total',14.2,HEAVY,accent)
    for i,n in enumerate(['Mandarina','Manzana','Pera']):
        y=284+47*i
        fruit(54,y,.92,i)
        text(77,y+5,n,14,BOLD)
        box(173,y-20,264,40,LIGHT,MID,.9,7);answer(481,y-20,50,40)
    separator(420)
    heading(455,2,'Pinta una casilla por voto. Empieza a la izquierda.')
    for i in range(3):
        y=496+37*i
        fruit(56,y,.95,i)
        sliced_bar(92,y-15,252,30,6)
    text(368,492,'¿Qué fruta ganó?',15,BOLD,INK)
    blank(369,530,178)
    text(368,560,'¿Cuántos votos',15,BOLD,INK)
    text(368,581,'más que la pera?',15,BOLD,INK)
    answer(494,541,50,41)
    separator(611)
    heading(645,3,'Sacas una ficha sin mirar. ¿Qué puede pasar?')
    # Bolsa con 3 estrellas y una ficha circular, codificada también por forma.
    poly([(70,689),(52,674),(165,674),(146,689),(177,709,181,772,145,772),(73,772),(35,772,42,708,70,689)],SAND,INK,1.55)
    line(66,689,149,689,INK,2.1)
    for a,b in [(83,712),(131,714),(87,749)]:star(a,b,1.18)
    shape(131,749,'circle',.83,TURQ)
    text(201,682,'Di si es seguro, posible o imposible.',15.5,HEAVY,accent,limit=R-201)
    for j,t in enumerate(['Sacar una estrella.','Sacar un triángulo.','Sacar una estrella o un círculo.']):
        circ(209,709+j*27,3.2,accent)
        text(222,714+j*27,t,15.5,NORMAL,INK)
    finish()

def cut_grid(x,y,cols,rows,w,h):
    for i in range(cols+1):
        line(x+w*i,y,x+w*i,y+rows*h,DARK,1.05,(4,3.5))
    for i in range(rows+1):
        line(x,y+h*i,x+w*cols,y+h*i,DARK,1.05,(4,3.5))
def page13():
    newpage('Fichas para mover','Recortables',CORAL,PEACH,'Con ayuda de un adulto, corta solo las líneas de rayas. Guarda las piezas.')
    heading(165,1,'Veinte fichas para los tableros y las mantas.')
    scissors(73,189,.95);cut_grid(CX-190,189,10,2,38,38)
    for i in range(20):
        x=CX-171+i%10*38;y=208+38*(i//10)
        circ(x,y,13,TURQ if i<10 else SUN,INK,1.3)
        if i>=10:circ(x,y,5,WHITE,INK,1.1)
    ct(CX,295,'Usa las fichas en las páginas 4 y 5.',15.2,BOLD,DARK)
    separator(317)
    heading(352,2,'Soles de juego para la feria de la página 7.')
    scissors(52,378,.92)
    cut_grid(CX-224,378,8,2,56,56)
    for i,n in enumerate([1]*10+[2]*4+[5]*2):
        coin(CX-196+i%8*56,406+56*(i//8),n,1.04)
    ct(CX,519,'Prueba dos formas distintas de pagar S/ 5.',15.2,BOLD,DARK)
    separator(542)
    heading(577,3,'Prueba el juego de la bolsa de la página 12.')
    scissors(CX-159,604,.95)
    cut_grid(CX-136,604,4,1,68,68)
    for i in range(3):star(CX-102+68*i,638,1.93)
    shape(CX+102,638,'circle',1.35,TURQ)
    para(L+6,710,'Pon estas cuatro fichas en una bolsa. Saca una sin mirar y di qué forma te tocó. Devuélvela a la bolsa antes de volver a jugar.',BW-12,16.2,22,NORMAL,INK,3)
    finish()

def page14():
    newpage('Busca las parejas','Recortables',CORAL,PEACH,'Recorta las 24 tarjetas por las rayas con ayuda de un adulto.')
    text(L,151,'Mezcla las tarjetas. Une cada número con sus puntos.',16.1,BOLD)
    x=L+15;w=(BW-30)/4;h=86;yy=180
    scissors(x-14,yy,.84)
    cut_grid(x,yy,4,6,w,h)
    for i in range(12):
        ix=x+(i%4+.5)*w;iy=yy+(i//4+.5)*h
        circ(ix,iy,32,MINT,JADE,.95)
        ct(ix,iy+13,i,39,HEAVY,JADE)
        if i in (6,9):line(ix-10,iy+18.5,ix+10,iy+18.5,JADE,1.6)
    for i,n in enumerate([7,3,10,0,8,1,5,9,11,4,2,6]):
        ix=x+(i%4+.5)*w;iy=yy+(i//4+3.5)*h
        box(ix-w/2+8,iy-h/2+9,w-16,h-18,SAND,'#B78241',.85,10)
        for j in range(n):
            xx=ix-36+j%5*18
            by=iy+(-17 if n==11 else -10 if n>5 else 0)+(j//5)*18
            circ(xx,by,6.35,CORAL if j<5 else JADE,INK,1)
    text(L,729,'El recuadro vacío va con el 0.',15.6,HEAVY,CORAL)
    para(L,755,'Para jugar de memoria, pega las tarjetas en cartulina opaca antes de recortar. Ponlas boca abajo y voltea dos por turno.',BW,14.5,19,NORMAL,INK,2)
    finish()

def page15():
    newpage('Mide y arma figuras','Recortables',CORAL,PEACH,'Imprime esta hoja y la página 10 con la misma escala. Pide ayuda para cortar.')
    heading(160,1,'Recorta la tira completa por su borde de rayas.')
    x=CX-200;y=186
    scissors(x-19,y,.85)
    box(x,y,400,46,SAND)
    for i in range(1,10):line(x+i*40,y,x+i*40,y+46,INK,1)
    for i in range(10):
        diamond(x+i*40+20,y+14,.87,JADE if i%2==0 else CORAL,WHITE)
        ct(x+i*40+20,y+38,i+1,12.8,HEAVY)
    dashed(x,y,400,46,DARK,1.2)
    text(L+4,264,'Pon el borde izquierdo al inicio del lápiz de la página 10.',15.1,BOLD,INK)
    text(L+4,287,'Cuenta las casillas completas hasta la punta. Repite con la cinta.',14.5,NORMAL,DARK,limit=BW-8)
    separator(309)
    heading(345,2,'Recorta dos cuadrados y luego sus diagonales.')
    s=166
    for i,x in enumerate((86,344)):
        y=379
        scissors(x-18,y,.86)
        for j,cl in enumerate(([MINT,SKY],[SAND,PEACH])[i]):
            pts=[(x,y),(x+s,y+s),(x+s,y) if j==0 else (x,y+s)]
            poly(pts,cl)
            diamond(x+s*(.71 if j==0 else .29),y+s*(.29 if j==0 else .71),1.56,[JADE,BLUE,GOLD,CORAL][i*2+j],WHITE)
        dashed(x,y,s,s,DARK,1.3)
        line(x,y,x+s,y+s,DARK,1.2,(4,4))
    ct(CX,581,'Ahora tienes cuatro triángulos. ¿Cómo los juntarías?',15.4,BOLD,DARK)
    heading(622,3,'Copia estos modelos con tus piezas sobre la mesa.')
    # Las siluetas se muestran a escala reducida. Las divisiones muestran dónde encajan.
    for i,n in enumerate(['2 piezas','2 piezas','4 piezas']):
        x=121+i*174;y=692;sz=56
        if i==0:
            box(x-28,y-28,56,56,SKY,INK,1.5);line(x-28,y-28,x+28,y+28,BLUE,1.25)
        elif i==1:
            poly([(x-56,y+28),(x,y-28),(x+56,y+28)],MINT,INK,1.5);line(x,y-28,x,y+28,JADE,1.35)
        else:
            box(x-56,y-28,112,56,PEACH,INK,1.5);line(x,y-28,x,y+28,CORAL,1.4)
            line(x-56,y-28,x,y+28,CORAL,1.3);line(x,y+28,x+56,y-28,CORAL,1.3)
        ct(x,752,n,15.6,HEAVY)
    finish()
def page16():
    newpage('Pistas para la familia','Soluciones',JADE,MINT,'Deja que explique su idea con dibujos y fichas antes de revisar los resultados.')
    items=[
        ('1 y 2','Hay 3 flores en la portada. En la página 2 sobra 1 flor. Los platos tienen 0, 3, 5 y 8 mandarinas. La tercera alpaca está en medio.'),
        ('3','Faltan 2, 6 y 9. El 7 está entre 6 y 8. El orden es 3 < 6 < 9. Compara 4 < 6, 5 = 5 y 7 > 3. A la izquierda hay 4 más que a la derecha.'),
        ('4','Un tablero lleno vale diez. Las cuentas son 10 + 3 = 13, 10 + 6 = 16 y 19 + 1 = 20. Dos tableros llenos forman dos decenas.'),
        ('5','Faltan 4 y 2 para llegar a 10. En las mantas, 2 + 5 = 7. El doble de 4 es 8. Al repartir 10 por igual quedan 5 y 5.'),
        ('6','Killa llega a 13 al sumar y a 8 al quitar. Al saltar de 7 a 10 y luego a 12 se ve que 7 + 5 = 12. Al sumar o restar cero a 12 se queda en 12.'),
        ('7','La manzana cuesta S/ 3. Sirven S/ 2 y S/ 1 o tres monedas de S/ 1. Mandarina y pera cuestan S/ 7. Vuelven S/ 3 porque 7 + 3 = 10.'),
        ('8','Siguen círculo y triángulo. En la otra cinta van dos cuadrados. Faltan 6 y 10 al avanzar y 7 y 6 al retroceder. Se añaden 4 cubos.'),
        ('9','La ruta A llega al libro y la B al bus. El libro está entre el árbol y la casa. Los lados rectos y esquinas son 3 y 3, 4 y 4, 0 y 0.'),
        ('10','El lápiz mide 6 pasos y la cinta 9. Faltan 3 para pasar de 6 a 9. En la jarra caben 5 vasos y en la botella 3. Son 2 más. La piedra pesa más.'),
        ('11','Ayer fue miércoles y mañana será viernes. Son las 7 y las 11. En el tercer reloj la corta va al 4 y la larga al 12. Bola al centro y lata a la derecha.'),
        ('12','Se cuentan 4 mandarinas, 6 manzanas y 2 peras. La manzana gana por 4 votos sobre la pera. En orden se dice posible, imposible y seguro.'),
        ('13 a 15','S/ 5 también se forma con 2 + 2 + 1. Cada número, del 0 al 11, va con su grupo de puntos. Dos triángulos unidos por el lado largo forman un cuadrado.')]
    y=158
    for j,(n,d) in enumerate(items):
        box(L,y-16,60,25,MINT if j%2==0 else SAND,r=8)
        ct(L+30,y+1,n,12.7,HEAVY,JADE if j%2==0 else INK)
        para(L+73,y,d,BW-73,12.7,16.4,NORMAL,INK,3)
        y+=49
    line(L,737,R,737,BORDER,.9)
    text(L,756,'Material original de Kantu Perú. Orientación curricular del Minedu.',12.1,BOLD,JADE)
    src=next(a for a in source_records[0]['sources'] if a['url'].startswith('https://www.gob.pe/institucion/minedu/'))
    title='Programa curricular de Educación Primaria · Ficha oficial de 2025'
    text(L,776,title,11.6,NORMAL,BLUE)
    line(L,778,L+labelwidth(title,11.6),778,BLUE,.55)
    c.linkURL(src['url'],(L,H-780,L+labelwidth(title,11.6),H-764),relative=0,thickness=0)
    finish()

def math_sources():
    files=['content/peru/ampliacion.json','content/colegio/lessons.json']
    recs=[r for f in files for r in json.loads((ROOT/f).read_text()) if r['grade']==1 and r['subject']=='Matemática']
    assert {f'matp{i:03}' for i in range(1,46)}|{f'c01{i:02}' for i in range(1,6)} <= {r['id'] for r in recs}
    return recs
source_records=math_sources()
def main():
    key='manos1'
    out=ASSETS/'cuadernos'/(key+'.pdf')
    title='Matemática con las manos · 1.º'
    newdoc(out,title)
    for pg in (cover,page02,page03,page04,page05,page06,page07,page08,page09,page10,page11,page12,page13,page14,page15,page16):
        pg()
    assert len(toc)==16 and current==16
    enddoc(out,key,title,'Acompaña a Killa por la feria y la plaza. Cuenta hasta 20, compara, reparte, mide y lee gráficos. Incluye fichas, soles de juego, tarjetas, figuras para recortar y soluciones para la familia.')
if __name__=='__main__':
    main()
