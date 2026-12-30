"""Material de cantidad. Bandas de fracciones y diagramas de grupos."""
from figures import SVG,ink,mint,blue,gold,white,gray,A,B,red,violet
from fractions import Fraction
from math import pi,sin,cos
def bandas(fig):
 s=SVG(1);p,*v=fig.split()[1:]
 if p=='pares':
  a,b,c,d=map(int,v)
  x,y=Fraction(a,b),Fraction(c,d)
  assert 0<=x<=1 and 0<=y<=1
  for i,(n,u) in enumerate(((a,b),(c,d))):
   h=31+i*115;w=502/u
   s.box(30,h,108,93,white,16)
   s.text(84,h+35,n,34,A[i]);s.line(56,h+46,112,h+46,A[i],3);s.text(84,h+80,u,34,A[i])
   for j in range(u):s.box(164+j*w,h+4,w-3,85,A[i] if j<n else white,5,A[i],2)
  rel='=' if x==y else '<' if x<y else '>'
  s.cap(f'{a}/{b}   {rel}   {c}/{d}     ·     El mismo entero')
 elif p in ['junta','quita']:
  a,b,u=map(int,v);r=a+b if p=='junta' else a-b
  assert 0<=r<=u and 0<=a<=u and b>=0
  s.text(360,49,'Cada parte vale 1/'+str(u),29)
  w=610/u
  for j in range(u):
   x=55+w*j
   s.box(x,79,w-4,103,blue if j<min(a,r) else mint if j<max(a,r) else white,6,ink,2)
   if p=='quita' and r<=j<a:
    s.line(x+7,89,x+w-11,172,white,6);s.line(x+7,172,x+w-11,89,white,6)
   s.text(x+w/2-2,224,j+1,24,gray)
  op='+' if p=='junta' else '−'
  s.cap(f'{a}/{u}  {op}  {b}/{u}  =  {r}/{u}')
 elif p=='grupos':
  n,u,q=map(int,v);assert q%u==0 and 0<=n<=u
  count=q//u;w=638/u
  for j in range(u):
   x=41+j*w;c=blue if j<n else gray
   s.box(x,20,w-6,220,white,16,c,3)
   s.text(x+w/2-3,63,j+1,30,c)
   cols=min(3,count);rows=(count-1)//cols+1;r=min(18,63/rows,(w-18)/2.3/cols)
   for k in range(count):s.dot(x+(k%cols+.5)*(w-6)/cols,84+142*((k//cols+.5)/rows),r,c if j<n else white,c,2)
  s.cap(f'{n}/{u} de {q}   =   {n} grupos de {count}   =   {n*count}')
 elif p=='hora':
  h,m,delta=map(int,v)
  for i,t in enumerate((h*60+m,h*60+m+delta)):
   x=172+376*i;y=120;t%=1440
   s.dot(x,y,97,white,A[i],4)
   for j in range(12):
    r=pi*j/6
    if j%3==0:s.text(x+74*sin(r),y-74*cos(r)+8,j or 12,23,A[i])
    else:s.dot(x+85*sin(r),y-85*cos(r),4,A[i])
   for ang,lw,l,c in [(pi*t/360,9,44,ink),(pi*t/30,5,67,red)]:
    s.line(x,y,x+l*sin(ang),y-l*cos(ang),c,lw)
   s.dot(x,y,6,ink)
   s.text(x,248,f'{t//60}:{t%60:02}',27,A[i])
  s.arrow(289,130,427,130);s.text(360,101,'+'+str(delta)+' min',26,ink,w=146)
  s.cap('La aguja larga señala los minutos')
 elif p=='proceso':
  lab,exp,ans=[a.replace('_',' ') for a in v]
  for i,value in enumerate([lab,exp,ans]):
   y=17+i*106
   s.box(24,y,672,94,white,18)
   s.dot(72,y+47,26,A[i]);s.text(72,y+56,i+1,26,white)
   s.text(387,y+60,value,37,A[i],w=538)
 else:raise ValueError(p)
 return s.out()
