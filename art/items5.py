import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from items import *
import items
from items4 import eyes
N={}
def new(n,**k):
    def d(f): IT[n]=(f,k); N[n]=1; return f
    return d
YARN=lambda c,c2=None:mat(c,.8,coat=0,col2=c2,grad=(-1,.9) if c2 else None,bump=.5,bscale=24)
# ---- knitting
@new('craft-1')
def _():
    for (x,y,z),r,c in (((-.35,.1,-.3),.62,'#ff5a6a'),((.48,-.25,-.62),.46,'#23b3c8'),((.3,.3,.3),.42,'#ffc42e')):
        M=mat(c,.2,coat=1); R=(62,0,x*30); lathe([(0,.0),(r*.8,.0),(r*.86,.1),(r,.1),(r,-.06),(0,-.06)],M,loc=(x,y,z),rot=R)
        from mathutils import Euler
        E=Euler([math.radians(a) for a in R]).to_matrix()
        for a,b in((-1,-1),(1,-1),(1,1),(-1,1)): ball(tuple(Vector((x,y,z))+E@Vector((a*r*.24,b*r*.24,.03))),r*.13,mat('#5a2433',.5))
@new('craft-2')
def _():
    Y=YARN('#ff7a4a','#ffb27a'); ball((0,0,-.18),.74,Y); random.seed(2)
    for g in range(4):
        ax=Vector((random.uniform(-1,1),random.uniform(-.6,.2),random.uniform(-1,1))).normalized(); u=ax.orthogonal().normalized(); v=ax.cross(u)
        for k in range(-3,4): o=k*.11; q=math.sqrt(max(0,.76**2-o*o)); tube([tuple(Vector((0,0,-.18))+ax*o+u*q*math.cos(t*.3927)+v*q*math.sin(t*.3927)) for t in range(16)],.05,Y,cyc=True)
    tube([(.6,-.3,-.6),(.95,-.4,-.9),(1.1,-.1,-.93),(.7,.1,-.93)],.05,Y)
    for s in(-1,1): tube([(s*-.75,.3,-.7),(s*.75,-.1,1.05)],.045,mat('#e9bd7a',.35,coat=.6)); ball((s*.78,-.11,1.1),.11,mat('#7a4ff0',.25,coat=1))
@new('craft-3')
def _():
    Y=YARN('#2bb8b0','#7fe6d2'); W=YARN('#fff3dc'); blob([((-.2,0,z),(.36,.32,.3)) for z in(.6,.3,0,-.3)]+[((-.12,0,-.58),(.4,.34,.34)),((.25,-.03,-.68),(.4,.32,.28)),((.55,-.05,-.7),(.32,.3,.25))],Y,vox=.035)
    lathe([(.34,.62),(.42,.66),(.42,.98),(.34,1.02),(.26,.98)],W,loc=(-.2,0,0),seg=80,wave=(22,.035)); 
    for z in(.42,.18): lathe([(.355,z-.05),(.385,z),(.355,z+.05)],YARN('#ffc42e'),loc=(-.2,0,0))
    ball((.72,-.06,-.72),(.24,.27,.23),W); ball((-.38,0,-.72),(.25,.3,.24),W)
@new('craft-4')
def _():
    Y=YARN('#e8485a','#ff8a7a'); lathe([(0,.62),(.3,.58),(.62,.35),(.8,-.05),(.84,-.4)],Y,seg=104,wave=(26,.02)); lathe([(.84,-.38),(.95,-.42),(.97,-.72),(.9,-.84),(.78,-.82)],YARN('#fff3dc'),seg=120,wave=(34,.022))
    lathe([(.76,.08),(.79,.05),(.82,-.1),(.8,-.14)],YARN('#ffd84a')); random.seed(1); blob([((random.gauss(0,.13),random.gauss(0,.13),.8+random.gauss(0,.12)),.15) for _ in range(22)],YARN('#fff3dc'),vox=.04,smooth=2)
