import os,sys,statistics as st
HERE=os.path.dirname(os.path.abspath(__file__))+'/'
EXE=os.environ.get('CHROME') or next((p for p in('/usr/bin/google-chrome','/usr/bin/chromium') if os.path.exists(p)),None)
from playwright.sync_api import sync_playwright
def sim(path,days=14,seeds=6,per=6,tweak='',sloppy=0):
    s=open(path).read()
    if 'dropRule, refused' not in s: s=s.replace("canMerge, nearestEmpty, addXP, setTab,","canMerge, nearestEmpty, addXP, setTab, dropRule, refused, syncEnergy, coolLeft,",1)
    s=s.replace('src="pics.js','src="../pics.js'); open(HERE+'page.html','w').write(s); out=[]
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=EXE); 
        for k in range(1,seeds+1):
            c=b.new_context(); g=c.new_page(); g.route('**/fonts*/**',lambda r:r.abort())
            g.add_init_script("window.__now=1.8e12;Date.now=()=>window.__now;window.setInterval=()=>0;")
            g.goto('file://'+HERE+'page.html'); g.evaluate("window.setTimeout=()=>0;Game.SaveManager.save=()=>{};Game.state.settings.sound=false;"+tweak); g.evaluate(open(HERE+'bot.js').read())
            out.append(g.evaluate(f"runBot({days},{per},{k},{sloppy})")); c.close()
        b.close()
    return out
def report(R,days):
    O=[o for r in R for o in r['orders']]; S=[s for r in R for s in r['sessions']]
    print('stuck (full board, nothing to do):',sum(r['dead'] for r in R),'in',len(S),'sessions | sold per run',round(st.mean(r['sold'] for r in R)))
    print('session ends:',{w:sum(s['why']==w for s in S) for w in('energy','waiting','stuck')})
    print('level reached on day:',{L:round(st.mean(r['lv'][str(L)] for r in R if str(L) in r['lv']),2) for L in(2,3,4,5,7,10,12,15,18,20,25) if any(str(L) in r['lv'] for r in R)})
    print('chores done',[r['end']['chores'] for r in R],'last',[r.get('story') for r in R][:3],'coins',[r['end']['coins'] for r in R])
    for d in(0,1,2,4,7,10,13,20,27):
        q=[s for s in S if int(s['d'])==d]
        if q: print(f" day {d+1}: level {st.mean(s['lv'] for s in q):.1f}  session {st.mean(s['min'] for s in q):.1f} min  orders/session {st.mean(s['served'] for s in q):.1f}  zero-order sessions {100*sum(s['served']==0 for s in q)//len(q)}%  free tiles {st.mean(s['free'] for s in q):.0f}  still locked {st.mean(s['locked'] for s in q):.0f}")
    for a,b in((1,3),(4,6),(7,9),(10,12),(13,16),(17,22),(23,40)):
        q=[o for o in O if a<=o['L']<=b and not o['auto']]
        if q: print(f" lv {a}-{b}: {len(q)//len(R)} orders, level-1 pieces each avg {st.mean(o['units'] for o in q):.1f} max {max(o['units'] for o in q)}, top tier avg {st.mean(o['top'] for o in q):.1f}, coins {st.mean(o['coins'] for o in q):.0f}, coins/piece {st.mean(o['coins']/o['units'] for o in q):.1f}, open {st.mean(o['age'] for o in q):.1f}h, longest {max(o['age'] for o in q):.0f}h")
if __name__=='__main__':
    d=int(sys.argv[2]) if len(sys.argv)>2 else 14; sl=float(sys.argv[4]) if len(sys.argv)>4 else 0; report(sim(sys.argv[1],d,int(sys.argv[3]) if len(sys.argv)>3 else 6,sloppy=sl),d)
