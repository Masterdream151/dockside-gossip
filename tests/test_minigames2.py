from fonts import HERE,URL as U,CHROME,route
from playwright.sync_api import sync_playwright
R=lambda n,ok:print('ok ' if ok else 'FAIL',n)
with sync_playwright() as p:
    b=p.chromium.launch(**CHROME); c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,has_touch=True); route(c)
    pg=c.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e))); J=pg.evaluate; W=pg.wait_for_timeout; M='Game.state.mini.'
    loot=lambda:(pg.click('#dlgLoot [data-close]'),W(120))
    pg.goto(U); W(400); J("Game.CONFIG.bonusChance=0;Game.CONFIG.partDrop=0")
    # saves from before this version, with and without the first two mini-games
    for name in('part1','part5'):
        J("r=>{localStorage.setItem('tattletide_save_v1',r);Game.SaveManager.save=()=>{}}",open(HERE+f'saves/{name}.json').read()); pg.reload(); W(300); R(f'{name} save opens with five running',J(M+'on.length')==5 and J(M+'signals.oil')==4 and J(M+'post.letters.length')==1)
    J("(()=>{const s=JSON.parse(JSON.stringify(Game.state));s.version=7;delete s.mini.on;delete s.mini.signals;delete s.mini.post;s.mini.bingo.horns=9;s.events.catch.round=2;localStorage.setItem('tattletide_save_v1',JSON.stringify(s));Game.SaveManager.save=()=>{}})()"); pg.reload(); W(300); R('last version keeps its horns and catches',J(M+'on.length')==5 and J(M+'bingo.horns')==9 and J('Game.state.events.catch.round')==2)
    J("localStorage.clear();Game.SaveManager.save=()=>{}"); pg.reload(); W(300); J("Game.CONFIG.bonusChance=0;Game.CONFIG.partDrop=0")
    # the limit
    R('five running, one resting',J(M+'on')==['signals','post','bingo','stroll','lantern'])
    pg.click('#btnEvents'); W(400); pg.screenshot(path='shots/n1.png'); pg.click('[data-act=evStart]'); W(150); R('a sixth asks which one rests',J(M+'on.length')==5 and pg.locator('[data-act=evSwap]').count()==5); pg.screenshot(path='shots/n2.png')
    pg.click('#evBack'); R('backing out changes nothing',J(M+'on.length')==5 and pg.locator('[data-ev]').count()==5)
    J("Game.state.events.lantern.end=Game.clock()+3600e3"); pg.click('[data-act=evStart]'); pg.click('[data-id=lantern]'); W(150); R('swapped',J(M+'on')==['signals','post','bingo','stroll','catch'] and pg.inner_text('#evH').startswith('Old Tam'))
    J("Game.state.daily.offset+=2"); pg.click('#evBack'); pg.click('[data-ev=stroll]'); pg.click('[data-act=evRest]'); W(100); R('can run fewer than five',J(M+'on.length')==4); pg.locator('[data-act=evStart][data-id=lantern]').click(); W(150)
    left=J('Game.state.events.lantern.end-Game.clock()'); R('a resting lantern night keeps its time',3500e3<left<=3600e3); J("Game.state.daily.offset-=2")
    h=J(M+'stroll.dice'); J("(()=>{const o=Game.state.orders[0];o.items.forEach((w,k)=>Game.state.board[43+k]={state:'occupied',item:Game.mkItem(w.chain,w.tier)});Game.Orders.serve(o.id)})()"); R('a resting game earns nothing',J(M+'stroll.dice')==h)
    J('Game.commit()'); on=J(M+'on'); pg.reload(); W(300); R('choices survive a reload',J(M+'on')==on); J("Game.CONFIG.bonusChance=0;Game.CONFIG.partDrop=0;localStorage.clear();Game.SaveManager.save=()=>{}"); pg.reload(); W(300)
    # earning
    J("(()=>{Game.state.player.level=30;Game.state.mini.signals.merges=24;const B=Game.state.board;B[30]={state:'occupied',item:Game.mkItem('tea',1)};B[31]={state:'occupied',item:Game.mkItem('tea',1)};Game.dropRule(30,31)})()"); R('25 merges is one oil',J(M+'signals.oil')==5 and J(M+'signals.merges')==0)
    k=J("(()=>{const O=Game.state.mini.post,B=Game.state.board;let n=0,gap=0,worst=0;const k0=O.keys;for(let i=0;i<6000;i++){Game.state.energy=50;Game.state.generators.kettle.used=0;const b=O.keys,x=Game.fireRule(56);B[x.to]={state:'empty',item:null};if(x.bonus)B[x.bonus.to]={state:'empty',item:null};gap++;if(O.keys>b){worst=Math.max(worst,gap);gap=0}}const g=O.keys-k0;O.keys=4;return [6000/g,worst]})()"); print('   energy a key:',round(k[0],1),'longest wait',k[1]); R('keys turn up steadily',10<k[0]<15 and k[1]<=25)
    # signals
    J("Object.assign(Game.state.mini.signals,{oil:4,round:0,code:[2,0,3],tries:[],row:[-1,-1,-1]})"); pg.click('#btnEvents'); pg.click('[data-ev=signals]'); W(200); R('cannot send half a signal',pg.locator('[data-act=signal]').is_disabled())
    for l in(2,3,1): pg.click(f'[data-act=lamp][data-k="{l}"]')
    pg.click('[data-act=signal]'); W(500); R('right, elsewhere, dark',J("Game.Signals.mark([2,3,1])")==[2,1,0] and J(M+'signals.row')==[2,-1,-1] and J(M+'signals.oil')==3 and pg.locator('.lampbox .dark').count()==1); pg.screenshot(path='shots/n3.png')
    pg.click('[data-act=lamp][data-k="0"]'); pg.click('[data-act=lamp][data-k="3"]'); pg.click('[data-act=signal]'); W(300); R('solved: ship 2, prize, message',J(M+'signals.round')==1 and 'SOUP' in pg.inner_text('#lootNote')); pg.screenshot(path='shots/n4.png'); loot()
    n=J("""(()=>{const perms=(a,n)=>n?a.flatMap(x=>perms(a.filter(y=>y!==x),n-1).map(p=>[x,...p])):[[]],out=[];for(let g=0;g<25;g++){const G=Game.state.mini.signals;Object.assign(G,{oil:999,round:0,code:[],tries:[],done:0});let used=0;while(!G.done&&used<200){Game.Signals.sync();const [n,of]=Game.SIGNALS.rounds[G.round];const seen=G.tries.map(t=>[t,Game.Signals.mark(t).join()]);const C=(this.P??={})[n+'-'+of]??=perms([...Array(of).keys()],n);const ok=C.filter(c=>seen.every(([t,m])=>t.map((l,k)=>c[k]===l?2:c.includes(l)?1:0).join()===m));G.row=[...ok[Math.floor(Math.random()*ok.length)]];Game.Signals.send();used++;document.querySelector('#dlgLoot').close()}out.push(used)}return out.reduce((a,b)=>a+b)/out.length})()"""); print('   oil for all six ships, sensible player:',round(n,1),'=',round(n*25),'merges'); R('every ship can be solved',J(M+'signals.done')>0 and 12<n<32)
    pg.click('#evBack'); pg.click('[data-ev=signals]'); R('finished ships say tomorrow','tomorrow' in pg.inner_text('#evBody')); pg.click('#evBack')
    # dead letter room
    J("Object.assign(Game.state.mini.post,{keys:6,room:0,letters:[8],opened:[],done:0})"); pg.click('[data-ev=post]'); pg.click('[data-act=parcel][data-k="0"]'); W(150); R('says how far',pg.inner_text('.room button >> nth=0')=='4' and J(M+'post.keys')==5); co=J('Game.state.coins'); pg.click('[data-act=parcel][data-k="8"]'); W(200); R('found it: room 2, and 4 coins for each of 7 closed parcels',J(M+'post.room')==1 and J('Game.state.coins')==co+60+28 and 'creaking' in pg.inner_text('#lootNote')); loot()
    J("Object.assign(Game.state.mini.post,{keys:9,room:4,letters:[0,19],opened:[1,6],done:0});Game.Events.draw()"); pg.click('[data-act=parcel][data-k="0"]'); W(150); R('finding one points the rest at the next',pg.inner_text('.room button >> nth=1')=='6'); pg.click('[data-act=parcel][data-k="13"]'); W(150); pg.screenshot(path='shots/n5.png')
    n=J("""(()=>{const out=[];for(let g=0;g<150;g++){const O=Game.state.mini.post;Object.assign(O,{keys:999,room:0,letters:[],opened:[],done:0});let used=0;while(!O.done&&used<300){Game.Post.sync();const R=Game.POST.rooms[O.room],w=R.w,all=[...Array(R.w*R.h).keys()],d=(a,b)=>Math.abs(a%w-b%w)+Math.abs(Math.floor(a/w)-Math.floor(b/w)),emp=O.opened.filter(i=>!O.letters.includes(i)),S=emp.map(i=>[i,Game.Post.steps(i)]),shut=all.filter(i=>!O.opened.includes(i)),can=shut.filter(i=>S.every(([e,n])=>d(e,i)>=n)),best=can.map(i=>[i,S.filter(([e,n])=>d(e,i)===n).length+Math.random()]).sort((a,b)=>b[1]-a[1])[0][0];Game.Post.open(best);used++;document.querySelector('#dlgLoot').close()}out.push(used)}return out.reduce((a,b)=>a+b)/out.length})()"""); print('   keys for all six rooms, sensible player:',round(n,1)); R('every room can be finished',J(M+'post.done')>0 and 18<n<50)
    J("Game.state.daily.offset++"); W(400); R('both start again the next day',J(M+'post.done')==0 and J(M+'signals.done')==0 and J(M+'post.room')==0)
    J('Game.commit()'); pg.reload(); W(300)
    for w,h in((360,620),(430,900)):
        cc=b.new_context(viewport={'width':w,'height':h},device_scale_factor=2); route(cc); q=cc.new_page(); q.on('pageerror',lambda e:errs.append(str(e))); q.goto(U); q.wait_for_timeout(400); J2=q.evaluate; q.click('#btnEvents'); ok=True
        J2("Object.assign(Game.state.mini.signals,{round:5,code:[0,1,2,3,4,5],tries:[[1,0,2,6,4,5],[0,1,2,4,3,5]],row:[0,1,2,-1,-1,5]});Object.assign(Game.state.mini.post,{room:5,letters:[3,9,24],opened:[0,12]})")
        for ev in('signals','post'): q.click(f'[data-ev={ev}]'); q.wait_for_timeout(200); ok&=J2("(d=>d.scrollWidth<=d.clientWidth)(document.querySelector('#dlgEvents'))"); q.screenshot(path=f'shots/n-{ev}-{w}.png'); q.click('#evBack')
        R(f'fits {w} wide',ok)
    print('errors',errs)
