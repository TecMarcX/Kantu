from figures import emofile, PICTOS
from catalog import *
import shutil
def copywords():
 gallery=DEST/'palabras';gallery.mkdir(exist_ok=True,parents=True)
 vocab=[]
 for r,line in enumerate((PERU/'ingles.tsv').read_text().splitlines()):
  theme,*values=line.split('|');items=[]
  for i,row in enumerate(values):
   pict,en,es=row.strip().split()
   id=f'voc{r:02d}{i:02d}'
   src=emofile(pict)
   if not src:raise ValueError((pict,row))
   image=gallery/(src.stem+'.svg')
   if not image.is_file():shutil.copyfile(src,image)
   items.append(dict(id=id,en=en.replace('_',' '),es=es.replace('_',' '),image='palabras/'+image.name))
  assert len({x['en'] for x in items})==len(items)
  vocab.append(dict(title=theme,items=items))
 # El material de cada edición solo incluye pictogramas todavía en uso.
 usados={Path(f['image']).name for t in vocab for f in t['items']}
 for imagen in gallery.glob('*.svg'):
  original=PICTOS/imagen.name
  if imagen.name not in usados and original.is_file() and not imagen.is_symlink() and imagen.read_bytes()==original.read_bytes():
   imagen.unlink()
 return vocab
if __name__=='__main__':print('Total',sum(len(d['items']) for d in copywords()))
def audio_examples(school):
 phrases={}
 source=PERU/'escucha.tsv'
 for line in '\n'.join(p.read_text() for p in [source,*sorted((PERU/'frases').glob('*.tsv'))]).strip().splitlines():
  if not line.strip():continue
  k,*parts=line.split('|')
  assert k not in phrases and all(x.strip() for x in parts),line
  phrases[k]=parts
 known=set()
 for d in school:
  if d['subject']!='Inglés':continue
  k=d['id'];known.add(k)
  if k.startswith('g01inv'):
   phrases[k]=[r['label'] for r in d['diagram']['items']]
  if d["grade"]<=10:assert k in phrases,k
 assert not phrases.keys()-known,phrases.keys()-known
 return phrases
