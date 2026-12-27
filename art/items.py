import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from r3 import *
import random
IT={}
def item(name,**k):
    def d(f): IT[name]=(f,k); return f
    return d
GOLD=lambda:mat('#ffbe3a',.18,metal=.75,coat=1); BRASS=lambda:mat('#e39b34',.2,metal=.8,coat=1,col2='#ffd27a',grad=(-1,.8)); GL=lambda c='#e8fbff':fglass(c)
WOOD=lambda:mat('#a8642f',.45,coat=.4,col2='#cf8a4a',grad=(-1,1)); GREEN=lambda:mat('#2f9e44',.35,coat=.5,col2='#8fdc4a',grad=(-.8,1)); CREAM=lambda:mat('#fff3dc',.35); PORC=lambda:mat('#ffffff',.12,coat=1)
def leaf(a,b,w,m,bend=.15,y=0):
    """a pointed leaf from a to b in the xz plane"""
    ax,az=a; bx,bz=b; dx,dz=bx-ax,bz-az; L=math.hypot(dx,dz); nx,nz=-dz/L,dx/L; V=[];F=[];n=14
    for i in range(n+1):
        t=i/n; h=w*math.sin(math.pi*t**.8)*(1-.25*t); cx,cz=ax+dx*t+nx*bend*math.sin(math.pi*t),az+dz*t+nz*bend*math.sin(math.pi*t)
        for q,d in((-1,.0),(-.5,-.05),(0,.04),(.5,-.05),(1,0)): V.append((cx+nx*h*q,y-.25*math.sin(math.pi*t)*.5+d-.12*t,cz+nz*h*q))
    for i in range(n):
        for j in range(4): k=i*5+j; F.append((k,k+1,k+6,k+5))
    me=bpy.data.meshes.new('f'); me.from_pydata(V,[],F); o=fin(link(me),m); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.07; s.offset=0; u=o.modifiers.new('u','SUBSURF'); u.levels=u.render_levels=2; return o
def bolt(loc,s,m=None,d=.12): return extrude([(.18,1),(-.55,-.12),(-.06,-.12),(-.22,-1),(.58,.2),(.08,.2),(.42,1)],d,m or mat('#ffd22e',.22,coat=1,emit=.12),loc=loc,bev=.05,sc=s)
def steam(x,z,y=0):
    tube([(x,y,z),(x-.09,y,z+.16),(x+.07,y,z+.34),(x-.03,y,z+.52)],.05,mat('#ffffff',.6,alpha=.55,coat=0,emit=.25),rad=[.5,1.1,1,.2])
def cup(loc,m,r=.5,liq='#b8622a',h=.62,sc=1,handle=True):
    x,y,z=loc; lathe([(0,0),(r*.5,0),(r*.6,.03),(r*.92,h*.5),(r,h),(r*.93,h),(r*.86,h*.55),(0,.1)],m,loc=loc); lathe([(0,h*.84),(r*.9,h*.84)],mat(liq,.06,coat=1),loc=loc,smooth=0)
    if handle: tube([(x+r*.9,y,z+h*.82),(x+r*1.45,y,z+h*.8),(x+r*1.5,y,z+h*.35),(x+r*.75,y,z+h*.22)],r*.13,m)
@item('tea-1')
def _():
    tube([(0,0,-.98),(.03,0,-.4),(0,0,.1)],.06,GREEN()); g=GREEN(); leaf((0,-.35),(-1.05,.45),.36,g,.2); leaf((.02,-.2),(1.08,.5),.36,g,-.2); leaf((0,.0),(0,1.12),.27,mat('#7ccb3a',.3,coat=.6,col2='#d6f57a',grad=(0,1.1)),0,-.05)
@item('tea-2')
def _():
    extrude([(-.55,-.95),(.55,-.95),(.6,-.8),(.6,.25),(.28,.62),(-.28,.62),(-.6,.25),(-.6,-.8)],.3,mat('#fff6e4',.5,sss=.2),bev=.1); extrude([(-.46,-.82),(.46,-.82),(.46,-.12),(-.46,-.12)],.3,mat('#c9793a',.55,bump=.5,bscale=22),loc=(0,-.06,0),bev=.06)
    box((0,-.02,.62),(.5,.42,.14),mat('#e9d9b4',.4),.05); tube([(0,0,.7),(-.05,0,1.0),(.35,-.05,1.12),(.75,-.15,.9),(.8,-.2,.6)],.022,'#ffffff')
    extrude([(-.26,-.32),(.26,-.32),(.26,.3),(-.26,.3)],.05,mat('#27b98a',.35),loc=(.82,-.28,.32),rot=(0,6,0),bev=.04); leaf((.72,.12),(.92,.52),.1,mat('#eaffd0',.4),.04,-.38)
@item('tea-3')
def _():
    lathe([(0,-.95),(.55,-.95),(1.05,-.78),(1.08,-.74),(.55,-.84),(0,-.84)],mat('#2bb8c8',.15,coat=1)); cup((-.08,0,-.84),PORC(),.74,h=1.0); lathe([(.70,.42),(.728,.5),(.735,.62),(.72,.7)],mat('#ff5a4a',.2),loc=(-.08,0,-.62)); steam(-.3,.3); steam(.12,.36)
@item('tea-4')
def _():
    C=mat('#d9522c',.24,col2='#f58a52',grad=(-.9,.6)); Y=mat('#ffd98f',.3); s=.86
    lathe([(0,-.92),(.45,-.92),(.62,-.85),(.88,-.45),(.9,-.05),(.7,.35),(.5,.46)],C,sc=s); lathe([(.8,-.62),(.925,-.45),(.95,-.25),(.93,-.06),(.86,.08)],Y,sc=s)
    for k in range(9): a=-1.35+k*.34; ball((math.sin(a)*.82,-math.cos(a)*.82,-.24),.055,mat('#e0532c',.3))
    lathe([(0,.72),(.2,.7),(.42,.6),(.56,.46),(.55,.42),(0,.42)],C,sc=s); ball((0,0,.7),.13,Y)
    tube([(.67,0,.17),(1.05,0,.2),(1.12,0,-.17),(.7,0,-.45)],.09,C); tube([(-.6,0,-.3),(-.86,0,-.1),(-.98,0,.2),(-1.1,0,.32)],.13,C,rad=[1.5,1.1,.8,.75])
@item('tea-5')
def _():
    B=mat('#2f4f86',.18,coat=1,col2='#5d86c9',grad=(-1,.2)); lathe([(0,-.92),(.4,-.92),(.45,-.8),(.8,-.55),(1.0,-.1),(1.04,.16),(.97,.18),(.86,-.1),(0,-.3)],B); lathe([(0,.04),(.94,.04)],mat('#93c83a',.5,coat=.3,bump=.6,bscale=9),smooth=0); tube([(-.45,-.35,.08),(-.1,-.5,.09),(.2,-.3,.09),(.5,-.42,.08)],.045,mat('#cbe87a',.5),rad=[.3,1,1,.3])
    lathe([(0,0),(.13,0),(.13,.6),(0,.62)],mat('#e8c07a',.4),loc=(.52,.2,.62),rot=(0,28,0)); lathe([(.12,.02),(.24,-.3),(.2,-.62),(.1,-.7)],mat('#ffe3a3',.45),loc=(.52,.2,.62),rot=(0,28,0),seg=72,wave=(18,.1)); lathe([(.14,.05),(.15,0),(.14,-.05)],'#3a5a9a',loc=(.52,.2,.62),rot=(0,28,0))
