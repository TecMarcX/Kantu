from screens import *
errors=[]
page.on('pageerror',lambda e:errors.append(str(e)))
page.on('response',lambda r:errors.append(r.url) if r.status>=400 else None)
def buttonpart(s):page.get_by_role('button',name=s,exact=False).first.click(timeout=4000)
try:
 openpage()
 assert page.locator('.course-tile[data-course="Inglés"]').count()==0
 click('.electives summary')
 button('Añadir Inglés a este grado')
 buttonpart('Inglés')
 click('details.projects summary')
 buttonpart('Mi vocabulario')
 screenshot('vocabulario')
 menu=page.locator('#words-select')
 n=menu.locator('option').count()-1
 assert n>=42
 for g in range(n):
  menu.select_option(str(g))
  click('button.word-picture')
  assert page.locator('.word-picture img').evaluate('async el=>{await el.decode();return el.naturalWidth>0}')
  assert page.locator('body').evaluate('x=>x.scrollWidth<=innerWidth')
 button('Reconocer')
 screenshot('vocabulario-test')
 for j in range(8):
  click('.alt')
  page.wait_for_selector('#vocab-feedback',timeout=3000)
  click('#vocab-feedback .solid')
 assert 'respuestas correctas' in page.locator('body').inner_text()
 assert not errors,errors
 print(n,'grupos y una prueba de inglés verificados')
finally:
 browser.close();p.stop()
