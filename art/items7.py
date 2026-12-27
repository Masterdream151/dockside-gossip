import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from items import *
import items
N={}
def new(n,**k):
    def d(f): IT[n]=(f,k); N[n]=1; return f
    return d
CREAM='#fff3dc'
@new('fun-horn',scale=2.05,look=(.05,0,-.1))
def _():
    # a conch, for listening in
    M=mat('#ff9e7a',.3,coat=.8,col2='#ffe6c4',grad=(-.9,1)); pts=[]
    for k in range(9):
        r=.62*(.78**k); z=-.25+sum(.62*(.78**j)*.42 for j in range(k)); pts+=[(r*.8,z-r*.2),(r,z),(r*.84,z+r*.2)]
    lathe([(0,-.62),(.3,-.52)]+pts+[(0,pts[-1][1]+.1)],M,rot=(0,28,0),loc=(-.1,0,-.05),seg=80)
    for k in range(7): a=k*.9; ball((-.1+.6*math.cos(a)*.95,-.35+.3*math.sin(a),-.1+.12*k%0.5),.09,mat(CREAM,.35,coat=.6))
    blob([((.28,-.42,-.42),(.44,.2,.46),(0,30,0)),((.1,-.4,-.72),(.26,.16,.24),(0,40,0))],mat('#ff6f7d',.18,coat=1,col2='#ffc0b0',grad=(-1,.2)))
    blob([((.3,-.56,-.42),(.24,.12,.3),(0,30,0))],mat('#a8324a',.35,coat=.6))
@new('fun-dice',scale=2.0,look=(.1,0,-.3))
def _():
    for (x,y,z),s,c,rot in (((-.3,-.05,-.32),.92,'#ff5a4e',(0,0,24)),((.52,.1,-.5),.66,'#1fb3c6',(0,0,-28))):
        box((x,y,z),(s,s,s),mat(c,.2,coat=1),s*.2,rot)
        from mathutils import Euler
        E=Euler([math.radians(a) for a in rot]).to_matrix(); W=mat(CREAM,.3,coat=.7); h=s/2
        def pip(v): ball(tuple(Vector((x,y,z))+E@Vector(v)),(s*.09,)*3,W)
        q=s*.24
        for a,b in((-q,-q),(q,q),(0,0),(-q,q),(q,-q)): pip((a,-h+.02,b))
        for a,b in((-q,-q),(q,q),(0,0)): pip((a,b,h-.02))
        for a,b in((-q,q),(q,-q)): pip((-h+.02,a,b)); pip((h-.02,a,b))
@new('fun-stamp',elev=52,scale=2.3)
def _():
    R=mat('#e23b3b',.28,coat=.9,col2='#ff7a5e',grad=(-1,1)); random.seed(5)
    pts=[]
    for k in range(40): a=k*math.pi/20; r=.86+.05*math.sin(5*a)+.035*math.sin(9*a+1); pts.append((r*math.cos(a),r*math.sin(a)))
    extrude(pts,.24,R,bev=.09); lathe([(.6,-.17),(.64,-.2),(.68,-.17)],R,rot=(90,0,0))
    G=mat('#ffe2a0',.3,coat=.8); y=-.2
    tube([(0,y,.36),(0,y,-.42)],.065,G); tube([(-.24,y,.16),(.24,y,.16)],.06,G); tube([(.12*math.cos(t*.63),y,.46+.12*math.sin(t*.63)) for t in range(10)],.045,G,cyc=True)
    tube([(-.42,y,-.12),(-.36,y,-.34),(-.16,y,-.46),(0,y,-.48),(.16,y,-.46),(.36,y,-.34),(.42,y,-.12)],.065,G)
@new('fun-bingo')
def _():
    box((0,.05,0),(1.7,.16,1.7),mat('#c98247',.5,coat=.5,col2='#eab475',grad=(-1,1)),.12,(-10,0,-7))
    from mathutils import Euler
    E=Euler([math.radians(a) for a in(-10,0,-7)]).to_matrix(); P=['#ffd45e','#7fdcec','#ffb3a0','#b9e6a0']
    for i in range(4):
        for j in range(4):
            v=E@Vector((-.57+i*.38,-.07,-.57+j*.38)); hit=i==j; box(tuple(v+Vector((0,.05,0))),(.33,.1,.33),mat(CREAM if not hit else '#fff8ea',.4,coat=.6),.06,(-10,0,-7))
            if hit: ball(tuple(v+E@Vector((0,-.06,0))),(.14,.07,.14),mat('#e8413c',.2,coat=1))
            else: ball(tuple(v+E@Vector((0,-.03,0))),(.09,.05,.09),mat(P[(i*3+j)%4],.25,coat=1))
