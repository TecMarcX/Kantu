from pathlib import Path
from playwright.sync_api import sync_playwright
import shutil
ROOT=Path(__file__).resolve().parents[1];BASE=ROOT/'out/assets';TMP=ROOT/'tmp/ui';TMP.mkdir(exist_ok=True)
p=sync_playwright().start()
browser=p.chromium.launch(executable_path=shutil.which('chromium'),headless=True,args=['--no-sandbox','--disable-gpu','--disable-dev-shm-usage'])
page=browser.new_page(viewport={'width':390,'height':844},device_scale_factor=1,is_mobile=True,has_touch=True)
page.on('pageerror',lambda err:print('ERROR',err))
page.on('console',lambda msg:print('Console',msg.text[:140]) if msg.type=='error' else None)
def assets(route):
 f=BASE/route.request.url.split('net/')[-1].split('?')[0]
 if f.is_file():route.fulfill(path=str(f))
 else:route.fulfill(status=404,body='')
page.route('https://appassets.androidplatform.net/**',assets)
def screenshot(name):
 page.evaluate('document.fonts.ready')
 page.wait_for_timeout(200)
 page.screenshot(path=str(TMP/(name+'.png')))
def openpage(width=390,height=844):
 page.set_viewport_size({'width':width,'height':height})
 page.goto('https://appassets.androidplatform.net/index.html',wait_until='load')
 page.wait_for_timeout(100)
 page.wait_for_selector('#nav button',timeout=5000)
def button(s):page.get_by_role('button',name=s,exact=True).first.click(timeout=3000)
def click(s):page.locator(s).first.click(timeout=3000)
if __name__=='__main__':
 openpage();screenshot('home')
 click('.course-tile');screenshot('course')
 click('.topic-row');screenshot('topic')
 button('Inicio');button('Admisión');screenshot('adm')
 button('Universidad');screenshot('uni')
 button('Colegio');button('Biblioteca');screenshot('library')
 button('Práctica');screenshot('practice')
 button('Mi avance');screenshot('progress')
 for w,h in [(320,700),(360,800),(412,900),(768,1024),(1000,840)]:
  openpage(w,h);screenshot('home'+str(w))
 browser.close();p.stop()
