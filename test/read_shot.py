import sys,subprocess,time,os
from playwright.sync_api import sync_playwright
root=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
srv=subprocess.Popen([sys.executable,'-m','http.server','8768','-d',root],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
try:
  with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=b.new_context(viewport={'width':390,'height':800}).new_page(); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('http://localhost:8768/index.html'); pg.wait_for_timeout(500)
    pg.click('#readGuideHome>summary')
    for t in pg.query_selector_all('#readBodyHome .gsec>summary')[1:]: t.click()
    pg.wait_for_timeout(300); pg.screenshot(path='/tmp/r_full.png',full_page=True)
    # solve screen version
    pg.click('#btnDemo'); pg.wait_for_timeout(300)
    pg.wait_for_function("document.querySelector('#solverState').classList.contains('ok')",timeout=20000)
    pg.click('#btnSolve'); pg.wait_for_selector('#screen-solve:not([hidden])',timeout=20000)
    pg.click('#readGuide>summary'); pg.wait_for_timeout(300); pg.screenshot(path='/tmp/r_solve.png')
    print(errs)
finally: srv.terminate()
