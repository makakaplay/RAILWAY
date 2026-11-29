from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--allow-file-access-from-files'])
    page=b.new_page(viewport={'width':390,'height':844},is_mobile=True,has_touch=True)
    errors=[]; page.on('pageerror',lambda e:errors.append(str(e)))
    html=(Path(__file__).resolve().parents[1]/'index.html').read_text()
    def load(data):
        import json
        stub='<script>Object.defineProperty(window,"localStorage",{configurable:true,value:{data:'+json.dumps(data)+',getItem(k){return this.data[k]??null},setItem(k,v){this.data[k]=v}}});</script>'
        page.set_content(html.replace('<script>',stub+'<script>',1))
    load({})
    page.locator('#lookOpen').click()
    for theme in ('steel','amber','night'):
        page.locator(f'[data-theme-pick="{theme}"]').click()
        assert page.locator('html').get_attribute('data-theme')==theme
        assert page.locator(f'[data-theme-pick="{theme}"]').get_attribute('aria-pressed')=='true'
    page.locator('[data-theme-pick="steel"]').click()
    page.locator('#lookVolume').evaluate("e=>{e.value=35;e.dispatchEvent(new Event('input'))}")
    page.locator('#lookEffects').click(); assert page.locator('html').get_attribute('data-motion')=='off'
    page.locator('#lookHaptic').click(); assert page.locator('#lookHaptic').get_attribute('aria-pressed')=='true'
    page.locator('#lookSound').click()
    data=page.evaluate('localStorage.data'); page2=b.new_page(viewport={'width':390,'height':844},is_mobile=True,has_touch=True);page2.on('pageerror',lambda e:errors.append(str(e)));page.close();page=page2;load(data);page.locator('#lookOpen').click()
    assert page.locator('html').get_attribute('data-theme')=='steel'
    assert page.locator('#lookVolume').input_value()=='35'
    assert page.locator('#lookEffects').get_attribute('aria-pressed')=='false'
    assert page.locator('#lookSound').get_attribute('aria-pressed')=='true'
    assert page.locator('#lookHaptic').get_attribute('aria-pressed')=='true'
    page.locator('#lookEffects').click();page.locator('#lookHaptic').click()
    page.screenshot(path='/tmp/rail19settings.png')
    page.locator('#lookBack').click();page.locator('#start').click();page.wait_for_timeout(1900)
    page.locator('#pause').click();page.locator('#lookOpen').click()
    elapsed=page.evaluate('elapsed');page.wait_for_timeout(180);assert page.evaluate('elapsed')==elapsed
    page.locator('[data-theme-pick="amber"]').click();page.locator('#lookBack').click();page.locator('#resume').click()
    page.evaluate("floatScore(150,470,'+125','#56dfb5');draw()")
    page.screenshot(path='/tmp/rail19play.png')
    page.set_viewport_size({'width':320,'height':568});page.wait_for_timeout(100)
    assert page.locator('#swD').is_visible();assert page.evaluate('document.documentElement.scrollHeight<=innerHeight')
    page.locator('#pause').click();page.locator('#menu').click();page.locator('#lookOpen').click()
    page.screenshot(path='/tmp/rail19small.png')
    assert page.locator('#lookBack').is_visible();page.locator('#lookBack').click()
    page.locator('#builderOpen').click();page.wait_for_timeout(120);assert page.locator('#bCanvas').is_visible();page.locator('#bExit').click()
    page.locator('#metroOpen').click();page.locator('#mGo').click();page.wait_for_timeout(120);assert page.locator('#mCanvas').is_visible();page.locator('#mExit').click()
    assert not errors,errors
    print('PASS simulated storage, theme settings persistence, pause, 320px viewport, builder, metro; JS errors:',errors)
    b.close()
