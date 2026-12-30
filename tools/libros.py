"""Prepara las ediciones abiertas y conserva los destinos de los índices.

Los originales se descargan en tmp/openstax. Usa la licencia impresa en cada PDF.
La versión para teléfono no reproduce las cubiertas ni los logotipos comerciales.
"""
import argparse, json, re, hashlib
from pathlib import Path
from urllib.parse import quote
import requests
import pymupdf as pdf

ROOT=Path(__file__).resolve().parents[1]
SRC=ROOT/'tmp/openstax'
OUT=ROOT/'out/assets/libros'
META=ROOT/'content/biblioteca'
for folder in [SRC,OUT]: folder.mkdir(parents=True,exist_ok=True)
CAT=json.loads((META/'ediciones.json').read_text())
# La segunda colección de Química se consulta en línea para evitar capítulos duplicados.
BY_ID={str(b['id']):b for b in CAT}
CONFIG={
'597':('Precálculo, 2.ª ed.','Funciones, trigonometría y geometría analítica. Incluye preguntas de repaso y clave de respuestas.','Ciencias','23837a'),
'564':('Introducción a la estadística','Muestras y datos, probabilidad, estimación e inferencia. Incluye proyectos y tablas.','Datos','255696'),
'565':('Estadística empresarial','De los datos de una empresa a la regresión y las pruebas de hipótesis.','Datos','167897'),
'578':('Cálculo, volumen 1','Límites, derivación, integración y sus aplicaciones. Con tablas de fórmulas y clave de respuestas.','Cálculo','55459b'),
'579':('Cálculo, volumen 2','Métodos de integración, ecuaciones diferenciales, series y coordenadas polares.','Cálculo','73529a'),
'580':('Cálculo, volumen 3','Curvas paramétricas, cálculo en varias dimensiones, campos vectoriales y ecuaciones diferenciales.','Cálculo','8a4a84'),
'534':('Física universitaria, vol. 1','Mecánica, fluidos, oscilaciones, ondas y sonido. Desde las unidades hasta las aplicaciones.','Física','235380'),
'547':('Física universitaria, vol. 2','Calor, termodinámica, electricidad, circuitos y magnetismo.','Física','126479'),
'548':('Física universitaria, vol. 3','Óptica, relatividad, estructura de la materia y cosmología.','Física','285786'),
'599':('Química, 2.ª ed.','Estructura atómica, enlaces, reacciones, soluciones, energía y química orgánica.','Química','a04334'),
}
def get(i):
    b=BY_ID[i]
    file=SRC/(i+'.pdf')
    if not file.is_file():
        with requests.get(b['pdf_url'],stream=True,timeout=300) as r:
            r.raise_for_status()
            with file.with_suffix('.part').open('wb') as w:
                for chunk in r.iter_content(262144): w.write(chunk)
            file.with_suffix('.part').replace(file)
    mf=SRC/(i+'.json')
    if not mf.is_file():
        r=requests.get('https://openstax.org/apps/cms/api/v2/pages/'+i+'/',timeout=45)
        r.raise_for_status(); mf.write_text(json.dumps(r.json(),ensure_ascii=False))
    return file,json.loads(mf.read_text())
def rgb(s):return tuple(x/255 for x in bytes.fromhex(s))
def header(pg,info,color):
    white=(1,1,1);ink=rgb('183449');accent=rgb(color)
    def say(x,y,s,fs=12,bold=False,tint=ink):
        pg.insert_text((x,y),s.replace('“','"').replace('”','"'),fontsize=fs,fontname='hebo' if bold else 'helv',color=tint)
    pg.draw_rect((0,0,612,340),fill=accent,color=None)
    # Motivo de andenes, creado especialmente para la colección.
    for n in range(6):
        x=350+n*31
        pg.draw_polyline([(x,340),(x,300-n*18),(x+34,276-n*18),(612,276-n*18)],color=white,width=2,stroke_opacity=.27)
    say(48,56,'KANTU PERÚ     /     BIBLIOTECA UNIVERSITARIA',12,True,white)
    title=info['title']
    if title.startswith('Física'): title=title.replace(', vol.',',\nvol.')
    elif title.startswith('Introducción'):title=title.replace(' a la',' a la\n').replace('\n ','\n')
    elif title.startswith('Estadística'):title=title.replace(' ','\n')
    for j,l in enumerate(title.split('\n')):say(48,159+52*j,l,42,True,white)
    say(48,300,'OpenStax   /   Rice University   /   '+str(info['year']),14,False,white)
    say(48,400,'AUTORÍA PRINCIPAL',11,True,accent)
    rect=pdf.Rect(48,418,550,496)
    rc=pg.insert_textbox(rect,info['authors'].replace('“','"').replace('”','"'),fontsize=17,fontname='helv',color=ink,lineheight=1.3)
    assert rc>0
    say(48,524,'EDICIÓN EDUCATIVA PARA DISPOSITIVOS MÓVILES',11,True,accent)
    lines=['El contenido de la obra es de sus autores y demás colaboradores.',
           'Se han sustituido la cubierta y las páginas preliminares de presentación,',
           'ajustado el índice, optimizado el PDF e incorporado la atribución al pie.',
           'Esta adaptación independiente se comparte con la licencia original.',
           'No implica aval de OpenStax, de Rice University ni de los autores.']
    for j,l in enumerate(lines):say(48,548+17*j,l)
    say(48,660,'© '+str(info['year'])+' Rice University   /   '+info['license'],13,True)
    say(48,682,info['licenseUrl'],11,False,accent)
    say(48,707,info['cite'],10,False,accent)
    for r,u in [((48,668,480,689),info['licenseUrl']),((48,691,550,714),info['url'])]:
        pg.insert_link({'kind':pdf.LINK_URI,'from':pdf.Rect(r),'uri':u})
