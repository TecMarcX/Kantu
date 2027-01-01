"""Constructor reproducible del banco de admisión. Solo requiere Python 3.10+."""
import json, re
from collections import Counter
from fractions import Fraction as Fr
from pathlib import Path
from random import Random
from sources import SOURCES

ROOT = Path(__file__).resolve().parent
SUBJECTS = {
    'M':'Razonamiento matemático', 'A':'Aritmética', 'R':'Álgebra',
    'G':'Geometría', 'T':'Trigonometría', 'F':'Física', 'Q':'Química',
    'B':'Biología', 'V':'Habilidad verbal', 'L':'Lenguaje', 'W':'Literatura',
    'H':'Historia del Perú', 'U':'Historia universal', 'S':'Geografía',
    'E':'Economía', 'C':'Cívica', 'P':'Filosofía', 'X':'Psicología', 'I':'Inglés'
}
# Los números que acompañan al temario indican la página física del PDF.
SYLLABUS = dict(zip(SUBJECTS, (
    'unamad_pdf:4','mol_all:4','mol_all:5','mol_all:6','mol_all:7','ucsm_pdf:10',
    'mol_all:9','mol_all:8','pucp_topics','unamad_pdf:13','unamad_pdf:14',
    'unamad_pdf:16','mol_all:11','mol_all:12','mol_all:10','unamad_pdf:29',
    'unamad_pdf:20','unamad_pdf:27','ucsm_pdf:7'
)))
BACKGROUND = dict(zip(SUBJECTS, (
    'unac_tem','es_arit','es_alg2','es_geo2','es_pre','es_fis2','es_qui2',
    'es_bio2','unac_tem','rae','lit_es','his_peru','histmun','es_geo3','esec2',
    'congpdf','es_fil2','es_psi2','britb'
)))
QUESTIONS=[]
COUNT=Counter()
STEMS=set()
# Para las lecturas que se publicaron antes de incorporarlas al generador.
CLAVES_PUBLICADAS=set()

# Una referencia @g08hsa01.3 enlaza la ficha de Colegio y copia su tercera fuente.
# Una referencia @u005 o @c0712 sin número solo vincula la ficha para el repaso.
_ficheros={}
def ficha_de_repaso(codigo):
    if re.fullmatch('g[0-9]{2}[a-z]+[0-9]{2,3}',codigo):
        nombre=re.sub('[0-9]+$','',codigo)
        archivo=ROOT.parent/'peru/series'/(nombre+'.json')
    elif re.fullmatch('c[0-9]{4}',codigo):
        archivo=ROOT.parent/'colegio/lessons.json'
    elif re.fullmatch('u[0-9]{3,4}',codigo):
        archivo=ROOT.parent/'universidad/lessons.json'
    else:raise ValueError('Código de repaso desconocido '+codigo)
    if archivo not in _ficheros:
        _ficheros[archivo]={d['id']:d for d in json.loads(archivo.read_text())}
    return _ficheros[archivo][codigo]

def reference(key):
    k,_,page=key.partition(':')
    name,url=SOURCES[k]
    if page:
        assert url.lower().endswith('.pdf') and int(page)>0
        name+=f' · pág. PDF {page}'
        url+=f'#page={page}'
    return dict(name=name,url=url)

def fmt(n):
    """Coma decimal y fracción exacta si el valor no tiene desarrollo decimal corto."""
    if isinstance(n,Fr):
        s=str(n)
    elif isinstance(n,float):
        s=f'{n:.9f}'.rstrip('0').rstrip('.').replace('.',',')
        assert abs(float(s.replace(',','.'))-n)<1e-10, (n,'Usa una fracción exacta')
    else:
        s=str(n)
    if not isinstance(n,str):s=s.replace('-','−')
    return s

def power(n):return str(n).translate(str.maketrans('-0123456789','⁻⁰¹²³⁴⁵⁶⁷⁸⁹'))
def sub(n):return str(n).translate(str.maketrans('-0123456789','₋₀₁₂₃₄₅₆₇₈₉'))
def signed(n):return (' + ' if n >= 0 else ' − ')+fmt(abs(n))
def coeff(n,letter='x'):return ('−' if n==-1 else '' if n==1 else fmt(n))+letter
def option_set(correct, alternatives, suffix='', prefix=''):
    """Toma distractores distintos incluso si dos errores previstos dan el mismo número."""
    values=[]
    for v in [correct,*alternatives]:
        if v is None or v in values:continue
        values.append(v)
        if len(values)==5:break
    assert len(values)==5,(correct,alternatives)
    return [prefix+fmt(v)+suffix for v in values]

