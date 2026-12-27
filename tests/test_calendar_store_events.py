from fonts import route
from playwright.sync_api import sync_playwright
from fonts import HERE,URL as U,CHROME
R=lambda n,ok:print('ok ' if ok else 'FAIL',n)
with sync_playwright() as p:
    b=p.chromium.launch(**CHROME); c=b.new_context(viewport={'width':390,'height':760},device_scale_factor=2,has_touch=True); route(c)
    pg=c.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:m.type=='error' and errs.append(m.text)); J=pg.evaluate; W=pg.wait_for_timeout
    raw=open(HERE+'saves/part3.json').read()
    pg.goto(U); W(200); J("r=>{localStorage.setItem('tattletide_save_v1',r);Game.SaveManager.save=()=>{}}",raw); pg.reload(); W(400)
    R('part3 save loads',J("Game.state.coins==432&&Game.state.version==8&&Game.state.story.zones.sign=='tile'&&Game.state.daily.claimed==0&&Game.state.events.lantern.end>Date.now()"))
    R('badges show',pg.locator('#btnDaily.hot').count()==1 and pg.locator('#btnStore.hot').count()==1 and pg.locator('#btnEvents.hot').count()==1)
    close=lambda:(pg.click('#dlgLoot .btn'),W(150))
    pg.click('#btnDaily'); W(300); pg.screenshot(path='shots/d1.png'); R('30 tiles',pg.locator('.dayt').count()==30 and pg.locator('.dayt.now').count()==1)
    co=J('Game.state.coins'); pg.click('.dayt.now'); W(300); pg.screenshot(path='shots/d2.png'); R('claim day 1',J('Game.state.coins')==co+50); close(); R('one claim a day',pg.locator('#btnClaim').is_disabled() and pg.locator('.dayt.got').count()==1)
    pg.click('[data-act=nextLogin]'); R('simulate unlocks day 2',pg.inner_text('#btnClaim')=='Claim day 2')
    J("(()=>{for(let i=0;i<200;i++){const k=Game.state.board.findIndex(c=>c.state=='occupied'&&c.item.kind=='item');if(k<0)break;Game.state.board[k]={state:'empty',item:null}}})()")
    for d in range(2,30): pg.click('#btnClaim'); close(); pg.click('[data-act=nextLogin]')
    R('day 30 up',pg.inner_text('#btnClaim')=='Claim day 30' and pg.locator('.dayt.jack.now').count()==1); W(200); pg.screenshot(path='shots/d3.png'); g=J('Game.state.gems'); pg.click('.dayt.jack'); W(500); pg.screenshot(path='shots/d4.png'); R('jackpot',J('Game.state.gems')==g+10 and J("[...Game.state.board.map(c=>c.item),...Game.state.mail].some(i=>i&&i.chain=='storm'&&i.tier==4)&&[...Game.state.board.map(c=>c.item),...Game.state.mail].some(i=>i&&(i.chain=='tea'||i.chain=='bake')&&i.tier>=4)")); close()
    R('board complete',pg.locator('.dayt.got').count()==30); pg.click('[data-act=nextLogin]'); R('restarts at day 1',pg.inner_text('#btnClaim')=='Claim day 1'); pg.click('#dlgDaily [data-close]')
    J("Game.state.board.forEach((c,i)=>{if(c.state=='occupied'&&c.item.kind=='item')Game.state.board[i]={state:'empty',item:null}});Game.state.mail=[];Game.state.gems=0;Game.Render.all()")
    pg.click('[aria-label="Get coins"]'); W(300); pg.screenshot(path='shots/d5.png'); e=J('Game.state.energy'); pg.click('#btnGift'); W(100); R('gift +25 & T2',J('Game.state.energy')==e+25 and J("Game.state.board.filter(c=>c.state=='occupied'&&c.item.tier==2).length")==1); close(); R('gift countdown',pg.locator('#btnGift').is_disabled() and pg.inner_text('#btnGift').startswith(('23:59','24:00')))
    pg.click('[data-id=e50]'); R('no gems no buy',J('Game.state.energy')==e+25); pg.click('[data-act=testGems]'); R('+50 gems',J('Game.state.gems')==50)
    pg.click('[data-id=e50]'); W(80); close(); pg.click('[data-id=e100]'); W(80); close(); R('energy packs',J('Game.state.energy')==e+175 and J('Game.state.gems')==22); n=J("Game.state.board.filter(c=>c.state=='occupied').length"); pg.click('[data-id=crate]'); W(400); pg.screenshot(path='shots/d6.png'); close(); R('crate 3 food T3-5',J("Game.state.board.filter(c=>c.state=='occupied').length")==n+3 and J('Game.state.gems')==7); pg.click('#dlgShop [data-close]')
    # events through real play
    J("Game.state.mini.on=['lantern','catch']")
    J("Game.state.board[30]={state:'occupied',item:Game.mkItem('tea',3)};Game.state.board[31]={state:'occupied',item:Game.mkItem('tea',3)};Game.state.events.lantern={end:Game.clock()+864e5,count:0,opened:[]};Game.Render.all()")
    def xy(i): r=pg.locator('.tile').nth(i).bounding_box(); return r['x']+r['width']/2,r['y']+r['height']/2
    pg.mouse.move(*xy(30)); pg.mouse.down(); pg.mouse.move(*xy(31),steps=6); pg.mouse.up(); W(300); R('T4 merge turns reel',J('Game.state.events.catch.points')==1)
    J("(()=>{const o=Game.state.orders[0];o.items.forEach((w,k)=>Game.state.board[43+k]={state:'occupied',item:Game.mkItem(w.chain,w.tier)});Game.Render.all()})()"); pg.locator('.card.ready').first.click(); W(900); R('order lights lantern',J('Game.state.events.lantern.count')>=1)
    J("Game.state.events.lantern.count=16;Game.state.events.catch.points=5"); pg.click('#btnEvents'); pg.click('[data-ev=lantern]'); W(300); pg.screenshot(path='shots/d7.png'); g=J('Game.state.gems'); pg.locator('[data-act=chest]:not(:disabled)').nth(1).click(); W(150); close(); R('chest 15',J('Game.state.gems')==g+3 and J('Game.state.events.lantern.opened.length')==1)
    pg.click('#evBack'); pg.click('[data-ev=catch]'); W(300); pg.screenshot(path='shots/d8.png'); pg.click('#dlgEvents [data-close]')
    J("Game.state.events.catch.points=7;Game.state.board[50]={state:'occupied',item:Game.mkItem('tea',4)};Game.state.board[51]={state:'occupied',item:Game.mkItem('tea',4)};Game.Render.all()"); g=J('Game.state.gems'); pg.mouse.move(*xy(50)); pg.mouse.down(); pg.mouse.move(*xy(51),steps=6); pg.mouse.up(); W(1200); R('catch pays',J('Game.state.gems')==g+5 and J('Game.state.events.catch.round')==1 and J('Game.state.events.catch.points')==1); pg.screenshot(path='shots/d9.png')
    J("Game.state.daily.offset++"); W(600); pg.click('#btnEvents'); pg.click('[data-ev=lantern]'); W(100); R('timer ends','up' in pg.inner_text('#evClock')); pg.click('[data-act=chest]:not(:disabled)'); W(100); close(); pg.click('[data-act=newNight]'); W(100); R('restart event',J('Game.state.events.lantern.count')==0 and pg.inner_text('#evClock').startswith(('23:59','24:00')) or pg.inner_text('#evClock')=='24:00:00'); pg.click('#dlgEvents [data-close]')
    s0=J('JSON.stringify([Game.state.daily,Game.state.shop,Game.state.events])'); J('Game.commit()'); pg.reload(); W(400); R('all persists',s0==J('JSON.stringify([Game.state.daily,Game.state.shop,Game.state.events])'))
    pg.click('[data-act=settings]'); W(200); 
    if pg.locator('#debug').is_hidden(): pg.click('#swDebug')
    W(200); pg.screenshot(path='shots/d10.png'); g=J('Game.state.gems'); o=J('Game.state.daily.offset'); pg.click('#btnGems'); pg.click('#btnDay'); R('debug tools',J('Game.state.gems')==g+50 and J('Game.state.daily.offset')==o+1); pg.click('[data-act=help]'); W(250); pg.screenshot(path='shots/d11.png'); pg.click('#dlgHelp [data-close]'); pg.click('#dlgSettings [data-close]')
    pg.click('[data-tab=story]'); W(400); R('hello banner',pg.locator('#hello').is_visible()); pg.screenshot(path='shots/d12.png')
    pg.click('#hello button') if pg.locator('#talk').is_hidden() else None; W(400); R('hello dismissed',pg.locator('#hello').is_hidden()); pg.click('[data-tab=board]'); pg.click('[data-tab=story]'); R('stays away',pg.locator('#hello').is_hidden())
    print('errors',errs)