@item('tea-6')
def _():
    lathe([(0,-.93),(.42,-.93),(.6,.5),(0,.5)],mat('#d39a62',.35,col2='#f3cfa0',grad=(-.8,.5),coat=.8)); lathe([(0,-.97),(.46,-.97),(.5,-.9),(.66,.58),(.62,.58)],GL()); random.seed(4)
    for k in range(17): a=random.uniform(-1.5,1.5); z=-.8+.09*(k%4)*1.3; r=.42+.1*(z+.9); ball((math.sin(a)*r,-math.cos(a)*r,z),.095,mat('#2a1518',.08,coat=1))
    lathe([(.72,.55),(.74,.6),(.72,.68),(.6,.72),(.55,.66)],mat('#1fa9bd',.25)); lathe([(.6,.68),(.52,.92),(.28,1.02),(0,1.04)],GL('#dffaff')); tube([(.08,0,.3),(.34,0,1.42)],.085,mat('#ff5a62',.25)); ball((0,-.62,-.02),(.2,.05,.2),mat('#ffffff',.3)); leaf((-.08,-.12),(.1,.1),.07,mat('#27b98a',.3),.03,-.62)
@item('tea-7')
def _():
    lathe([(0,-.9),(.6,-.9),(.72,-.75),(.74,.05),(0,.1)],mat('#ff7a2a',.2,coat=.6,emit=.35,col2='#ffc04a',grad=(-.9,.1))); lathe([(0,-.97),(.66,-.97),(.8,-.8),(.82,.1),(.66,.42),(.66,.62)],GL()); lathe([(.66,.5),(.72,.55),(.72,.62),(.66,.66)],mat('#cfe3ea',.15,metal=.8))
    for p,r in(((-.2,-.5,.12),(10,20,15)),((.25,-.42,.1),(30,-15,40)),((.0,-.1,.18),(5,40,5))): box(p,(.36,.36,.36),mat('#f4feff',.08,alpha=.75,emit=.35),.06,r)
    tube([(-.15,0,.0),(-.42,0,1.28)],.075,mat('#27b98a',.25)); ball((.62,-.1,.72),(.42,.24,.4),mat('#ff8a4a',.45,coat=.3,col2='#ffc25a',grad=(.4,1.05))); ball((.62,-.26,.72),(.3,.14,.28),mat('#ffdc8a',.4)); ball((.62,-.38,.72),(.1,.06,.12),'#a8502a'); leaf((.6,1.08),(.98,1.32),.12,GREEN(),.05,-.1); ball((-.15,-.8,-.4),(.05,.03,.18),mat('#ffffff',.2,alpha=.5))
@item('tea-8')
def _():
    G=GOLD(); lathe([(0,-.95),(.4,-.95),(.2,-.86),(.06,-.8),(.05,1.0),(0,1.0)],G)
    for z,r in((-.62,1.08),(.0,.8),(.52,.5)): lathe([(0,z-.03),(r*.8,z-.03),(r,z+.06),(r,z+.1),(r*.8,z+.02),(0,z+.02)],PORC(),seg=72,wave=(16,.025)); lathe([(r*.99,z+.07),(r*1.01,z+.09),(r*.99,z+.11)],G,seg=72,wave=(16,.025))
    P=['#ff7fa6','#8fcf4a','#ff6a4a','#a98bf0','#ffd04a']
    for k in range(9): a=-1.5+k*.375; x,y=math.sin(a)*.84,-math.cos(a)*.84; lathe([(0,.0),(.13,0),(.16,.09),(.13,.17),(0,.2)],mat(P[k%5],.35),loc=(x,y,-.58)); ball((x,y,-.36),.045,mat('#fff',.3) if False else CREAM())
    for k in range(6): a=-1.3+k*.52; x,y=math.sin(a)*.58,-math.cos(a)*.58; ball((x,y,.12),(.15,.15,.12),mat(['#d98a3a','#fff0d0'][k%2],.35)); ball((x,y,.24),.05,'#e8304a')
    lathe([(0,.56),(.2,.56),(.3,.7),(.26,.88),(.12,.94),(0,.95)],mat('#1fa9bd',.15,coat=1)); ball((0,0,1.0),.06,G); tube([(.26,0,.84),(.44,0,.84),(.42,0,.66),(.27,0,.66)],.035,mat('#1fa9bd',.15)); tube([(-.24,0,.68),(-.4,0,.78),(-.46,0,.88)],.045,mat('#1fa9bd',.15),rad=[1.3,1,.7])
@item('bake-1')
def _():
    tube([(-.1,0,-.98),(0,0,-.3),(0,0,.4)],.05,mat('#d9a23a',.45)); W=mat('#e8a01f',.35,coat=.6,col2='#ffdc6a',grad=(-.4,1.1)); 
    for k in range(5):
        z=-.1+k*.24
        for x in(-1,1): ball((x*(.25-.02*k),-.05,z),(.13,.13,.25),W,(0,x*32,0)); tube([(x*.34,-.05,z+.2),(x*.62,-.05,z+.52)],.014,mat('#f0c24a',.5),rad=[1,.4])
        ball((0,-.2,z+.08),(.12,.12,.22),W)
    ball((0,-.05,1.12),(.12,.12,.24),W); leaf((-.02,-.7),(-.75,-.02),.15,mat('#8fb83a',.4),.12)
@item('bake-2')
def _():
    S=mat('#f7e6c4',.75,coat=0,bump=.25,bscale=30); lathe([(0,-.95),(.6,-.95),(.84,-.75),(.86,-.2),(.7,.3),(.42,.52),(.5,.72),(.62,.9),(.5,.94),(.3,.8),(0,.8)],S,wave=(9,.03)); lathe([(0,.8),(.5,.86)],mat('#ffffff',.9),smooth=0); ball((0,0,.84),(.42,.42,.14),mat('#ffffff',.9,coat=0)); tube([(.46*math.cos(k*.63),.46*math.sin(k*.63),.54) for k in range(10)],.065,mat('#ff5a4a',.5),cyc=True); tube([(.1,-.46,.52),(.25,-.62,.3),(.2,-.72,.1)],.05,'#ff5a4a'); tube([(0,-.46,.52),(-.12,-.62,.28),(-.05,-.74,.05)],.05,'#ff5a4a')
    ball((0,-.72,-.42),(.4,.16,.36),mat('#ffcf5a',.5)); 
    for z in(-.6,-.45,-.3):
        for x in(-1,1): ball((x*.1,-.87,z),(.06,.04,.12),'#b86a1c',(0,x*35,0))
    ball((0,-.88,-.18),(.05,.04,.1),'#b86a1c')
@item('bake-3',elev=35)
def _():
    P=[(-.62,0,-.7),(-.2,-.14,-.35),(.3,0,.05),(.88,0,.25),(.74,0,.78),(.25,0,.74),(0,0,.32),(-.25,0,.74),(-.74,0,.78),(-.88,0,.25),(-.3,0,.05),(.2,.1,-.35),(.62,0,-.7)]
    tube(P,.215,mat('#8f3d10',.25,col2='#ee9a3c',grad=(-.8,1.0),coat=.8,bump=.2,bscale=9),rot=(-10,0,0)); random.seed(3)
    for p in cr(P,4)[3:-3:3]: box((p.x+random.uniform(-.09,.09),p.y-.21,p.z+.14),(.08,.08,.08),mat('#ffffff',.3,sss=.2),.02,(20,random.random()*90,30))