@new('craft-5',scale=2.7,look=(0,0,-.32),catcher=-1.45)
def _():
    A=YARN('#3f7fe0','#7fb2ff'); B=YARN('#fff3dc')
    for k in range(12): a=k*math.pi/6; blob([((.68*math.cos(a),.5*math.sin(a),-.1+.1*math.cos(a)),(.24,.24,.24))],[A,B][k%2])
    for x,sw,L in((-.3,-.12,6),(.32,.1,5)):
        for k in range(L): box((x+sw*k*.4,-.62-.03*k,-.22-.17*k),(.42,.17,.19),[A,B][k%2],.05,(0,-sw*40,0))
        for q in range(5): tube([(x+sw*L*.4-.17+q*.085,-.62-.03*L,-.2-.17*L),(x+sw*L*.4-.18+q*.09,-.66-.03*L,-.36-.17*L)],.028,A)
@new('craft-6',elev=30)
def _():
    P=['#ff6a6a','#ffc42e','#34b8a8','#8f6cf0','#fff3dc','#4a90e8']; random.seed(3)
    blob([((0,.15,-.35),(1.0,.55,.62)),((-.75,.1,-.6),(.35,.4,.3)),((.75,.1,-.6),(.35,.4,.3)),((-.7,.2,.05),(.35,.36,.3)),((.7,.2,.05),(.35,.36,.3))],YARN('#fff3dc'))
    for i in range(5):
        for j in range(4):
            x=-.72+i*.36; z=-.78+j*.31; y=-.42-.16*(1-(x/.95)**2)-.02+.1*(j-1.5)*(.6 if j>1 else -.2); box((x,y+.02,z),(.35,.12,.3),mat(P[(i*2+j)%6],.75,coat=0,bump=.4,bscale=20),.05,(-14+j*-9,0,x*22))
    for x,z in((-1.02,-.8),(1.02,-.8),(-.98,.3),(.98,.3)): blob([((x+random.gauss(0,.05),-.05+random.gauss(0,.05),z+random.gauss(0,.05)),.08) for _ in range(9)],YARN('#ff6a6a'),vox=.03,smooth=2)
@new('craft-7')
def _():
    B=mat('#b9764a',.8,coat=0,col2='#e3a870',grad=(-1,1),bump=.5,bscale=18); L=mat('#f7dfb8',.8,coat=0,bump=.4,bscale=18)
    blob([((0,.05,-.45),(.6,.5,.52)),((0,0,.35),(.52,.46,.46)),((-.42,.02,.72),(.19,.13,.19)),((.42,.02,.72),(.19,.13,.19)),((-.58,-.2,-.35),(.18,.2,.3),(0,35,0)),((.58,-.2,-.35),(.18,.2,.3),(0,-35,0)),((-.42,-.4,-.82),(.24,.32,.2)),((.42,-.4,-.82),(.24,.32,.2))],B)
    ball((0,-.38,.22),(.24,.18,.19),L); ball((0,-.55,.29),(.08,.05,.06),mat('#3a2018',.15,coat=1)); tube([(-.08,-.555,.17),(0,-.56,.14),(.08,-.555,.17)],.015,'#3a2018')
    for x in(-1,1): ball((x*.2,-.42,.45),(.065,.04,.075),mat('#1f1214',.05,coat=1)); ball((x*.2+.02,-.46,.48),.018,mat('#ffffff',.2,emit=1)); ball((x*.42,-.1,.72),(.11,.05,.11),L); ball((x*.43,-.70,-.82),(.13,.05,.12),L)
    box((.18,-.45,-.5),(.3,.08,.3),mat('#ff6a6a',.75,coat=0),.04,(0,8,0)); lathe([(.4,-.06),(.47,.0),(.4,.07)],mat('#23b3c8',.6),loc=(0,0,-.02)); extrude([(0,0),(.22,.14),(.22,-.14)],.08,mat('#23b3c8',.6),loc=(.02,-.5,-.03),bev=.03); extrude([(0,0),(-.22,.14),(-.22,-.14)],.08,mat('#23b3c8',.6),loc=(-.02,-.5,-.03),bev=.03); ball((0,-.54,-.03),.07,mat('#23b3c8',.6))