def build(i,quality,dpi):
    src,meta=get(i)
    title,desc,subj,color=CONFIG[i]
    b=BY_ID[i]
    raw=pdf.open(src)
    lic=raw[3].get_text()
    assert 'Rice University' in lic and 'Creative Commons' in lic and ('Contenido' in raw[6].get_text() or 'Tabla de' in raw[6].get_text()),i
    noncomm=('NC-SA' in lic or 'NoComercial' in lic)
    assert noncomm or 'CC BY 4.0' in lic,i
    year=re.search('© *([0-9]{4})',lic).group(1)
    cite='https://openstax.org/details/'+b['slug']
    info=dict(id='b'+i,title=title,original=b['title'],intro=desc,subject=subj,year=year,color='#'+color,
              authors=', '.join(a['value']['name'] for a in meta['authors'] if a['value'].get('senior_author')),
              license='CC BY-NC-SA 4.0' if noncomm else 'CC BY 4.0',
              licenseUrl='https://creativecommons.org/licenses/'+('by-nc-sa' if noncomm else 'by')+'/4.0/',
              url=quote(cite,safe=':/'),cite=cite,online=b['webview_rex_link'],originalPdf=b['pdf_url'],
              sha256=hashlib.sha256(src.read_bytes()).hexdigest())
    toc=[[k,s.strip(),n-4] for k,s,n in raw.get_toc() if n>6 and s.strip() and s!='Blank Page']
    info['toc']=toc
    d=pdf.open()
    p=d.new_page(width=612,height=792)
    header(p,info,color)
    d.insert_pdf(raw,from_page=3,to_page=3,final=0)
    d.insert_pdf(raw,from_page=6)
    d.set_toc([[1,'Créditos y licencia',1],*toc])
    d.set_metadata(dict(author=info['authors']+' y colaboradores de OpenStax',title=b['title'],subject='© '+year+' Rice University. '+info['license']+' · Acceso gratuito en openstax.org',creator='Kantu Perú · edición educativa independiente'))
    info['pages']=len(d)
    assert len(d)==len(raw)-4
    # Añadimos la atribución exacta exigida incluso a las páginas en blanco.
    for n in range(len(d)):
        page=d[n]
        page.insert_text((page.rect.width-204,page.rect.height-17),'Acceso gratuito en openstax.org',fontsize=8,fontname='helv',color=rgb('334b62'))
    d.rewrite_images(dpi_threshold=dpi+35,dpi_target=dpi,quality=quality,lossless=False,bitonal=False)
    out=OUT/(info['id']+'.pdf')
    d.save(out,garbage=3,deflate=True,use_objstms=1)
    d.close()
    check=pdf.open(out)
    assert check.page_count==info['pages']
    assert len(check.get_toc())==len(toc)+1
    # Examina los destinos internos después de rehacer el índice.
    assert check[2].get_links()[0]['page']==raw[6].get_links()[0]['page']-4
    for t in toc:assert 1<=t[2]<=len(check)
    for n in [0,1,2,5,17,112,199,len(check)//2,len(check)-1]:
        pg=check[n]
        assert 'Acceso gratuito en openstax.org' in pg.get_text()
        assert len(pg.get_pixmap(matrix=pdf.Matrix(.33,.33)).samples)>0
    info['size']=out.stat().st_size
    (SRC/(info['id']+'.info')).write_text(json.dumps(info,ensure_ascii=False,indent=2))
    print(i,title,len(check),len(toc),info['license'],round(info['size']/1e6,2),'MB',flush=True)
def combine():
    books=[]
    for i in CONFIG:
        p=SRC/('b'+i+'.info')
        if p.exists():books.append(json.loads(p.read_text()))
    (META/'books.json').write_text(json.dumps(books,ensure_ascii=False,indent=1)+'\n')
    print(len(books),'tomos',sum(b['pages'] for b in books),'páginas',round(sum(b['size'] for b in books)/1e6,1),'MB')
if __name__=='__main__':
    a=argparse.ArgumentParser()
    a.add_argument('books',nargs='*')
    a.add_argument('--quality',type=int,default=93)
    a.add_argument('--dpi',type=int,default=245)
    a.add_argument('--only-combine',action='store_true')
    args=a.parse_args()
    if not args.only_combine:
        for id in (args.books or CONFIG):build(id,args.quality,args.dpi)
    combine()