@item('bake-4',elev=42)
def _():
    B=mat('#c9752c',.3,coat=.8,col2='#f7bd6c',grad=(-.9,.0)); P=[]
    for k in range(34): a=k*.52; r=.12+.0265*k; P.append((r*math.cos(a),r*math.sin(a),-.48+.12*math.cos(k*.09)))
    for off,m,rr in((0,B,.2),): tube(P,rr,m,sc=(1,1,1.7),loc=(0,0,.22))
    tube([(p[0]*1.0,p[1]*1.0,p[2]*1.7+.22+.33) for p in P[1:-3]],.045,mat('#7a3512',.4)); I=mat('#fffdf6',.12,coat=1,sss=.3)
    tube([(-.85,-.35,.0),(-.55,.3,.16),(-.3,-.45,.14),(-.02,.4,.2),(.22,-.5,.14),(.48,.3,.16),(.8,-.3,.0)],.085,I); ball((-.86,-.42,-.12),(.1,.09,.16),I); ball((.8,-.38,-.1),(.1,.09,.18),I)
@item('bake-6')
def _():
    lathe([(0,-.95),(.48,-.95),(.7,-.2),(.6,-.2)],mat('#1fa9bd',.4),seg=120,wave=(20,.045)); F=mat('#ff86ac',.3,coat=.6,sss=.15,col2='#ffc4d6',grad=(-.2,1)); 
    P=[(math.cos(k*.42)*(.6-.0118*k),math.sin(k*.42)*(.6-.0118*k),-.12+.0205*k) for k in range(48)]; tube(P,.23,F,rad=[1,1.05,1,.8,.45]); lathe([(0,-.25),(.7,-.22),(.55,.2),(.2,.8),(0,.85)],F); ball((.02,0,1.05),.2,mat('#e0122e',.08,coat=1)); tube([(.04,0,1.2),(.14,0,1.38),(.3,0,1.45)],.022,'#4a8a2a'); random.seed(6)
    for k in range(20): a=random.uniform(-1.6,1.6); z=random.uniform(-.1,.65); r=.86-.62*(z+.1); tube([(math.sin(a)*r,-math.cos(a)*r,z),(math.sin(a)*r+random.uniform(-.07,.07),-math.cos(a)*r,z+.07)],.024,mat(['#ffd22e','#27b9d0','#ffffff','#7a5af0'][k%4],.3))
@item('bake-5',elev=26)
def _():
    P=mat('#b5601c',.5,coat=.2,col2='#f7c46c',grad=(-1,.2))
    for k,(x,y) in enumerate(((0,0),(.04,-.03),(-.04,.02),(.02,0))): z=-.86+.26*k; lathe([(0,z-.12),(.82,z-.12),(.93,z-.02),(.82,z+.1),(0,z+.12)],mat('#f3c884',.5,coat=.2),loc=(x,y,0)); lathe([(0,z+.112),(.8,z+.105),(.86,z+.06)],mat('#c9762c',.45,coat=.3,bump=.2),loc=(x,y,0))
    Y=mat('#a3410c',.05,coat=1,glass=.25,col2='#d9741c',grad=(-.6,.2)); blob([((0,0,.09),(.62,.6,.07)),((.3,-.6,.0),(.16,.14,.1)),((.3,-.86,-.28),(.09,.07,.3)),((-.28,-.62,.02),(.15,.13,.09)),((-.3,-.9,-.18),(.08,.07,.22)),((0,-.7,.03),(.1,.12,.08)),((.02,-.93,-.4),(.07,.06,.26)),((.68,-.3,.0),(.16,.16,.09)),((.86,-.4,-.25),(.07,.07,.2))],Y,vox=.025,smooth=5); box((0,-.05,.28),(.42,.4,.24),mat('#ffe36a',.25,sss=.3,coat=.6),.06,(4,3,28))
@item('bake-7',elev=32)
def _():
    lathe([(0,-.95),(.72,-.95),(1.0,-.35),(1.05,-.32),(1.03,-.28)],mat('#c9d6dc',.2,metal=.8)); C=mat('#b65a1c',.35,coat=.7,col2='#f4b45e',grad=(-.35,.2),bump=.25,bscale=12); lathe([(0,-.2),(.95,-.24),(.6,-.05),(0,.0)],mat('#c4102c',.08,coat=1)); random.seed(2)
    for k in range(26): a=random.random()*6.28; r=random.random()**.5*.78; ball((r*math.cos(a),r*math.sin(a),-.08),.13,mat('#d8142f',.08,coat=1))
    for k in range(-2,3): box((k*.37,0,.08),(.15,2*math.sqrt(max(.05,.9-(k*.37)**2)),.07),C,.03)
    for k in range(-2,3): box((0,k*.37,.11),(2*math.sqrt(max(.05,.9-(k*.37)**2)),.15,.07),C,.03)
    for k in range(26): a=k*2*math.pi/26; ball((.98*math.cos(a),.98*math.sin(a),-.18),(.15,.13,.13),C,(0,0,math.degrees(a)))
    steam(-.2,.4); steam(.22,.45)
@item('bake-8',elev=14)
def _():
    lathe([(0,-.98),(1.05,-.98),(1.08,-.92),(1.05,-.86),(0,-.86)],GOLD()); lathe([(0,-.86),(.92,-.86),(.95,-.8),(.95,-.5),(.88,-.42),(0,-.42)],mat('#25b3c8',.3,coat=.7)); W=mat('#fffaf0',.3,coat=.6,sss=.15)
    for k in range(16): a=k*math.pi/8; ball((.93*math.cos(a),.93*math.sin(a),-.45),(.15,.15,.12),W); ball((.93*math.cos(a),.93*math.sin(a),-.58-.05*(k%2)),(.08,.08,.12),W); ball((.95*math.cos(a+.2),.95*math.sin(a+.2),-.82),.075,mat('#ffd9e4',.3))
    R=mat('#f0463c',.3,coat=.7); rr=lambda z:.52-.2*(z+.42)/1.02
    for k in range(5): z=-.42+.204*k; lathe([(rr(z),z),(rr(z)+.012,z+.01),(rr(z+.2)+.012,z+.194),(rr(z+.2),z+.204)],[R,W][k%2],smooth=0)
    lathe([(0,.6),(.42,.6),(.45,.64),(.42,.68),(0,.68)],W); lathe([(.25,.68),(.25,.94)],mat('#ffe27a',.2,emit=1.1),smooth=0); 
    for k in range(6): a=k*math.pi/3+.3; tube([(.27*math.cos(a),.27*math.sin(a),.68),(.27*math.cos(a),.27*math.sin(a),.94)],.02,GOLD())
    lathe([(.38,.94),(.36,.99),(.16,1.2),(0,1.27)],mat('#15607a',.25,coat=.8)); ball((0,0,1.3),.06,GOLD())
    for k in range(5): a=-1.2+k*.6; ball((.72*math.sin(a),-.72*math.cos(a),-.3),.115,mat('#e0122e',.08,coat=1)); leaf
@item('tide-1')
def _():
    ball((0,0,-.3),(1.0,.62,.62),mat('#0fb3bd',.2,coat=1,sss=.35,emit=.1,col2='#84f5e2',grad=(-.95,.3)),(0,-16,0)); ball((-.3,-.5,.02),(.34,.06,.1),mat('#ffffff',.3,alpha=.55,emit=.5),(0,-24,0)); ball((-.78,-.5,-.86),(.2,.17,.13),mat('#ff8a3a',.2,coat=1)); ball((.72,-.5,-.86),(.18,.15,.13),mat('#8fd83a',.2,coat=1))
