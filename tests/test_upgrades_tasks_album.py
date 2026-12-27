from fonts import route
from playwright.sync_api import sync_playwright
from fonts import HERE,URL as U,CHROME
R=lambda n,ok:print('ok ' if ok else 'FAIL',n)
with sync_playwright() as p:
    b=p.chromium.launch(**CHROME); c=b.new_context(viewport={'width':390,'height':760},device_scale_factor=2,has_touch=True); route(c)
    pg=c.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:m.type=='error' and errs.append(m.text)); J=pg.evaluate; W=pg.wait_for_timeout
    raw=open(HERE+'saves/part4.json').read()
    pg.goto(U); W(200); J("r=>{localStorage.setItem('tattletide_save_v1',r);Game.SaveManager.save=()=>{}}",raw); pg.reload(); W(500)
    R('part4 save loads',J("Game.state.coins==321&&Game.state.gems==77&&Game.state.version==7&&Game.state.daily.claimed==3&&Game.state.generators.kettle.used==5&&Game.state.generators.kettle.level==1&&Game.state.generators.loom.level==1&&Game.state.tasks.list.length==4"))
    quiet="Game.CONFIG.partServe=0;Game.CONFIG.partDrop=0;Game.CONFIG.bonusChance=0;"
    J(quiet)
    xy=lambda i:(lambda r:(r['x']+r['width']/2,r['y']+r['height']/2))(pg.locator('.tile').nth(i).bounding_box())
    def drag(a,z,shot=None):
        pg.mouse.move(*xy(a)); pg.mouse.down(); pg.mouse.move(xy(a)[0]+12,xy(a)[1]); pg.mouse.move(*xy(z),steps=6)
        if shot: W(80); pg.screenshot(path=shot)
        pg.mouse.up(); W(420)
    put=lambda i,ch,t:J(f"Game.state.board[{i}]={{state:'occupied',item:Game.mkItem('{ch}',{t})}};Game.Render.all()")
    cell=lambda i:J(f"(c=>c.state+':'+(c.item?(c.item.gen||c.item.chain+c.item.tier):''))(Game.state.board[{i}])")
    # upgrades
    put(30,'parts',1); drag(30,56); R('screw too small, bounces',cell(30)=='occupied:parts1' and cell(56)=='occupied:kettle' and J('Game.state.generators.kettle.level')==1)
    put(31,'parts',1); drag(30,31); R('parts merge',cell(31)=='occupied:parts2'); drag(31,56,'e1.png'); R('spring upgrades kettle',J('Game.state.generators.kettle.level')==2 and cell(31)=='empty:' and pg.locator('.tile').nth(56).locator('.pips i').count()==1)
    R('stats grow',J("JSON.stringify(Game.genStats('kettle'))")==J("JSON.stringify({level:2,taps:15,cd:41,t2:.23,t3:0})") or J("Game.genStats('kettle').taps==15&&Game.genStats('kettle').cd<45")); pg.screenshot(path='shots/e2.png')
    J("Game.state.generators.kettle.level=5"); put(31,'parts',4); drag(31,56); R('max level refuses',cell(31)=='occupied:parts4')
    # tools
    J("Game.state.board[31]={state:'empty',item:null}"); put(30,'tool',1); put(31,'bake',5); drag(30,31); R('scissors split',cell(30)=='occupied:bake4' and cell(31)=='occupied:bake4')
    J('Game.ui.selected=-1'); put(32,'tool',3); drag(32,31); R('pearl raises',cell(31)=='occupied:bake5' and cell(32)=='empty:')
    put(32,'tool',3); drag(32,18); R('pearl frees a netted item',cell(18)=='occupied:bake2')
    put(32,'tool',1); put(33,'tool',1); drag(32,33); R('tools never merge',cell(32)=='occupied:tool1' and cell(33)=='occupied:tool1')
    J("Game.state.board[33]={state:'empty',item:null};Game.state.board[32]={state:'empty',item:null};Game.state.generators.oven.cooldownUntil=Date.now()+50000"); put(34,'tool',2); J('Game.ui.selected=-1'); pg.mouse.click(*xy(34)); W(150); pg.screenshot(path='shots/e3.png'); pg.click('[data-act=sand]'); W(400); R('sand timer',J('Game.sandLeft()>595000') and J('Game.state.generators.oven.cooldownUntil')==0 and pg.locator('#sand').is_visible() and cell(34)=='empty:')
    J("Game.state.energy=100;Game.state.generators.oven.used=9"); pg.mouse.click(*xy(57)); W(450); R('no cooldown under sand',J('Game.state.generators.oven.used')==0 and J('Game.state.generators.oven.cooldownUntil')==0); J('Game.state.sandUntil=0')
    # boost
    pg.click('#btnBoost'); R('boost x2',J('Game.state.boost')==2); e=J('Game.state.energy'); J("window.r=Game.fireRule(57,.9,.9);Game.Render.all()"); R('x2 costs 2, tier 2',J('Game.state.energy')==e-2 and J('r.item.tier')==2)
    pg.click('#btnBoost'); R('x4 locked at level 2',J('Game.state.boost')==1); J('Game.state.player.level=4;Game.state.boost=2'); pg.click('#btnBoost'); e=J('Game.state.energy'); J("window.r=Game.fireRule(57,.9,.9);Game.Render.all()"); R('x4 costs 4, tier 3',J('Game.state.boost')==4 and J('Game.state.energy')==e-4 and J('r.item.tier')==3)
    J("Game.state.energy=3;window.r=Game.fireRule(57,.9,.9);Game.Render.all()"); R('boost steps down',J('r.ok&&r.slow&&Game.state.boost==2&&Game.state.energy==1')); e=J('Game.state.energy'); J("window.r=Game.fireRule(59,.9,.9);Game.Render.all()"); R('hive ignores boost',J('Game.state.energy')==e and J('r.item.tier')==1); J('Game.state.boost=1;Game.state.energy=100')
    # unlocks
    W(700); R('knitting basket at level 4',J("Game.owned('loom')&&!Game.owned('cart')")); R('no garden orders before cart',J("(()=>{for(let i=0;i<300;i++)if(Game.Orders.make(false).items.some(w=>w.chain=='farm'))return false;return true})()")); R('knitting orders appear',J("(()=>{for(let i=0;i<300;i++)if(Game.Orders.make(false).items.some(w=>w.chain=='craft'))return true;return false})()"))
    J('Game.state.player.level=7'); W(700); R('garden cart at level 7',J("Game.owned('cart')")); pg.screenshot(path='shots/e4.png')
    # tasks
    J("Game.state.daily.last=99999999;Game.state.tasks.list=[{id:'merge',have:24,paid:false},{id:'sell',have:0,paid:false},{id:'serve',have:4,paid:false},{id:'hive',have:8,paid:false}];Game.state.tasks.bonus=false;Game.state.tasks.day=Math.floor((Date.now()-new Date().getTimezoneOffset()*6e4)/864e5)")
    put(43,'honey',2); put(44,'honey',2); drag(43,44); R('merge counts',J("Game.state.tasks.list[0].have")==25)
    pg.click('#btnDaily'); W(250); R('opens on tasks',pg.locator('#pTasks').is_visible()); pg.screenshot(path='shots/e5.png'); co=J('Game.state.coins'); pg.locator('[data-act=payTask]').first.click(); W(120); pg.click('#dlgLoot .btn'); W(100); R('task pays',J('Game.state.coins')==co+60)
    J("Game.state.tasks.list[1].have=5"); 
    pg.click('#nbLogin'); pg.click('#nbTasks')
    for _ in range(3): pg.locator('[data-act=payTask]:not(:disabled)').first.click(); W(100); pg.click('#dlgLoot .btn'); W(80)
    k=J('Game.state.album.packs'); pg.click('[data-act=payAll]'); W(150); pg.click('#dlgLoot .btn'); R('all four pays pack+tool',J('Game.state.album.packs')==k+1)
    # album
    pg.click('#nbAlbum'); W(150); n=J('Game.Album.missing().length'); pg.click('[data-act=openPack]'); W(450); pg.screenshot(path='shots/e6.png'); pg.click('#dlgLoot .btn'); W(80); R('pack opens with new card',J('Game.Album.missing().length')<n and J('Game.state.album.packs')==k)
    J("for(const id of ['0-0','0-1','0-2','0-3','0-4','0-5'])Game.state.album.have[id]=(Game.state.album.have[id]||0)+1;Game.state.album.have['0-0']=6;Game.Board.draw()"); W(100); pg.screenshot(path='shots/e7.png'); g=J('Game.state.gems'); pg.click('[data-act=paySet]'); W(100); pg.click('#dlgLoot .btn'); R('set prize',J('Game.state.gems')==g+10 and J('Game.state.album.sets.length')==1)
    n=J('Game.Album.missing().length'); pg.click('[data-act=trade]'); W(100); pg.click('#dlgLoot .btn'); R('trade spares',J('Game.Album.missing().length')==n-1)
    pg.locator('[data-card]').nth(3).click(); R('rumor reads',len(pg.inner_text('#rumor'))>20)
    J("for(let x=0;x<4;x++)for(let k=0;k<6;k++)Game.state.album.have[x+'-'+k]||=1;Game.state.album.sets=[0,1,2,3];Game.Board.draw()"); g=J('Game.state.gems'); pg.click('[data-act=payAlbum]'); W(100); pg.click('#dlgLoot .btn'); R('full album prize',J('Game.state.gems')==g+40); pg.click('#dlgDaily [data-close]')
    J('Game.commit()'); s0=J("JSON.stringify([Object.entries(Game.state.album.have).sort(),Game.state.album.sets,Game.state.album.packs,Game.state.tasks,Object.entries(Game.state.generators).sort().map(([k,v])=>[k,v.used,v.level]),Game.state.boost])"); pg.reload(); W(400); R('persists',s0==J("JSON.stringify([Object.entries(Game.state.album.have).sort(),Game.state.album.sets,Game.state.album.packs,Game.state.tasks,Object.entries(Game.state.generators).sort().map(([k,v])=>[k,v.used,v.level]),Game.state.boost])"))
    pg.click('#btnStore'); W(250); pg.locator('[data-id=snip]').scroll_into_view_if_needed(); pg.screenshot(path='shots/e8.png'); g=J('Game.state.gems'); pg.click('[data-id=snip]'); W(100); pg.click('#dlgLoot .btn'); R('buy scissors',J('Game.state.gems')==g-8 and J("[...Game.state.board.map(c=>c.item),...Game.state.mail].some(i=>i&&i.chain=='tool'&&i.tier==1)")); pg.click('#dlgShop [data-close]')
    for w,h in((360,620),(430,900)):
        cc=b.new_context(viewport={'width':w,'height':h},device_scale_factor=2); route(cc); q=cc.new_page(); q.goto(U); q.wait_for_timeout(500); q.evaluate("Game.state.energy=275;Game.state.coins=123456;Game.state.gems=1234;Game.state.sandUntil=Date.now()+5e5;Game.state.generators.oven.level=5;Game.Render.all()"); q.wait_for_timeout(300); q.screenshot(path=f'shots/e-{w}.png'); print(w,q.evaluate("[document.documentElement.scrollWidth,[...document.querySelectorAll('.pill')].map(e=>e.scrollWidth-e.clientWidth)]"))
    print('errors',errs)
