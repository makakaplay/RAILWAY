from pathlib import Path
from playwright.sync_api import sync_playwright
from functools import partial
import threading,http.server,json
from PIL import Image,ImageOps,ImageDraw
root=Path(__file__).resolve().parents[1]
shots=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']); ctx=b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,device_scale_factor=1); page=ctx.new_page(); errors=[]; page.on('pageerror',lambda e:errors.append(str(e))); page.set_content((root/'index.html').read_text().replace('<script>', '<script>Object.defineProperty(window,"localStorage",{value:{data:{},getItem(k){return this.data[k]??null},setItem(k,v){this.data[k]=v}}});</script><script>',1))
 for label,w,h in [('iphone-p',390,844),('iphone-l',844,390),('ipad-p',820,1180),('ipad-l',1180,820),('split',507,820),('desktop',1440,900)]:
  page.set_viewport_size({'width':w,'height':h});page.evaluate('showMenu()');page.locator('#start').tap();page.wait_for_timeout(100)
  def bounds(sel):
   r=page.locator(sel).bounding_box(); assert r and r['width']>0 and r['height']>0,(label,sel,r); assert r['x']>=-1 and r['y']>=-1 and r['x']+r['width']<=w+1 and r['y']+r['height']<=h+1,(label,sel,r); return r
  for sel in ['#app header','#map','#swD','#sig4','#priority','#app footer']: bounds(sel)
  assert page.evaluate('document.documentElement.scrollHeight<=innerHeight && document.documentElement.scrollWidth<=innerWidth')
  page.evaluate('pause()');page.evaluate('resume()');page.locator('#swA').tap(); before=page.evaluate('({state,sw:sw.A,delivered,points})');page.set_viewport_size({'width':h,'height':w});page.wait_for_timeout(80);after=page.evaluate('({state,sw:sw.A,delivered,points})');assert before==after,(before,after);page.set_viewport_size({'width':w,'height':h});page.wait_for_timeout(50)
  dest=f'/tmp/rail-{label}-rail.png';page.screenshot(path=dest);shots.append((label+' rail',dest));page.evaluate('showMenu()');page.locator('#metroOpen').tap();page.locator('#mGo').tap();page.wait_for_timeout(100);bounds('#mCanvas');bounds('#mD21');page.locator('#mD00').tap(); assert page.evaluate('metro.inspect().trains.length')>=1;dest=f'/tmp/rail-{label}-metro.png';page.screenshot(path=dest);shots.append((label+' metro',dest));page.locator('#mExit').tap();page.locator('#builderOpen').tap();page.wait_for_timeout(50);bounds('#bCanvas');bounds('#bStart');dest=f'/tmp/rail-{label}-builder.png';page.screenshot(path=dest);shots.append((label+' builder',dest));page.locator('#bExit').tap(); print(label,'PASS')
 assert not errors,errors; print("JS errors",errors); b.close()