@item('tide-2',elev=12)
def _():
    n=11; V=[];F=[];N=96;M=22
    for i in range(M+1):
        t=i/M
        for j in range(N+1):
            u=j/N*2-1; a=u*1.22; rib=math.cos(u*n*math.pi); R=1.62*(1+.03*rib*t)*(1-.10*abs(u)**3); r=.1+t*(R-.1); V.append((math.sin(a)*r*.92,-(.5*math.sin(math.pi*min(1,t*.92+.06))*(1-.55*u*u))-.055*rib*t**.6,-.82+math.cos(a)*r))
    for i in range(M):
        for j in range(N): k=i*(N+1)+j; F.append((k,k+1,k+N+2,k+N+1))
    me=bpy.data.meshes.new('s'); me.from_pydata(V,[],F); o=fin(link(me),mat('#ff6f8e',.25,coat=.8,sss=.1,col2='#ffc9a8',grad=(-.8,.8))); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.06; box((0,-.05,-.86),(.72,.26,.2),mat('#ff7f8e',.3),.08)
@item('tide-3',elev=48)
def _():
    parts=[((0,0,-.62),(.42,.42,.26))]
    for k in range(5):
        a=math.pi/2+k*2*math.pi/5
        for q in range(7): r=.22+q*.13; parts.append(((r*math.cos(a),r*math.sin(a),-.66),(.27-.025*q,.27-.025*q,.23-.018*q)))
    blob(parts,mat('#ff7a2e',.45,coat=.4,sss=.1,col2='#ffb35a',grad=(-.8,-.35),bump=.25,bscale=18)); D=mat('#ffe9c2',.4)
    for k in range(5):
        a=math.pi/2+k*2*math.pi/5
        for q in range(5): r=.3+q*.17; ball((r*math.cos(a),r*math.sin(a),-.42-.03*q),.06-.006*q,D)
    for x in(-1,1): ball((x*.14,-.14,-.36),(.06,.06,.05),mat('#2a1518',.08,coat=1)); ball((x*.14+.02,-.12,-.31),.018,mat('#fff',.2,emit=1) if False else mat('#ffffff',.2,emit=1))
    tube([(-.09,-.29,-.36),(0,-.34,-.36),(.09,-.29,-.36)],.02,'#7a2a1c')
@item('fun-bottle')
def _():
    R=(0,38,0); lathe([(0,-1.05),(.36,-1.05),(.46,-.95),(.47,.05),(.36,.36),(.19,.52),(.18,.82),(.22,.86),(.2,.9)],GL('#b8f2e6'),rot=R); lathe([(0,-.6),(.24,-.6),(.24,.12),(0,.12)],mat('#ffedbd',.6),rot=R); lathe([(.245,-.3),(.262,-.27),(.262,-.18),(.245,-.15)],mat('#ff4f45',.4),rot=R); lathe([(0,.74),(.17,.74),(.2,1.1),(0,1.12)],mat('#c98a4f',.7,bump=.4,bscale=20),rot=R)
    for z in(.52,.58,.64): lathe([(.2,z-.03),(.235,z),(.2,z+.03)],mat('#f0d9a0',.6),rot=R)
    ball((-.7,-.2,-.95),(.6,.4,.13),mat('#f6dca0',.8,coat=0,bump=.3,bscale=30)); ball((.2,-.15,-.98),(.7,.4,.1),mat('#f6dca0',.8,coat=0,bump=.3,bscale=30))
@item('tide-4')
def _():
    C=mat('#f0323c',.35,coat=.6,sss=.12,col2='#ff8a6a',grad=(-.6,1.1)); parts=[]
    def br(P,r0,r1):
        q=cr([(a,b,c) for a,b,c in P],8); 
        for i,p in enumerate(q): t=i/(len(q)-1); parts.append((tuple(p),r0+(r1-r0)*t))
        parts.append((tuple(q[-1]),r1*1.3))
    br([(0,0,-.95),(0,0,-.3),(.02,0,.4),(-.06,0,1.05)],.2,.12); br([(0,0,-.45),(-.45,-.05,-.2),(-.72,-.05,.45)],.16,.11); br([(0,0,-.2),(.45,-.05,.0),(.7,-.05,.68)],.16,.11); br([(0,0,.2),(-.3,-.1,.45),(-.36,-.1,.88)],.13,.1); br([(.02,0,.35),(.26,-.1,.6),(.3,-.1,1.0)],.12,.1); br([(-.6,-.05,.1),(-.95,0,.3),(-1.02,0,.62)],.11,.09); br([(.55,-.05,.2),(.92,0,.3),(1.05,0,.55)],.11,.09)
    blob(parts,C,vox=.035,smooth=5); ball((0,0,-.95),(.8,.5,.18),mat('#f3d79c',.85,coat=0,bump=.3,bscale=30)); ball((.5,-.35,-.86),(.13,.1,.09),mat('#fff',.3) if False else PORC())
@item('tide-5',elev=16)
def _():
    S=mat('#7b5ad0',.3,coat=.8,col2='#c9b2ff',grad=(-.9,.9)); I=mat('#ffe3ef',.12,coat=1,sss=.15); w=(13,.035)
    lathe([(0,-.92),(.5,-.9),(.98,-.62),(1.08,-.44),(1.0,-.42)],S,seg=104,wave=w,sc=(1,.8,1)); lathe([(1.02,-.43),(.85,-.55),(.4,-.68),(0,-.7)],I,sc=(1,.8,1)); lathe([(0,.62),(.5,.58),(.95,.3),(1.08,0),(1.02,-.02)],S,seg=104,wave=w,loc=(0,.55,.08),rot=(-58,0,0),sc=(1,1,.8)); lathe([(1.03,-.0),(.85,.18),(.4,.36),(0,.4)],mat('#ffb3d0',.15,coat=1),loc=(0,.5,.08),rot=(-58,0,0),sc=(1,1,.8))
    ball((0,-.2,-.32),.36,mat('#fff6f2',.08,coat=1,sss=.3,col2='#ffffff',grad=(-.6,0)))
@item('tide-7',elev=16)
def _():
    G=mat('#f5a01c',.16,metal=.7,coat=1,col2='#ffdc6a',grad=(-.9,.9)); n=80; V=[];F=[]
    for j in range(n):
        a=2*math.pi*j/n; s=(j/n*7)%1; h=.22+.78*(1-abs(2*s-1))**1.15; r=.78
        for z,e in((-.7,0),(-.35,.02),(h-.35,.12)): V.append(((r+e)*math.cos(a-math.pi/2-.45),(r+e)*math.sin(a-math.pi/2-.45),z))
    for j in range(n):
        for q in range(2): F.append((j*3+q,((j+1)%n)*3+q,((j+1)%n)*3+q+1,j*3+q+1))
    me=bpy.data.meshes.new('c'); me.from_pydata(V,[],F); o=fin(link(me),G); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.09; b=o.modifiers.new('b','BEVEL'); b.width=.02; b.segments=2
    lathe([(.8,-.92),(.88,-.9),(.9,-.8),(.88,-.7),(.8,-.68)],G)
    for k in range(7): a=2*math.pi*(k+.5)/7-math.pi/2-.45; ball((.93*math.cos(a),.93*math.sin(a),.72),.115,PORC())
    for k in range(12): a=k*math.pi/6-math.pi/2; ball((.9*math.cos(a),.9*math.sin(a),-.8),.085,mat(['#ff3f4f','#19b8d0'][k%2],.05,coat=1,emit=.12))
    lathe([(0,.25),(.45,.12),(.68,-.2),(.7,-.5)],mat('#1c6d8a',.8,coat=0)); o=extrude([(.0,.3),(-.2,.22),(-.3,0),(-.2,-.22),(0,-.3),(-.1,-.12),(-.12,0),(-.1,.12)],.06,mat('#eafcff',.1,coat=1,emit=.35),loc=(.08,-.9,.05),bev=.03,smooth=4)
