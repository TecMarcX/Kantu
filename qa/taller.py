from screens import *
import re
errors=[]
page.on('pageerror',lambda e:errors.append(str(e)))
page.on('response',lambda r:errors.append(r.url) if r.status>=400 else None)
def buttonpart(s):page.get_by_role('button',name=s,exact=False).first.click(timeout=4500)
try:
 openpage()
 buttonpart('Arte y Cultura')
 click('details.projects summary')
 buttonpart('Taller de patrones')
 page.wait_for_selector('#pixel5')
 assert page.locator('#pixel4').bounding_box()['height']>=30
 button('Comprobar')
 page.wait_for_selector('.pinpoint')
 screenshot('taller')
 for mode in ['Reflejar','Repetir']:
  button(mode)
  def done():return page.evaluate("""m=>{
    let t=[...document.querySelectorAll('.pot-pixel')].map(e=>e.style.backgroundColor)
    let colors=[...document.querySelectorAll('.pot-color')].map(e=>e.style.backgroundColor)
    return t.map((c,k)=>{if(k%8<4)return -1;let other=m==='Reflejar'?k+7-2*(k%8):k-4;return c===t[other]?-1:colors.indexOf(t[other]);});
  }""",mode)
  for i,c in enumerate(done()):
   if c<0:continue
   page.locator('.pot-color').nth(c).click()
   click('#pixel'+str(i))
  assert set(done())=={-1},done()
  button('Comprobar')
  page.wait_for_selector('.loom-result')
  screenshot('taller-ok')
  button('Otro diseño')
 button('Crear')
 button('Pino');click('#pixel15')
 assert 'Pino' in page.locator('#pixel15').get_attribute('aria-label')
 button('Deshacer');assert 'Marfil' in page.locator('#pixel15').get_attribute('aria-label')
 loc=page.locator('#pixel16').bounding_box()
 page.mouse.move(loc['x']+10,loc['y']+10)
 page.mouse.down()
 page.mouse.move(loc['x']+loc['width']*6,loc['y']+10,steps=24)
 page.mouse.up()
 assert 'Pino' in page.locator('#pixel19').get_attribute('aria-label')
 with page.expect_download(timeout=3800) as log:
  button('Guardar mi diseño')
 assert log.value.suggested_filename.endswith('.png')
 assert not errors,errors
 print('Reflexión, repetición, dedo, deshacer y guardado PNG verificados.')
finally:
 browser.close();p.stop()