# ---- garden
G1=lambda:mat('#2f9e44',.4,coat=.5,col2='#8fdc4a',grad=(-.6,1.1))
@new('farm-1')
def _():
    extrude([(-.55,-.9),(.55,-.9),(.58,.7),(-.58,.7)],.12,mat('#fff1cf',.6),loc=(-.05,0,0),rot=(-8,6,0),bev=.04); extrude([(-.55,.45),(.55,.45),(.56,.72),(-.56,.72)],.14,mat('#3fae5a',.5),loc=(-.05,-.02,0),rot=(-8,6,0),bev=.04); ball((-.02,-.16,-.1),(.3,.07,.3),mat('#ff7a2e',.35,coat=.6)); 
    for a in(-30,0,30): leaf((-.0,.12),(math.sin(math.radians(a))*.3,.42),.07,G1(),0,-.2)
    random.seed(2)
    for k in range(8): ball((.45+random.uniform(-.25,.45),-.5+random.uniform(-.2,.2),-.93),(.09,.06,.05),mat('#c98a3f',.5),(0,0,random.random()*180))
@new('farm-2')
def _():
    for x,z,q in((-.42,-.35,.38),(.4,-.4,.36),(0,-.5,.42)):
        y=-.25 if x==0 else .05; ball((x,y,z),(q,q*.95,q),mat('#e8244f',.2,coat=1,col2='#ff6a8a',grad=(-.8,.1))); lathe([(q*.38,-q*.85),(q*.12,-q*1.2),(.02,-q*1.55),(0,-q*1.6)],mat('#fff3f0',.4),loc=(x,y,z)); 
        for a in(-28,0,28): leaf((x,z+q*.8),(x+math.sin(math.radians(a))*.75,z+q+.75-abs(a)*.004),.13,G1(),a*.002,y)
    tube([(-.3,-.35,.0),(0,-.5,.02),(.3,-.3,.0)],.04,mat('#e9cf98',.7))
@new('farm-3')
def _():
    from mathutils import Euler
    for x,rot,s in((-.28,-16,1),(.34,14,.92)):
        Y=mat('#ffc21a',.25,coat=.9,col2='#ffe97a',grad=(-.8,.9)); E=Euler((0,math.radians(rot),0)).to_matrix(); O=Vector((x,-.05,-.1))
        lathe([(0,-.8*s),(.2*s,-.75*s),(.3*s,-.3*s),(.27*s,.3*s),(.14*s,.75*s),(0,.88*s)],Y,loc=tuple(O),rot=(0,rot,0))
        for r in range(13):
            z=-.6+r*.105; q=.31*math.sqrt(max(.05,1-((z+.15)/1.02)**2))
            for k in range(8): a=-1.5+k*.43+(r%2)*.2; ball(tuple(O+E@Vector((q*math.sin(a)*s,-q*math.cos(a)*s,z*s))),(.062*s,.05*s,.056*s),Y,seg=12)
        for a,b in((-.55,.35),(.55,.3),(-.35,.75),(.35,.7)): e=O+E@Vector((a*s,.05,b*s-.05)); b0=O+E@Vector((0,0,-.88*s)); leaf((b0.x,b0.z),(e.x,e.z),.2,G1(),.12*(1 if a<0 else -1),-.12 if abs(a)>.4 else .1)
@new('farm-4')
def _():
    P=mat('#f0701a',.3,coat=.8,col2='#ffa83e',grad=(-.9,.5)); blob([((.46*math.cos(k*math.pi/5),.42*math.sin(k*math.pi/5),-.3),(.44,.42,.58)) for k in range(10)],P,vox=.035,smooth=3)
    tube([(0,0,.18),(.02,0,.45),(.18,-.04,.66)],.11,mat('#6f8f3a',.5,col2='#a5c25a',grad=(.1,.7)),rad=[1.5,1,.9]); leaf((.05,.35),(.85,.62),.26,G1(),-.12,-.1); tube([(.0,-.1,.38),(-.3,-.35,.5),(-.5,-.4,.3),(-.62,-.42,.46),(-.74,-.4,.36)],.025,G1())