@item('honey-1',elev=30)
def _():
    P=mat('#8f6cf0',.35,coat=.5,sss=.15,col2='#d9c6ff',grad=(-1,.9))
    for k in range(6): a=k*60+30; r=math.radians(a); ball((.52*math.cos(r),-.02,.05+.52*math.sin(r)),(.44,.12,.3),P,(0,-a,0)); tube([(.2*math.cos(r),-.12,.05+.2*math.sin(r)),(.62*math.cos(r),-.14,.05+.62*math.sin(r))],.02,mat('#6a46c8',.4),rad=[1,.2])
    ball((0,-.12,.05),(.26,.18,.26),mat('#ffc21c',.5,bump=.8,bscale=16)); random.seed(1)
    for k in range(14): a=k*2.4; r=.05*math.sqrt(k); ball((r*math.cos(a),-.3+.25*r,.05+r*math.sin(a)),.034,'#e8860c')
    leaf((.05,-.45),(.85,-.92),.16,GREEN(),-.08,.1); leaf((-.05,-.45),(-.85,-.9),.16,GREEN(),.08,.1)
@item('honey-2')
def _():
    W=mat('#f0960f',.25,coat=.8,sss=.2,col2='#ffc43a',grad=(-.8,.8)); H=mat('#ffb01f',.05,glass=.3,coat=1,emit=.35); R=.33
    for x,z in((-.57,.5),(0,.5),(.57,.5),(-.86,.0),(-.285,.0),(.285,.0),(.86,0),(-.57,-.5),(0,-.5),(.57,-.5)):
        hx=lambda r:[(r*math.sin(k*math.pi/3),r*math.cos(k*math.pi/3)) for k in range(6)]; extrude(hx(R),.42,W,loc=(x,0,z),bev=.03,holes=(hx(R*.72),)); extrude(hx(R*.74),.3,H,loc=(x,0,z),bev=.01)
    D=mat('#ffa812',.04,glass=.25,coat=1,emit=.25); blob([((0,-.22,-.72),(.13,.1,.2)),((0,-.22,-.92),(.1,.09,.13)),((-.4,-.22,-.7),(.1,.08,.14)),((.6,-.22,-.72),(.1,.08,.1))],D,vox=.025)
@item('honey-3',scale=2.2,look=(-.1,0,-.05))
def _():
    W=WOOD(); R=(0,42,0); D=(-.3,0,-.3); lathe([(0,0),(.075,0),(.08,1.3),(.11,1.42),(0,1.46)],W,loc=D,rot=R)
    for k,r in enumerate((.2,.32,.38,.38,.32,.22)): z=-.42+k*.13; lathe([(0,z-.045),(r,z-.045),(r+.03,z),(r,z+.045),(0,z+.045)],mat('#d9944a',.4,coat=.5),loc=D,rot=R)
    H=mat('#ff9f0f',.04,glass=.35,coat=1,emit=.28,col2='#ffd04a',grad=(-.9,.1)); blob([((-.38,-.1,-.32),(.42,.4,.3)),((-.55,-.12,-.55),(.34,.32,.24)),((-.55,-.1,-.8),(.09,.09,.28)),((-.3,-.2,-.72),(.08,.08,.24)),((-.78,-.05,-.72),(.07,.07,.2)),((-.5,-.05,-.97),(.6,.42,.06))],H,vox=.03,smooth=6)
@item('honey-4')
def _():
    H=mat('#ff8e08',.15,coat=.6,emit=.38,col2='#ffc21f',grad=(-.9,.3)); lathe([(0,-.88),(.6,-.88),(.76,-.78),(.8,-.5),(.8,.0),(.72,.22),(.6,.28),(0,.28)],H); lathe([(0,-.95),(.65,-.95),(.84,-.84),(.88,-.5),(.88,.05),(.78,.34),(.62,.42),(.62,.55)],GL()); lathe([(0,.86),(.55,.86),(.7,.82),(.72,.74),(.72,.52),(.68,.48),(0,.48)],mat('#ff4f45',.28,coat=.8),wave=(28,.012))
    extrude([(-.46,-.3),(.46,-.3),(.46,.3),(-.46,.3)],.02,'#fffaf0',loc=(0,-.87,-.32),bev=.07); bee(0,-1.0,-.35,1.25); tube([(-.6,-.55,.05),(-.68,-.5,-.45)],.035,mat('#ffffff',.2,alpha=.6,emit=.4))
def bee(x,y,z,s=1):
    ball((x,y,z),(.21*s,.12*s,.15*s),mat('#ffc61c',.3)); K=mat('#3a2018',.25)
    for q in(-.075,.055): ball((x+q*s,y,z),(.03*s,.128*s,.155*s),K)
    ball((x-.2*s,y-.02*s,z+.03*s),.095*s,K)
    for q in(-1,1): ball((x+(.03+q*.07)*s,y,z+.19*s),(.07*s,.035*s,.12*s),mat('#e4f8ff',.15,alpha=.85),(0,q*28,0))
@item('honey-5',scale=2.8,look=(.1,0,.05))
def _():
    lathe([(0,-.95),(.85,-.95),(1.0,-.78),(1.02,-.72),(.8,-.8),(0,-.8)],BRASS()); tube([(.95,0,-.75),(1.28,0,-.6),(1.2,0,-.92),(.9,0,-.88)],.06,BRASS()); W=mat('#ffab1c',.4,coat=.5,sss=.25,emit=.1,col2='#ffd45a',grad=(-.8,.5)); lathe([(0,-.8),(.48,-.8),(.48,.3),(.44,.36),(0,.3)],W)
    for r in range(3):
        for k in range(7): a=-1.4+k*.47+(r%2)*.235; hx=[(.16*math.sin(j*math.pi/3),.16*math.cos(j*math.pi/3)) for j in range(6)]; extrude(hx,.03,mat('#ef8f0e',.4),loc=(.47*math.sin(a),-.47*math.cos(a),-.5+r*.26),rot=(0,0,math.degrees(a)),bev=.02,sc=.75)
    M=mat('#fff0b8',.3,coat=.7,sss=.3); blob([((0,0,.33),(.46,.46,.09)),((-.25,-.4,.2),(.1,.09,.2)),((.12,-.46,.15),(.1,.08,.27)),((.4,-.25,.22),(.09,.09,.18)),((-.45,-.12,.2),(.08,.1,.17))],M,vox=.025,smooth=5); tube([(0,0,.35),(.02,0,.55)],.025,'#4a2c20'); lathe([(0,.0),(.17,.1),(.2,.26),(.12,.46),(.03,.66),(0,.7)],mat('#ff7a10',.3,emit=1.5,coat=0,col2='#ffd23a',grad=(.5,1.05)),loc=(0,0,.46)); ball((0,-.12,.68),(.09,.09,.13),mat('#fff6c0',.3,emit=2,coat=0))
