"""Metadatos para estudiar sobre la copia del examen obtenida por cada lector.
Las preguntas y los facsímiles se quedan en el documento original publicado por cada institución.
"""
from colecciones import CACHE, BUNDLES, read, write, sha, SRC
import re
import pymupdf as pdf

def official(it,year,starts):
    ref='prepa%02d'%it
    data=next(d for d in read(BUNDLES/'oceano.json') if d['id']=='pub_'+ref)
    path=CACHE/(ref+'.pdf')
    assert sha(path)==data['sha256']
    doc=pdf.open(path)
    matches=re.findall(r'\b(\d+)\s+([A-D])\b',doc[-1].get_text().upper())
    pairs={int(n):letter for n,letter in matches}
    assert len(matches)==60 and sorted(pairs)==list(range(1,61))
    # La primera columna de claves corresponde a Matemática.
    keys=''.join(pairs[n] for n in range(1,61))
    points=[]
    for page in doc[1:-1]:
        words=page.get_text("words")
        wid,hei=page.rect.width,page.rect.height
        if year==2023:nums=[w for w in words if w[0]<80 and re.fullmatch(r'\d+\.',w[4])]
        if year==2024:nums=[w for w in words if w[0]<wid*.133 and hei*.07<w[1]<hei*.94 and w[4].isdigit() and page.number!=23]
        if year==2025:nums=[w for w in words if w[4].startswith('35(*817$')]
        for w in sorted(nums,key=lambda w:w[1]):
            n=len(points)+1
            if year!=2025:assert int(w[4].rstrip('.'))==n
            points.append([page.number+1,round(1000*w[1]/hei),next((p for i,p in reversed(starts) if i<=n),0)])
    assert len(points)==60
    assert all((n<30 or 0<point[2]<=point[0]) for n,point in enumerate(points))
    return {'doc':data['id'],'name':'Beca 18 · '+str(year),'group':'Beca 18','length':60,
            'labels':[[1,'Matemática'],[31,'Lectura']],'options':'ABCD','points':points,
            'key':keys,'last':len(doc)-1,'fingerprint':data['sha256']}
def modelo_cientifica():
    """La numeración vuelve a empezar en el bloque de razonamiento."""
    identificador='ucsur2023'
    obra=next(f for f in read(BUNDLES/'modelos.json') if f['id']=='pub_'+identificador)
    ruta=CACHE/(identificador+'.pdf')
    assert sha(ruta)==obra['sha256']
    documento=pdf.open(ruta)
    assert len(documento)==31 and '2023.1' in documento[2].get_text()
    puntos=[]
    for seccion,(inicio,fin) in enumerate([(2,12),(12,29)]):
        anterior=0
        for indice in range(inicio,fin):
            hoja=documento[indice]
            for x,y,_,__,palabra,*otros in hoja.get_text('words'):
                if x>122:continue
                if indice==18 and palabra=='.' and 90<y<100:
                    # El índice de la pregunta del ciclista no se extrae como texto.
                    numero=21
                elif re.match(r'^\d{1,2}\.',palabra):
                    numero=int(palabra.split('.')[0])
                else:continue
                if numero!=anterior+1:continue
                lectura=0
                if seccion==0:
                    if 16<=numero<=20:lectura=5
                    if 31<=numero<=35:lectura=8
                    if 46<=numero<=50:lectura=11
                puntos.append([indice+1,round(1000*y/hoja.rect.height),lectura if lectura<indice+1 else 0])
                anterior+=1
        assert anterior==50
    def pares(texto):
        return re.findall(r'\b(\d+)\.\s*([A-E])\b',texto)
    claves=pares(documento[29].get_text())
    assert [int(a)for a,b in claves]==list(range(1,51))*2 and len(puntos)==100
    for k,region in enumerate([(74,155,299,765),(303,155,549,765)]):
        assert claves[50*k:50*k+50]==pares(documento[29].get_text(clip=region))
    return {'doc':obra['id'],'name':'Científica · 2023.1','group':'Examen modelo','length':100,
            'labels':[[1,'Lenguaje escrito'],[51,'Razonamiento lógico matemático']],
            'options':'ABCDE','points':puntos,'key':''.join(b for a,b in claves),
            'last':29,'fingerprint':obra['sha256'],'renumerar':True}

def main():
    arr=[official(7,2025,[(31,15),(36,17),(41,19),(46,21),(51,23),(56,25)]),
        official(6,2024,[(31,16),(36,18),(41,20),(46,22),(51,24),(56,26)]),
        official(5,2023,[(31,15),(34,16),(38,18),(41,19),(45,21),(50,23),(54,24),(58,26)])]
    arr.append(modelo_cientifica())
    write(SRC/'planillas.json',arr)
    print(len(arr),'cuadernillos.', sum(t['length'] for t in arr),'marcas verificadas')
if __name__=='__main__':main()

