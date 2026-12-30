from colecciones import *
# Las publicaciones se conservan enteras, con sus páginas de créditos.
def authorize(s,k,expect):
 dest=BUNDLES/(s+'.json');items=read(dest)
 d=next(t for t in items if t['id']=='pub_'+k)
 src=CACHE/(k+'.pdf');assert src.stat().st_size==d['size'] and sha(src)==d['sha256']
 content=' '.join(src.with_suffix('.txt').read_text().split())
 match=re.search(expect,content,flags=re.I)
 assert match,(s,k)
 perm=match.group()
 if k=='len08':
  d['org']='UNESCO y Ministerio de Cultura del Perú'
  d['licenseUrl']='https://creativecommons.org/licenses/by-nc-sa/3.0/igo/'
  perm='© UNESCO y Ministerio de Cultura del Perú, 2026. CC BY-NC-SA 3.0 IGO. PDF íntegro, sin cambios.'
 else:perm=perm.rstrip('.')+'.'
 path=DEST/src.name
 if not path.exists() or sha(path)!=d['sha256']:shutil.copyfile(src,path)
 d.update(permission=perm,pdf='archivo/'+src.name)
 write(dest,items)
 print(k,round(d['size']/1e6,1),perm[:80],flush=True)
def sync():
 for name,ids in [('peru','inter96'),('cultura','len04 len06 len07 len16 doc12 doc13 doc17 div14 div15')]:
  for k in ids.split():authorize(name,k,'Se permite la reproducción de esta obra siempre y cuando se cite la fuente(?: original)?')
 authorize('cultura','len08','CC-BY-NC-SA 3.0 IGO')
def caslit():
 for k in ['lita2530','lita2831','litc3730']:
  authorize('caslit',k,'Esta edición es gratuita y su uso es de libre circulación[.](?: Está prohibida su comercialización[.])?')
 authorize('caslit','litc4030','Su acceso y circulación son libres y no puede ser utilizada con fines lucrativos[.] Para todo uso de esta edición, deberá citarse la fuente[.]')
if __name__=='__main__':
 sync()
 if (BUNDLES/'caslit.json').exists():caslit()