@new('farm-6',elev=30)
def _():
    lathe([(0,-.92),(.45,-.92),(.5,-.84),(.9,-.4),(1.05,-.02),(1.0,.0),(.85,-.3),(0,-.6)],mat('#2f6fb5',.18,coat=1,col2='#6fa8e8',grad=(-1,0))); random.seed(6); L=[mat(c,.45,coat=.4) for c in('#3fae4a','#7acb4a','#a5dc5a')]
    for k in range(38): a=random.random()*6.28; r=random.random()**.5*.82; ball((r*math.cos(a),r*math.sin(a),.02+.28*(1-r)+random.uniform(-.05,.1)),(.24,.17,.07),random.choice(L),(random.uniform(-40,40),random.uniform(-40,40),random.random()*180))
    for x,y in((-.4,-.45),(.35,-.5),(.0,-.15),(.55,.05),(-.55,.1)): ball((x,y,.3),.17,mat('#f0323c',.12,coat=1))
    for x,y in((.02,-.62),(-.2,.2),(.62,-.25)): lathe([(0,.03),(.17,.03),(.18,0),(.17,-.03),(0,-.03)],mat('#ff9a3a',.4),loc=(x,y,.3),rot=(28,14,0))
    for x,y in((-.62,-.2),(.2,.12),(.15,-.42)): lathe([(0,.03),(.15,.03),(.18,0),(.17,-.03),(0,-.03)],mat('#d9f5c0',.3),loc=(x,y,.33),rot=(20,-18,0))
@new('farm-7')
def _():
    lathe([(0,-.92),(.75,-.92),(.95,-.72),(1.0,-.2),(.98,.05),(.9,.08),(0,.0)],mat('#d9522c',.25,coat=.9,col2='#f5895a',grad=(-.9,.1))); lathe([(0,.02),(.88,.04)],mat('#ffab3a',.15,coat=1),smooth=0); 
    for x in(-1,1): tube([(x*.92,0,-.15),(x*1.22,0,-.12),(x*1.2,0,-.42),(x*.95,0,-.45)],.08,mat('#d9522c',.25,coat=.9))
    tube([(.45*math.cos(k*.5)*(1-.018*k),.42*math.sin(k*.5)*(1-.018*k),.07) for k in range(18)],.045,mat('#fff6e2',.3)); random.seed(4)
    for k in range(9): a=random.random()*6.28; r=random.uniform(.2,.72); ball((r*math.cos(a),r*math.sin(a),.1),(.07,.05,.04),mat('#3f8f3a',.4),(0,0,random.random()*180))
    steam(-.28,.3); steam(.2,.36)
@new('farm-5')
def _():
    W=mat('#c98544',.5,coat=.3,col2='#eebb74',grad=(-.95,-.1)); D=mat('#9a5c28',.5)
    for k in range(5): z=-.88+k*.15; r=.72+.05*k; tube([(r*1.15*math.cos(q*.2618),r*.85*math.sin(q*.2618),z+(.02 if (q+k)%2 else -.02)) for q in range(24)],.085,[W,D][k%2],cyc=True)
    tube([(-1.0,0,-.2),(-.75,.05,.75),(0,.05,1.1),(.75,.05,.75),(1.0,0,-.2)],.075,D); lathe([(0,-.95),(.7,-.95),(.85,-.3),(0,-.25)],mat('#7a4520',.7)); extrude([(0,0),(.24,.16),(.24,-.16)],.08,'#ff5a4a',loc=(.0,-.02,1.1),bev=.04); extrude([(0,0),(-.24,.16),(-.24,-.16)],.08,'#ff5a4a',loc=(0,-.02,1.1),bev=.04)
    blob([((-.45+.2*math.cos(k*1.257),-.15+.2*math.sin(k*1.257),.02),(.2,.2,.26)) for k in range(5)],mat('#f07a1a',.3,coat=.8)); ball((.28,-.35,-.02),.24,mat('#e8244f',.2,coat=1)); ball((.05,-.55,-.08),.17,mat('#f0323c',.12,coat=1)); lathe([(0,-.5),(.15,-.4),(.18,0),(.08,.45),(0,.5)],mat('#ffd02e',.3,coat=.8,bump=.6,bscale=14),loc=(.55,.05,.25),rot=(0,24,0)); leaf((.4,0),(.95,.45),.14,G1(),.1,-.1); 
    for a in(-.55,-.2,.15): leaf((a,.1),(a*1.4,.75),.14,G1(),.05,.25)
