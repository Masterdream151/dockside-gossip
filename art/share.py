"""Makes the link preview (share.jpg) and the icons from the game's own art. Run from the repo root."""
import os,sys; sys.path.insert(0,'tests'); root=os.getcwd()
from fonts import route,URL,CHROME
from playwright.sync_api import sync_playwright
from PIL import Image
os.chdir(root); T='/tmp/share_'
CARD='''<div id=c style="position:fixed;inset:0;z-index:999;overflow:hidden;background:linear-gradient(#1c86c9,#6cc9ee 46%,#d8f3ea 66%,#48bcd0 67%,#1d8fb5)">
<style>#c svg{position:absolute;overflow:visible;filter:drop-shadow(0 10px 10px #0a335066)}#c .sun{position:absolute;left:300px;top:-40px;width:600px;height:600px;border-radius:50%;background:radial-gradient(#fff9,#fff0 68%)}
#c .raft{position:absolute;left:-40px;right:-40px;bottom:-70px;height:190px;border-radius:40px;background:linear-gradient(#e6a869,#b87440);box-shadow:inset 0 8px 0 #f6c890,0 -8px 24px #0a335044}
#c .tag{position:absolute;left:0;right:0;top:368px;text-align:center;font:800 38px/1.12 Grandstander;color:#fff;text-shadow:0 3px 0 #14598a,0 5px 10px #0a335099}</style>
<div class=sun></div>@back<div class=raft></div>@front<div class=tag>Merge. Serve.<br>Spill the tea.</div></div>'''
def pic(id,x,y,w,rot=0): return f"${{I('{id}','{x}px','{y}px','{w}px',{rot})}}"
with sync_playwright() as p:
    b=p.chromium.launch(**CHROME)
    def shot(w,h,html,out,scale=1):
        c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=scale); route(c); g=c.new_page(); g.goto(URL); g.wait_for_timeout(500)
        g.evaluate("window.I=(id,x,y,w,r)=>Game.icon(id).replace('<svg',`<svg style=\"left:${x};top:${y};width:${w};height:${w};transform:rotate(${r}deg)\"`)")
        g.evaluate("document.body.insertAdjacentHTML('beforeend',`"+html+"`)"); g.wait_for_timeout(500); g.screenshot(path=out); c.close()
    back=pic('bust-pilar',-30,150,430)+pic('bust-zadie',884,150,430)+pic('bust-pudge',150,300,330)+pic('bust-yuki',760,300,330)
    front='<img src="art/renders/logo.png" style="position:absolute;left:310px;top:22px;width:580px;filter:drop-shadow(0 10px 10px #0a335077)">'+''.join(pic(i,x,y,w,r) for i,x,y,w,r in [('kettle',45,455,165,-6),('tea-3',235,490,125,8),('bake-4',385,480,135,-6),('fun-bottle',540,485,130,5),('honey-4',690,480,130,-4),('storm-3',835,480,130,6),('oven',985,450,170,3)])
    shot(1200,630,CARD.replace('@back',back).replace('@front',front),T+'card.png')
    ICON='<div style="position:fixed;inset:0;z-index:999;overflow:hidden;background:radial-gradient(circle at 50% 38%,#b9ecfb,#36a6dc 62%,#1670ad)"><style>.k svg{position:absolute;overflow:visible;filter:drop-shadow(0 14px 12px #0a335077)}</style><div class=k>'+pic('kettle',30,46,452)+'</div></div>'
    shot(512,512,ICON,T+'icon.png'); b.close()
Image.open(T+'card.png').convert('RGB').save('share.jpg',quality=88)
i=Image.open(T+'icon.png').convert('RGB')
for n in(512,192,180): i.resize((n,n),Image.LANCZOS).save({180:'apple-touch-icon.png'}.get(n,f'icon-{n}.png'))
