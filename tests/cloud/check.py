"""Guest saves, email login and syncing between phones. In three terminals, from tests/cloud:
     npx firebase-tools emulators:start --only auth --project demo-dg
     node server.mjs
     python3 check.py"""
import json,urllib.request as u
import os,sys; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fonts import CHROME
from playwright.sync_api import sync_playwright
def ctl(p=''): return json.loads(u.urlopen('http://127.0.0.1:8088/ctl'+p).read() or b'0')
R=lambda n,ok:print('ok ' if ok else 'FAIL',n)
U='http://localhost:8080/'; E,P='nick@example.com','harbor-tea-9'
with sync_playwright() as p:
    b=p.chromium.launch(**CHROME); errs=[]
    def phone(w=390,h=844):
        c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=2); c.route('**/fonts.g*/**',lambda r:r.abort()); g=c.new_page(); g.on('pageerror',lambda e:errs.append(str(e))); g.goto(U); g.wait_for_timeout(1500); return g
    coins=lambda g:g.evaluate('Game.state.coins')
    def play(g,n): g.evaluate(f"Game.state.stats.merges++;Game.state.coins={n};Game.Render.all();Game.commit()"); g.wait_for_timeout(1700)
    def acct(g):
        if not g.locator('#dlgAccount').is_visible(): g.click('[data-act=settings]'); g.click('#acOpen')
    def msg(g): return (g.inner_text('#acMsg') if g.locator('#acForm').is_visible() else g.inner_text('#acMsg2'))
    def fill(g,e,pw,btn): acct(g); g.fill('#acEmail',e); g.fill('#acPass',pw); g.click(btn); g.wait_for_timeout(1500)
    back=lambda g:(g.evaluate("document.dispatchEvent(new Event('visibilitychange'))"),g.wait_for_timeout(2500))
    A=phone(); R('visitor makes no player',ctl()['writes']==0)
    play(A,111); d=ctl()['docs']; R('guest saved with no login',len(d)==1 and d[0][1]==111); uid=d[0][0]
    A.click('[data-act=settings]'); print('  ',A.inner_text('#saveNote')); A.screenshot(path='shots/cloud-s1.png'); A.click('#acOpen'); A.wait_for_timeout(300); A.screenshot(path='shots/cloud-s2.png')
    A.click('#acNew'); A.wait_for_timeout(200); R('asks for an email','email' in msg(A)); fill(A,'nope','x','#acNew'); print('  ',msg(A)); fill(A,E,'123','#acNew'); R('short password refused','6 characters' in msg(A))
    fill(A,E,P,'#acNew'); print('  ',msg(A)); d=ctl()['docs']; R('guest became a login, same player, same save',len(d)==1 and d[0][0]==uid and A.inner_text('#acWho')==E); A.screenshot(path='shots/cloud-s3.png'); A.click('#acClose')
    B=phone(); fill(B,E,'wrong-one','#acLogin'); R('wrong password refused',"don't match" in msg(B)); fill(B,E,P,'#acNew'); R('email already used','already has a login' in msg(B))
    fill(B,E,P,'#acLogin'); B.wait_for_timeout(2500); R('new phone gets the game',coins(B)==111); B.click('[data-act=settings]'); R('phone B stays logged in after restart',E in B.inner_text('#acLabel')); B.click('[data-close] >> visible=true')
    play(B,222); back(A); R('play on B shows up on A',coins(A)==222)
    play(A,333); back(B); R('and back again',coins(B)==333)
    # both play without seeing each other
    B.context.set_offline(True); B.evaluate("Game.state.stats.merges++;Game.state.coins=500;Game.commit()"); play(A,444); B.wait_for_timeout(1500); B.context.set_offline(False); back(B); B.wait_for_timeout(2500)
    if not B.locator('#dlgKeep').is_visible(): back(B)
    R('asks when both moved on',B.locator('#dlgKeep').is_visible()); B.screenshot(path='shots/cloud-s4.png'); print('  ',B.inner_text('#dlgKeep').replace('\n',' | ')[-150:]); B.keyboard.press('Escape'); R('cannot skip it by accident',B.locator('#dlgKeep').is_visible())
    B.click('#keepHere'); B.wait_for_timeout(1500); R('kept the picked game',ctl()['docs'][0][1]==500); back(A); R('A follows',coins(A)==500)
    # guest with own progress logs in, keeps the account's game
    C=phone(360,620); play(C,77); fill(C,E,P,'#acLogin'); C.wait_for_timeout(800); R('guest with progress is asked',C.locator('#dlgKeep').is_visible()); C.screenshot(path='shots/cloud-s5.png'); C.click('#keepFar'); C.wait_for_timeout(2500); R('picked the online game',coins(C)==500); 
    # log out
    acct(C); C.screenshot(path='shots/cloud-s6.png'); C.click('#acOut'); C.click('#acYes'); C.wait_for_timeout(2500); R('logged out, new game here, save safe',coins(C)==100 and any(x[1]==500 for x in ctl()['docs'])); 
    fill(C,E,P,'#acLogin'); C.wait_for_timeout(2500); R('log back in',coins(C)==500)
    # reset stays reset
    A.click('[data-act=settings]'); A.click('#btnReset'); A.click('#btnErase'); A.wait_for_timeout(2000); A.reload(); A.wait_for_timeout(2500); R('reset is not undone by the online copy',coins(A)==100 and A.evaluate('Game.state.stats.merges')==0)
    # forgot + down + delete
    D=phone(); acct(D); D.fill('#acEmail',E); D.click('#acForgot'); D.wait_for_timeout(900); R('reset link sent','reset link' in msg(D))
    play(A,900); ctl('/down'); acct(A); A.click('#acOut'); A.click('#acYes'); A.wait_for_timeout(1500); R('will not log out if it could not save',coins(A)==900 and A.locator('#acIn').is_visible()); print('  ',msg(A)); ctl('/down'); 
    A.click('#acNo'); A.click('#acDel'); A.fill('#acPass2','bad'); A.click('#acYes'); A.wait_for_timeout(1200); R('delete needs the right password',"don't match" in msg(A) and any(x[0]==uid for x in ctl()['docs'])); A.fill('#acPass2',P); A.click('#acYes'); A.wait_for_timeout(1300); R('login and save deleted, game stays',not any(x[0]==uid for x in ctl()['docs']) and coins(A)==900 and A.locator('#acForm').is_visible())
    print('denied',ctl()['denied'],'errors',errs)
