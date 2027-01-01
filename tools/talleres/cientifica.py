"""Hojas de marcación y guía independiente para el examen modelo de la Científica."""
import json
import manos1 as m
from beca import only as fuente_matematica

BASE = m.ROOT / 'content/peru'
IDENTIFICADOR = 'ucsur2023'
TITULO = 'Solucionario de Kantu · Científica 2023.1'
PIE = 'Admisión   /   Científica del Sur 2023.1   /   Guía independiente'
BLOQUES = [('Lenguaje escrito', 'Lenguaje', m.JADE, m.MINT),
           ('Razonamiento lógico matemático', 'Matemática', m.CORAL, m.PEACH)]

def enlace(x, y, titulo, direccion, tam=12):
    largo = m.labelwidth(titulo, tam, m.HEAVY)
    m.text(x, y, titulo, tam, m.HEAVY, m.BLUE)
    m.line(x, y+2, x+largo, y+2, m.BLUE, .6)
    m.c.linkURL(direccion, (x, m.H-y-4, x+largo, m.H-y+tam), relative=0, thickness=0)
    return largo

def marcar(bloque, origen, general=None):
    nombre, corto, color, fondo = BLOQUES[bloque]
    desplazamiento=50*bloque if general else 0
    if general:
        nombre=general['nombre']
    m.newpage('Hoja de respuestas' if general else 'Hoja de ' + corto.lower(), f'Bloque {bloque+1} de 2', color, fondo,
              nombre + '   /   Una alternativa por pregunta')
    for columna in range(2):
        x = m.L + columna*269
        m.box(x, 138, 253, 25, fondo, r=6)
        m.ct(x+126, 155, f'Preguntas {desplazamiento+25*columna+1} a {desplazamiento+25*columna+25}', 13, m.HEAVY, color)
        for j in range(25):
            numero = desplazamiento+25*columna+j+1
            y = 178+j*21
            if j%2==0:
                m.box(x, y-10, 253, 20, m.LIGHT, r=4)
            m.rt(x+31, y+4, numero, 12, m.HEAVY, m.DARK)
            for k, letra in enumerate('ABCDE'):
                posicion = x+61+k*41
                m.circ(posicion, y, 8.35, m.WHITE, m.MID, .9)
                m.ct(posicion, y+3.55, letra, 9.6, m.BOLD, m.MID)
    m.text(m.L, 715, 'Aciertos          / 50', 13, m.HEAVY, color)
    m.text(m.L+174, 715, 'En blanco', 13, m.HEAVY, color)
    m.blank(m.L+247, 716, 45)
    m.rt(m.R, 715, 'Tiempo                     min', 13, m.HEAVY, color)
    if general:
        m.text(m.L,745,general['aviso'],13,m.BOLD,m.INK,limit=m.BW)
        enlace(m.L,769,'Abrir el examen original',origen)
        enlace(m.L+270,769,'Ver la clave publicada',general['clave'])
    else:
        m.text(m.L, 745, 'El cuadernillo reinicia la numeración al cambiar de bloque.', 13, m.BOLD, m.INK)
        enlace(m.L, 769, 'Abrir el examen modelo de la Universidad Científica del Sur', origen)
    m.finish(general['pie'] if general else PIE)