@new('fun-stroll')
def _():
    W=mat('#c98247',.6,coat=.3,col2='#f0bd80',grad=(-1,1),bump=.4,bscale=14)
    for k in range(5): box((0,-.55+k*.3,-.72),(1.8,.26,.14),W,.04,(0,0,random.Random(k).uniform(-2,2)))
    for x in(-.78,.78): lathe([(0,.62),(.1,.6),(.1,-1),(0,-1)],mat('#fff3dc',.5,coat=.5),loc=(x,.55,0)); ball((x,.55,.68),.15,GOLD())
    for k,c in enumerate(['#ff5a4e','#ffc42e','#1fb3c6','#ff8fb0','#5fca6a']): x=-.58+k*.29; z=.42-.26*(1-(x/.75)**2); extrude([(-.13,.0),(.13,.0),(0,-.32)],.05,mat(c,.4,coat=.6),loc=(x,.5,z),bev=.015)
    tube([(-.78+k*.13,.52,.44-.28*(1-((-.78+k*.13)/.78)**2)) for k in range(13)],.025,mat('#8a5232',.6))
    box((.05,-.28,-.34),(.58,.58,.58),mat('#ff5a4e',.2,coat=1),.12,(0,0,22))
    from mathutils import Euler
    E=Euler([0,0,math.radians(22)]).to_matrix()
    for a,b in((-.15,-.15),(.15,.15),(0,0),(-.15,.15),(.15,-.15)): ball(tuple(Vector((.05,-.28,-.34))+E@Vector((a,-.28,b))),(.055,.055,.055),mat(CREAM,.3))
    for a,b in((-.14,-.14),(.14,.14),(0,0)): ball(tuple(Vector((.05,-.28,-.34))+E@Vector((a,b,.28))),(.055,.055,.055),mat(CREAM,.3))
@new('fun-cup')
def _():
    lathe([(0,.78),(.42,.76),(.5,.68),(.52,.6),(.74,-.62),(.8,-.66),(.8,-.8),(.72,-.82)],mat('#7a4ff0',.22,coat=1,col2='#b79bff',grad=(-1,1)))
    for z,r in((.42,.555),(-.4,.7)): lathe([(r-.01,z-.05),(r+.035,z),(r-.02,z+.05)],GOLD())
@new('craft-1',scale=2.35,look=(0,0,-.12))
def _():
    # raw wool: even little puffs like a fleece, curls on the front, a ribbon round the middle
    random.seed(4); W=mat('#fff0d6',.9,coat=0,col2='#fffdf6',grad=(-.9,.7),bump=.25,bscale=30); n=74
    for k in range(n):
        z=1-2*(k+.5)/n; a=k*2.39996; q=math.sqrt(1-z*z); ball((.72*q*math.cos(a),.5*q*math.sin(a),-.2+.6*z),random.uniform(.2,.25),W)
    C=mat('#e9c99a',.8,coat=0)
    for x,z,s,f in((-.42,.2,.17,1),(.4,.24,.17,-1),(0,.42,.15,1),(-.5,-.42,.14,-1),(.5,-.44,.15,1)):
        y=-.74+.55*(x*x+(z+.2)**2)*.75; tube([(x+f*s*(1-t/15)*math.cos(t*.75),y-.02,z+s*(1-t/15)*math.sin(t*.75)) for t in range(14)],.03,C)
    R=mat('#19a9bd',.35,coat=.6,col2='#5fdcea',grad=(-.4,.1)); tube([(.97*math.cos(t*.2618),.74*math.sin(t*.2618),-.14+.015*math.sin(t)) for t in range(24)],.075,R,cyc=True)
    for s in(1,-1): blob([((s*.2,-.84,-.06),(.17,.07,.12),(0,s*-25,0)),((s*.14,-.84,-.34),(.07,.05,.17),(0,s*-25,0))],R)
    ball((0,-.88,-.12),(.1,.08,.1),R)
@new('tide-6',elev=14,scale=2.45)
def _():
    V=mat('#7a4ff0',.6,coat=.25,col2='#b39bff',grad=(-1,.9)); W=mat('#fff4ee',.1,coat=1,sss=.25); G=GOLD()
    blob([((0,.1,.72),(.23,.22,.4)),((0,.08,.2),(.72,.34,.24)),((0,.06,-.12),(.66,.36,.4)),((0,.06,-.5),(.5,.34,.34))],V,vox=.03,smooth=10)
    lathe([(0,-.74),(.4,-.76),(.5,-.84),(.52,-.96),(0,-.96)],G,loc=(0,.06,0)); ball((0,.1,1.12),(.2,.19,.07),G)
    n=13
    for k in range(n):
        u=(k-(n-1)/2)/((n-1)/2); x=.5*u; z=.36-.62*(1-u*u); y=-.36-.02*(1-u*u)+.2*u**4+(.05 if z>.1 else 0); ball((x,y,z),.125-.03*abs(u),W)
    ball((0,-.4,-.5),(.15,.09,.17),mat('#1fb3c6',.06,coat=1,col2='#8ff0ff',grad=(-1,1))); lathe([(.15,-.03),(.19,0),(.15,.03)],G,loc=(0,-.4,-.5),rot=(90,0,0),sc=(1,1.12,1)); ball((0,-.42,-.36),.05,G)
