import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from items import *
import items
@item('sealed',catcher=None,elev=6,scale=2.12,look=(0,0,0))
def _():
    C=mat('#2a9aa6',.75,coat=.05,col2='#67cfc9',grad=(-1,1),bump=.35,bscale=30); random.seed(4); n=26; V=[];F=[]
    for i in range(n+1):
        for j in range(n+1):
            x,z=-1+2*i/n,-1+2*j/n; e=max(abs(x),abs(z)); d=max(0,1-e**6)**.5
            fold=.05*math.sin(5*x+3*z)+.035*math.sin(9*z-4*x)+.04*math.sin(7*x*z*2); V.append((x*.98,-.5*d+fold*d-.02,z*.98))
    for i in range(n):
        for j in range(n): k=i*(n+1)+j; F.append((k,k+n+1,k+n+2,k+1))
    me=bpy.data.meshes.new('t'); me.from_pydata(V,[],F); o=fin(link(me),C); s=o.modifiers.new('s','SUBSURF'); s.levels=s.render_levels=2; q=o.modifiers.new('q','SOLIDIFY'); q.thickness=.05
    R=mat('#f3d79c',.7,coat=.1,bump=.8,bscale=26); f=lambda x,z:-.5*max(0,1-max(abs(x),abs(z))**6)**.5-.09
    for s in(1,-1): tube([(x,f(x,s*x),s*x) for x in[-.95+.19*k for k in range(11)]],.055,R)
    ball((0,f(0,0)-.03,0),(.17,.1,.15),R); 
    for a in(-1,1): tube([(0,f(0,0)-.06,0),(a*.22,f(0,0)-.12,.16),(a*.3,f(0,0)-.08,.0),(a*.08,f(0,0)-.06,-.03)],.045,R); tube([(0,f(0,0)-.05,0),(a*.14,f(0,0)-.08,-.2),(a*.2,f(0,0)-.04,-.34)],.045,R)
    G=GOLD()
    for x in(-1,1):
        for z in(-1,1): tube([(x*.84+.09*math.cos(k*.63),-.2,z*.84+.09*math.sin(k*.63)) for k in range(10)],.035,G,cyc=True)
if __name__=='__main__': items.run(['sealed'])
