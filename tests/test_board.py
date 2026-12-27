import json,time
from fonts import route
from playwright.sync_api import sync_playwright
from fonts import HERE,URL as U,CHROME
with sync_playwright() as p:
    b=p.chromium.launch(**CHROME)
    c=b.new_context(viewport={'width':390,'height':760},device_scale_factor=2,has_touch=True)
    route(c); pg=c.new_page(); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:m.type=='error' and errs.append(m.text))
    pg.goto(U); pg.wait_for_timeout(700)
    pg.screenshot(path='shots/a.png')
    J=pg.evaluate
    def xy(i):
        r=pg.locator('.tile').nth(i).bounding_box(); return r['x']+r['width']/2,r['y']+r['height']/2
    def drag(a,z,shot=None):
        pg.mouse.move(*xy(a)); pg.mouse.down(); pg.mouse.move(xy(a)[0]+12,xy(a)[1]); pg.mouse.move(*xy(z),steps=6)
        if shot: pg.screenshot(path=shot)
        pg.mouse.up(); pg.wait_for_timeout(420)
    def tap(i): pg.mouse.click(*xy(i))
    cell=lambda i:J(f"(c=>c.state+':'+(c.item?(c.item.gen||c.item.chain+c.item.tier):''))(Game.state.board[{i}])")
    R=lambda n,ok:print('ok ' if ok else 'FAIL',n)
    # 43,44 tea1; 46 bake1; 38 tide1; netted 32 tea1, 24 tea2; covered 25 bake3
    drag(46,32,'shots/drag.png'); R('blocked non-match',cell(46)=='occupied:bake1' and cell(32)=='locked_dusty:tea1')
    drag(46,25); R('cover blocks drops',cell(46)=='occupied:bake1' and cell(25)=='sealed:bake3')
    drag(32,30); R('dusty cannot drag',cell(32)=='locked_dusty:tea1' and cell(30)=='empty:')
    tap(43); pg.wait_for_timeout(60); tap(44); pg.wait_for_timeout(500); R('tap merge',cell(44)=='occupied:tea2' and cell(43)=='empty:')
    drag(44,24); R('free dusty',cell(24)=='occupied:tea3' and cell(44)=='empty:'); R('merge pulls neighbour cover',cell(25)=='locked_dusty:bake3' and cell(26)=='sealed:tea3')
    drag(38,46); R('swap',cell(38)=='occupied:bake1' and cell(46)=='occupied:tide1')
    drag(46,45); R('move',cell(45)=='occupied:tide1')
    tap(45);tap(45)
    e=J('Game.state.energy'); tap(56); pg.wait_for_timeout(120); pg.screenshot(path='shots/fire.png'); pg.wait_for_timeout(400)
    R('spawn -1 energy',J('Game.state.energy')==e-1 and J('Game.state.stats.spawns')==1)
    for _ in range(11): tap(56); pg.wait_for_timeout(30)
    pg.wait_for_timeout(500); R('kettle cooling after 12',J('Game.state.stats.spawns')==12 and J('Game.state.generators.kettle.cooldownUntil>Date.now()+43000'))
    tap(56); R('no spawn cooling',J('Game.state.stats.spawns')==12); pg.wait_for_timeout(300); pg.screenshot(path='shots/cool.png')
    pg.click('[data-act=skip]'); R('skip 5 gems',J('Game.state.generators.kettle.cooldownUntil')==0); print('gems',J('Game.state.gems'),'lvl',J('Game.state.player'))
    e=J('Game.state.energy'); tap(59); pg.wait_for_timeout(450); R('hive free',J('Game.state.energy')==e)
    # sell / undo
    i=J("Game.state.board.findIndex(c=>c.state=='occupied'&&c.item.kind=='item')"); s0=cell(i); co=J('Game.state.coins')
    tap(i)
    if J('Game.ui.selected')!=i: tap(i)
    pg.click('[data-act=sell]'); R('sell',cell(i)=='empty:' and J('Game.state.coins')>co); pg.click('[data-act=undo]'); R('undo',cell(i)==s0 and J('Game.state.coins')==co)
    # board full
    J("Game.state.board.forEach((c,i)=>{if(c.state=='empty')Game.state.board[i]={state:'occupied',item:Game.mkItem('bake',8)}});Game.Render.all()")
    n=J('Game.state.stats.spawns'); tap(57); pg.wait_for_timeout(150); R('board full toast',J('document.getElementById("toast").textContent')=='Board full! Merge or sell an item.' and J('Game.state.stats.spawns')==n)
    # max tier no merge
    m=J("Game.state.board.map((c,i)=>c.item&&c.item.tier==8?i:-1).filter(i=>i>=0)"); R('max tier no merge',not J(f'Game.canMerge({m[0]},{m[1]})'))
    # offline catch up + persistence
    J("Game.state.energy=40;Game.state.lastEnergyTimestamp=Date.now()-(120000*7+30000);const k='tattletide_save_v1';localStorage.setItem(k,JSON.stringify(Game.state));Game.SaveManager.save=()=>{}")
    pg.reload(); pg.wait_for_timeout(300); R('offline +7',J('Game.state.energy')==47); print('timer',pg.inner_text('#energyTimer'))
    pg.click('[data-act=settings]'); pg.click('#swDebug'); pg.click('#btnEnergy'); R('+50',J('Game.state.energy')==97); pg.click('#btnReset'); pg.wait_for_timeout(250); pg.screenshot(path='shots/set.png'); pg.click('#btnErase'); pg.wait_for_timeout(200); R('reset',J('Game.state.energy')==100 and cell(43)=='occupied:tea1')
    # corrupt save
    J("localStorage.setItem('tattletide_save_v1','{\"board\":[1]}');Game.SaveManager.save=()=>{}"); pg.reload(); R('corrupt save ok',cell(43)=='occupied:tea1')
    pg.click('[data-tab=story]'); pg.wait_for_timeout(200); pg.screenshot(path='shots/story.png')
    # art sheet
    J("document.body.innerHTML+='<div id=sheet style=\"position:fixed;inset:0;z-index:99;background:#F7EAD0;display:grid;grid-template-columns:repeat(8,1fr);gap:4px;padding:8px\">'+Object.keys(Game.ART).map(k=>Game.icon(k)).join('')+'</div>'")
    pg.set_viewport_size({'width':1000,'height':780}); pg.screenshot(path='shots/art.png')
    dc=b.new_context(viewport={'width':430,'height':880},device_scale_factor=2); route(dc); d=dc.new_page(); d.goto(U); d.wait_for_timeout(600); d.screenshot(path='shots/desk.png')
    sc=b.new_context(viewport={'width':360,'height':600},device_scale_factor=2); route(sc); s=sc.new_page(); s.goto(U); s.wait_for_timeout(500); s.screenshot(path='shots/small.png')
    print('small overflow',s.evaluate("[document.documentElement.scrollWidth,document.querySelector('#info').getBoundingClientRect().bottom,document.querySelector('.nav').getBoundingClientRect().top,getComputedStyle(document.documentElement).getPropertyValue('--t')]"))
    print('errors',errs)
