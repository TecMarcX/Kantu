"""Rutas, paneles y secuencias de trabajo en comunidades de aprendizaje."""
from pathlib import Path
from functools import lru_cache
import re
from figures import SVG, ink as tinta, gray as gris, white as blanco
from figures import A as tonos, B as fondos

@lru_cache(None)
def trazos(nombre):
    # Los contornos provienen de la dependencia Lucide incluida en la compilación.
    if not re.fullmatch(r'[a-z][a-z0-9-]*', nombre):
        raise ValueError(nombre)
    ruta = Path(__file__).resolve().parents[1]/'node_modules/lucide-static/icons'
    archivo = (ruta/(nombre+'.svg')).read_text()
    return archivo.split('<svg', 1)[1].split('>', 1)[1].split('</svg>', 1)[0].strip()

def comunidades10(ficha):
    _, modo, *iconos = ficha['fig'].split()
    esquema = ficha['diagram']
    d = SVG(dict(ruta=0, lista=1, ventana=2, serie=4)[modo])
    def icono(i,x,y,k):
        d.add(f'<g transform="translate({x-12*k} {y-12*k}) scale({k})" fill="none" stroke="{tonos[i]}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">')
        d.add(trazos(iconos[i]))
        d.add('</g>')
    if modo=='ventana':
        d.box(24,14,672,236,blanco,16)
        d.box(24,14,672,32,tinta,15)
        d.box(24,30,672,16,tinta,0)
        for i in range(3):
            d.dot(48+19*i,30,5,fondos[i])
        d.box(159,24,401,12,'#567486',6)
    if modo=='serie':
        d.line(134,199,586,199,gris,4)
    for i, item in enumerate(esquema['items']):
        x=134+i*226
        titulo=item['label']
        contenido=item['detail']
        if modo=='lista':
            y=53+i*80
            d.box(26,y-35,668,70,blanco,14)
            d.box(42,y-27,54,54,fondos[i],12)
            icono(i,69,y,1.6)
            d.lines(204,y,titulo,186,59,22,tonos[i],True,2)
            d.line(307,y-19,307,y+19,fondos[i],3)
            d.lines(496,y,contenido,344,60,22,tinta,True,2)
        elif modo=='ruta':
            d.box(x-99,19,198,225,blanco,18)
            d.dot(x,72,40,fondos[i])
            icono(i,x,72,2.0)
            d.lines(x,140,titulo,176,47,23,tonos[i],True,2)
            d.lines(x,198,contenido,174,65,21,tinta,True,3)
            if i<2:
                d.dot(x+113,130,17,tinta)
                d.path(f'M{x+109} 123 l8 7 -8 7','none',blanco,3)
        elif modo=='ventana':
            if i>0:d.line(x-113,66,x-113,225,'#dde7ef',2)
            icono(i,x,93,2.35)
            d.lines(x,146,titulo,186,41,23,tonos[i],True,2)
            d.lines(x,201,contenido,186,63,21,tinta,True,3)
        elif modo=='serie':
            d.box(x-103,18,206,162,blanco,16)
            d.lines(x,51,titulo,184,44,22,tonos[i],True,2)
            d.lines(x,112,contenido,178,84,21,tinta,True,3)
            d.dot(x,200,39,blanco,tonos[i],3)
            icono(i,x,200,2)
    d.cap(esquema['title'])
    return d.out()