# ---- parts, tools, pack
STEEL=lambda:mat('#aebfcb',.2,metal=.75,coat=.6,col2='#eaf3f8',grad=(-1,1))
@new('parts-1')
def _():
    B=BRASS(); R=(0,28,0); lathe([(0,.95),(.42,.92),(.5,.8),(.5,.62),(.2,.56),(.19,-.75),(0,-1.0)],B,rot=R); box((.27,-.02,.86),(.72,.12,.16),mat('#8a5a18',.4),.02,(0,28,0)) if False else None
    from mathutils import Euler
    E=Euler((0,math.radians(28),0)).to_matrix(); tube([tuple(E@Vector((.23*math.cos(t*.7),.23*math.sin(t*.7),.45-t*.028))) for t in range(42)],.055,B); box(tuple(E@Vector((0,0,.95))),(.72,.13,.1),mat('#7a4a12',.5),.02,(0,28,20))
@new('parts-2')
def _():
    S=STEEL(); tube([(.5*math.cos(t*.42),.5*math.sin(t*.42),-.85+t*.0215) for t in range(80)],.09,S); 
    for z in(-.88,.9): lathe([(.0,z-.05),(.55,z-.05),(.6,z),(.55,z+.05),(0,z+.05)],mat('#ff6a4a',.3,coat=.8))
@new('parts-3')
def _():
    for (x,z,r,n,c) in((-.22,-.12,.78,10,BRASS()),(.66,.6,.42,8,STEEL())):
        P=[]
        for k in range(n):
            a=k*2*math.pi/n
            for d,q in((-.21,.78),(-.13,1),(.13,1),(.21,.78)): P.append((r*q*math.sin(a+d*10/n),r*q*math.cos(a+d*10/n)))
        extrude(P,.24,c,loc=(x,0 if r>.5 else -.15,z),bev=.045,holes=([(r*.3*math.sin(k*math.pi/12),r*.3*math.cos(k*math.pi/12)) for k in range(24)],)); tube([(x+r*.42*math.cos(k*.5236),-.17 if r>.5 else -.32,z+r*.42*math.sin(k*.5236)) for k in range(12)],.05,mat('#ff6a4a',.3),cyc=True)
@new('parts-4')
def _():
    R=mat('#e23a3a',.22,coat=1,col2='#ff7a66',grad=(-1,.2)); box((0,0,-.55),(1.75,.95,.78),R,.08); box((0,0,-.08),(1.85,1.02,.2),mat('#c22c30',.25,coat=1),.06); box((0,-.5,-.2),(.36,.1,.3),GOLD(),.05); tube([(-.5,0,0),(-.45,0,.42),(.45,0,.42),(.5,0,0)],.075,mat('#3a3f4a',.4)); S=STEEL()
    tube([(-.62,.1,0),(-.8,.1,.85)],.07,S); lathe([(0,0),(.16,.02),(.2,.18),(.14,.34),(.06,.34),(.06,.16),(-.0,.14)],S,loc=(-.8,.1,.8),rot=(0,-12,0)); tube([(.68,.05,0),(.76,.05,.6)],.045,S); lathe([(0,0),(.12,.0),(.15,.1),(.12,.42),(0,.46)],mat('#ffc42e',.3,coat=.8),loc=(.77,.05,.58),rot=(0,8,0)); ball((-.5,-.5,-.62),.05,GOLD()); ball((.5,-.5,-.62),.05,GOLD())
