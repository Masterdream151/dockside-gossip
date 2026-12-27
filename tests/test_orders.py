import json
from fonts import route
from playwright.sync_api import sync_playwright
from fonts import HERE,URL as U,CHROME
R=lambda n,ok:print('ok ' if ok else 'FAIL',n)
with sync_playwright() as p:
    b=p.chromium.launch(**CHROME)
    c=b.new_context(viewport={'width':390,'height':760},device_scale_factor=2,has_touch=True); route(c)
    pg=c.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e))); J=pg.evaluate
    W=pg.wait_for_timeout
    # genuine Part 1 save carried over
    raw=open(HERE+'saves/part1.json').read()
    pg.goto(U); W(400); J("(r)=>{localStorage.setItem('tattletide_save_v1',r);Game.SaveManager.save=()=>{}}",raw); pg.reload(); W(500)
    R('part1 save loads',J("Game.state.coins==777&&Game.state.version==7&&Game.state.storage.unlocked==4&&Game.state.orders.length>=3"))
    J("localStorage.clear();Game.SaveManager.save=()=>{}"); pg.reload(); W(700); pg.screenshot(path='shots/b1.png')
    def xy(i):
        r=pg.locator('.tile').nth(i).bounding_box(); return r['x']+r['width']/2,r['y']+r['height']/2
    def drag(a,to):
        pg.mouse.move(*xy(a)); pg.mouse.down(); pg.mouse.move(xy(a)[0]+12,xy(a)[1]); pg.mouse.move(*to,steps=6); pg.mouse.up(); W(420)
    def tap(i): pg.mouse.click(*xy(i))
    put=lambda i,ch,t:J(f"Game.state.board[{i}]={{state:'occupied',item:Game.mkItem('{ch}',{t})}};Game.Render.all()")
    cell=lambda i:J(f"(c=>c.state+':'+(c.item?(c.item.gen||c.item.chain+c.item.tier):''))(Game.state.board[{i}])")
    R('3 orders',J("document.querySelectorAll('.card').length")==3 and pg.locator('.card.ready').count()==0)
    drag(43,xy(44)); R('order ready live',pg.locator('.card.ready').count()==1 and J("document.querySelectorAll('.tile.want').length")==1); W(300); pg.screenshot(path='shots/b2.png')
    co=J('Game.state.coins'); pay=J('Game.state.orders[0].coins'); pg.click('.card.ready .pays'); W(180); pg.screenshot(path='shots/b3.png'); W(1500)
    R('serve',J('Game.state.coins')==co+pay and cell(44)=='empty:' and J('Game.state.orders.length')==3 and J("document.querySelectorAll('.card').length")==3 and pg.inner_text('#coinTxt')==str(co+pay))
    R('order tiers fair',J("(()=>{for(let k=0;k<400;k++){const o=Game.Orders.make(k%2);for(const w of o.items){const s=Game.state;if(w.tier>(s.seen[w.chain]||1)+1||w.tier>=Game.ITEMS[w.chain].tiers.length||w.chain=='storm')return false}}return true})()"))
    # storm chain
    put(30,'storm',1); put(31,'storm',1); drag(30,xy(31)); R('storm merges',cell(31)=='occupied:storm2')
    J('Game.state.energy=50;Game.Render.all()'); W(100); pg.screenshot(path='shots/b4.png'); W(500); 
    pg.mouse.dblclick(*xy(31)); W(80); R('double tap +15',J('Game.state.energy')==65 and cell(31)=='empty:'); W(600)
    put(31,'storm',4); tap(31); pg.click('[data-act=collect]'); R('collect +100 overflow',J('Game.state.energy')==165)
    n=J("(()=>{let n=0;for(let k=0;k<4000;k++){const s=Game.state;s.generators.kettle.used=0;s.energy=100;s.board[40]={state:'empty',item:null};s.board[41]={state:'empty',item:null};const r=Game.fireRule(56);if(r.bonus&&r.bonus.item.chain=='storm')n++;s.board[r.to]={state:'empty',item:null};if(r.bonus)s.board[r.bonus.to]={state:'empty',item:null}}Game.Render.all();return n/4000})()"); print('bonus rate',n); R('~2% bonus',.01<n<.032)
    # auto order
    J("Game.state.player={level:9,xp:0}"); put(30,'bake',7); put(31,'bake',7); drag(30,xy(31)); W(300)
    R('golden order first',J("Game.state.orders[0].auto&&Game.state.orders[0].items[0].tier==8&&document.querySelector('#orders').firstElementChild.classList.contains('auto')")); J("Game.Render.all()"); W(500); pg.screenshot(path='shots/b5.png')
    g=J('Game.state.gems'); co=J('Game.state.coins'); gp=J('Game.state.orders[0].coins'); pg.click('.card.auto .pays'); W(1300); R('golden pays + gem',J('Game.state.gems')==g+1 and J('Game.state.coins')==co+gp)
    # storage
    put(30,'tea',3); d=pg.locator('#dock').bounding_box(); drag(30,(d['x']+20,d['y']+20)); R('drag to crate',cell(30)=='empty:' and J("Game.state.storage.slots[0].tier==3")); 
    put(30,'tide',2); 
    if J('Game.ui.selected')>=0: J('Game.ui.selected=-1')
    tap(30); pg.click('[data-act=store]'); R('store button',J("Game.state.storage.slots[1].chain=='tide'") and pg.inner_text('#dockTxt')=='2/4')
    drag(56,(d['x']+20,d['y']+20)); R('generator refuses crate',cell(56)=='occupied:kettle')
    pg.click('#dock'); W(350); pg.screenshot(path='shots/b6.png'); sl=pg.locator('.slot')
    sl.nth(0).click(); W(450); R('click takes out',J("!Game.state.storage.slots[0]") and J("Game.state.board.some(c=>c.state=='occupied'&&c.item.chain=='tea'&&c.item.tier==3)"))
    bx=sl.nth(1).bounding_box(); pg.mouse.move(bx['x']+15,bx['y']+15); pg.mouse.down(); W(520); pg.mouse.up(); W(100); R('hold shows info',J('Game.ui.slot')==1 and pg.locator('[data-act=sell]').count()==1)
    pg.click('[data-act=sell]'); pg.click('[data-act=undo]'); R('sell+undo from crate',J("Game.state.storage.slots[1].chain=='tide'"))
    J('Game.state.gems=20'); sl.nth(5).click(); R('locked in order',pg.locator('[data-act=unlock]').count()==0); sl.nth(4).click(); W(60); pg.screenshot(path='shots/b7.png'); pg.click('[data-act=unlock]'); R('unlock 15',J('Game.state.storage.unlocked')==5 and J('Game.state.gems')==5)
    pg.click('#dock'); W(350)
    # undo persists over selection, dies on move
    put(30,'tea',4); J('Game.ui.selected=-1'); tap(30); pg.click('[data-act=sell]'); tap(32); W(50); R('undo persists on select',pg.locator('#undo').is_visible()); pg.click('#undo'); R('undo works',cell(30)=='occupied:tea4')
    pg.click('[data-act=sell]'); put(31,'tea',5); drag(31,xy(30)); R('move clears undo',not J('Game.ui.sold'))
    # full board: gift goes to mail
    J("Game.state.player={level:1,xp:25};Game.state.energy=12;Game.state.board.forEach((c,i)=>{if(c.state=='empty')Game.state.board[i]={state:'occupied',item:Game.mkItem('honey',6)}});Game.state.board[30]={state:'occupied',item:Game.mkItem('tide',2)};Game.state.board[31]={state:'occupied',item:Game.mkItem('tide',2)};Game.Render.all()")
    g=J('Game.state.gems'); drag(30,xy(31)); W(1300); R('level modal',J("document.querySelector('#dlgLevel').open") and J('Game.state.player.level')==2 and J('Game.state.energy')==100 and J('Game.state.gems')==g+5); R('gift on tile',cell(30)=='occupied:storm1'); pg.screenshot(path='shots/b8.png'); pg.click('#dlgLevel .btn'); W(300); R('4 orders at lvl 2',J("Game.state.orders.filter(o=>!o.auto).length")==4)
    J("Game.giveItem(Game.mkItem('storm',1))"); R('mail waits',J('Game.state.mail.length')==1); J("Game.state.board[10]={state:'empty',item:null}"); W(700); R('mail delivered',J('Game.state.mail.length')==0 and cell(10)=='occupied:storm1')
    pg.click('#btnMute'); R('mute',not J('Game.state.settings.sound')); pg.click('#btnMute')
    J("for(const k of ['tap','drop','spawn','merge','free','serve','coin','energy','ready','levelUp','error'])sfx[k]()")
    pg.reload(); W(300); R('state survives reload',J("Game.state.storage.unlocked==5&&Game.state.orders.filter(o=>!o.auto).length==4"))
    J("document.body.innerHTML+='<div style=\"position:fixed;inset:0;z-index:99;background:#7fdbe2;display:grid;grid-template-columns:repeat(7,1fr);gap:6px;padding:8px\">'+Object.keys(Game.ART).filter(k=>/who|storm|marlo|ui-(xp|snd|mute|crate|lock)/.test(k)).map(k=>Game.icon(k)).join('')+'</div>'"); pg.set_viewport_size({'width':900,'height':400}); pg.screenshot(path='shots/art2.png')
    for n,w,h in [('s1',360,620),('s2',430,880)]:
        cc=b.new_context(viewport={'width':w,'height':h},device_scale_factor=2); route(cc); q=cc.new_page(); q.goto(U); W(10); q.wait_for_timeout(600); q.screenshot(path='shots/'+n+'.png'); print(n,q.evaluate("[document.documentElement.scrollWidth,document.querySelector('#tools').getBoundingClientRect().bottom,document.querySelector('.nav').getBoundingClientRect().top,getComputedStyle(document.documentElement).getPropertyValue('--t')]"))
    print('errors',errs)