@item('honey-6')
def _():
    G=BRASS(); lathe([(0,-.97),(.7,-.97),(.74,-.88),(.66,-.8),(.6,-.72),(0,-.72)],G,seg=6,smooth=0); lathe([(.58,-.72),(.86,-.1),(.58,.5)],mat('#fff0b0',.05,glass=.75,ior=1.1,coat=0,emit=.35),seg=6,smooth=0); lathe([(0,.86),(.12,.84),(.3,.7),(.64,.56),(.66,.48),(0,.48)],G,seg=6,smooth=0)
    for k in range(6): a=k*math.pi/3; tube([(.6*math.cos(a),.6*math.sin(a),-.72),(.88*math.cos(a),.88*math.sin(a),-.1),(.6*math.cos(a),.6*math.sin(a),.5)],.045,G,smooth=False)
    tube([(.2*math.cos(k*.63),0,1.02+.2*math.sin(k*.63)) for k in range(10)],.04,G,cyc=True); ball((0,-.75,-.14),(.22,.14,.3),mat('#ffbf14',.25)); K=mat('#3a2018',.25)
    for z in(-.24,-.08): ball((0,-.75,z),(.225,.145,.04),K)
    ball((0,-.8,.22),.15,K); lathe([(.12,0),(.15,.16)],GOLD(),loc=(0,-.8,.32),seg=40,wave=(5,.12),smooth=0)
    for q in(-1,1): ball((q*.3,-.72,.02),(.13,.04,.26),mat('#e4f8ff',.12,alpha=.85),(0,q*42,0)); ball((q*.06,-.93,.24),.03,mat('#ffffff',.2,emit=.8))
def storm(cl): return mat('#5a2fe0',.15,coat=.6,emit=.3,col2='#b48aff',grad=cl)
def cloud(x,y,z,s): blob([((x,y,z),(.26*s,.16*s,.18*s)),((x-.22*s,y,z-.05*s),(.18*s,.13*s,.13*s)),((x+.24*s,y,z-.04*s),(.2*s,.13*s,.14*s)),((x+.06*s,y,z+.12*s),(.17*s,.13*s,.15*s))],mat('#ffffff',.6,emit=.25,coat=.1),vox=.03,smooth=4)
def cork(z,r,h=.3): lathe([(0,z),(r*.92,z),(r*1.1,z+h),(0,z+h+.02)],mat('#c98a4f',.7,coat=.1,bump=.4,bscale=20))
@item('storm-1')
def _():
    lathe([(0,-.88),(.34,-.88),(.46,-.75),(.47,.0),(0,.02)],storm((-.9,0))); lathe([(0,-.95),(.4,-.95),(.54,-.8),(.55,.1),(.4,.38),(.26,.46),(.26,.66),(.32,.7),(.3,.75)],GL()); cork(.6,.23); bolt((0,-.62,-.38),.36)
@item('storm-2')
def _():
    p=[(0,-.9),(.4,-.88),(.75,-.6),(.86,-.25),(.8,.02),(0,.04)]; lathe(p,storm((-.9,.1))); lathe([(0,-.96),(.42,-.95),(.8,-.66),(.93,-.25),(.8,.2),(.45,.46),(.26,.54),(.26,.86),(.33,.9),(.3,.95)],GL()); cork(.8,.23); cloud(0,-.86,.02,1.35); bolt((.04,-1.0,-.45),.34)
@item('storm-3')
def _():
    lathe([(0,-.9),(.85,-.9),(.93,-.78),(.52,.02),(0,.04)],storm((-.9,.1))); lathe([(0,-.97),(.9,-.97),(1.02,-.82),(.34,.42),(.3,.8),(.36,.86)],GL()); lathe([(.3,.5),(.37,.56),(.37,.68),(.31,.74)],GOLD()); cork(.8,.25); bolt((0,-.88,-.28),.56,rotation if False else None); cloud(-.45,-.8,-.72,.7); cloud(.5,-.8,-.72,.7)
@item('storm-4',scale=2.75,look=(.12,0,.05))
def _():
    lathe([(0,-.9),(.6,-.9),(.8,-.72),(.82,.1),(.6,.38),(0,.4)],storm((-.9,.4)),loc=(-.12,0,0)); lathe([(0,-.97),(.66,-.97),(.88,-.78),(.9,.12),(.66,.46),(.6,.62)],GL(),loc=(-.12,0,0)); G=GOLD(); lathe([(0,1.0),(.2,.98),(.62,.84),(.68,.72),(.66,.58),(0,.58)],G,loc=(-.12,0,0)); ball((-.12,0,1.08),.13,mat('#ff4f55',.08,coat=1)); lathe([(.86,-.78),(.92,-.74),(.92,-.62),(.86,-.58)],G,loc=(-.12,0,0)); tube([(.7,0,.32),(1.18,0,.3),(1.22,0,-.3),(.74,0,-.45)],.1,G); cloud(-.12,-.86,.2,1.5); bolt((-.1,-1.05,-.28),.5)
@item('kettle',scale=3.0,look=(.12,0,.08))
def _():
    B=BRASS(); lathe([(0,-.62),(.7,-.62),(.92,-.4),(.98,-.1),(.8,.28),(.5,.46)],B); lathe([(0,.72),(.2,.7),(.46,.56),(.54,.46),(.52,.42),(0,.42)],B); ball((0,0,.8),.12,mat('#ff4f45',.2,coat=1)); tube([(-.7,0,.2),(-.72,0,.85),(-.3,0,1.24),(.3,0,1.24),(.72,0,.85),(.7,0,.2)],.055,B); tube([(-.42,0,1.2),(0,0,1.28),(.42,0,1.2)],.1,mat('#7a3f1f',.4,coat=.7)); tube([(.78,0,-.2),(1.1,0,.1),(1.22,0,.42),(1.36,0,.56)],.14,B,rad=[1.6,1.1,.8,.8])
    lathe([(0,-.98),(.86,-.98),(.78,-.66),(0,-.66)],mat('#4a3a44',.5,metal=.3)); 
    for k in range(7): a=-1.2+k*.4; lathe([(0,0),(.09,.05),(.1,.12),(.03,.26),(0,.28)],mat('#ff6a10',.3,emit=1.6,coat=0,col2='#ffd23a',grad=(-.95,-.62)),loc=(.86*math.sin(a),-.86*math.cos(a),-.96))
@item('oven',scale=2.75,look=(0,0,.06))
def _():
    C=mat('#d0603a',.55,coat=.2,col2='#f2946a',grad=(-.8,.7),bump=.15,bscale=10); lathe([(.98,-.8),(1.0,-.5),(.9,.0),(.62,.42),(.3,.6),(0,.64)],C); lathe([(0,.0),(.17,0),(.17,.5),(.24,.52),(.24,.64),(0,.64)],mat('#a8452a',.5),loc=(.45,.2,.45)); random.seed(3)
    for k in range(22):
        a=random.uniform(-1.5,1.5); z=random.uniform(-.55,.4); 
        if abs(a)<.62 and z<.12: continue
        r=(1-((z+.6)/1.3)**2)**.5*1.0; box((r*math.sin(a),-r*math.cos(a),z),(.24,.06,.12),mat('#b84e30',.55),.03,(-(z+.6)*45,0,math.degrees(a)))
    arch=lambda w,h:[(-w,-.42),(w,-.42),(w,0),(w*.92,h*.45),(w*.6,h*.85),(0,h),(-w*.6,h*.85),(-w*.92,h*.45),(-w,0)]; extrude(arch(.56,.52),.3,mat('#ffd9a0',.5),loc=(0,-.86,-.36),bev=.05,holes=(arch(.42,.36),)); extrude(arch(.44,.38),.1,mat('#3a1712',.8,emit=.05),loc=(0,-.82,-.36),bev=.0)
    for x,h in((-.2,.7),(.02,1),(.22,.75)): lathe([(0,0),(.15*h,.08),(.16*h,.2),(.05,.42*h),(0,.46*h)],mat('#ff5a0c',.3,emit=1.7,coat=0,col2='#ffd84a',grad=(-.75,-.25)),loc=(x,-.98,-.76))
    lathe([(0,-.98),(1.12,-.98),(1.16,-.88),(1.1,-.78),(0,-.78)],mat('#f0c890',.5)); 
