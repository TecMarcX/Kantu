"""Importa transcripciones de obras de dominio público. Las guías de lectura son de Kantu."""
from catalog import *
from bs4 import BeautifulSoup
import re,unicodedata as u,subprocess
folder=ROOT/'tmp/textos'
folder.mkdir(exist_ok=True,parents=True)
lect=[]
def download(f,url):
 p=folder/f
 if not p.is_file():
  subprocess.run(['curl','-fsSL','--retry','2','-o',str(p),url],check=True)
 return p.read_text(encoding='utf-8-sig').replace('\xa0',' ')
def clean(a):return re.sub(r'\s+',' ',a).strip()
def chapter(s):return s and s not in ('[editar]','[editar código]','editar')
def add(file,wiki,title,author,intro,q,guide):
 url='https://es.wikisource.org/wiki/'+wiki
 html=download(file,url)
 s=BeautifulSoup(html,'html.parser')
 assert s.select_one('link[rel="canonical"]')['href']==url
 content=s.select_one('.mw-parser-output')
 for a in content.select('.mw-editsection,.noprint,sup.reference'):a.decompose()
 body=[]
 for node in content.select('p,h2,h3,h4'):
  for br in node.select('br'):br.replace_with('\n\n')
  if node.name!='p' and not re.match('^[IVX]+$',node.get_text(strip=True)):continue
  for text in node.get_text().split('\n\n'):
   if chapter(clean(text)):body.append(clean(text))
 text='\n\n'.join(body)
 assert len(text)>3800,(file,len(text))
 lect.append(dict(id='lec'+file,title=title,author=author,intro=intro,text=text,challenge=q,guide=guide,credits='Obra original de dominio público. Transcripción de colaboradores de Wikisource en español. Se adaptó la presentación de párrafos. CC BY-SA 4.0 • https://creativecommons.org/licenses/by-sa/4.0/',url=url))
add('paco','Paco_Yunque','Paco Yunque','César Vallejo','Cuento publicado en 1951. Sigue a un niño en su primer día de escuela. Incluye escenas de maltrato y abuso de poder. Lectura con acompañamiento.','¿Quién recibe el reconocimiento por el trabajo de clase y qué sabe el lector que desconoce el maestro? Encuentra dos frases que lo demuestren.','Contrasta lo que le pasa al cuaderno de Paco con la decisión que se toma al final. Observa también qué hace Paco Fariña cuando ve una injusticia. Propón una intervención de un adulto que proteja al niño.')
add('valdelomar','El_caballero_Carmelo','El caballero Carmelo','Abraham Valdelomar','Cuento de 1913 sobre los recuerdos de infancia en la costa de Ica. La narración incluye una pelea de gallos y la muerte de un animal. Recomendado para secundaria.','¿Qué recuerdos hacen que el lector sienta cariño por Carmelo antes del desenlace? ¿Cómo valora el narrador la decisión de los adultos?','Marca una descripción del paisaje, una escena de familia y un detalle de Carmelo. Compáralos con las últimas líneas. Distingue la perspectiva del niño de la voz adulta que recuerda.')
add('pra','Discurso_en_el_Politeama','Discurso en el Politeama','Manuel González Prada','Discurso de 1888, recogido en Pájinas libres. Conserva rasgos de la ortografía del autor. Para secundaria y universidad.','¿Por qué el autor se dirige especialmente a la juventud? Localiza un contraste entre generaciones y explica su efecto.','Compara el comienzo y el cierre. Distingue diagnóstico, argumento y llamado a la acción. Contrasta sus juicios sobre la sociedad peruana con otra fuente del periodo de la reconstrucción nacional.')
def z(a):return ''.join(c for c in u.normalize('NFD',a.lower()) if c.isalnum())
def tidy(txt):
 return '\n\n'.join(clean(re.sub(r'_([^_\n]+)_',r'\1',p)).replace('_','').replace('--','—') for p in re.split(r'\n\s*\n',txt) if clean(p))
url='https://www.gutenberg.org/ebooks/21282'
s=download('ipalm','https://www.gutenberg.org/cache/epub/21282/pg21282.txt').splitlines()
ix=s.index('INDICE')
titles=[v for v in s[ix+1:] if v.strip()][:27]
begin=s.index('TRADICIONES PERUANAS',ix+2)+1
bounds=[next(j for j in range(begin,len(s)) if z(s[j])==z(v)) for v in titles]+[s.index('FIN',begin)]
guides=(PERU/'palma.txt').read_text().strip().splitlines()
assert len(guides)==len(titles)
for i,title in enumerate(titles):
 txt=tidy('\n'.join(s[bounds[i]+1:bounds[i+1]]))
 assert len(txt)>800 and 'GUTENBERG' not in txt
 q,guide=guides[i].split('|')
 lect.append(dict(id=f'lecp{i+1:02}',title=title,author='Ricardo Palma',intro='Tradiciones peruanas · Secundaria y universidad. El relato mezcla hechos, invención y valoraciones de su época. Algunos pasajes reflejan violencia o prejuicios históricos.',text=txt,challenge=q,guide=guide,credits='Obra de dominio público. Transcripción de Chuck Greif y el equipo de Distributed Proofreading. Adaptación tipográfica. Guía didáctica de Kantu Perú.',url=url))
 if i+1==25:
  # La transcripción base intercala aquí parte del párrafo siguiente sobre Lima.
  error='no alcanzó al número de doscientos once años, contados desde la fundación de la ciudad por las olas.'
  cotejo='no alcanzó al número de doscientos el de los que salvaron de perecer arrastrados por las olas.'
  assert txt.count(error)+txt.count(cotejo)==1
  if error in txt:
   lect[-1]['text']=txt.replace(error,cotejo)
   lect[-1]['credits']+=' Se restituyó el final de la oración sobre los sobrevivientes del Callao según la transcripción de colaboradores de Wikisource en español, https://es.wikisource.org/wiki/Conversi%C3%B3n_de_un_libertino (CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0/).'
print('Lecturas',len(lect),'palabras',sum(len(d['text'].split()) for d in lect))
savej(PERU/'lecturas.json',lect)