# ---- Bram's Night Signals: seven lamps, each with its own color and its own mark
def star(n,a,b): return [((a if k%2==0 else b)*math.sin(k*math.pi/n),(a if k%2==0 else b)*math.cos(k*math.pi/n)) for k in range(2*n)]
def ring(r,n=24): return [(r*math.cos(k*2*math.pi/n),r*math.sin(k*2*math.pi/n)) for k in range(n)]
MARK={'fish':[(-.42,.0),(-.2,.2),(.08,.24),(.26,.06),(.46,.24),(.46,-.24),(.26,-.06),(.08,-.24),(-.2,-.2)],
 'star':star(5,.42,.19),'moon':[(.36*math.cos(math.radians(d)),.36*math.sin(math.radians(d))) for d in range(-125,126,14)]+[(-.1+.27*math.cos(math.radians(d)),.27*math.sin(math.radians(d))) for d in range(100,-101,-16)],
 'heart':[(0,-.4),(.36,-.04),(.4,.18),(.24,.34),(.07,.28),(0,.14),(-.07,.28),(-.24,.34),(-.4,.18),(-.36,-.04)],
 'drop':[(0,.46),(.17,.14),(.29,-.1),(.22,-.32),(0,-.4),(-.22,-.32),(-.29,-.1),(-.17,.14)],'cross':[(-.13,.4),(.13,.4),(.13,.13),(.4,.13),(.4,-.13),(.13,-.13),(.13,-.4),(-.13,-.4),(-.13,-.13),(-.4,-.13),(-.4,.13),(-.13,.13)],'dot':ring(.27)}
def lamp(col,hi,mark):
    B=mat('#8a5a30',.3,metal=.5,coat=.8,col2='#e0a860',grad=(-1,1)); L=mat(col,.12,coat=1,emit=.35,col2=hi,grad=(-.8,.8))
    ball((0,0,-.08),(.78,.6,.74),L); lathe([(0,-.7),(.5,-.72),(.58,-.82),(.58,-.96),(0,-.96)],B); lathe([(.44,.56),(.5,.62),(.34,.84),(0,.88)],B)
    tube([(-.2,0,.84),(-.18,0,1.04),(0,0,1.12),(.18,0,1.04),(.2,0,.84)],.05,B)
    extrude(MARK[mark],.1,mat('#fffaf0',.35,coat=.6,emit=.25),loc=(0,-.62,-.08),bev=.03)
for n,(c,h,m) in enumerate([('#e02f38','#ff8a7a','star'),('#f08a1a','#ffd07a','fish'),('#e8c010','#fff08a','cross'),('#2a9d4e','#9be88a','drop'),('#1f86d8','#8fdcff','moon'),('#7a45e0','#cfa8ff','dot'),('#e85a9c','#ffc2dc','heart')],1):
    new(f'sig-{n}',scale=2.25)(lambda c=c,h=h,m=m: lamp(c,h,m))
@new('fun-oil',scale=2.2)
def _():
    M=mat('#1fa0b8',.2,coat=1,col2='#8fe8f4',grad=(-1,1)); G=GOLD(); lathe([(0,-.92),(.66,-.92),(.74,-.8),(.7,-.2),(.5,.12),(.2,.3),(.17,.46),(0,.46)],M); lathe([(.2,.42),(.25,.48),(.2,.56),(0,.58)],G)
    tube([(.55,0,-.3),(.86,0,.12),(1.02,0,.66)],.07,G,rad=[1.3,1,.6]); tube([(-.6,0,-.1),(-.98,0,-.02),(-1.0,0,-.5),(-.68,0,-.62)],.07,G)
    extrude([(0,.34),(.13,.08),(.2,-.1),(.13,-.27),(0,-.32),(-.13,-.27),(-.2,-.1),(-.13,.08)],.1,mat('#ffb21e',.2,coat=1,emit=.3,col2='#fff07a',grad=(1,-1)),loc=(0,-.68,-.45),bev=.03)