def explicaciones(bloque, grupo, notas, general=None):
    nombre, corto, color, fondo = BLOQUES[bloque]
    if general:
        corto='Preguntas'
    desplazamiento=0 if general else bloque*50
    inicio, fin = [int(fila[0])-desplazamiento for fila in (grupo[0],grupo[-1])]
    m.newpage(f'{corto} · {inicio} a {fin}', 'Soluciones', color, fondo,
              'Resuelve antes de mirar la clave. El asterisco señala una observación.')
    for posicion,(n, letra, titulo, explicacion) in enumerate(grupo):
        y = 144+posicion*213
        m.box(m.L,y,43,33,fondo,r=9)
        m.ct(m.L+21.5,y+22,int(n)-desplazamiento,15.5,m.HEAVY,color)
        m.text(m.L+53,y+22,titulo,16,m.HEAVY,m.INK,limit=m.BW-145,minimum=11.4)
        m.box(m.R-81,y,81,33,color,r=8)
        marca = '*' if n in notas['observaciones'] else ''
        m.ct(m.R-40.5,y+22,'Clave '+letra+marca,14,m.HEAVY,m.WHITE)
        fuente = m.NORMAL if all(ord(c) in m.pdfmetrics.getFont(m.NORMAL).face.charWidths for c in explicacion) else fuente_matematica
        refs = notas['referencias'].get(n,[])
        for tam in (15.2,14.5,14,13.4,12.9,12.5,12,11.6,11.2):
            paso = tam*1.28
            try:
                m.para(m.L,y+56,explicacion,m.BW,tam,paso,fuente,m.INK,1+int((118 if refs else 137)/paso))
                break
            except AssertionError:
                if tam==11.2:
                    raise
        x = m.L
        for ref in refs:
            x += 19+enlace(x,y+196,ref['name'],ref['url'],11.3)
        assert x<=m.R+19
    m.finish(general["pie"] if general else PIE)

def revision(notas, general=None):
    m.newpage('Preguntas para contrastar', 'Revisión', m.VIOLET, m.LILAC,
              'La calificación de práctica usa las letras que publicó la institución.')
    m.para(m.L,157,'En estos casos conviene contrastar la clave con el enunciado. Revisa la explicación, busca evidencia y escribe otra formulación que elimine la ambigüedad.',m.BW,15,20,m.NORMAL,m.INK,3)
    for i,(n,detalle) in enumerate(notas['observaciones'].items()):
        bloque, numero = divmod(int(n)-1,50)
        _,corto,color,fondo = BLOQUES[bloque]
        y = 214 + i*36
        m.box(m.L,y,128,29,fondo,r=6)
        etiqueta='Pregunta '+n if general else corto+' '+str(numero+1)
        m.ct(m.L+64,y+19,etiqueta,13,m.HEAVY,color)
        m.text(m.L+142,y+19,detalle,14,m.BOLD,m.INK)
        m.c.linkRect('', 'p'+str(3+17*bloque+numero//3), (m.L,y,m.R,y+30), relative=1, thickness=0)
    m.text(m.L,647,'Una pregunta nueva para practicar con IA',16,m.HEAVY,m.VIOLET)
    m.para(m.L,674,'«Crea un problema del mismo tipo con datos distintos y una única respuesta defendible. Espera mi intento. Luego ayúdame a revisar los supuestos, comprobar cada opción y corregir mi razonamiento».',m.BW,15,20,m.NORMAL,m.INK,5)
    m.text(m.L,769,'Evita compartir datos personales. Contrasta la respuesta con fuentes fiables.',13,m.BOLD,m.DARK,limit=m.BW)
    m.finish(general["pie"] if general else PIE)

def construir():
    clave='pub_'+IDENTIFICADOR
    obra=next(x for x in json.loads((BASE/'obras/modelos.json').read_text()) if x['id']==clave)
    prueba=next(x for x in json.loads((BASE/'planillas.json').read_text()) if x['doc']==clave)
    notas=json.loads((BASE/'claves/notas.json').read_text())[clave]
    filas=[l.split('|') for l in (BASE/'claves'/f'{IDENTIFICADOR}.txt').read_text().splitlines()]
    assert [int(f[0]) for f in filas]==list(range(1,101))
    assert ''.join(f[1] for f in filas)==prueba['key']
    ident='sol'+IDENTIFICADOR
    archivo=m.ASSETS/'cuadernos'/(ident+'.pdf')
    m.newdoc(archivo,TITULO)
    m.c.setSubject('Admisión · Examen modelo 2023.1')
    for bloque in range(2):
        marcar(bloque,obra['url'])
    for bloque in range(2):
        serie=filas[50*bloque:50*bloque+50]
        for i in range(0,50,3):
            explicaciones(bloque,serie[i:i+3],notas)
    revision(notas)
    m.enddoc(archivo,ident,TITULO,'Dos hojas para marcar y cien explicaciones de Kantu. Sigue los números de cada sección del examen original. La última página reúne las preguntas que conviene contrastar.',1,'Científica del Sur','A')

if __name__=='__main__':
    construir()
