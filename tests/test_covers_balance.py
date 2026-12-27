from fonts import route
from playwright.sync_api import sync_playwright
from fonts import HERE,URL as U,CHROME
R=lambda n,ok:print('ok ' if ok else 'FAIL',n)
with sync_playwright() as p:
    b=p.chromium.launch(**CHROME); c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,has_touch=True); route(c)
    pg=c.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e))); J=pg.evaluate; W=pg.wait_for_timeout
    raw=open(HERE+'saves/part5.json').read()
    pg.goto(U); W(200); J("r=>{localStorage.setItem('tattletide_save_v1',r);Game.SaveManager.save=()=>{}}",raw); pg.reload(); W(400)
    R('part5 save keeps its board',J("Game.state.coins==4321&&Game.state.version==8&&Game.state.board[4].state=='locked_dusty'&&!Game.state.board.some(c=>c.state=='sealed')&&Game.state.story.done.length==2"))
    J("localStorage.clear();Game.SaveManager.save=()=>{}"); pg.reload(); W(700); pg.screenshot(path='shots/f1.png')
    R('63 tiles, covers + nets',J("Game.state.board.length==63&&Game.state.board.filter(c=>c.state=='sealed').length>20&&Game.state.board.filter(c=>c.state=='locked_dusty').length==9"))
    xy=lambda i:(lambda r:(r['x']+r['width']/2,r['y']+r['height']/2))(pg.locator('.tile').nth(i).bounding_box())
    pg.mouse.click(*xy(0)); W(150); R('tapping a cover explains it','beside a cover' in pg.inner_text('#toast') and J('Game.ui.selected')==-1)
    R('no edge wrap',J("(()=>{const S=Game.state;S.board[27]={state:'occupied',item:Game.mkItem('tea',1)};S.board[26]={state:'occupied',item:Game.mkItem('tea',1)};S.board[28]={state:'sealed',item:Game.mkItem('tea',1)};S.board[20]={state:'sealed',item:Game.mkItem('tea',1)};Game.dropRule(26,27);return S.board[28].state=='sealed'&&S.board[20].state=='locked_dusty'})()"))
    J("Game.SaveManager.save=()=>{};localStorage.clear()"); pg.reload(); W(300)
    R('maxed generators stop part drops',J("(()=>{for(const g in Game.state.generators)Game.state.generators[g].level=5;const r=Math.random;Math.random=()=>.03;let n=0;for(let k=0;k<200;k++){Game.state.generators.kettle.used=0;Game.state.energy=50;const x=Game.fireRule(56);if(x.bonus)n++;Game.state.board[x.to]={state:'empty',item:null}}Math.random=r;return n==0})()"))
    R('orders grow with level',J("(()=>{const S=Game.state,avg=l=>{S.player.level=l;for(const c in S.seen)S.seen[c]=7;let n=0;for(let k=0;k<400;k++)n+=Game.Orders.make(false).items.reduce((a,w)=>a+2**(w.tier-1),0);return n/400};const a=avg(3),b=avg(10),c=avg(18);return a<b&&b<c&&c<110})()"))
    R('one easy order always up',J("(()=>{for(let l=2;l<30;l++){Game.state.player.level=l;Game.state.orders=[];Game.Orders.fill();if(!Game.state.orders.some(o=>o.items.reduce((a,w)=>a+2**(w.tier-1),0)<=Math.max(4,Game.CONFIG.demand(l)*.56)))return false}return true})()"))
    R('every merge gives the next step of the same family, with its own picture',J("(()=>{for(const ch in Game.ITEMS){const n=Game.ITEMS[ch].tiers.length;if(new Set(Game.ITEMS[ch].tiers).size!==n)return false;for(let t=1;t<=n;t++){if(!Game.ART[ch+'-'+t])return false;if(t===n||Game.ITEMS[ch].single)continue;Game.state.player.xp=0;const B=Game.state.board;B[30]={state:'occupied',item:Game.mkItem(ch,t)};B[31]={state:'occupied',item:Game.mkItem(ch,t)};Game.dropRule(30,31);if(B[31].item.chain!==ch||B[31].item.tier!==t+1||B[30].item?.chain===ch)return false}}return true})()"))
    J("Game.SaveManager.save=()=>{};localStorage.clear()"); pg.reload(); W(300); pg.click('[data-act=settings]'); W(200)
    for w,h in((360,620),(430,900)):
        cc=b.new_context(viewport={'width':w,'height':h},device_scale_factor=2); route(cc); q=cc.new_page(); q.goto(U); q.wait_for_timeout(600); q.screenshot(path=f'shots/f-{w}.png'); R(f'no overflow {w}',q.evaluate('document.documentElement.scrollWidth')<=w)
    import os; R('page is light enough for link previews',os.path.getsize(HERE+'../index.html')<900_000)
    print('errors',errs)