@new('fun-signal',scale=2.75,look=(0,0,-.05))
def _():
    R=mat('#e8413c',.3,coat=.9); W=mat('#fff6e6',.35,coat=.8); N=mat('#1f5a78',.3,coat=.9)
    blob([((0,0,-1.0),(.85,.6,.22)),((-.5,-.1,-.95),(.34,.3,.24)),((.5,-.05,-.96),(.36,.3,.22))],mat('#7f8fa8',.7,coat=.2,bump=.4,bscale=10))
    for k in range(5): lathe([(.52-.045*k,-.9+.27*k),(.475-.045*k,-.63+.27*k)],[W,R][k%2],smooth=1)
    lathe([(0,.44),(.42,.44),(.42,.52),(0,.52)],N); lathe([(0,.52),(.22,.52),(.22,.84),(0,.84)],mat('#ffe15a',.1,coat=1,emit=1.6)); lathe([(.36,.84),(.3,.92),(.06,1.12),(0,1.14)],N); ball((0,0,1.18),.07,GOLD())
    for s in(1,-1): extrude([(s*.24,.72),(s*1.15,1.02),(s*1.15,.42),(s*.24,.62)][::s],.05,mat('#fff2a0',.4,emit=.9,alpha=.62),loc=(0,.1,0),bev=.01)
# ---- the Dead Letter Room
@new('fun-key',scale=2.2)
def _():
    G=mat('#f0a818',.18,metal=.55,coat=1,col2='#ffe48a',grad=(-1,1)); a=.62; q=lambda x,z:(x*math.cos(a)-z*math.sin(a),0,x*math.sin(a)+z*math.cos(a))
    tube([q(0,.62+0)]+[q(0,-.95)],.11,G)
    for x,z in((-.2,.72),(.2,.72),(0,1.02)): tube([tuple(Vector(q(x,z))+Vector((.21*math.cos(t*.5236),0,.21*math.sin(t*.5236)))) for t in range(12)],.085,G,cyc=True)
    for z,l in((-.9,.36),(-.66,.26)): tube([q(0,z),q(l,z)],.095,G)
    lathe([(.15,-.06),(.2,0),(.15,.06)],G,loc=q(0,.42),rot=(0,-math.degrees(a),0)); ball(q(0,.79),.11,mat('#e23b4a',.08,coat=1))
@new('fun-parcel',scale=2.3)
def _():
    P=mat('#c98a4c',.7,coat=.2,col2='#e8b478',grad=(-1,1),bump=.25,bscale=14); S=mat('#fff3dc',.6,coat=.3); box((0,0,-.22),(1.5,1.1,1.3),P,.07,(0,0,16))
    from mathutils import Euler
    E=Euler([0,0,math.radians(16)]).to_matrix(); f=lambda *v:tuple(E@Vector(v)+Vector((0,0,-.22)))
    for pts in([(-.0,-.57,-.65),(0,-.57,.67),(0,.57,.67)],[(-.77,-.57,.05),(.77,-.57,.05),(.77,.57,.05)],[(-.77,-.57,.05),(-.77,.57,.05)],[(-.77,0,.67),(.77,0,.67)],[(-.77,0,.67),(-.77,0,-.6)],[(.77,0,.67),(.77,0,-.6)]): tube([f(*v) for v in pts],.04,S,smooth=False)
    for s in(1,-1): tube([f(0,0,.7),f(s*.3,-.04,.95),f(s*.42,-.02,.76),f(0,0,.7)],.045,S)
    box(f(.38,-.57,-.33),(.46,.03,.32),mat('#fff8ea',.6),.02,(0,0,16)); box(f(-.45,-.57,.34),(.26,.03,.3),mat('#e8413c',.5),.02,(0,0,16))
@new('fun-letter',scale=2.35)
def _():
    P=mat('#fff3dc',.6,coat=.35,col2='#ffffff',grad=(-1,1)); box((0,0,-.15),(1.9,.12,1.3),P,.06,(-14,0,-7))
    from mathutils import Euler
    E=Euler([math.radians(a) for a in(-14,0,-7)]).to_matrix(); f=lambda *v:tuple(E@Vector(v)+Vector((0,0,-.15))); L=mat('#dcb98a',.6)
    tube([f(-.92,-.075,.6),f(0,-.1,-.08),f(.92,-.075,.6)],.028,L,smooth=False); tube([f(-.92,-.075,-.6),f(-.22,-.085,.02)],.02,L); tube([f(.92,-.075,-.6),f(.22,-.085,.02)],.02,L)
    lathe([(0,.07),(.2,.08),(.3,.04),(.33,-.02),(0,-.02)],mat('#e02f38',.2,coat=1),loc=f(0,-.1,-.06),rot=(76,0,-7),wave=(9,.03),seg=90); extrude([(0,-.15),(.14,-.01),(.15,.08),(.08,.13),(0,.07),(-.08,.13),(-.15,.08),(-.14,-.01)],.05,mat('#ff9a8a',.25,coat=1),loc=f(0,-.2,-.06),bev=.015)
if __name__=='__main__': items.run(sys.argv[1:] or list(N))