@item('pot',scale=2.75,look=(0,0,.1))
def _():
    W=mat('#d08a42',.5,coat=.3,col2='#f0bd74',grad=(-.9,.2)); D=mat('#a5622a',.5)
    for k in range(6): z=-.88+k*.155; r=.74+.045*k; tube([(r*math.cos(q*.2618),r*math.sin(q*.2618),z+(.025 if (q+k)%2 else -.025)) for q in range(24)],.085,[W,D][k%2],cyc=True)
    lathe([(0,-.95),(.72,-.95),(.9,-.1),(0,-.1)],mat('#7a4520',.7)); tube([(1.0*math.cos(k*.3),1.0*math.sin(k*.3),.02) for k in range(21)],.1,W,cyc=True); tube([(-.98,0,.02),(-.8,0,.85),(0,0,1.22),(.8,0,.85),(.98,0,.02)],.07,D)
    for k in range(9): t=k/8; a=math.pi*(1-t); ball((.95*math.cos(a),-.02,.1+1.1*math.sin(a)),(.05,.085,.085),mat('#1fb0c4',.4)) if k in(3,4,5) else None
    N=None
    ball((-.42,-.15,.2),(.36,.3,.32),mat('#ff7f98',.25,coat=.8)); 
    for q in range(-2,3): tube([(-.42+q*.05,-.42,-.0),(-.42+q*.13,-.47,.22),(-.42+q*.1,-.3,.5)],.02,'#e0557a')
    pr=[((.4,-.3,.32),(.2,.13,.2))]
    for k in range(5):
        a=math.pi/2+k*2*math.pi/5
        for q in range(4): r=.12+q*.1; pr.append(((.4+r*math.cos(a),-.3,.32+r*math.sin(a)),(.13-.018*q,.1-.01*q,.13-.018*q)))
    blob(pr,mat('#ff8a2e',.45,sss=.1),vox=.03); ball((0,.25,.2),(.4,.3,.3),mat('#19c3c4',.15,glass=.3,emit=.2)); ball((.02,-.45,.14),.13,PORC()); lathe([(0,.1),(.2,.08),(.26,0),(.2,-.08),(0,-.1)],mat('#ff4f45',.3),loc=(.68,-.72,-.42),rot=(70,0,30)); ball((.7,-.84,-.42),(.1,.04,.1),PORC())
@item('hive',scale=2.75,look=(.03,0,.06))
def _():
    H=mat('#e8890f',.4,coat=.5,sss=.1,col2='#ffcb4a',grad=(-.9,.9))
    for z,r in((-.68,.86),(-.44,.95),(-.2,.95),(.04,.88),(.28,.74),(.5,.55),(.68,.33)): lathe([(0,z-.14),(r*.9,z-.13),(r,z),(r*.9,z+.13),(0,z+.14)],H,seg=72)
    ball((0,0,.85),(.14,.14,.12),H); lathe([(0,.03),(.27,.03),(.3,0),(.27,-.03),(0,-.03)],mat('#4a200e',.7),loc=(0,-.92,-.38),rot=(84,0,0)); tube([(.29*math.cos(k*.52),-.96,-.38+.29*math.sin(k*.52)) for k in range(12)],.05,mat('#c9660a',.4),cyc=True)
    box((0,0,-.9),(2.1,1.7,.16),WOOD(),.05); bee(.88,-.7,.72,1.3); bee(-.86,-.75,.25,1.0); blob([((-.3,-.85,-.72),(.1,.07,.16)),((-.12,-.9,-.76),(.08,.06,.1))],mat('#ffb01f',.05,emit=.3,coat=1),vox=.025)
# interface icons, no ground shadow
UI=dict(catcher=None,elev=10,scale=2.65)
@item('ui-bolt',**UI)
def _(): bolt((0,0,0),1.05,mat('#ffb20c',.2,coat=1,emit=.12,col2='#fff06a',grad=(-1,1)),.24)
@item('ui-coin',**UI)
def _():
    G=mat('#ffb41f',.22,metal=.1,coat=1,emit=.2,col2='#ffe06a',grad=(-1,1)); lathe([(0,.1),(.74,.1),(.78,.17),(.96,.17),(1.02,.08),(1.02,-.1),(0,-.1)],G,rot=(80,0,14),smooth=0); tube([(-.45,-.2,-.06),(-.22,-.2,.2),(0,-.2,.0),(.22,-.2,-.2),(.45,-.2,.06)],.1,mat('#e8850c',.2,coat=1),rot=(0,0,14))
@item('ui-gem',**UI)
def _():
    R=mat('#f01f48',.04,coat=1,emit=.22,glass=.25,col2='#ff7f96',grad=(-.9,.7)); o=lathe([(0,-1),(1.02,.22),(.62,.72),(0,.72)],R,seg=8,smooth=0,rot=(8,0,22)); 
    for p in o.data.polygons: p.use_smooth=False
    ball((-.35,-.7,.5),(.1,.05,.06),mat('#ffffff',.2,emit=1))
@item('ui-xp',**UI)
def _(): extrude([((1.05 if k%2==0 else .5)*math.sin(k*math.pi/5),(1.05 if k%2==0 else .5)*math.cos(k*math.pi/5)) for k in range(10)],.2,mat('#7a4ff0',.18,coat=1,emit=.15,col2='#c9a8ff',grad=(-1,1)),bev=.12)
@item('ui-daily',**UI)
def _():
    box((0,.06,-.05),(1.9,.16,1.7),WOOD(),.08); box((0,-.02,-.05),(1.66,.1,1.46),mat('#e8c188',.8,coat=0),.04)
    for x,z,c,w,h,a in((-.42,.3,'#ffffff',.62,.58,5),(.4,.28,'#ffd22e',.6,.62,-6),(-.38,-.42,'#4fd19a',.62,.5,-4),(.4,-.44,'#ff7a6a',.6,.5,5)): box((x,-.1,z),(w,.04,h),mat(c,.5),.015,(0,a,0)); ball((x,-.15,z+h*.36),.07,mat('#ff3f3f' if c!='#ff7a6a' else '#1fa9d0',.15,coat=1))
    extrude([(.16*(1 if k%2==0 else .45)*math.sin(k*math.pi/5),.16*(1 if k%2==0 else .45)*math.cos(k*math.pi/5)) for k in range(10)],.03,'#ff8a1c',loc=(.4,-.14,.2),bev=.02)
@item('ui-store',**UI)
def _():
    box((0,.1,-.4),(1.6,.9,1.15),mat('#fff1d6',.5),.05); box((.36,-.36,-.5),(.46,.08,.86),mat('#1c7f96',.35),.04); box((-.34,-.36,-.38),(.62,.08,.5),mat('#ffe9a0',.15,emit=.5),.03); tube([(-.66,-.42,-.68),(-.02,-.42,-.68)],.05,WOOD())
    for k in range(7): x=-.84+k*.28; m=mat(['#ff4f45','#fffaf0'][k%2],.35); extrude([(-.14,0),(.14,0),(.14,.62),(-.14,.62)],.04,m,loc=(x,-.52,.18),rot=(-38,0,0),bev=.02); ball((x,-.56,.18),(.145,.05,.13),m)
    box((0,.1,.72),(1.3,.5,.22),WOOD(),.06)