@new('tool-1')
def _():
    S=STEEL(); O=mat('#ff8a2a',.25,coat=1,col2='#ffb45a',grad=(-1,0))
    for x in(-1,1): extrude([(x*-.02,-.1),(x*.16,-.02),(x*.52,.95),(x*.46,1.08),(x*.3,.95)],.07,S,loc=(0,-.05*x,.05),bev=.025); tube([(x*-.06,-.05*x,.05),(x*-.26,-.05*x,-.28)],.09,O); tube([(x*-.42+.27*math.cos(t*.5236),-.05*x,-.58+.33*math.sin(t*.5236)) for t in range(12)],.105,O,cyc=True)
    ball((0,-.13,.08),(.1,.06,.1),GOLD())
@new('tool-2')
def _():
    W=WOOD(); GO=GOLD(); 
    for z in(-.9,.9): lathe([(0,z-.09),(.66,z-.09),(.72,z),(.66,z+.09),(0,z+.09)],W)
    for k in range(3): a=k*2.094+.9; tube([(.58*math.cos(a),.58*math.sin(a),-.85),(.58*math.cos(a),.58*math.sin(a),.85)],.05,GO)
    lathe([(.48,-.8),(.5,-.45),(.1,-.02),(.1,.02),(.5,.45),(.48,.8)],GL()); lathe([(0,-.8),(.44,-.8),(.4,-.55),(0,-.32)],mat('#ffb83a',.6,emit=.15)); lathe([(0,.04),(.1,.06),(.4,.4),(.4,.48),(0,.5)],mat('#ffb83a',.6,emit=.15)); tube([(0,0,.05),(0,0,-.5)],.022,mat('#ffb83a',.6,emit=.2))
@new('tool-3')
def _():
    ball((0,-.1,-.18),.62,mat('#fff2fb',.06,coat=1,sss=.3,col2='#cfe9ff',grad=(.3,-.8))); ball((-.2,-.62,.08),(.16,.06,.13),mat('#ffffff',.2,emit=1)); ball((.26,-.55,-.42),(.2,.08,.14),mat('#ffb8e6',.2,alpha=.5)); ball((-.3,-.52,-.46),(.18,.08,.12),mat('#a5ffe6',.2,alpha=.5)); G=GOLD()
    lathe([(0,-.95),(.55,-.95),(.6,-.86),(.42,-.74),(.4,-.6),(.5,-.5)],G); 
    for k in range(5): a=-1.2+k*.6; x,z=math.sin(a)*1.02,math.cos(a)*.98-.12; extrude([((.17 if j%2==0 else .06)*math.sin(j*math.pi/4),(.17 if j%2==0 else .06)*math.cos(j*math.pi/4)) for j in range(8)],.04,mat('#ffd84a',.2,emit=.5),loc=(x,-.2,z),bev=.02)
@new('pack')
def _():
    for a,c,x in((-14,'#23b3c8',-.32),(12,'#ff6a5a',.32),(0,'#7a4ff0',0)):
        y=.12 if a else -.08; extrude([(-.52,-.78),(.52,-.78),(.52,.78),(-.52,.78)],.07,mat('#fffaf0',.4,coat=.5),loc=(x,y,-.05),rot=(0,a,0),bev=.06); extrude([(-.44,-.7),(.44,-.7),(.44,.7),(-.44,.7)],.07,mat(c,.25,coat=1),loc=(x,y-.03,-.05),rot=(0,a,0),bev=.05)
    box((0,-.2,-.02),(.62,.05,.4),mat('#fffaf0',.4),.1); extrude([(-.1,-.1),(.1,-.12),(-.06,-.36)],.04,mat('#fffaf0',.4),loc=(-.08,-.2,-.08),bev=.01)
    for x in(-.17,0,.17): ball((x,-.24,-.02),.055,'#7a4ff0')
