from fonts import HERE,URL as U,CHROME,route
from playwright.sync_api import sync_playwright
R=lambda n,ok:print('ok ' if ok else 'FAIL',n)
with sync_playwright() as p:
    b=p.chromium.launch(**CHROME); c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,has_touch=True); route(c)
    pg=c.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e))); J=pg.evaluate; W=pg.wait_for_timeout
    raw=open(HERE+'saves/part5.json').read()
    pg.goto(U); W(300); J("r=>{localStorage.setItem('tattletide_save_v1',r);Game.SaveManager.save=()=>{}}",raw); pg.reload(); W(300)
    R('older save gains the mini-games',J("Game.state.coins==4321&&Game.state.mini.bingo.squares.length==25&&Game.state.mini.stroll.dice==4"))
    J("localStorage.clear();Game.SaveManager.save=()=>{}"); pg.reload(); W(300); M='Game.state.mini.'
    # earning
    J("Game.CONFIG.bonusChance=0;Game.CONFIG.partDrop=0;for(let i=0;i<12;i++){const x=Game.fireRule(56);Game.state.board[x.to]={state:'empty',item:null}}"); R('energy fills the horn meter',J(M+'bingo.energy')==12); J("for(let i=0;i<8;i++){const x=Game.fireRule(57);Game.state.board[x.to]={state:'empty',item:null}}"); R('20 energy is one horn',J(M+'bingo.horns')==5 and J(M+'bingo.energy')==0)
    J("Game.state.board=Game.state.board.map(c=>c.item?.kind=='item'&&c.state=='occupied'?{state:'empty',item:null}:c);const o=Game.state.orders[0];o.items.forEach((w,k)=>Game.state.board[43+k]={state:'occupied',item:Game.mkItem(w.chain,w.tier)});Game.Orders.serve(o.id)"); R('an order earns dice',J(M+'stroll.dice')==5)
    pg.click('#btnEvents'); W(400); R('menu shows five on, one resting',pg.locator('[data-ev]').count()==5 and pg.locator('[data-act=evStart]').count()==1); pg.screenshot(path='shots/m1.png')
    # bingo
    pg.click('[data-ev=bingo]'); W(200); pg.click('[data-act=listen]'); W(200); hand=J(M+'bingo.hand'); R('three rumors to choose from',len(set(hand))==3 and J(M+'bingo.horns')==4 and pg.locator('.say').count()==3); pg.screenshot(path='shots/m2.png')
    J('Game.commit()'); keep=J('JSON.stringify(Game.state.mini)'); pg.reload(); W(300); R('reloading does not reroll',J('JSON.stringify(Game.state.mini)')==keep); pg.click('#btnEvents'); pg.click('[data-ev=bingo]'); W(100)
    pg.locator('.say').nth(1).click(); W(300); R('stamps the chosen one',J(f"{M}bingo.hit[{hand[1]}]&&!{M}bingo.hit[{hand[0]}]") and J(M+'bingo.hand.length')==0)
    co=J('Game.state.coins'); J("(()=>{const B=Game.state.mini.bingo;B.hit=B.hit.map((_,i)=>[12,0,6,18].includes(i));B.hand=[24,1,2];Game.Events.draw()})()"); pg.locator('.say').first.click(); W(300)
    R('a line finishes card 1 and pays',J("document.querySelector('#dlgLoot').open") and J(M+'bingo.card')==1 and J('Game.state.coins')==co+25+60); pg.click('#dlgLoot [data-close]'); W(200)
    n=J("""(()=>{const out=[];for(let t=0;t<60;t++){const B=Game.state.mini.bingo;Object.assign(B,{card:0,done:0,horns:999,squares:[],hand:[]});let used=0;while(!B.done&&used<400){Game.Bingo.listen();used++;const score=i=>Math.max(...Game.LINES.filter(l=>l.includes(i)).map(l=>l.filter(k=>B.hit[k]).length));Game.Bingo.stamp([...B.hand].sort((a,b)=>score(b)-score(a))[0]);document.querySelector('#dlgLoot').close()}out.push(used)}return out.reduce((a,b)=>a+b)/out.length})()"""); print('   horns for all six cards:',round(n,1),'=',round(n*20),'energy'); R('six cards take a fair number of horns',30<n<75)
    pg.click('#evBack'); pg.click('[data-ev=bingo]'); R('finished cards say tomorrow','tomorrow' in pg.inner_text('#evBody')); J("Game.state.daily.offset++"); W(400); pg.click('#evBack'); pg.click('[data-ev=bingo]'); R('new cards the next day',J(M+'bingo.card')==0 and not J(M+'bingo.done') and pg.locator('.bcard').count()==1); pg.click('#evBack')
    # stroll
    J("Object.assign(Game.state.mini.stroll,{dice:6,pos:0,laps:0});Game.state.mini.bingo.horns=0"); pg.click('[data-ev=stroll]'); W(200); pg.screenshot(path='shots/m3.png'); pg.click('[data-act=bet]'); pg.click('[data-act=roll]'); W(500); S=J(M+'stroll'); R('a x2 roll costs 2 dice and shows two',S['dice']==4 and len(S['hand'])==2 and S['stake']==2 and pg.locator('.dest').count() in(1,2)); pg.screenshot(path='shots/m4.png')
    J("Game.state.mini.stroll.hand=[1,2];Game.Events.draw()"); co=J('Game.state.coins'); lv=J('Game.state.player.level'); pg.locator('.die').first.click(); W(60); pg.screenshot(path='shots/m5.png'); W(1100); R('coin tile pays double',J('Game.state.coins')==co+2*(12+2*lv) and J(M+'stroll.pos')==1)
    J("Object.assign(Game.state.mini.stroll,{hand:[1,1],stake:1});Game.Events.draw()"); pg.locator('.die').first.click(); W(1500); R('gust carries three more, onto the cups',J(M+'stroll.pos')==5 and J(M+'stroll.cups')==1); pg.screenshot(path='shots/m6.png'); pg.locator('[data-act=cup]').nth(1).click(); W(200); R('one cup only',J(M+'stroll.cups')==0 and pg.locator('[data-act=cup]').count()==0); print('  ',pg.inner_text('.mid p'))
    J("Object.assign(Game.state.mini.stroll,{pos:18,laps:1,hand:[4,3],stake:1});Game.Events.draw()"); pg.locator('.die').first.click(); W(2000); R('passing home counts a lap',J(M+'stroll.laps')==2); g=J('Game.state.coins'); pg.click('[data-act=lapChest]:not(:disabled)'); W(200); R('lap chest opens once',J('Game.state.coins')==g+80 and J(M+'stroll.opened')==[0]); pg.click('#dlgLoot [data-close]'); R('cannot open it again',pg.locator('[data-act=lapChest]:not(:disabled)').count()==0)
    J("Object.assign(Game.state.mini.stroll,{dice:0,hand:[],cups:0});Game.Events.draw()"); R('no dice, no roll',pg.locator('[data-act=roll]').is_disabled())
    e=J("""(()=>{const S=Game.state,T=S.mini.stroll,q=matchMedia;let c0=S.coins,g0=S.gems,e0=S.energy,rolls=4000;T.laps=0;T.opened=[];for(let i=0;i<rolls;i++){Object.assign(T,{dice:9,bet:1});Game.Stroll.busy=false;T.hand=[];Game.Stroll.roll();const pick=Math.random()<.5?0:1;Game.Stroll.walk(pick);Game.Stroll.busy=false;if(T.cups)Game.Stroll.cup(0);S.board.forEach((c,k)=>{if(k<50&&c.state=='occupied')S.board[k]={state:'empty',item:null}});S.mail=[]}return [(S.coins-c0)/rolls,(S.gems-g0)/rolls,(S.energy-e0)/rolls,rolls/T.laps].map(x=>+x.toFixed(2))})()"""); print('   per roll: coins, gems, energy, rolls a lap:',e); R('stroll prizes stay modest',e[0]<60 and e[1]<.5 and e[2]<1)
    pg.reload(); W(300)
    for w,h in((360,620),(430,900)):
        cc=b.new_context(viewport={'width':w,'height':h},device_scale_factor=2); route(cc); q=cc.new_page(); q.on('pageerror',lambda e:errs.append(str(e))); q.goto(U); q.wait_for_timeout(400); q.click('#btnEvents'); ok=True
        for ev,act in(('bingo','listen'),('stroll','roll')): q.click(f'[data-ev={ev}]'); q.click(f'[data-act={act}]'); q.wait_for_timeout(500); ok&=q.evaluate("(d=>d.scrollWidth<=d.clientWidth)(document.querySelector('#dlgEvents'))"); q.screenshot(path=f'shots/m-{ev}-{w}.png'); q.click('#evBack')
        R(f'fits {w} wide',ok)
    print('errors',errs)
