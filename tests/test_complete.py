from pathlib import Path
from playwright.sync_api import sync_playwright
import json
html=(Path(__file__).resolve().parents[1]/'index.html').read_text()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':390,'height':844},is_mobile=True,has_touch=True)
    errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    def load(data):
        stub='<script>window.requestAnimationFrame=()=>0;Object.defineProperty(window,"localStorage",{configurable:true,value:{data:'+json.dumps(data)+',getItem(k){return this.data[k]??null},setItem(k,v){this.data[k]=v}}});</script>'
        page.set_content(html.replace('<script>',stub+'<script>',1))
    load({'railway.core.best14':'321'})
    page.locator('#careerOpen').click()
    assert page.locator('.ach').count()==12
    assert page.locator('.ach.earned').count()==0
    page.screenshot(path='/tmp/rail20career.png')
    page.locator('#menu').click()
    page.locator('[data-difficulty=relaxed]').click()
    assert page.locator('[data-difficulty=relaxed]').get_attribute('aria-pressed')=='true'
    page.locator('#start').click()
    result=page.evaluate('''()=>{const ok=(x,m)=>{if(!x)throw Error(m)};ok(best===0,'separate relaxed best');ok(interval()>6.5,'relaxed gap');for(let i=0;i<10;i++){const t={id:i+99,type:types[0],dest:destinations[0],due:100};arrive(t,'L');}ok(career.endless.deliveries===10&&career.endless.punctual===10,'delivery accounting');ok(career.endless.bestStreak===10,'streak');ok(earnedCareer.has('Безупречная серия'),'achievement');lose('Столкновение',100,100);ok(streak===0&&career.endless.collisions===1,'collision');tick(.5);let old=careerClock.endless;pause();tick(5);ok(careerClock.endless===old,'pause time');resume();careerTime('endless',10);careerFlush();ok(career.endless.seconds>=10,'time');const relaxedBest=best;lose('error',1,1);lose('error',1,1);ok(career.endless.finished===1,'finish');showMenu();difficulty='expert';beginEndless();ok(interval()<6.5&&best===0,'expert');showMenu();difficulty='normal';beginEndless();ok(best===321&&interval()===6.5,'legacy best and gap');showMenu();return {relaxedBest,records:career.endless,achievements:[...earnedCareer]};}''')
    print(result)
    # Campaign and company regression using deliberately serialized dispatch.
    result=page.evaluate('''()=>{const results=[];function auto(){for(const t of trains){const p=pathBetween(t.to,t.dest.id);if(p&&p.length>1&&choices[t.to])sw[t.to]=choices[t.to].indexOf(p[1]);}held.I=held.J=true;if(!trains.length){const src=['I','J'].filter(s=>waiting[s].length).sort((a,b)=>waiting[a][0].at-waiting[b][0].at)[0];if(src)held[src]=false;}tick(.04);}for(let k=0;k<campaigns.length;k++){if(!beginChapter(k))throw Error('chapter locked');for(let i=0;i<4000&&state==='playing';i++)auto();results.push([state,delivered,campaignProgress[k].stars]);}showMenu();beginCompany();for(let i=0;i<2300&&state==='playing';i++)auto();return {chapters:results,company:{state,delivered,net:shiftNet(),starts:career.company.starts,finished:career.company.finished},stars:totalStars()};}''')
    print(result); assert all(x[0]=='won' for x in result['chapters']);assert result['company']['state']=='companyResult'
    page.evaluate('showMenu()');page.locator('#builderOpen').click();page.locator('#bStart').click();page.locator('#bEdit').click();assert page.evaluate('career.builder.starts===1&&career.builder.finished===1');page.locator('#bExit').click()
    page.locator('#metroOpen').click();page.locator('#mGo').click();page.evaluate('metro.reset(123); for(let i=0;i<1200;i++){for(let k=0;k<3;k++)for(let s=0;s<2;s++)if(metro.canDispatch(k,s))metro.dispatch(k,s);metro.step(.025)}');assert page.evaluate('career.metro.metroPassengers===metro.inspect().done&&career.metro.metroPassengers>0');page.locator('#mExit').click()
    page.locator('#careerOpen').click();page.screenshot(path='/tmp/rail20career_filled.png');assert page.locator('.ach.earned').count()>=4
    data=page.evaluate('localStorage.data');page2=b.new_page(viewport={'width':320,'height':568},is_mobile=True,has_touch=True);page2.on('pageerror',lambda e:errors.append(str(e)));page.close();page=page2;load(data);page.locator('#careerOpen').click();assert page.locator('.ach.earned').count()>=4;assert page.evaluate('career.endless.deliveries===10');page.locator('#menu').scroll_into_view_if_needed();page.screenshot(path='/tmp/rail20career_small.png');page.locator('#menu').click();page.locator('#start').click();page.evaluate('draw()');assert page.locator('#swD').is_visible();assert page.evaluate('document.documentElement.scrollHeight<=innerHeight');assert not errors,errors
    print('PASS career, 12 achievements, difficulty, 5 chapters, company, builder, metro accounting, simulated persistence, mobile UI; JS errors:',errors)
    b.close()