def add(code,level,topic,stem,options,steps,explanation,refs=''):
    if isinstance(options,str):options=options.split('|')
    if isinstance(steps,str):steps=steps.split('~')
    assert type(level)==int and level in (1,2,3)
    assert len(options)==len(set(s.strip() for s in options))==5,(stem,options)
    assert len(steps)>=2 and min(map(len,steps))>=16 and len(explanation)>=40,(stem,steps,explanation)
    assert min(map(len,options))>=1 and len(stem)>=25,(stem,options)
    assert all(s==s.strip() for s in [topic,stem,*options,*steps,explanation]),(stem,options,steps)
    assert stem not in STEMS,stem
    STEMS.add(stem)
    offset=list(SUBJECTS).index(code)*500
    count=COUNT[code]
    assert count<500
    ident='a'+str(offset+count+1).zfill(4)
    # Cada tanda de cinco ítems distribuye la clave una vez en cada posición.
    order=list(range(5))
    Random(f'pos-{code}-{count//5}').shuffle(order)
    index=order[count%5]
    alternatives=options[1:]
    Random(f'opt-{ident}').shuffle(alternatives)
    alternatives.insert(index,options[0])
    assert alternatives[index]==options[0]
    refs=(refs or BACKGROUND[code]).split()
    if SYLLABUS[code].split(':')[0] not in [r.split(':')[0] for r in refs]:refs.append(SYLLABUS[code])
    sources=[]
    repasar=[]
    for clave in dict.fromkeys(refs):
        if clave.startswith('@'):
            tema,_,numero=clave[1:].partition('.')
            ficha=ficha_de_repaso(tema)
            if tema not in repasar:repasar.append(tema)
            if not numero:continue
            assert numero.isdecimal() and int(numero)>0,clave
            registro=ficha['sources'][int(numero)-1]
            fuente=dict(name=registro['name'],url=registro['url'])
        else:fuente=reference(clave)
        if fuente['url'] not in [a['url'] for a in sources]:sources.append(fuente)
    QUESTIONS.append(dict(id=ident,subject=SUBJECTS[code],topic=topic,level=level,q=stem,
        options=alternatives,correct=index,steps=steps,explanation=explanation,sources=sources))
    if repasar:
        assert len(sources)>=2 and len(repasar)<=3,stem
        QUESTIONS[-1]['repasar']=repasar
    COUNT[code]+=1

def num(code,level,topic,stem,ans,distractors,steps,explanation,refs='',suffix='',prefix=''):
    add(code,level,topic,stem,option_set(ans,distractors,suffix,prefix),steps,explanation,refs)

def read_set(filename):
    code=None
    lectura=None
    obra=None
    desde_obra=0
    inicio=0
    for line_no,line in enumerate((ROOT/filename).read_text().splitlines(),1):
        if not line.strip() or line.startswith('#'):continue
        if line.startswith('!'):
            if obra:assert len(QUESTIONS)-desde_obra==3,(filename,obra)
            obra=line[1:]
            assert code=='W' and re.fullmatch(r'lec[a-z0-9]+',obra) and not lectura
            desde_obra=len(QUESTIONS)
            continue
        if line.startswith('>'):
            if lectura:assert len(QUESTIONS)-inicio==5,(filename,lectura[0])
            lectura=line[1:].split('|')
            assert code=='V' and 3<=len(lectura)<=6 and all(s.strip()==s and s for s in lectura)
            assert sum(len(s.split()) for s in lectura[1:])>=75,(filename,line_no)
            inicio=len(QUESTIONS)
            continue
        if line.startswith('@'):
            code=line[1:].strip()
            assert code in SUBJECTS
            continue
        parts=line.split('|')
        posicion=None
        if obra:
            numero,separador,pasaje=parts.pop().partition(':')
            parte=int(numero)
            assert separador and len(pasaje.strip())>=4,(filename,line_no)
            assert parte>=1,(filename,line_no)
            if len(parts)==13:
                letra=parts.pop()
                assert re.fullmatch('[A-E]',letra),(filename,line_no)
                posicion='ABCDE'.index(letra)
        assert len(parts)==12,(filename,line_no,parts)
        level,topic,stem,*rest=parts
        options=rest[:5];s1,s2,explanation,refs=rest[5:]
        titulo='Lectura · '+lectura[0] if lectura else topic
        try:add(code,int(level),titulo,stem,options,s1+'~'+s2,explanation,refs)
        except Exception as e:raise ValueError(f'{filename} línea {line_no}: {line}') from e
        if lectura:QUESTIONS[-1].update(textoBase=lectura[1:],habilidad=topic)
        if obra:
            # Mantener los códigos estables aunque se amplíe el temario general.
            nro=len(QUESTIONS)-desde_obra
            pregunta=QUESTIONS[-1]
            pregunta.update(id=f'a_{obra}_{nro}',readingId=obra,parteObra=parte,pasajeObra=pasaje)
            if posicion is not None:
                # La opción correcta abre la fila y las demás conservan su orden.
                # Los intentos guardados en el dispositivo contienen el índice.
                originales=options[1:]
                originales.insert(posicion,options[0])
                pregunta.update(options=originales,correct=posicion)
                CLAVES_PUBLICADAS.add(pregunta['id'])
    if obra:assert len(QUESTIONS)-desde_obra==3,(filename,obra)
    if lectura:assert len(QUESTIONS)-inicio==5,(filename,lectura[0])

def save():
    assert len(QUESTIONS)==len({item['id'] for item in QUESTIONS})
    data=sorted(QUESTIONS,key=lambda q:'~' if q['id'] in CLAVES_PUBLICADAS else q['id'])
    temp=ROOT/'.questions.tmp'
    temp.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
    temp.replace(ROOT/'questions.json')
    print('Banco',len(data),'preguntas en',len(COUNT),'materias.',dict(COUNT))
    print('Niveles',dict(Counter(q['level'] for q in data)),'Temas',len(set((q['subject'],q['topic']) for q in data)))
