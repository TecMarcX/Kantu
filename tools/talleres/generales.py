"""Guías para los exámenes generales con cien preguntas y numeración continua."""
from cientifica import BASE,marcar,explicaciones,revision,m
import json

def leer(ruta):
    return json.loads((BASE/ruta).read_text())

def construir(prueba,obras):
    clave=prueba['doc']
    identificador=clave.removeprefix('pub_')
    obra=obras[clave]
    notas=leer('claves/notas.json')[clave]
    assert len(notas['observaciones'])<=11
    filas=[l.split('|') for l in (BASE/'claves'/f'{identificador}.txt').read_text().splitlines()]
    assert [int(f[0]) for f in filas]==list(range(1,101))
    assert ''.join(f[1] for f in filas)==prueba['key']
    ident='sol'+identificador
    archivo=m.ASSETS/'cuadernos'/(ident+'.pdf')
    titulo='Solucionario de Kantu · '+prueba['name']
    datos=dict(nombre=prueba['name'],pie='Admisión   /   '+prueba['name']+'   /   Guía independiente',
               clave=obras[prueba['claveExterna']]['url'],aviso='Usa una sola marca por fila. Compara las respuestas al final.')
    if prueba.get('descuento')==0.25:
        datos['aviso']='Práctica sobre 100. Suma 1 por acierto, resta 0,25 por error y deja 0 en blanco.'
    m.newdoc(archivo,titulo)
    m.c.setSubject('Admisión · '+prueba['name'])
    for parte in range(2):
        marcar(parte,obra['url'],datos)
    for parte in range(2):
        serie=filas[50*parte:50*parte+50]
        for i in range(0,50,3):
            explicaciones(parte,serie[i:i+3],notas,datos)
    revision(notas,datos)
    intro='Dos hojas para marcar y cien explicaciones de Kantu para el examen general. Usa los enlaces de las hojas para consultar el examen y la clave. La página final reúne las preguntas para contrastar.'
    m.enddoc(archivo,ident,titulo,intro,1,obra['org'],'A')

if __name__=='__main__':
    obras={o['id']:o for o in leer('obras/peru.json')}
    for prueba in leer('planillas.json'):
        if prueba.get('claveExterna') and prueba['length']==100:
            construir(prueba,obras)
