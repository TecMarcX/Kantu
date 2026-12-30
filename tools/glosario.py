"""Prepara el glosario escolar y comprueba que sus ejemplos tengan un solo espacio."""
from pathlib import Path
from collections import Counter
import json, unicodedata
CARPETA=Path(__file__).resolve().parents[1]/'content/peru'

def glosario(fotos):
    imagenes={f['id'] for f in fotos}
    resultado=[]
    claves=set()
    grupos=Counter()
    for fila in (CARPETA/'glosario.txt').read_text().splitlines():
        if not fila:continue
        if fila.startswith('@'):
            grupo=fila[1:]
            continue
        grado,lema,significado,frase,*foto=fila.split('|')
        clave=''.join(c for c in unicodedata.normalize('NFD',lema.lower())if not unicodedata.combining(c)).replace(' ','-')
        assert clave not in claves and lema==lema.strip(),clave
        assert frase.count('_')==1 and significado.strip(),fila
        assert len(foto)<=1 and 1<=int(grado)<=11,fila
        claves.add(clave)
        grupos[grupo,int(grado)]+=1
        item=dict(clave=clave,grado=int(grado),tema=grupo,palabra=lema,definicion=significado,ejemplo=frase)
        if foto:
            item['imagen']='p'+foto[0].zfill(3)
            assert item['imagen'] in imagenes,fila
        resultado.append(item)
    assert min(grupos.values())>=4,grupos
    return sorted(resultado,key=lambda t:t['clave'])

if __name__=='__main__':
    entradas=glosario(json.loads((CARPETA/'atlas.json').read_text()))
    print(len(entradas),'entradas,',sum('imagen'in t for t in entradas),'con imagen')