@item('ui-event',**UI)
def _():
    for k in range(10): a=k*math.pi/5; 
    lathe([(0,.72),(.3,.7),(.72,.4),(.86,.05),(.72,-.32),(.3,-.62),(0,-.64)],mat('#ff4f45',.45,emit=.22,coat=.3,sss=.2,col2='#ff9a4a',grad=(-.6,.7)),seg=100,wave=(10,.05)); G=GOLD(); lathe([(0,.86),(.28,.84),(.32,.74),(.28,.66)],G); lathe([(.28,-.58),(.32,-.66),(.28,-.76),(0,-.78)],G); tube([(0,0,.84),(0,0,1.1)],.04,G)
    for x in(-.1,0,.1): tube([(x,0,-.76),(x*1.4,0,-1.12)],.03,mat('#ffd22e',.4))
@item('ui-gear',**UI)
def _():
    M=mat('#5f8fa8',.22,metal=.5,coat=1,col2='#c4e2ee',grad=(-1,1)); P=[]
    for k in range(8):
        a=k*math.pi/4
        for d,r in((-.24,.74),(-.16,1.02),(.16,1.02),(.24,.74)): P.append((r*math.sin(a+d),r*math.cos(a+d)))
    extrude(P,.26,M,bev=.06,holes=([(.36*math.sin(k*math.pi/16),.36*math.cos(k*math.pi/16)) for k in range(32)],)); tube([(.44*math.cos(k*.52),-.2,.44*math.sin(k*.52)) for k in range(12)],.07,mat('#ffc42e',.2,metal=.6),cyc=True)
@item('ui-snd',**UI)
def _(): 
    B=mat('#1f9fc0',.25,coat=1,col2='#6fe0ee',grad=(-.8,.8)); box((-.72,0,0),(.4,.4,.62),B,.1); lathe([(.24,-.5),(.3,-.45),(.78,.12),(.82,.2),(.7,.2),(0,.0)],B,rot=(0,90,0),loc=(-.2,0,0)); 
    for r in(.42,.76): tube([(.42+r*math.cos(a),-.05,r*math.sin(a)) for a in(-.8,-.4,0,.4,.8)],.095,'#ffc42e')
@item('ui-mute',**UI)
def _():
    B=mat('#8f9aa3',.3,coat=.8,col2='#cfd8de',grad=(-.8,.8)); box((-.72,0,0),(.4,.4,.62),B,.1); lathe([(.24,-.5),(.3,-.45),(.78,.12),(.82,.2),(.7,.2),(0,.0)],B,rot=(0,90,0),loc=(-.2,0,0)); R=mat('#f0322e',.25,coat=1); tube([(.42,-.3,-.34),(1.05,-.3,.34)],.12,R); tube([(.42,-.3,.34),(1.05,-.3,-.34)],.12,R)
@item('ui-crate',catcher=None,elev=20,scale=2.5,look=(0,0,.05))
def _():
    W=mat('#c07a3c',.5,coat=.35,col2='#eab06c',grad=(-1,.4)); D=mat('#8f5426',.5,coat=.3)
    for k in range(4): box((0,-.62,-.78+k*.3),(1.8,.12,.27),W,.03); box((.92,0,-.78+k*.3),(.12,1.2,.27),W,.03)
    for x in(-.84,.84): box((x,-.68,-.33),(.2,.14,1.3),D,.04)
    box((0,.6,-.33),(1.8,.1,1.2),D,.03); box((0,0,.0),(1.7,1.2,.05),mat('#4a2a18',.8),.01); ball((-.45,-.1,.12),(.34,.3,.3),mat('#ff5a4a',.25,coat=1)); ball((.2,-.15,.16),.32,mat('#ffc42e',.25,coat=1)); ball((.62,.0,.08),.24,mat('#1fb0c4',.2,coat=1)); extrude([(0,.34),(.36,0),(.16,0),(.16,-.28),(-.16,-.28),(-.16,0),(-.36,0)],.1,mat('#33c98a',.25,coat=1),loc=(0,-.82,-.34),bev=.06)
@item('ui-lock',**UI)
def _(): tube([(-.42,0,0),(-.42,0,.55),(0,0,.95),(.42,0,.55),(.42,0,0)],.13,mat('#e4edf2',.15,metal=.8)); box((0,0,-.4),(1.4,.5,1.1),mat('#ffae1c',.2,metal=.3,coat=1,col2='#ffdc6a',grad=(-1,.2)),.16); ball((0,-.26,-.32),(.14,.06,.14),'#6a3a10'); box((0,-.26,-.55),(.12,.08,.34),'#6a3a10',.04)
@item('ui-raft',**UI)
def _():
    for k in range(5): lathe([(0,-.55),(.13,-.55),(.17,-.5),(.17,.5),(.13,.55),(0,.55)],WOOD(),loc=(-.7+k*.35,0,-.62),rot=(90,0,0))
    tube([(0,0,-.5),(0,0,1.05)],.05,WOOD()); extrude([(.08,-.3),(.95,-.3),(.7,.2),(.08,.95)],.05,mat('#ff4f45',.5),bev=.03); extrude([(-.08,-.3),(-.75,-.3),(-.08,.7)],.05,mat('#fffaf0',.5),bev=.03); tube([(-.9,-.6,-.62),(.9,-.6,-.62)],.05,mat('#f0d9a0',.7)); 
@item('ui-house',**UI)
def _():
    box((0,0,-.35),(1.4,1.0,1.0),mat('#fff1d6',.5),.05); lathe([(1.3,.12),(1.05,.3),(.6,.68),(.42,.92),(0,.94)],mat('#ff4f45',.35,coat=.5),seg=4,smooth=5,rot=(0,0,45)); box((0,-.52,-.42),(.42,.08,.82),mat('#1c7f96',.35),.04); 
    for x in(-.48,.48): box((x,-.52,-.25),(.28,.06,.34),mat('#ffe48a',.15,emit=.7),.03)
    box((0,-.1,-.92),(2.0,1.4,.16),WOOD(),.05)
@item('ui-book',**UI)
def _():
    R=mat('#e8453f',.35,coat=.7)
    for x in(-1,1): box((x*.52,.06,0),(1.0,.12,1.5),R,.06,(0,0,x*-14)); box((x*.5,-.06,.03),(.92,.16,1.34),mat('#fff8e6',.6),.06,(0,0,x*-14)); [tube([(x*.22,-.24,z),(x*.78,-.32+.2,z)],.022,'#c9a56a') for z in(.4,.18,-.04,-.26)]
    tube([(0,-.12,.72),(.05,-.22,-.2),(.02,-.24,-.95)],.05,'#ffc42e')
def run(names):
    for n in names:
        f,k=IT[n]; a=dict(scale=2.6,elev=22,look=(0,0,.05),res=256,samples=48); a.update(k)
        if n.startswith('ui-'): a['res']=160
        try: start(**a); f(); shot(n)
        except Exception as e:
            import traceback; print('FAILED',n,e); traceback.print_exc(limit=2)
if __name__=='__main__': run(sys.argv[1:] or list(IT))