# ---- generators
@new('loom',scale=2.75,look=(0,0,.05))
def _():
    W=mat('#d99a58',.5,coat=.3,col2='#f5cd92',grad=(-.95,.0)); D=mat('#b06a34',.5)
    for k in range(6): z=-.88+k*.15; r=.78+.03*k; tube([(r*1.1*math.cos(q*.2618),r*.85*math.sin(q*.2618),z+(.02 if (q+k)%2 else -.02)) for q in range(24)],.085,[W,D][k%2],cyc=True)
    lathe([(0,-.95),(.75,-.95),(.88,-.12),(0,-.1)],mat('#ff9aa8',.8),sc=(1.05,.85,1)); 
    for k in range(18): a=k*math.pi/9; ball((1.0*math.cos(a),.8*math.sin(a),.02),(.15,.13,.12),mat(['#ff8a9a','#fff3dc'][k%2],.8,coat=0))
    for (x,y,z),r,c in(((-.42,-.05,.22),.36,'#ff7a4a'),((.35,-.15,.2),.38,'#23b3c8'),((.02,.25,.38),.34,'#ffc42e')):
        Y=YARN(c); ball((x,y,z),r,Y); random.seed(x)
        for g in range(3):
            ax=Vector((random.uniform(-1,1),-.4,random.uniform(-1,1))).normalized(); u=ax.orthogonal().normalized(); v=ax.cross(u)
            for q in range(-1,2): o=q*r*.28; h=math.sqrt(r*r*1.05-o*o); tube([tuple(Vector((x,y,z))+ax*o+u*h*math.cos(t*.524)+v*h*math.sin(t*.524)) for t in range(12)],.032,Y,cyc=True)
    for s in(-1,1): tube([(s*.05,.1,.2),(s*.62,.05,1.1)],.042,mat('#e9bd7a',.35,coat=.6)); ball((s*.65,.05,1.14),.1,mat('#e8485a',.25,coat=1))
@new('cart',scale=2.85,look=(0,0,.05))
def _():
    B=mat('#2fa36a',.35,coat=.7,col2='#6fd89a',grad=(-.8,.2)); W=WOOD(); box((0,0,-.28),(1.9,1.0,.56),B,.07); box((0,0,.02),(2.05,1.12,.12),W,.04); 
    for x in(-.55,.55):
        tube([(x+.34*math.cos(k*.5236),-.6,-.62+.34*math.sin(k*.5236)) for k in range(12)],.075,mat('#5a3a2a',.5),cyc=True); [tube([(x,-.6,-.62),(x+.32*math.cos(k*1.047),-.6,-.62+.32*math.sin(k*1.047))],.03,W) for k in range(6)]; ball((x,-.62,-.62),.09,GOLD())
    box((0,-.02,.1),(1.8,.9,.1),mat('#5a3420',.9,coat=0),.03); random.seed(5); L=[mat(c,.45,coat=.4) for c in('#2f9e44','#5cc04a','#93d84f')]
    for k in range(46): x=random.uniform(-.85,.85); y=random.uniform(-.4,.35); ball((x,y,.2+random.uniform(0,.3)),(.19,.08,.12),random.choice(L),(random.uniform(-50,50),random.uniform(-60,60),random.random()*90),16)
    ball((-.5,-.42,.32),.21,mat('#e8244f',.2,coat=1)); ball((.05,-.46,.3),.19,mat('#ff8a1c',.25,coat=.9)); ball((.55,-.42,.33),.2,mat('#f0323c',.12,coat=1)); 
    tube([(.35,.25,.2),(.35,.25,1.0)],.04,G1()); [ball((.35+.24*math.cos(k*.628),.18,1.08+.24*math.sin(k*.628)),(.13,.05,.08),mat('#ffc42e',.4),(0,-k*36,0),16) for k in range(10)]; ball((.35,.14,1.08),(.17,.08,.17),mat('#6a3a18',.7,bump=.6,bscale=18)); tube([(.95,.2,.0),(1.2,.2,.42)],.05,W)
if __name__=='__main__': items.run(sys.argv[1:] or list(N))
