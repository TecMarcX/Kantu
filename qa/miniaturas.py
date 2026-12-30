from screens import *
import json
arr=json.load(open(ROOT/'tmp/photos/credits.json'))
for i in range(0,len(arr),40):
 rows=arr[i:i+40]
 markup='<style>body{font:13px sans-serif;display:grid;grid-template-columns:repeat(5,1fr);gap:8px;}img{height:97px;object-fit:contain;width:100%}div{text-align:center}</style>'+''.join('<div><img src="'+('https://appassets.androidplatform.net/'+d['image'])+'">'+d['id']+'</div>' for d in rows)
 f=TMP/'thumb.html';f.write_text(markup)
 page.set_viewport_size({'width':765,'height':1060})
 page.set_content(markup,wait_until='load')
 page.screenshot(path=str(TMP/('photos'+str(i)+'.png')))
browser.close();p.stop()
