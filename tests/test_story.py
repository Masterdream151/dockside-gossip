from fonts import route
from playwright.sync_api import sync_playwright
from fonts import HERE,URL as U,CHROME
R=lambda n,ok:print('ok ' if ok else 'FAIL',n)
with sync_playwright() as p:
    b=p.chromium.launch(**CHROME)
    c=b.new_context(viewport={'width':390,'height':760},device_scale_factor=2,has_touch=True); route(c)
    pg=c.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e))); J=pg.evaluate; W=pg.wait_for_timeout
    raw=open(HERE+'saves/part2.json').read()
    pg.goto(U); W(200); J("r=>{localStorage.setItem('tattletide_save_v1',r);Game.SaveManager.save=()=>{}}",raw); pg.reload(); W(400)
    R('part2 save loads',J("Game.state.coins==20&&Game.state.version==7&&Game.state.storage.slots[0].tier==5&&Game.state.story.queue.length==1"))
    R('dot shows for new story',pg.locator('#dot').is_visible())
    pg.click('[data-tab=story]'); W(400); pg.screenshot(path='shots/c1.png'); pg.click('#card .btn'); W(300)
    a=pg.inner_text('#line'); pg.click('#say'); full=pg.inner_text('#line'); R('typewriter + tap completes',len(a)<len(full) and full.endswith('only water.'))
    pg.click('#btnNext'); W(900); pg.click('#btnNext'); pg.click('#btnNext'); W(1500); pg.screenshot(path='shots/c2.png')
    R('two portraits, one lit',pg.locator('.actor.on').count()==1 and pg.locator('.actor svg').count()==2)
    pg.click('#btnSkip'); W(300); R('skip ends scene',pg.locator('#talk').is_hidden() and J('Game.state.story.queue.length')==0)
    pg.screenshot(path='shots/c3.png'); R('no dot when poor',pg.locator('#dot').is_hidden())
    pg.click('[data-act=chore]'); R('cannot overspend',J('Game.state.coins')==20 and J('Game.state.story.done.length')==0)
    J("Game.state.coins=20260;Game.Render.hud();Game.Render.story()"); R('dot when affordable',pg.locator('#dot').is_visible())
    def skipall(style):
        for _ in range(60):
            if pg.locator('#card').is_visible(): pg.click('#card .btn')
            elif pg.locator('#btnSkip').is_visible(): pg.click('#btnSkip')
            elif pg.locator('#dlgPick').is_visible():
                pg.click(f'[data-style={style}]')
            elif J('Game.state.story.queue.length')==0: break
            W(150)
    st=['drift','tile','neon','drift','tile','neon']; k=0
    for i,(cost,shot) in enumerate([(30,None),(50,'pick'),(80,None),(400,None),(900,None),(1800,None),(5000,None),(12000,'end')]):
        if pg.locator('[data-act=nextDay]').count(): pg.click('[data-act=nextDay]'); skipall('drift')
        co=J('Game.state.coins'); pg.click('[data-act=chore]'); R(f'pays {cost}',co-J('Game.state.coins')==cost)
        if shot=='pick':
            pg.wait_for_selector('#btnSkip',state='visible'); pg.click('#btnSkip'); pg.wait_for_selector('#dlgPick[open]'); W(400); pg.screenshot(path='shots/c4.png')
            pg.reload(); W(300); R('reload resumes at picker',J("Game.state.story.queue[0].t")=='pick'); pg.click('[data-tab=story]'); W(300)
        if shot=='end':
            for _ in range(80):
                W(100)
                if pg.locator('#talk').is_visible() and 'dial' in J("document.querySelector('#lineFull').textContent"): break
                if pg.locator('#btnSkip').is_visible(): pg.click('#btnSkip')
            for _ in range(5): pg.click('#btnNext');W(60); pg.click('#btnNext');W(60)
            W(1500); pg.screenshot(path='shots/c5.png'); pg.click('#btnSkip'); W(300); R('cliffhanger card','To be continued' in pg.inner_text('#card')); pg.screenshot(path='shots/c6.png')
        skipall(st[min(i,5)]); W(1300)
        if i in(0,2,4): pg.screenshot(path=f'shots/z{i}.png')
    R('all done',J('Game.state.story.done.length')==8 and J('Object.keys(Game.state.story.zones).length')==6); R('gems +30',J('Game.state.gems')==55); print(J('Game.state.story.zones'))
    W(1500); pg.screenshot(path='shots/c7.png')
    for sty in ['drift','tile','neon']:
        J(f"for(const z in Game.ZONES)Game.state.story.zones[z]='{sty}';Game.Render.story()"); W(100); pg.locator('#place').screenshot(path=f'shots/y-{sty}.png')
    pg.locator('[data-zone=bar]').click(position={'x':30,'y':70}); W(300); R('restyle opens','Restyle' in pg.inner_text('#pickH')); pg.screenshot(path='shots/c8.png'); pg.click('[data-style=tile]'); W(300); R('restyle saves',J("JSON.parse(localStorage.tattletide_save_v1).story.zones.bar")=='tile')
    W(700); pg.click('#book'); W(300); R('replay list',pg.locator('[data-replay]').count()==len(J('Object.keys(Game.SCENES)'))); pg.locator('[data-replay]').nth(3).click(); W(300); R('replay plays',pg.locator('#talk').is_visible()); pg.click('#btnSkip'); W(200)
    pg.click('[data-tab=board]'); W(300); R('board fine',pg.locator('.card').count()>=3)
    J("document.body.innerHTML+='<div style=\"position:fixed;inset:0;z-index:99;background:#0E5E6F;display:grid;grid-template-columns:repeat(7,1fr);gap:6px;padding:8px\">'+Object.keys(Game.ART).filter(k=>/bust/.test(k)).map(k=>Game.icon(k)).join('')+'</div>'"); pg.set_viewport_size({'width':900,'height':270}); pg.screenshot(path='shots/busts.png')
    for n,w,h in [('s1',360,620),('s2',430,880)]:
        cc=b.new_context(viewport={'width':w,'height':h}); route(cc); q=cc.new_page(); q.goto(U); q.wait_for_timeout(200); q.click('[data-tab=story]'); q.wait_for_timeout(200); q.click('#card .btn'); q.wait_for_timeout(700); q.screenshot(path='shots/'+n+'t.png'); q.click('#btnSkip'); q.wait_for_timeout(300); q.screenshot(path='shots/'+n+'.png'); print(n,q.evaluate("[document.documentElement.scrollWidth,document.querySelector('#place').offsetHeight]"))
    print('errors',errs)
