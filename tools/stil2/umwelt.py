"""Häuser, Natur, Möbel, Rätselteile und Effekte in Stil 2."""
from tiere import *
import tiere,zlib
NEU=set(ALLE)
SN=["34384c","5c6480","8c96b0","bcc6d8","e8eef8"];BK=["24140e","44281a","6c4228","946038","bc8850"];LAUB=["0c3028","1c5434","3c843c","78b83c","c0e458"];SW=["101420","24283c"]
GL=["d88820","ffc850","fff0a0","ffffff"];LEI=["2060a8","60c8ff","d0f8ff"];WASS=["2868b8","60a8f0","c0e8ff","ffffff"]
Rn=lambda s:np.random.default_rng(zlib.crc32(s.encode()))
def bretter(z,x,y,w,h,F,k,ton=0,senk=False):
    z.R(x,y,w,h,F,rund=1.6,ton=ton)
    for q in range(1,k):
        if senk: z.D([(x+w*q/k,y+.4),(x+w*q/k,y+h-.4)],.4,F,-.42)
        else: z.D([(x+.4,y+h*q/k),(x+w-.4,y+h*q/k)],.4,F,-.42)
def steine(z,x0,y0,w,h,F,R,sh=3.6,sw=5.4,ton=0):
    z.R(x0,y0,w,h,F,rund=1,ton=ton-.24);n=max(1,int(round(h/sh)));sh=h/n
    for r in range(n):
        x=x0-(r%2)*sw*.5
        while x<x0+w:
            q=R.uniform(sw*.8,sw*1.2);a,b=max(x,x0),min(x+q,x0+w);y=y0+r*sh
            if b-a>1.2: z.A([(a+.5,y+.2),(b-.5,y+.2),(b-.2,y+.8),(b-.2,y+sh-.8),(b-.5,y+sh-.2),(a+.5,y+sh-.2),(a+.2,y+sh-.8),(a+.2,y+.8)],F,rund=.9,ton=ton+R.uniform(-.09,.09),schatten=.08,kontur=False)
            x+=q
def krone(z,K,G,R,frucht=None,ton=0,schnee=False):
    for x,y,r,t in K:
        z.E(x,y,r,r*.86,G,rund=4.4,ton=t+ton,schatten=.5)
        for k in range(int(r*3.6)):
            q=R.uniform(0,2*pi);w=r*np.sqrt(R.uniform(0,.92));X,Y=x+cos(q)*w,y+sin(q)*w*.82;h=(-cos(q)*.4+sin(q)*.75)*w/r;S=schnee and h>.12 and R.random()<.85
            z.L([(X-.9,Y-.15),(X,Y+.45),(X+.9,Y-.15)],[.5,1,.5] if not S else [.8,1.5,.8],["a8c4e4","dcecfa","ffffff","ffffff"] if S else G,rund=.7,ton=t+h*.42+R.uniform(-.06,.1),schatten=.14,kontur=False)
    if frucht:
        for k in range(6): x,y,r,_=K[int(R.integers(len(K)))];z.E(x+R.uniform(-.6,.6)*r,y+R.uniform(-.5,.4)*r,1.05,1.05,frucht,rund=.8,schatten=.4)
def stamm(z,b=2.2,h=12,F=BK): z.A([(-b,h),(-b*.95,4),(-b*2.2,.4),(-b,1.2),(0,-.1),(b,1.2),(b*2.3,.2),(b,4),(b*1.05,h)],F,rund=2);[z.D([(x*b,h-1),(x*b*1.1,3)],[.4,.3],F,-.4) for x in(-.45,.3)]
def laub(name,w,h,G,frucht=None,k=1.,F=BK,schnee=False,s=""):
    @wesen(name,w,h,1)
    def f(z,i):
        R=Rn(name);stamm(z,2.2*k,12*k,F);H=h-4;B=w/2-1.6
        krone(z,[(x*B,y*H,r*B,t) for x,y,r,t in((-.52,.36,.42,-.2),(.52,.36,.42,-.24),(0,.33,.46,-.2),(-.6,.54,.4,-.05),(.6,.54,.4,-.12),(0,.55,.55,-.03),(-.4,.73,.42,.04),(.4,.73,.42,-.02),(0,.84,.43,.08))],G,R,frucht,schnee=schnee)
laub("tree0",36,46,LAUB);laub("tree1",34,44,["103428","246038","509838","90c840","d4ec70"],RO);laub("tree2",36,48,["0c2c30","185048","2c7854","58a864","a0d880"]);laub("blossom",36,46,["682850","a84878","e080a8","f8b8d0","fff0f8"],["f8f0ff","ffffff"]);laub("mystic0",36,46,["201c58","3c3c94","6468cc","9ca4f0","dce0ff"],["80f0ff","e0ffff"]);laub("mystic1",36,46,["0c3c50","187078","38a8a0","80dcc8","d8fff0"],["fff080","ffffd0"]);laub("snowtree1",36,48,["143c44","28605c","4c8c78","84b898","c0dcc8"],schnee=True)
def tanne(name,G,schnee=False):
    @wesen(name,32,46,1)
    def f(z,i):
        R=Rn(name);stamm(z,1.6,8)
        for k,(y,b,h) in enumerate(((5,14,14),(12,12.4,13),(19,10,12),(26,7.4,11),(33,4.6,9.4))):
            P=[(-b,y+1.4)]+[(-b+2*b*q/8,y+(0 if q%2 else 2)) for q in range(1,8)]+[(b,y+1.4),(b*.3,y+h*.7),(0,y+h),(-b*.3,y+h*.7)];z.A(P,G,rund=3.4,ton=-.06+k*.03)
            for q in range(int(b*2.2)): u=R.uniform(-.85,.85);v=R.uniform(.12,.8);x=u*b*(1-v);z.L([(x,y+v*h),(x+u*2.2,y+v*h-2)],[.9,.4],G,ton=(.16 if u<0 else -.08)+R.uniform(-.06,.1),schatten=.1,kontur=False,rund=.6)
            if schnee:
                for u in np.linspace(-.9,.9,7): z.L([(u*b*.55,y+h*.55-abs(u)*1.4),(u*b*.95,y+2.6)],[2,1],["a8c4e4","dcecfa","ffffff","ffffff"],rund=1,schatten=.15,kontur=False)
        z.L([(0,40),(0,42)],[1.6,.4],["ffffff"] if schnee else G)
tanne("tree3",["082824","144a3c","287050","4c9860","88c87c"]);tanne("snowtree0",["102c3c","20505c","3c7c7c","70a89c","a8d0c0"],True)
def kahl(name,F,s,blatt=None):
    @wesen(name,34,46,1)
    def f(z,i):
        R=Rn(name+s);z.L([(0,.4),(-.4*R.choice([-1,1]),10),(.6,20)],[6.4,4.4,3.6],F,rund=2);[z.L([(q,2),(q*2.4,.4)],[2.4,.5],F,rund=.9) for q in(-1.6,1.6)]
        def ast(x,y,g,l,w,t):
            X,Y=x+cos(rad(g))*l,y+sin(rad(g))*l
            if abs(X)>15: X=np.sign(X)*15
            z.L([(x,y),((x+X)/2+R.uniform(-1,1),(y+Y)/2),(X,min(Y,42))],[w,w*.8,w*.55],F,rund=1.2,ton=.02*t,schatten=.2)
            if t<3 and Y<41: [ast(X,min(Y,42),g+d+R.uniform(-9,9),l*.7,w*.58,t+1) for d in(-32,26)]
            elif blatt and R.random()<.6: z.E(X,min(Y,42),1.4,1.2,blatt,rund=.9)
        ast(.4,19,128,11,3,0);ast(.4,19,52,11,3,0);ast(.5,20,92,10,2.4,1)
kahl("deadtree0",["18141c","342c34","584c50","84746c","b8a490"],"a");kahl("deadtree1",["18141c","342c34","584c50","84746c","b8a490"],"q");kahl("voidtree0",["0c0818","1c1430","382858","5c4488","9078c0"],"v",["8030c0","d070ff","f8c8ff"])
def palme(name,f_):
    @wesen(name,40,48,1)
    def f(z,i):
        F=R5("6c4824","a87840","dcb074");P=[(-1*f_,1),(0,9),(2*f_,18),(1*f_,28)];z.L(P,[5,3.8,3.4,3.2],F,rund=1.7)
        for k in range(9): u=k/9*3;a=int(u);x=P[a][0]+(P[a+1][0]-P[a][0])*(u-a);y=P[a][1]+(P[a+1][1]-P[a][1])*(u-a);z.D([(x-1.8,y+.6),(x,y),(x+1.8,y+.6)],.6,F,-.34)
        G=["0c3828","1c6438","3c9840","80c844","d0f070"];cx,cy=1*f_,29
        for g,l,t in((8,15,-.16),(172,15,-.12),(-24,13,-.06),(204,13,-.03),(36,16,.02),(146,16,.06),(68,12,.08),(112,12,.12)):
            X=lambda u:(cx+cos(rad(g))*l*u,cy+sin(rad(g))*l*u*.9+6*u-11*u*u);pts=[X(u) for u in(0,.33,.66,1)];z.L(pts,[1.6,1.8,1.4,.4],G,rund=.8,ton=t+.06)
            for u in np.linspace(.2,.98,7): x,y=X(u);[z.L([(x,y),(x+cos(rad(g))*2,y+s*1.2-2.6*(1-u*.3))],[1.7,.3],G,rund=.7,ton=t-.05*(s<0),schatten=.18,kontur=False) for s in(-1,1)]
        [z.E(cx+q,cy-1.6,1.8,1.8,BR_,rund=1.2) for q in(-1.8,1.6)]
BR_=R5("4c2814","84502c","c08850");palme("palm0",1);palme("palm1",-1)
@wesen("bush",18,16,1)
def busch(z,i): krone(z,[(-3.6,4.6,4.4,-.12),(3.8,4.6,4.2,-.16),(0,5,5,-.04),(-1.6,8.6,4.4,.06),(2.4,8.4,3.8,.02)],LAUB,Rn("b"),RO)
@wesen("cactus",20,26,1)
def kaktusd(z,i):
    G=["104828","20803c","50b850","a0e878"];[z.L([(s*2,h),(s*6.4,h+.4),(s*6.6,h+5)],[3,3,2.6],G,rund=1.4) for s,h in((-1,8),(1,11))];z.L([(0,.4),(0,12),(0,20)],[6.4,6.8,5.6],G,rund=3);[z.D([(x,1.6),(x,20.6)],.45,G,-.36) for x in(-1.5,1.3)];[z.P(x,y,1,1,"fffbe0") for x,y in((-3,6),(-3,14),(3,9),(3,17),(0,18),(0,8),(-7.4,12),(7.6,15),(0,13))];z.E(.4,22.8,1.8,1.4,["b83068","f878a8","ffd0e4"],rund=1)
@wesen("grass",16,18,2)
def gras(z,i):
    R=Rn("g")
    if i: [z.L([(x,.4),(x+R.uniform(-.4,.4),R.uniform(2.4,4.6))],[1.2,.5],LAUB,rund=.5,ton=-.05,kontur=False) for x in np.linspace(-6.4,6.4,10)];return
    for q in range(3): [z.L([(x,.4),(x+R.uniform(-.6,.6),h*.55),(x+d*1.6,h)],[1.9,1.5,.3],LAUB,rund=.7,ton=-.16+q*.12+R.uniform(-.04,.04),schatten=.25) for x,h,d in((x,R.uniform(9,14)-q*3,R.uniform(-1,1)) for x in np.linspace(-6,6,7)+q*.6-.6)]
def pilz_(z,x,y,h,b,V): z.L([(x,y),(x+.3,y+h)],[b*.42,b*.36],["8c94b0","d0d8ec","ffffff"],rund=.9);z.A([(x-b*.5,y+h),(x-b*.42,y+h+b*.26),(x,y+h+b*.46),(x+b*.42,y+h+b*.26),(x+b*.5,y+h),(x,y+h-b*.12)],V,True,rund=2.4);[z.E(x+b*q,y+h+b*r,.8,.6,["ffffff"],flach=1,schatten=0,kontur=False) for q,r in((-.24,.16),(.06,.28),(.26,.1))]
@wesen("shroom",18,24,1)
def shroom(z,i): V=["1c5490","38a0d8","80e4f8","e0ffff"];pilz_(z,3,.6,13,11,V);pilz_(z,-3.6,.4,7,9,V)
@wesen("leuchtpilz",24,33,1)
def leuchtpilz(z,i): V=["1c5490","38a0d8","80e4f8","e0ffff"];pilz_(z,0,.6,18,20,V);pilz_(z,-7,.4,5,7,V);pilz_(z,6.6,.4,3.4,6,V)
@wesen("pflanze",20,31,1)
def topfpflanze(z,i):
    for a,h in((-7,17),(7,18),(-4,23),(4.4,24),(0,26)): z.L([(a*.2,9),(a*.6,h*.7),(a,h)],[1.6,2.6,.4],LAUB,rund=1,ton=a*-.01)
    for x,y in((-4,24.6),(4,25),(0,27)): z.E(x,y,1.8,2,["b03060","ff80a0","ffd8e0"],rund=1.1)
    z.A([(-5.4,9.6),(5.4,9.6),(4,.6),(-4,.6)],R5("8c3818","d07038","f8b078"),rund=2.2);z.R(-6.2,8.6,12.4,2.6,R5("8c3818","d07038","f8b078"),rund=1,ton=.06);z.D([(-4.4,5),(-1.6,6.4),(1.4,5),(4.2,6.4)],.7,["ffe0b0"])
@wesen("seedlight",22,27,3)
def lichtsamen(z,i):
    r=(4.6,5,5.6)[i];z.L([(0,2),(.4,8),(0,13)],[1.6,1.3,1.2],LAUB);[z.A([(0,h),(s*3.4,h+2.4),(s*6.6,h+1.4),(s*4,h-1)],LAUB,True,rund=1,ton=.05) for s,h in((-1,6.4),(1,8.6))];z.E(0,2.4,6,2.2,LAUB,rund=1.2,ton=-.08);z.E(0,17,r,r,["38a878","90f0c0","e0fff0","ffffff"],rund=3,ton=.06);[z.P(x*r*1.5,17+y*r*1.3,1,1,"d0ffe8") for x,y in((-1,.6),(1,.9),(.9,-.5))] if i else None
@wesen("wurzel",24,31,1)
def wurzel(z,i):
    F=["0c0814","201628","402c48","6c4c70","a080a0"];[z.L(p,w,F,rund=1.4,ton=t) for p,w,t in(([(-9,.6),(-5,9),(-6,18),(-1,28)],[4,3.4,3,.8],-.05),([(9,.6),(5,8),(7,17),(2,27),(5,29)],[4,3.4,3,2,.5],-.02),([(0,.6),(1,10),(-3,19),(4,27)],[4.4,3.6,3,.8],.05),([(-8,9),(0,13),(8,10)],[2,2.4,1.6],.06),([(-6,20),(2,17),(7,21)],[1.6,2,1.4],0))];[z.A([(x,y),(x+s*4,y+1.8),(x+s*1,y+4.4)],["80103c","e03068","ff90b0"],rund=.9) for x,y,s in((-7,14,-1),(-2,24,-1),(5,26,1),(7,6,1),(-3,6,-1),(6,16,1))]
@wesen("koralle",32,31,1)
def koralle(z,i): C=["8c1848","e04070","ff90a0","ffe0e0"];[z.L([(x*.3,1),(x*.8,h*.5),(x,h)],[4,3.4,2.6],C,rund=1.5,ton=t) for x,h,t in((-13,17,-.1),(13,18,-.1),(-7,25,0),(8,26,-.02),(0,22,.05))];[z.L([(x,y),(x+d,y+5)],[2.4,1.8],C,rund=1.1) for x,y,d in((-6,14,-4),(7,15,4),(0,12,3),(-11,9,-3),(11,11,3))];z.E(0,1.6,8,2,SN,rund=1,ton=-.05)
# ------------------------------------------------------------ Häuser
def haus(z,D,P,B,T_,schild,S=SN,schnee=False,name="h",G=LAUB):
    R=Rn(name);z.ox=0;ky=.86;Y=lambda v:v*ky
    z.R(-33,0,66,Y(34),P,rund=5,flach=.4)
    for _ in range(40): x,y=R.uniform(-31,31),R.uniform(6,27);z.D([(x,y),(x+R.uniform(.8,2),y+.2)],[.5,.4],P,-.22)
    steine(z,-33.6,0,67.2,5,S,R,2.5,5.6,-.05)
    for x in(-33.6,-16,12.8,30.4): z.R(x,4.8,3.2,24.6,B,rund=1.2,ton=.05);z.D([(x+1.2,6),(x+1.5,16),(x+1.1,27)],.35,B,-.35)
    z.R(-33.6,15,67.2,2.4,B,rund=1,ton=.05)
    for s in(-1,1):
        cx=s*22.8;z.R(cx-6,9.8,12,11.4,B,rund=1);z.R(cx-4.7,11,9.4,9,GL,rund=4,ton=.12,schatten=.2);z.R(cx-.5,11,1,9,B,rund=.5,schatten=.1);z.R(cx-4.7,15,9.4,1,B,rund=.5,schatten=.1);z.R(cx-7,7.6,14,2.4,HO,rund=1)
        for k in range(9): x=cx-6.2+k*1.55;z.E(x,10.2+(k%2)*.6,1.2,1,G,rund=.8,schatten=.2);k%2 and z.E(x,11.3,.9,.9,RO if k%4==1 else ["b06090","ffb0d8","ffffff"],rund=.7,schatten=.2)
    z.A([(-8,0),(-8,17),(-5.6,21),(0,22.6),(5.6,21),(8,17),(8,0)],B,rund=1.2);z.A([(-6,0),(-6,16.4),(-3.8,19.6),(0,20.6),(3.8,19.6),(6,16.4),(6,0)],T_,rund=2);[z.D([(x,.6),(x,18.6)],.4,T_,-.4) for x in(-3,0,3)];[z.L([(-5.8,y),(2.2,y)],[1.1,.8],S,rund=.4) for y in(4,13.6)];z.E(4.1,9.2,1.05,1.05,GO,rund=.7);z.R(-9,-.4,18,1.7,S,rund=.8,ton=.1)
    z.R(15,53,11,17,S,rund=1,ton=-.2);steine(z,15.4,53,10.2,16.6,S,R,3.3,4.6,-.06);z.R(14,68.6,13,2.8,S,rund=1,ton=.05)
    U=lambda y:42-max(0,(y-40))*.45;top=63
    z.A([(-42,26.4),(-42.4,31),(-U(top),top),(U(top),top),(42.4,31),(42,26.4)],D,rund=5,ton=-.2);rei=np.arange(58.6,25.4,-3.9)
    for r,y in enumerate(rei):
        b=U(y+2);x=-b-(r%2)*2.8
        while x<b:
            a,e=max(x,-b),min(x+5.4,b)
            if e-a>1.4: z.A([(a+.1,y+4.8),(e-.1,y+4.8),(e-.1,y+1.1),((a+e)/2+1.3,y),((a+e)/2-1.3,y),(a+.1,y+1.1)],D,rund=1.3,ton=R.uniform(-.1,.08)-x*.0035+.02,schatten=.32)
            x+=5.6
    z.L([(-U(top)-1,top+.4),(U(top)+1,top+.4)],3,D,rund=1.3,ton=.1)
    if schnee:
        W=["88a8d0","c0d8f0","f0f8ff","ffffff","ffffff"];K=[(-U(46)-1,45)]
        x=-U(46)
        while x<U(46): w=R.uniform(3,5.4);K+=[(x+w*.5,R.uniform(37,46)),(x+w,R.uniform(43,49))];x+=w
        z.A(K+[(U(46)+1,46),(U(top)+1.4,top+1),(U(top)-2,top+3),(-U(top)+2,top+3),(-U(top)-1.4,top+1)],W,rund=4,ton=.05);[z.L([(x,28),(x,28-R.uniform(2.4,5))],[1.6,.3],EI,rund=.6) for x in np.arange(-39,40,5)];z.L([(-41,29),(41,29)],[2.4,2.4],W,rund=1.2);z.L([(13.6,71),(27.6,71)],2.6,W,rund=1.1)
        for k in range(26): x=R.uniform(-30,30);y=R.uniform(48,62);z.D([(x,y),(x+R.uniform(2,5),y+.2)],.6,W,-.16)
    if schild:
        z.R(-10,24,20,7.8,HO,rund=1.4);[z.D(p,.35,HO,-.35) for p in([(-9,26.4),(9,26.4)],[(-9,29.4),(9,29.4)])]
        if schild==1: z.L([(-5,26),(4.6,29.6)],[1.4,.6],ST,rund=.6,ton=.2);z.L([(-4.4,28.2),(-2.8,25.2)],1,GO,rund=.5)
        if schild==2: z.E(0,27.4,2.4,2.2,RO,rund=1.6);z.R(-.9,29,1.8,2,["a8c8d8","ffffff"],rund=.5);z.P(-1,28.4,1,2,"ffffff")
        if schild==3: z.E(0,27.8,2.7,2.7,GO,rund=1);z.A(st5(0,27.8,1.6),GO,rund=.5,ton=.2)
DA=[["581420","902830","cc4838","f08050","ffc090"],["142c4c","20507c","3478a8","5ca4d0","98d4f0"],["2c1854","502c84","7c4cb4","ac7cdc","dcb8f8"],["5c2c0c","985018","d08428","f0b448","ffe090"],["0c3c30","1c6040","3c8c50","70b868","b0e098"]]
TU=[["3c1c10","703820","a45c30","d08c50"],["142048","243c7c","3c60b4","6c94e0"],["103424","1c5c3c","389060","70c08c"],["3c1c10","703820","a45c30","d08c50"],["142048","243c7c","3c60b4","6c94e0"]]
mix=lambda F,c,a:[np.clip(np.array(hx(q))*(1-a)+np.array(hx(c))*a,0,255) for q in F]
PU=["94784c","c8a870","e8d0a0","fff0cc"]
for v,(P,B,S,f_) in {"house":(PU,BK,SN,lambda D:D),"ash":(["6c4438","a07058","c89478","e8c0a0"],["1c1014","382024","583838","805850"],["2c2430","4c404c","746470","a0909c"],lambda D:mix(D,"30202c",.38)),"coast":(["b09c78","e4d4ac","fff4d4","ffffff"],["7c5c44","b08864","d8b48c","f4dcb8"],["78889c","a8b8c8","d8e4ec","ffffff"],lambda D:mix(D,"ffe8dc",.38)),"mond":(["585070","88809c","b0a8c4","dcd8ec"],["201c40","3c3464","5c5088","8478b4"],["2c3468","50609c","8494cc","bcccf4"],lambda D:mix(D,"4048b0",.38)),"snow":(PU,BK,SN,lambda D:D)}.items():
    for k in range(5): (lambda v,k,P,B,S,f_:ALLE.__setitem__(v+str(k),(88,74,1,lambda z,i:haus(z,f_(DA[k]),P,B,TU[k],[0,1,2,3,0][k],S,v=="snow",v+str(k)),{})))(v,k,P,B,S,f_)
def lehm(z,k):
    R=Rn("s%d"%k);P=[["7c4c28","b88048","dcac6c","f8d8a0"],["8c5040","c48868","e8b494","ffe0c8"]][k in(1,3)];M=[RO,R5("1c4c8c","3c84c8","90c8f0"),R5("4c2080","8850c0","d0a0f0"),R5("a05010","e89028","ffd880"),R5("1c6438","40a060","a0e0a0")][k]
    z.R(-37,0,74,58,P,rund=7);[z.R(x,56,6.4,6.6,P,rund=1.4,ton=.05) for x in np.arange(-38,36,11.7)];z.R(-38.6,53.6,77.2,3.4,P,rund=1.4,ton=.08);z.R(-38,0,76,3.6,P,rund=1.2,ton=-.14)
    for _ in range(70): x,y=R.uniform(-35,35),R.uniform(4,52);z.D([(x,y),(x+R.uniform(.6,2.4),y)],.5,P,-.16 if R.random()<.7 else .14)
    for _ in range(5): x,y=R.uniform(-33,30),R.uniform(34,50);steine(z,x,y,R.uniform(4,7),3.4,P,R,1.7,3,-.06)
    [(z.L([(x,33),(x,36.4)],2,BK,rund=.8),z.E(x,33.4,1.6,1.5,BK,rund=1)) for x in(-28,-14,0,14,28)]
    for s in(-1,1): cx=s*24;z.R(cx-6,12,12,12,HO,rund=1);z.R(cx-4.8,13.2,9.6,9.6,GL,rund=4,ton=.1,schatten=.2);[z.R(cx+q-.4,13.2,.8,9.6,HO,rund=.4,schatten=.1) for q in(-1.8,1.8)];z.R(cx-4.8,17.6,9.6,.8,HO,rund=.4,schatten=.1);z.A([(cx-3,40),(cx-3,43.4),(cx-1.8,45.4),(cx,46),(cx+1.8,45.4),(cx+3,43.4),(cx+3,40)],SW,flach=1,schatten=0)
    z.A([(-8,0),(-8,17),(-5,21),(0,22.4),(5,21),(8,17),(8,0)],P,rund=1.2,ton=.12);z.A([(-6,0),(-6,16.4),(-3.6,19.4),(0,20.4),(3.6,19.4),(6,16.4),(6,0)],TU[k],rund=2);[z.D([(x,.6),(x,18.4)],.4,TU[k],-.4) for x in(-3,0,3)];z.E(4,9,1,1,GO,rund=.6);z.R(-9,-.4,18,1.7,P,rund=.8,ton=.12)
    for q in range(8): x=-16+q*4;F=M if q%2 else ["d0b8a0","f8ecd8","ffffff"];z.A([(x,29),(x+4,29),(x+4.4+q*.05,24.4),(x+2,22.6),(x-.2,24.4)],F,rund=1.1,schatten=.25)
    z.L([(-17,29.4),(17,29.4)],1.6,HO,rund=.6);z.E(33,2.6,3,3.4,R5("8c3818","d07038","f8b078"),rund=2);[z.L([(33,5),(33+q,10)],[1.2,.4],LAUB) for q in(-2.4,0,2.4)]
for k in range(5): ALLE["sand%d"%k]=(88,74,1,(lambda k:lambda z,i:lehm(z,k))(k),{})
@wesen("muehle",98,107,1)
def muehle(z,i):
    R=Rn("m");P=PU;z.A([(-25,0),(25,0),(19,54),(-19,54)],P,rund=9)
    for y in range(0,50,5):
        b=25-y*.11;[z.D([(x,y+R.uniform(1,4)),(x+R.uniform(2,5),y+3)],.5,P,-.2) for x in R.uniform(-b+2,b-6,5)]
    steine(z,-25.6,0,51.2,7.4,SN,R,3.7,6);z.A([(-22,52),(22,52),(15,63),(0,76),(-15,63)],DA[0],rund=5)
    for r in range(5): y=54+r*4;b=20-r*3.6;[z.A([(x,y+4),(x+4.4,y+4),(x+4.4,y+1),(x+2.2,y),(x,y+1)],DA[0],rund=1.1,ton=R.uniform(-.1,.1),schatten=.25) for x in np.arange(-b,b-3,4.6)]
    z.A([(-9,0),(-9,20),(-5,25),(0,26.4),(5,25),(9,20),(9,0)],BK,rund=1.2);z.A([(-7,0),(-7,19),(-4,23),(0,24.4),(4,23),(7,19),(7,0)],TU[0],rund=2);z.E(4.6,11,1.1,1.1,GO,rund=.7);z.R(-7,35,14,12,BK,rund=1);z.R(-5.6,36.4,11.2,9.4,GL,rund=4,ton=.1,schatten=.2);z.R(-.6,36.4,1.2,9.4,BK,schatten=.1)
    for g in(28,118,208,298):
        c,s=cos(rad(g)),sin(rad(g));X=lambda u,v:(c*u-s*v,63+s*u+c*v);z.A([X(12,1),X(43,1),X(43,11),X(12,11)],["b8a888","e8dcc0","fffaf0","ffffff"],rund=3);[z.D([X(u,1),X(u,11)],.8,HO) for u in range(16,43,5)];z.L([X(12,6),X(43,6)],.8,HO,schatten=0);z.L([X(0,0),X(44,0)],[3,2],BK,rund=1)
    z.E(0,63,4.4,4.4,BK,rund=2,ton=.1);z.E(0,63,1.8,1.8,GO,rund=1)
@wesen("moosbart",94,99,1)
def moosbart(z,i):
    B=["1c1014","3c2820","64442c","946c40","ccA468".lower()];R=Rn("mo");z.A([(-20,58),(-22,30),(-30,12),(-44,1),(-28,3),(-16,0),(0,2),(16,0),(28,3),(44,1),(30,12),(22,30),(20,58)],B,rund=12);[z.D([(x,8),(x*.8,26),(x*.7,50)],[.6,1.1,.5],B,-.3) for x in(-24,-17,17,24)]
    for s in(-1,1): z.A([(s*4,46),(s*9,49),(s*15,45),(s*9,41)],SW,flach=1,schatten=0);z.E(s*9,45,3,3,["b87808","ffd040","fff8b0"],rund=1.8);z.P(s*9-.5,46.2,2,5,"201008");z.L([(s*3,49),(s*10,53),(s*18,50)],[3,4.4,2],LAUB,rund=1.8)
    z.A([(-4,45),(4,45),(6,36),(0,33),(-6,36)],B,True,rund=3,ton=.1);z.A([(-12,30),(12,30),(9,24),(-9,24)],SW,True,flach=1,schatten=0)
    [z.L([(x,33+abs(x)*-.1),(x*1.04,22),(x*.9,R.uniform(5,12)+abs(x)*.4)],[5,4,.6],["0c3028","1c5434","3c843c","68a848","b0d868"],rund=1.6,ton=R.uniform(-.1,.1),schatten=.3) for x in(-15,-10,-5,0,5,10,15,-12.6,-7.4,-2.4,2.6,7.6,12.4)]
    krone(z,[(-34,64,11,-.16),(34,64,11,-.2),(-22,70,14,-.06),(22,70,14,-.12),(0,66,14,-.1),(-24,82,12,.04),(24,82,12,-.02),(0,83,14,.08)],LAUB,R,RO)
@wesen("ship",120,110,1)
def schiff(z,i):
    H=HO;[z.L([(x,30),(x,104 if x>0 else 96)],[3.4,2.2],BK,rund=1.4) for x in(-22,20)];T=["9890b0","d4d0e4","f8f4ff","ffffff"]
    for x,y,w,h in((-22,46,15,24),(-22,71,12,20),(20,44,18,27),(20,73,14,23)): z.A([(x-w,y+h),(x+w,y+h),(x+w+4,y+h*.5),(x+w,y),(x,y+3),(x-w,y),(x-w+4,y+h*.5)],T,rund=5);[z.D([(x+q*w*.5,y+h-1),(x+q*w*.5+2.6,y+h*.5),(x+q*w*.5,y+3)],.6,T,-.24) for q in(-1,0,1)];z.L([(x-w-1.4,y+h),(x+w+1.4,y+h)],2,BK,rund=.8)
    z.A(st5(20,58,6),R5("1c5098","4898e0","b8e0ff"),rund=1.6);z.A([(21,103),(34,105),(30,101),(34,97),(21,98)],RO,rund=1.2)
    z.A([(-56,34),(-50,36),(30,36),(32,46),(56,46),(57,30),(50,14),(38,4),(20,0),(-24,0),(-40,6),(-50,18)],H,rund=9)
    for y in(8,14,20,26): b=lambda q:(-52+(26-q)*.62+(8-min(q,8))*1.2,53-(26-q)*.5);z.D([(b(y)[0],y),(b(y)[1],y)],.7,H,-.4)
    z.L([(-56,33),(30,33)],3,GO,rund=1.2);z.L([(31,45),(57,45)],3,GO,rund=1.2);[z.R(x,35,6,7,GL,rund=1.4,ton=.05) for x in(35,43.4,50)] if 0 else [z.R(x,35,5,7,GL,rund=1.4,ton=.05) for x in(35,42.6,50)];[z.E(x,20,2.6,2.6,GO,rund=1) or z.E(x,20,1.6,1.6,SW,flach=1,schatten=0) for x in(-34,-18,-2,14,30)];z.L([(-54,36),(-58,46)],[2.6,1],BK,rund=1)
@wesen("wrack",112,67,1)
def wrack(z,i):
    z.L([(-12,28),(-6,64)],[3.4,2.2],BK,rund=1.4);z.L([(-6,58),(30,40)],[2.4,1.6],BK,rund=1);z.A([(-34,54),(-7,58),(-10,38),(-20,42),(-22,36),(-28,44)],["9890b0","d4d0e4","f8f4ff","ffffff"],rund=4)
    z.A([(-52,32),(-44,28),(-30,30),(-26,25),(-18,30),(20,29),(24,24),(32,31),(54,36),(48,16),(40,5),(26,0),(-34,0),(-46,10)],HO,rund=8,ton=-.06);[z.D([(-46+abs(20-y)*.3,y),(47-abs(28-y)*.5,y+1)],.7,HO,-.4) for y in(7,13,19,25)];z.A([(-20,1),(-21,9),(-16,13),(-10,11),(-6,14),(-3,8),(-4,1)],SW,flach=1,schatten=0);z.A([(12,18),(17,21),(22,17),(16,13)],SW,flach=1,schatten=0);z.E(37,18,6.4,6.4,GO,rund=2);z.E(37,18,4,4,["305068","70a8c8","d0f0ff"],rund=2);[z.L([(-50,y),(-56+q,y-1)],[2.4,1],HO,rund=1) for y,q in((20,0),(14,2),(8,3))];[z.E(x,2,4,2,LAUB,rund=1.2,ton=-.1) for x in(-38,-28,10,28)]
# ------------------------------------------------------------ Höhlen, Türme, Zelte
def fels(z,R,F,b,h,n=16):
    for k in range(n): g=pi*k/(n-1);z.E(cos(g)*b*.76,3+sin(g)*h*.72,R.uniform(5.4,8),R.uniform(4.6,6.6),F,rund=3,ton=R.uniform(-.08,.08)+(.05 if cos(g)<0 else -.08),schatten=.4)
def loch(z,b,h): z.A([(-b,0),(-b,h*.6),(-b*.6,h*.92),(0,h),(b*.6,h*.92),(b,h*.6),(b,0)],["06060c","0c0c18"],True and False,flach=1,schatten=0)
@wesen("cave_mine",48,44,1)
def c_mine(z,i): R=Rn("cm");F=["2c2830","4c4650","746c74","a49a9c","d4c8c4"];fels(z,R,F,21,38);z.A([(-14,2),(-14,26),(0,33),(14,26),(14,2)],F,rund=2,ton=-.15);loch(z,9.4,24);[z.R(s*10.4-2,0,4,25,HO,rund=1.6) for s in(-1,1)];z.R(-15,23,30,4.4,HO,rund=1.6,ton=.05);z.E(0,25.2,2.6,2.6,GO,rund=1.2);[z.D([(q-3,2),(q+3,1)],1,BK) for q in(-3,3)];[z.E(x,2,3,1.8,LAUB,rund=1) for x in(-19,19)]
@wesen("cave_ice",48,44,1)
def c_eis(z,i):
    R=Rn("ci");F=["6c90c0","a0c4e8","d8ecfc","ffffff","ffffff"];fels(z,R,F,20,37);loch(z,9.4,22);[z.L([(x,23-abs(x)*.5),(x,23-abs(x)*.5-l)],[2.4,.3],EI,rund=.9) for x,l in((-7,6),(-3.4,9),(0,5),(3.4,8),(7,5))];[z.A([(x-3,1),(x-3.4,h-5),(x+g,h),(x+3,h-6),(x+3,1)],["5848b0","9088e8","ccc8ff","ffffff"],rund=2.2,ton=t) for x,h,g,t in((-18,22,-1.6,0),(-13,14,-1,.05),(18,24,1.6,-.05),(13.4,13,1,0))];[z.A([(x-2.4,33),(x+g,h),(x+2.4,33)],EI,rund=1.5) for x,h,g in((-7,41,-1),(0,42.6,0),(7,40,1))]
@wesen("cave_tomb",48,44,1)
def c_grab(z,i): R=Rn("ct");S=["6c4824","a87c44","d8b070","f8dca4","fff8dc"];z.R(-21,0,42,36,S,rund=2,ton=-.1);[steine(z,s*16-5,0,10,34,S,R,5,10) for s in(-1,1)];loch(z,11,27);z.R(-22.6,34,45.2,6.4,S,rund=2,ton=.06);z.R(-20.6,28,41.2,6,S,rund=1.4,ton=-.05);[z.A([(x-1.6,29),(x,32.8),(x+1.6,29)],["187080","40c8c0","c8ffff"],rund=.8) for x in(-14,-7,7,14)];z.E(0,37.4,3.6,3.2,GO,rund=1.8);z.E(0,37.4,1.4,1.4,RO,rund=.9);[z.L([(s*3,37.4),(s*9,39),(s*13,37)],[2,2.2,.5],GO,rund=1) for s in(-1,1)]
@wesen("cave_well",48,44,1)
def c_brunnen(z,i): R=Rn("cw");[z.L([(s*17,14),(s*18,30),(s*13,38)],[3.4,3,3],SN,rund=1.4) for s in(-1,1)];z.L([(-14,38),(0,40),(14,38)],3,SN,rund=1.4);z.E(0,38,5,4,["1c2c60","304c98","6890e0"],rund=2.4);z.A([(-22,14),(22,14),(20,3),(14,0),(-14,0),(-20,3)],SN,rund=4);[steine(z,-20+q*8,2+(q%2)*.1,8,9,SN,R,4.4,5) for q in range(5)];z.E(0,15,22.4,7.4,SN,rund=2.4,ton=.1);z.E(0,15,18,5.2,WASS,rund=3);z.D([(-9,16),(-3,17)],[.8,.5],["ffffff"]);[z.P(x,y,1,1,"ffffff") for x,y in((-5,21),(3,24),(7,20),(0,29))]
@wesen("cave_tower",52,86,1)
def c_turm(z,i):
    R=Rn("ctu");F=["28346c","4458a0","7088cc","a8bcf0","e4ecff"];z.A([(-20,0),(20,0),(17,56),(-17,56)],F,rund=8,ton=-.1)
    for r in range(13): y=r*4.3;b=20-y*.055;z.sx=b/20;x=-20-(r%2)*3
    z.sx=1
    for r in range(13):
        y=r*4.3;b=19.6-y*.055;x=-b-(r%2)*3
        while x<b:
            a,e=max(x,-b),min(x+6,b)
            if e-a>1.4: z.R(a+.2,y+.2,e-a-.4,3.9,F,rund=1,ton=R.uniform(-.08,.08)-(a/90),schatten=.08,kontur=False)
            x+=6
    z.R(-22,54,44,4.6,F,rund=1.8,ton=.08);V=["241050","4c2c90","8054c8","b890f0"];z.A([(-24,58),(24,58),(13,68),(4,80),(0,84),(-4,80),(-13,68)],V,rund=6);[z.D([(-(23-4.4*q if q<3 else 14.6-3*(q-2)),58+q*4),((23-4.4*q if q<3 else 14.6-3*(q-2)),58+q*4)],1,V,-.3) for q in range(1,5)];z.E(0,83,1.8,1.8,GO,rund=1.1);z.R(-9.4,0,18.8,14,F,rund=1,ton=.1);loch(z,7.4,17)
    for x,y in((-6,40),(8,31),(-1,23)): z.A([(x-2.6,y),(x-2.6,y+6),(x,y+8.6),(x+2.6,y+6),(x+2.6,y)],GL,rund=1.6)
    z.A(st5(0,21.6,4.4),GO,rund=1.2)
def zelt(n,F):
    @wesen(n,48,39,1)
    def f(z,i): [z.L([(s*2,33),(s*-3,37.4)],1.6,HO,rund=.6) for s in(-1,1)];z.A([(-22,.6),(0,35.4),(22,.6)],F,rund=6);[z.D([(0,34),(x,1)],[.3,1.2],F,-.28) for x in(-15,15,18.6,-18.6)];z.A([(-8,.4),(0,26),(8,.4)],SW,flach=1,schatten=0);[z.A([(s*.4,27),(s*12,.6),(s*7,.6),(s*5,8)],F,rund=1.6,ton=.1) for s in(-1,1)];z.L([(-22,1),(-9,1)],1.6,GO,rund=.6);z.L([(9,1),(22,1)],1.6,GO,rund=.6);z.E(0,34.6,1.6,1.6,GO,rund=.9)
zelt("zelt",["581420","902830","cc4838","f08870"]);zelt("zelt2",["84683c","b89858","e0c488","fff0c8"]);zelt("zelt3",["142c5c","24508c","4080c0","88b8e8"])
# ------------------------------------------------------------ Steine, Statuen, Felsen
def sockel(z,b=7,h=4,F=SN): z.R(-b,0,2*b,h*.6,F,rund=1);z.R(-b*.82,h*.55,b*1.64,h*.5,F,rund=.8,ton=.06)
def statue(n,F,stern_):
    @wesen(n,28,47,1)
    def f(z,i):
        z.R(-11,0,22,5,F,rund=1.4,ton=-.05);z.R(-9.4,4.8,18.8,3,F,rund=1,ton=.05);z.A([(-6,30),(6,30),(8,18),(9.6,7.6),(-9.6,7.6),(-8,18)],F,rund=4.4);[z.D([(x*.5,28),(x,9)],[.5,1],F,-.3) for x in(-6.6,-2.6,2.6,6.6)];z.L([(6,29),(9,22),(5,18)],[3.6,3.2,2.6],F,rund=1.4)
        if stern_: z.L([(-6,29),(-10,33),(-10.6,38)],[3.6,3,2.4],F,rund=1.4);z.A(st5(-10.4,41.4,3.4),["f0b030","fff080","ffffff"],rund=1.1)
        else: z.L([(-6,29),(-9,22),(-3,18)],[3.6,3.2,2.6],F,rund=1.4);z.E(1,18.4,3,2.4,F,rund=1.2,ton=.12)
        z.E(0,35,5,5.6,F,rund=3.4);z.A([(-5.4,34),(-5.6,39),(0,42.4),(5.6,39),(5.4,34),(4,38),(0,39.4),(-4,38)],F,True,rund=1.8,ton=.05);[z.P(x,35.8,2,1,F[0]) for x in(-2.6,1.2)];[z.E(x,y,2,1.2,LAUB,rund=.8,ton=-.1) for x,y in((-8,8.4),(6,5.2),(9,1.4))]
statue("statue",SN,True);statue("statue2",["7c5c34","b49058","e0c088","fff0c8"],False);statue("statue3",["140c28","302058","5c449c","9c80d8"],False)
def stein_(z,F,b,h,s): z.A([(-b,0),(-b*.96,h*.7),(-b*.5,h*.95),(0,h),(b*.5,h*.95),(b*.96,h*.7),(b,0)],F,rund=3);[z.D(p,.5,F,-.36) for p in([(-b*.8,h*.3),(-b*.5,h*.22)],[(b*.4,h*.8),(b*.7,h*.66),(b*.6,h*.55)])];z.E(-b*.8,1.4,2.4,1.4,LAUB,rund=.8);z.E(b*.7,1,2.8,1.3,LAUB,rund=.8)
@wesen("grab",22,27,1)
def grab(z,i): stein_(z,SN,8.6,23,1);z.L([(0,8),(0,19)],2,SN,ton=-.4,schatten=0,kontur=False);z.L([(-3.6,15),(3.6,15)],2,SN,ton=-.4,schatten=0,kontur=False)
@wesen("songstone",24,35,2)
def liedstein(z,i):
    stein_(z,SN if i==0 else ["2c4870","4c78a8","84b0d8","c0e0f8"],9.6,31,2);C=SW if i==0 else ["40e0ff","d0ffff"];z.L([(1.6,12),(1.6,22),(4.6,19.6)],[1.4,1.4,.8],C,flach=1,schatten=0,kontur=False);z.E(-.4,11.8,2.6,2,C,flach=1,schatten=0,kontur=False);z.L([(-5,7),(5,7)],1,C,flach=1,schatten=0,kontur=False)
@wesen("obelisk",26,63,1)
def obelisk(z,i): F=["7c5c34","b49058","e0c088","fff0c8"];z.R(-11,0,22,4.4,F,rund=1.2,ton=-.05);z.R(-9,4,18,3.4,F,rund=1,ton=.05);z.A([(-7.4,7),(7.4,7),(5,50),(0,59),(-5,50)],F,rund=3);z.A([(1.6,7),(7.4,7),(5,50),(0,59),(1,50)],F,ton=-.16,schatten=0,kontur=False,flach=.6);[z.D([(-3.4,y),(-.6,y+(1.4 if k%2 else 0)),(1,y)],.8,F,-.42) for k,y in enumerate(range(12,48,5))];z.E(-.6,46,1.6,1.4,["187080","40c8c0","c8ffff"],rund=.9);z.A([(-5,50),(5,50),(0,59)],GO,rund=1.6)
def duene(n,F,w,h,s):
    @wesen(n,w,h,1)
    def f(z,i):
        R=Rn(n+s);b=w/2-1.6;H=h-4 if s!="x" else h-11;z.A([(-b,1),(-b*.82,H*.3),(-b*.5,H*.66),(-b*.2,H*.95),(b*.04,H),(b*.34,H*.76),(b*.74,H*.36),(b,1),(b*.5,0),(-b*.5,0)],F,True,rund=6);z.A([(b*.03,H*.97),(b*.34,H*.76),(b*.74,H*.36),(b,1),(b*.36,.6),(b*.02,H*.45)],F,True,ton=-.14,schatten=0,kontur=False,flach=.5)
        for k in range(4): y=H*(.2+k*.18);z.D([(-b*(.72-k*.13),y),(-b*.2,y+2),(b*.1,y+.4)],[.4,.8,.4],F,-.2)
SA=["8c5c30","c49050","e4bc7c","fce4b0","fff8dc"];duene("dune0",SA,38,34,"");duene("dune1",SA,38,34,"x");duene("sanddrift",SA,38,26,"");duene("drift",["88a8d0","c0d8f0","f0f8ff","ffffff","ffffff"],20,18,"")
@wesen("schaedel",46,33,1)
def schaedel(z,i): z.A([(-20,14),(-20,22),(-13,28.6),(0,30.4),(13,28.6),(20,22),(20,14),(13,9),(12,2),(-12,2),(-13,9)],KN,True,rund=7);[z.E(s*8.6,16,5,5,SW,flach=1,schatten=0) for s in(-1,1)];z.A([(-2,12),(2,12),(0,8)],SW,flach=1,schatten=0);[z.D([(x,1.4),(x,7)],.7,KN,-.5) for x in(-8,-4,0,4,8)];z.D([(6,29),(9,24),(7,22)],.6,KN,-.4);z.E(-19,1.6,4,1.8,SA,rund=1);z.E(17,1.4,5,1.8,SA,rund=1)
@wesen("schneemann",28,37,1)
def schneemann(z,i):
    W=["88a8d0","c8dcf0","f4faff","ffffff"];[z.L([(s*5,18),(s*11,22)],[1.4,1],BK) or z.L([(s*9,20.6),(s*12,19.6)],[.9,.4],BK) for s in(-1,1)];z.E(0,7,9.4,7.4,W,rund=5);z.E(0,17.4,7,6,W,rund=4);z.E(0,27,5.4,5,W,rund=3);z.L([(-5,23),(0,22),(5,23)],2.4,RO,rund=.9);z.L([(3,22.6),(4.4,17)],[2.4,2],RO,rund=.8);z.A([(-.6,27.6),(-.6,26),(5,26)],["d06010","ff9830"],rund=.6);[z.P(x,29,2,2,"181828") for x in(-2.6,1.4)];[z.P(-.4,y,2,2,"181828") for y in(18.4,15,10,7)];z.R(-4,30.6,8,4,SW,rund=1.4,ton=.1);z.L([(-6.4,31),(6.4,31)],1.6,SW,rund=.6,ton=.1)
@wesen("eiszapfen",26,39,1)
def eiszapfen(z,i): [z.A([(x-w,.6),(x+g,h),(x+w,.6)],EI,rund=2.4,ton=t) for x,h,w,g,t in((-7,18,4,-1,-.1),(7.4,16,4,1,-.12),(0,36,7.4,0,0))];z.A([(0,36),(-7,1),(-1,1)],EI,ton=.18,schatten=0,kontur=False,flach=.6);z.D([(2,28),(4,10)],[.4,.9],["ffffff"])
def block_(z,b,h,F,o=3.4): z.R(-b,0,2*b,h-o,F,rund=1.4,ton=-.1);z.R(-b,h-o,2*b,o,F,rund=1,ton=.2)
@wesen("iceblock",18,22,1)
def eisblock(z,i): block_(z,7.8,19,EI,5);z.D([(-5,6),(2,13)],[1,.8],["ffffff"]);z.D([(-1,4),(4,9)],[.7,.6],["ffffff"]);z.D([(-6.6,15.6),(-1,17.4)],.7,["ffffff"])
@wesen("ice",16,16,1,rand=0)
def eis(z,i,rand): z.R(-9,-3,18,20,EI,flach=.7,schatten=0,ton=.04);z.D([(-5,1),(3,10)],[1,.8],["ffffff"]);z.D([(1,1),(6,6)],[.7,.6],["e0f8ff"]);z.D([(-7,8),(-3,12)],.6,["e0f8ff"]);z.D([(-9,13.6),(9,13.6)],.8,["ffffff"]);z.D([(-9,-1.4),(9,-1.4)],1.6,EI,-.2)
@wesen("block",16,20,1)
def schiebeblock(z,i): F=["34384c","5c6480","8c96b0","bcc6d8"];z.R(-7.9,-1.6,15.8,8.4,F,rund=1.4,ton=-.14);z.R(-7.9,6.6,15.8,11.4,F,rund=1.6,ton=.05);z.R(-5.6,8.6,11.2,7.4,F,rund=1,ton=-.08);z.A(stern4(0,12.3,3.4,1.2),LEI,rund=.9);[z.E(x,2.4,1,1,F,rund=.6,ton=.16) for x in(-5.4,5.4)]
@wesen("crack",18,18,2)
def riss(z,i):
    if i==0: F=["34384c","5c6480","8c96b0","bcc6d8","e8eef8"];z.A([(-7.6,2),(-8,9),(-4,14.4),(3,15),(7.6,10.6),(8,4),(4,0),(-4,0)],F,True,rund=4);z.D([(.4,14),(-1.4,9),(1.6,6),(4,1.4)],[.6,1.1,1,.5],F,-.6);z.D([(-1.4,9),(-5.4,7)],[1,.4],F,-.6);z.D([(1.6,6),(5.4,8)],[.8,.3],F,-.6)
    else: z.oy=-1;steine(z,-8,0,16,16,["241c40","40346c","685c9c","9c90c8"],Rn("ri"),4,6);z.D([(0,15.6),(-1.4,10),(2.4,6),(.4,.4)],[.7,1.4,1.4,.7],SW);z.D([(-1.4,10),(-6,8)],[1.1,.4],SW);z.D([(2.4,6),(6.4,7.4)],[1.1,.4],SW)
@wesen("kluft",18,20,1)
def kluft(z,i): z.R(-10,-3,20,24,["06080f","0c1020"],flach=1,schatten=0,kontur=False);z.A([(-10,19),(10,19),(10,11),(7,13),(4,9),(1,12),(-2,8),(-5,12),(-8,9),(-10,11)],["1c2840","34486c","5c7ca4","a0c0dc"],rund=2,ton=-.1);z.R(-10,16.4,20,3,["6888ac","a8c8e4","e8f8ff"],rund=.8,ton=.1)
@wesen("kiste",22,23,1)
def kiste(z,i): bretter(z,-9.4,0,18.8,14,HO,4,-.06);bretter(z,-9.4,14,18.8,6,HO,3,.14);[z.R(x,0,2.6,14,HO,rund=1,ton=.05) for x in(-9.6,7)];z.L([(-7,1.6),(7,12.6)],2.2,HO,rund=.9,ton=.04);z.R(-9.6,12.4,19.2,2.2,HO,rund=.9,ton=.08);z.R(-9.6,-.2,19.2,2.2,HO,rund=.9);[z.P(x,y,1,1,"e8eef8") for x in(-8.6,8) for y in(1.4,13.8)]
@wesen("barrel",16,18,1)
def fass(z,i):
    z.A([(-5,.4),(-6.6,4),(-6.9,8),(-6.4,12),(-5.2,14.6),(5.2,14.6),(6.4,12),(6.9,8),(6.6,4),(5,.4),(0,-.1)],HO,rund=5);[z.D([(x*.82,.6),(x*1.05,8),(x*.84,14)],.4,HO,-.45) for x in(-4.4,-1.5,1.5,4.4)];[z.L([(-b,y+.4),(0,y-.5),(b,y+.4)],1.5,SN,rund=.6,ton=-.05) for y,b in((3.2,6.4),(11.4,6.5))];z.E(0,14.6,5.3,1.6,HO,rund=.8,ton=.14);z.D([(-3.6,14.6),(3.6,14.6)],.4,HO,-.35)
@wesen("barrier",20,20,1)
def barriere(z,i): [(z.L([(-8,y),(8,y+.4)],5.4,BK if k%2 else HO,rund=2.4),z.E(8,y+.3,1.8,2.7,HO,rund=1,ton=.16),z.D([(-6,y+1),(3,y+1.2)],.4,HO,-.4)) for k,y in enumerate((2.8,8.4,14))]
@wesen("fence",16,16,1)
def zaun(z,i): [z.R(-8.6,y,17.2,2.4,HO,rund=1,ton=-.03) for y in(3.4,8.4)];[(z.A([(x-1.5,0),(x-1.5,12),(x,13.6),(x+1.5,12),(x+1.5,0)],HO,rund=1.2,ton=.06),z.P(x-.25,9.8,1,1,"442c1c"),z.P(x-.25,5,1,1,"442c1c")) for x in(-4.4,3.6)]
# Zaun je nach Nachbarn: 1 links, 2 rechts, 4 oben, 8 unten. Seitenzäune zeigen die Latten von oben, in den Ecken trifft beides auf einen Pfosten
@wesen("zaun",18,26,16)
def zaunstueck(z,i):
    l,r,o,u=i&1,i&2,i&4,i&8;pf=lambda x:(z.A([(x-1.7,0),(x-1.7,12),(x,13.8),(x+1.7,12),(x+1.7,0)],HO,rund=1.2,ton=.06),z.P(x-.25,9.8,1,1,"442c1c"),z.P(x-.25,5,1,1,"442c1c"))
    if not o and not u: zaun(z,0);return
    if o: [z.R(x,11,1.5,14,HO,rund=.7,ton=.16) for x in(-1.9,.5)]
    if l: [z.R(-8.8,y,9.4,2.4,HO,rund=1,ton=-.03) for y in(3.4,8.4)]
    if r: [z.R(-.6,y,9.4,2.4,HO,rund=1,ton=-.03) for y in(3.4,8.4)]
    pf(0)
@wesen("sign",18,20,1)
def schild(z,i): z.R(-1.4,0,2.8,9,BK,rund=1);bretter(z,-8,7,16,10,HO,3);z.D([(-5.6,13.6),(4,13.6)],.9,BK);z.D([(-5.6,11),(2,11)],.9,BK);z.L([(3,10.4),(6,11.4),(4,12.6)],.9,BK);[z.P(x,15.8,1,1,"e8eef8") for x in(-7.2,6.8)]
@wesen("heu",28,23,1)
def heu(z,i): H=["94601c","cc9430","f0c850","fff0a0"];R=Rn("he");z.A([(-12.4,2),(-12.4,17),(-9,19.6),(9,19.6),(12.4,17),(12.4,2),(9,0),(-9,0)],H,rund=5);[z.D([(x,y),(x+R.uniform(2,5),y+R.uniform(-1,1))],[.6,.3],H,R.choice([-.3,.22])) for x,y in zip(R.uniform(-11,8,46),R.uniform(1.4,18.4,46))];[z.L([(x,0),(x,19.6)],1.4,RO,rund=.5) for x in(-5.4,5.4)]
@wesen("garbe",28,33,1)
def garbe(z,i): H=["94601c","cc9430","f0c850","fff0a0"];[z.L([(x*.24,8),(x*.5,16),(x,27)],[1.6,1.4,1.1],H,ton=t,rund=.6) or z.L([(x,25),(x*1.1,30)],[2.6,.8],H,rund=1.1,ton=t+.08) for x,t in((-11,-.08),(-7.4,0),(-3.6,.05),(0,.08),(3.6,.02),(7.4,-.04),(11,-.1))];z.A([(-4.6,.4),(4.6,.4),(3,10),(-3,10)],H,rund=2.4,ton=-.05);z.L([(-3.6,10),(3.6,10)],2.4,RO,rund=.8)
@wesen("saecke",32,27,1)
def saecke(z,i): S=["7c5c38","b08c58","dcbc88","fcecc4"];[(z.A([(x-6.6,y),(x-7.2,y+6),(x-3,y+10.4),(x+3,y+10.4),(x+7.2,y+6),(x+6.6,y),(x,y-.6)],S,True,rund=4,ton=t),z.A([(x-2.4,y+10),(x-3.2,y+13),(x+3.2,y+13),(x+2.4,y+10)],S,rund=1,ton=t+.08),z.L([(x-2.4,y+10.4),(x+2.4,y+10.4)],1,BK)) for x,y,t in((0,9,-.06),(-7.4,.6,.02),(7.6,.6,-.03))]
@wesen("amboss",28,23,1)
def amboss(z,i): S=["1c2030","3c445c","6c7894","a8b4cc"];z.A([(-6,0),(6,0),(4,4),(3,9),(-3,9),(-4,4)],S,rund=2);z.A([(-13,17),(-5,19),(12,19),(12,13),(5,12),(-4,11),(-8,14)],S,rund=2.4,ton=.05);z.D([(-10,17.6),(11,18)],.8,S,.4);z.L([(3,20),(8,20)],1.4,FE,rund=.6)
@wesen("karren",42,31,1)
def karren(z,i): z.L([(12,13),(20,8)],2.4,BK,rund=1);[z.E(x,20,5,4,F,rund=2.6) for x,F in((-8,LAUB),(-1,["d87010","ff9c30","ffd890"]),(6,RO),(-4,LAUB),(3,GO))];z.A([(-17,19),(14,19),(11,9),(-14,9)],HO,rund=2);[z.D([(-16+q*.8,19-q*3.2),(13-q*.8,19-q*3.2)],.5,HO,-.42) for q in(1,2)];[(z.E(x,6,6.2,6.2,BK,rund=1.4,ton=.05),z.E(x,6,4.2,4.2,HO,rund=1,ton=-.25),[z.D([(x+cos(rad(g))*4.4,6+sin(rad(g))*4.4),(x-cos(rad(g))*4.4,6-sin(rad(g))*4.4)],1,HO,.05) for g in(0,60,120)],z.E(x,6,1.4,1.4,GO,rund=.8)) for x in(-8,7)]
@wesen("boot",48,25,1)
def boot(z,i): z.L([(-15,20),(6,9)],1.4,HO,rund=.6);z.A([(-22,15),(-15,13),(15,13),(22,17),(17,4),(12,.6),(-12,.6),(-18,5)],HO,rund=4);z.A([(-19,14.6),(-14,15.6),(14,15.6),(19,16),(14,12),(-14,12)],BK,rund=1,ton=-.25);[z.D([(-19+q*.7,13-q*3),(18-q*.4,13-q*3)],.5,HO,-.42) for q in(1.2,2.4,3.4)];z.L([(-22,15.4),(-14,13.4),(14,13.4),(22,17.2)],2,HO,rund=.9,ton=.12);[z.R(x,12.4,4,2,HO,rund=.7,ton=.05) for x in(-8,4)]
@wesen("raft",42,33,1)
def floss(z,i): [(z.L([(-18,y),(18,y)],5.4,HO,rund=2.6,ton=-.03*(k%2)),z.E(18.4,y,1.4,2.5,HO,rund=1,ton=.16),z.D([(-14,y+1),(12,y+.8)],.4,HO,-.4)) for k,y in enumerate((3,8.4,13.8,19.2,24.6))];[z.R(x,0,3,28,["b08c58","e0c890","fff4d0"],rund=1.2) for x in(-12.6,9.6)]
@wesen("netz",36,33,1)
def netz(z,i): [z.L([(x,.4),(x,30)],2.6,BK,rund=1) for x in(-15,15)];N=["908060","d0c098","fff4d0"];[z.L([(-15,y),(0,y-2),(15,y)],.9,N,rund=.4) for y in(27,21.6,16,10.6,5.4)];[z.L([(x,27-abs(x)*-.0),(x*.96,4)],.9,N,rund=.4) for x in(-10,-5,0,5,10)];z.E(4,14,2.6,1.6,ST,rund=1);z.A([(6,14),(8.6,15.6),(8.6,12.4)],ST);z.E(-9,8,1.7,1.7,RO,rund=1)
@wesen("fernrohr",46,51,1)
def fernrohr(z,i): [z.L([(0,24),(x,1)],[2.6,2],BK,rund=1.1) for x in(-10,10,1)];z.L([(-15,24),(12,41)],[6.4,9],GO,rund=3.6);z.L([(6,37),(18,45)],[10,11],GO,rund=4,ton=.05);[z.L([(x-2.4,y+3.8),(x+2.4,y-3.8)],1.4,GO,ton=-.25,rund=.5) for x,y in((-6,29.6),(3,35.4))];z.E(18.6,45.4,2.6,4.6,LEI,g=32,rund=1.6);z.E(0,26,2.6,2.6,GO,rund=1.4)
@wesen("altar",24,34,2)
def altar(z,i): z.R(-10,0,20,5,SN,rund=1.4,ton=-.03);z.R(-8,4.6,16,3.2,SN,rund=1,ton=.05);z.A([(-4.6,7.6),(4.6,7.6),(3.6,17),(-3.6,17)],SN,rund=2);z.R(-6,16.4,12,2.8,SN,rund=1,ton=.08);z.A(st5(0,24.8,6.4),SN if i==0 else ["f0b030","fff080","ffffff"],rund=2);[z.D([(-1.2,y),(1.2,y)],.7,SN if i==0 else ["ffe060"],-.3 if i==0 else .2) for y in(10,12.4,14.6)]
@wesen("shrine",24,36,2)
def schrein(z,i): z.R(-10.4,0,20.8,4,SN,rund=1.4);z.R(-7.6,3.8,15.2,3.4,SN,rund=1.2,ton=.05);z.A([(-4,7),(4,7),(3.2,9),(3.2,15.4),(4.4,17.2),(-4.4,17.2),(-3.2,15.4),(-3.2,9)],SN,rund=2);[z.D([(-1,y),(0,y+.9),(1,y)],.6,LEI,.3) for y in(9.6,12,14.2)];z.R(-4,17,8,1.4,GO,rund=.6);C=["2c6cc0","5cb4f4","b0e8ff","ffffff"];z.A(stern4(0,25.4,7.6+i*.4,2),C,rund=2,ton=.05+i*.08);z.A(stern4(0,25.4,4,1.7,45),C,rund=1.2,schatten=.1,ton=.1);z.E(0,25.4,1.5,1.5,["ffffff"],flach=1,schatten=0,kontur=False);[z.E(x,y,1.6,.9,LAUB,rund=.7) for x,y in((-9,4),(8,4.2),(-7,7.4))]
def stern4(x,y,r,q,g=0): return [(x+cos(rad(k*45+90+g))*(r if k%2==0 else q),y+sin(rad(k*45+90+g))*(r if k%2==0 else q)) for k in range(8)]
@wesen("banner",20,47,1)
def banner(z,i): z.L([(-6.4,.4),(-6.4,43)],2,GO,rund=.9);z.E(-6.4,43.6,1.7,1.7,GO,rund=1.1);z.A([(-5.4,40),(8,40),(8,19),(4.4,22.4),(1.4,18),(-1.6,22.4),(-5.4,19)],["34081c","6c1430","a82848","e06078"],rund=3);z.L([(-6.4,40.6),(8.8,40.6)],1.8,GO,rund=.7);z.A(st5(1.4,31.4,4.4),GO,rund=1.1);z.D([(-5,24),(1.4,24),(8,24)],.5,GO)
@wesen("bell",30,41,2)
def glocke(z,i): [z.L([(s*12,.4),(s*11,34)],2.8,BK,rund=1.2) for s in(-1,1)];z.L([(-13.4,35),(13.4,35)],3.6,HO,rund=1.6);F=ST if i==0 else GO;z.R(-1.2,30,2.4,4,SN);z.A([(-2.6,31),(2.6,31),(5,27),(5.6,18),(8.6,13),(-8.6,13),(-5.6,18),(-5,27)],F,rund=4);z.L([(-8.6,13),(8.6,13)],2.2,F,rund=1,ton=.08);z.E(0,10.8,2,2,F,rund=1.3,ton=-.1);z.D([(-6,17),(6,17)],.6,F,-.3)
@wesen("lamp",12,32,1)
def laterne(z,i): z.A([(-3.2,0),(3.2,0),(2,1.6),(1.4,3.4),(-1.4,3.4),(-2,1.6)],SN,rund=1);z.R(-.9,3,1.8,15,SN,rund=.9);z.R(-1.5,11,3,1.1,SN,rund=.5,ton=.1);z.L([(-3.6,18.2),(3.6,18.2)],1,SN,rund=.5);z.R(-3.1,19,6.2,5.8,GL,rund=3,ton=.18);[z.R(x,18.6,.6,6.6,SN,rund=.3,schatten=.1,ton=-.1) for x in(-3.4,-.3,2.8)];z.A([(-4.4,24.8),(4.4,24.8),(2,27.6),(-2,27.6)],SN,rund=1.2);z.E(0,28.4,.9,.9,GO,rund=.6)
@wesen("lantern",20,37,2)
def haenge(z,i): z.L([(-6,.4),(-6,32),(-2,34),(4,33)],[2.8,2.4,2.2,1.6],BK,rund=1.1);z.L([(4,33),(4,29.6)],.8,SN);z.A([(-.4,28.6),(8.4,28.6),(6,31),(2,31)],SN,rund=1);z.A([(.4,28.4),(7.6,28.4),(8.4,22),(6.4,17.4),(1.6,17.4),(-.4,22)],GL if i else ["2c3048","505878","8890b0"],rund=2.6,ton=.1);[z.L([(x,28),(x+(x-4)*.1,18)],.7,RO if i else SN,rund=.3) for x in(1.6,4,6.4)];z.R(1.4,15.8,5.2,1.6,SN,rund=.6)
@wesen("candle",14,23,1)
def kerze(z,i): z.E(0,1.8,5.4,1.9,GO,rund=1);z.L([(0,2),(0,11)],[3.8,3.6],["c0b48c","f0e8c8","ffffff"],rund=1.8);z.L([(-1.8,10.6),(-1.8,7.6)],[1.2,1],["ffffff"]);z.L([(0,12),(0,13.4)],.7,SW);z.A([(0,20),(-1.9,16.4),(-1.5,13.6),(0,12.8),(1.5,13.6),(1.9,16.4)],FE,True,rund=1.2,ton=.1)
def flammen(z,x,y,b,h,i,s=0):
    w=lambda k:sin(i*1.57+k+s)*b*.14;z.A([(x+w(0),y+h),(x-b*.3+w(1),y+h*.62),(x-b*.6,y+h*.7+w(2)),(x-b*.9,y+h*.3),(x-b*.6,y),(x+b*.6,y),(x+b*.9,y+h*.3),(x+b*.5,y+h*.66+w(3)),(x+b*.26+w(4),y+h*.56)],["901008","d83010","ff6c18","ff9c30"],rund=b*.5,ton=.05,schatten=0);z.A([(x+w(1),y+h*.7),(x-b*.34,y+h*.42),(x-b*.5,y+h*.2),(x-b*.3,y+.3),(x+b*.3,y+.3),(x+b*.5,y+h*.2),(x+b*.24,y+h*.46)],["f8a020","ffd050","fff4b0"],rund=b*.4,schatten=0,kontur=False,ton=.1)
@wesen("campfire",26,25,4)
def feuer(z,i,an=True):
    [z.E(cos(rad(g))*9.8,3+sin(rad(g))*3,2.6,2.1,SN,rund=1.4,ton=-.05) for g in range(0,180,30)];z.L([(-7,2),(6,5.4)],2.8,BK,rund=1.2);z.L([(7,2),(-6,5.4)],2.8,BK,rund=1.2,ton=.05);an and flammen(z,0,3.6,6.8,18,i);[z.E(cos(rad(g))*9.8,3+sin(rad(g))*3,2.6,2.1,SN,rund=1.4) for g in range(180,361,30)]
variante("campfire0","campfire",an=False);ALLE["campfire0"]=(26,25,1)+ALLE["campfire0"][3:]
@wesen("flame",10,12,4)
def flamme(z,i): flammen(z,0,0,3.9,9.6,i)
@wesen("torch",10,16,1)
def fackel(z,i): z.L([(0,.4),(0,7)],[1.8,2.4],BK,rund=1);z.L([(-2,7),(2,7)],1.6,SN,rund=.6);flammen(z,0,7.2,2.7,6.4,0)
@wesen("brazier",18,20,1)
def becken(z,i): z.R(-5.4,0,10.8,2.4,SN,rund=1);z.R(-1.8,2,3.6,8,SN,rund=1.4);z.A([(-8,15.4),(8,15.4),(5.6,10),(3,8.6),(-3,8.6),(-5.6,10)],SN,rund=2.4,ton=.03);z.E(0,15.4,8,2,SN,rund=1,ton=.1);z.E(0,15.4,6,1.2,["281008","582010"],flach=1,schatten=0)
def spitzen(n,F,w=24,h=32,basis=None,art=0):
    @wesen(n,w,h,3)
    def f(z,i):
        k=w/24;B=basis or F;z.E(0,3,9.6*k,2.7,B,rund=1.2,ton=-.16);z.E(0,3,7*k,1.6,B,ton=.1 if i==0 else -.2,schatten=0,kontur=False)
        if i==0: [z.P(x*k,4.4,1,1,"ffffff",.7) for x in(-4,1,5)];return
        H=(12,h-5)[i-1]
        if art==1: flammen(z,0,2,8*k,H,i);return
        if art==2: [z.L([(x*.5,2.4),(x*.8,H*.5),(x,H-abs(x)*.8)],[3.4,3,1],F,rund=1.5,ton=.04) for x in(-5,5,-2.4,2.4,0)];[z.E(x,H-abs(x)*.5-1,2.8,2.2,F,rund=1.6,ton=.12) for x in(-5,5,0)];return
        [z.A([(x*k-b,2.6),(x*k+g,H*q),(x*k+b,2.6)],F,rund=1.6,ton=t) for x,q,b,g,t in((-6.6,.5,2.2,-1,-.06),(6.6,.55,2.2,1,-.1),(-3.4,.78,2.4,-.6,0),(3.6,.74,2.4,.6,-.05),(0,1,2.8,0,.06))]
spitzen("icespike",EI);spitzen("soulspike",["40207c","7848c0","b898f0","f0e4ff"]);spitzen("sandspike",["84501c","c08838","f0c870","fff0c0"]);spitzen("thorn",["1c1010","402420","70483c","a87c60"]);spitzen("rockspike",["28242c","504850","847c80","bcb4b0"],20,24);spitzen("flame_spike",FE,art=1);spitzen("geyser",WASS,art=2)
@wesen("bolt_spike",24,32,3)
def blitz(z,i):
    C=["f0c020","fff080","ffffff"]
    if i==0: z.E(0,3,9.6,2.7,["3840a0","6878e0","b0c0ff"],rund=1.2);z.D([(-4,3),(0,4),(4,2.6)],.6,C)
    else: z.E(0,2.6,8,2.2,C,rund=1);W=1.6 if i==1 else 3;z.L([(1,30),(-3.4,23),(2.4,18),(-2.6,11),(1,3)],[W*.7,W,W,W,W*.5],C,rund=.9,ton=.12);[z.L([(-3,23),(-8,18),(-6,14)],[1.2,1,.3],C),z.L([(2.4,18),(7.4,12),(6,7)],[1.2,1,.3],C)] if i==2 else None
# ------------------------------------------------------------ Schalter und Rätsel
@wesen("chest",18,18,2)
def truhe(z,i,F=HO,G=GO,D=None):
    z.R(-7.6,0,15.2,7.4,F,rund=2.6);[z.D([(-7.4,y),(7.4,y)],.35,F,-.45) for y in(2.5,5)]
    if i==0: z.A([(-7.8,7),(-7.8,10),(-6,12.8),(-3,14),(3,14),(6,12.8),(7.8,10),(7.8,7)],D or F,rund=3.4,ton=.04);[z.D([(-7+q,y),(7-q,y)],.35,D or F,-.42) for y,q in((9.6,0),(11.8,.8))]
    else: z.A([(-7.6,7),(-7.8,14.6),(7.8,14.6),(7.6,7)],SW,flach=.8,schatten=0);z.A([(-8,12),(-7,15),(7,15),(8,12)],D or F,rund=1.2,ton=.08);z.L([(-7.8,12),(7.8,12)],1.2,G,rund=.5);z.E(0,7.4,5.4,1.4,["806010","ffd040","fff8c0"],flach=.4,schatten=0,ton=.1)
    [z.R(x,0,1.9,7.2,G,rund=.6) for x in(-8,6.1)];i==0 and [z.A([(s*7.9,7),(s*7.9,10.1),(s*6.1,13),(s*4.4,13.6),(s*4.4,12),(s*5.9,9.8),(s*5.9,7)],G,rund=.6) for s in(-1,1)];z.R(-8.1,6.4,16.2,1.4,G,rund=.6);z.R(-8,-.1,16,1,G,rund=.4,ton=-.1)
    if i==0: z.A([(-1.8,9),(1.8,9),(1.8,5),(0,4),(-1.8,5)],G,rund=.9);z.P(-.4,7,2,3,"100810")
@wesen("vault",24,24,2)
def tresor(z,i): z.sx=1.36;z.sy=1.36;truhe(z,i,["241c4c","443884","6c60b8","a8a0e8"],GO,["6050a0","9c90d8","d0c8f8","ffffff"])
@wesen("crystal",18,28,6,rows=3)
def kristall(z,i,rows=3):
    on=i%2;F=[["2c4cb0","5c94f0","b0dcff","ffffff"],["b05c10","f0a028","ffe080","ffffff"],["6c28b0","b060f0","ecb8ff","ffffff"]][i//2];F=F if on else mix(F[:3],"20202c",.62);z.R(-7,0,14,5.4,SN,rund=1.4,ton=-.03);z.R(-5.6,5,11,1.8,SN,rund=.8,ton=.08);P=[(0,25.4),(6.4,19),(6.4,12),(0,6.4),(-6.4,12),(-6.4,19)];z.A(P,F,rund=3);z.A([(0,25.4),(-6.4,19),(-6.4,12),(0,6.4),(-1.6,16)],F,ton=.14,schatten=0,kontur=False,flach=.6);z.A([(0,25.4),(6.4,19),(6.4,12),(0,6.4),(2.4,16)],F,ton=-.14,schatten=0,kontur=False,flach=.6)
    C=["ffffff"] if on else F
    if i//2==0: z.A([(1.8,19),(-1.6,18.6),(-2.6,15.8),(-1,13),(2,12.8),(.2,14.6),(.2,17.2)],C,True,flach=1,schatten=0,kontur=False,ton=0 if on else .3)
    elif i//2==1: z.E(0,16,1.9,1.9,C,flach=1,schatten=0,kontur=False,ton=.3);[z.D([(cos(rad(g))*2.6,16+sin(rad(g))*2.6),(cos(rad(g))*3.9,16+sin(rad(g))*3.9)],.7,C,.3) for g in range(0,360,45)]
    else: z.A(st5(0,16,3.4),C,flach=1,schatten=0,kontur=False,ton=.3)
@wesen("door",32,18,3,rows=3,voll=0)
def tuer(z,i,rows,voll):
    if i==1: [z.R(-15+q*5.2,-3,2.4,22,["3c4868","7c88a8","c0cce0"],rund=1) for q in range(6)];[z.R(-17,y,34,2.4,["2c3450","5c6888","98a4c0"],rund=1) for y in(1.6,10.6)];return
    M=GO if i==0 else RO;z.R(-17,-3,34,22,HO,rund=1,flach=.5);[z.D([(x,-3),(x,19)],.6,HO,-.45) for x in range(-12,14,4)];[z.R(-17,y,34,2.6,M,rund=1) for y in(.4,12.4)];z.E(0,8,4.8,4.4,M,rund=2);z.E(0,9,1.2,1.2,SW,flach=1,schatten=0,kontur=False);z.A([(-.6,9),(.6,9),(1.1,5.6),(-1.1,5.6)],SW,flach=1,schatten=0,kontur=False)
@wesen("door_side",16,18,3,rows=3,voll=0)
def tuer_s(z,i,rows,voll):
    if i==1: z.R(-9,-3,18,22,SW,flach=1,schatten=0,kontur=False);[z.R(-7+q*3.9,-3,2,22,["3c4868","7c88a8","c0cce0"],rund=.9) for q in range(4)];[z.R(-9,y,18,2.2,["2c3450","5c6888","98a4c0"],rund=1) for y in(1.6,10.6)];return
    M=GO if i==0 else RO;z.R(-7.8,-1.6,15.6,17.4,HO,rund=1.4);[z.D([(x,0),(x,15)],.6,HO,-.45) for x in(-4,0,4)];[z.R(-7.8,y,15.6,2.4,M,rund=1) for y in(-.6,13.2)];z.E(0,7.8,3.9,3.8,M,rund=1.8);z.E(0,8.6,1.1,1.1,SW,flach=1,schatten=0,kontur=False);z.A([(-.5,8.4),(.5,8.4),(1,5.6),(-1,5.6)],SW,flach=1,schatten=0,kontur=False)
@wesen("plate",16,16,2)
def platte(z,i): z.R(-7.8,-1.6,15.6,15.4,GO,rund=1.4);z.R(-5.8,.4,11.6,11.4,["142c60","24509c","4884d8"] if i==0 else ["2878d8","60b8ff","c0ecff"],rund=1,ton=-.05,schatten=.1);z.A(stern4(0,6,4.6,1.5),["58b0f0","a0e0ff"] if i==0 else ["ffffff"],rund=.8,schatten=.2)
@wesen("button",18,16,2)
def knopf(z,i): z.R(-8.4,-.4,16.8,13.8,SN,rund=1.6,ton=-.08);z.E(0,6.2,6.6,5,SW,flach=1,schatten=0);z.E(0,7.2 if i==0 else 6.2,5.8,4.6,RO if i==0 else ["186838","38b058","a0f0a0"],rund=2.4);z.D([(-3,9.4 if i==0 else 8.4),(0,10.2 if i==0 else 9)],[.9,.5],["ffffff"])
@wesen("goal",20,28,2)
def ziel(z,i): F=ST if i==0 else GO;z.R(-6.8,0,13.6,5.4,["342c38","60545c","948488"],rund=1.4);z.A([(-5.4,5),(5.4,5),(4.8,18),(0,25.4),(-4.8,18)],F,rund=2.4);z.A([(-5.4,5),(-4.8,18),(0,25.4),(-1,17),(-1,5)],F,ton=.16,schatten=0,kontur=False,flach=.6);i and z.E(0,14,1.7,1.7,["ffffff"],flach=1,schatten=0,kontur=False)
@wesen("moonstone",20,28,2)
def mondstein(z,i): z.R(-6.8,0,13.6,5.4,["342c38","60545c","948488"],rund=1.4);z.A([(-3,5),(3,5),(2.2,10),(-2.2,10)],["1c3070","3c60b8","84b0f0"],rund=1.2);z.E(0,17.4,8,7.8,["5870b0","a0b8e8","e8f0ff","ffffff"],rund=5);i==0 and z.E(2.2,17.2,6,6.4,["101c40","243468"],rund=3,schatten=0,kontur=False);i and [z.E(x,y,r,r,["5870b0","a0b8e8","e8f0ff"],ton=-.1,schatten=0,kontur=False) for x,y,r in((-2.4,20,1.2),(3,16,1.6),(-1.4,14,1))]
@wesen("moonwall",16,26,4,voll=0)
def mondmauer(z,i,voll):
    F=["3c5098","7490d8","b8ccff","f0f6ff"] if i<2 else ["1c1048","3c2880","6c50b8","a88cf0"]
    if i%2==0: z.R(-9,13.4,18,14,F,rund=1,ton=.14);z.R(-9,-3,18,16.6,F,rund=1.4,ton=-.08);[z.D(p,.5,F,-.4) for p in([(-8,13.2),(8,13.2)],[(-8,.4),(8,.4)])]
    else: z.R(-7.8,-1.6,15.6,15.4,F,rund=1.4,ton=-.16);z.R(-5.8,.4,11.6,11.4,F,rund=1,ton=-.28,schatten=.1)
    t=.2 if i%2==0 else -.05
    if i<2: z.E(0,6.2,3.4,3.4,["d0e0ff","ffffff"] if i==0 else F,rund=1.4,ton=t)
    else: z.A([(2,9.6),(-1.6,9.4),(-3,6.2),(-1.6,3),(2,2.8),(.2,4.8),(.2,7.6)],["c0a0ff","f0e0ff"] if i==2 else F,True,rund=1,ton=t)
@wesen("prism",20,28,2)
def prisma(z,i): s=1 if i==0 else -1;z.R(-6.8,0,13.6,5.4,["342c38","60545c","948488"],rund=1.4);z.R(-2.4,5,4.8,5,GO,rund=1.2);z.L([(-s*8,8.6),(s*7.4,23)],5,["4c28a0","8c60e0","d0b8ff","ffffff"],rund=1.8);z.L([(-s*7,9.6),(s*6.6,22.2)],1.4,GO,rund=.6,schatten=0);z.D([(-s*6,11.6),(s*4,21)],.7,["ffffff"])
@wesen("lens",18,26,1)
def linse(z,i): z.R(-6,0,12,5.4,["342c38","60545c","948488"],rund=1.4);z.R(-1.7,5,3.4,5,GO,rund=1.2);z.E(0,16.4,7.6,7.6,GO,rund=2);z.E(0,16.4,5.6,5.6,["e8b040","fff0a0","ffffff"],rund=3,ton=.1);z.P(-2.8,18.8,2,2,"ffffff")
@wesen("post",18,28,1)
def pfosten(z,i): z.R(-6.8,0,13.6,3.6,SN,rund=1.2);z.R(-1.8,3.4,3.6,12,SN,rund=1.5);t=np.linspace(0,2*pi,30);z.L([(cos(q)*4.8,20+sin(q)*4.6) for q in t],3.4,GO,rund=1.6)
@wesen("peg",18,20,1)
def pflock(z,i): z.L([(0,.6),(0,13)],[10,10],HO,rund=4.6);[z.D([(x,1),(x,12)],.5,HO,-.4) for x in(-3,0,3)];z.L([(-5.2,9),(5.2,9)],1.8,SN,rund=.7);z.E(0,14.4,5.4,2.6,HO,rund=1,ton=.16);z.E(0,14.4,2.8,1.3,HO,ton=-.1,schatten=0,kontur=False)
@wesen("target",22,26,1)
def scheibe(z,i): z.L([(-3,.4),(0,8)],2.2,BK);z.L([(3,.4),(0,8)],2.2,BK);[z.E(0,14.4,r,r,F,rund=1.2,schatten=.15) for r,F in((9,RO),(6.9,["d8d0c8","ffffff"]),(4.7,RO),(2.4,["d8d0c8","ffffff"]))];z.E(0,14.4,1,1,RO,schatten=0)
@wesen("mini_shield",18,22,1)
def steinschild(z,i): F=["2c3440","4c5866","78868f","aab8bc","dce6e4"];z.A([(-7.6,8),(-7,15),(0,18),(7,15),(7.6,8),(4.6,2),(0,0),(-4.6,2)],F,True,rund=4);z.E(0,9.6,3,3,GO,rund=1.8);z.D([(-5,13),(-2,12)],.5,F,-.4);[z.E(x,y,2.2,1.5,LAUB,rund=1) for x,y in((-4.4,15),(4.6,4),(5,13.6))]
@wesen("mirror",26,42,1)
def spiegel(z,i): z.R(-7,0,14,4,GO,rund=1.2);z.E(0,22,11.4,17,GO,rund=2.6);z.E(0,22,8.8,14.2,["4878c0","90c4f4","d8f0ff","ffffff"],rund=5);[z.L([(x-3,y-4),(x+3,y+4)],w,["ffffff"],flach=1,schatten=0,kontur=False) for x,y,w in((-2,26,1.6),(1.6,24,.8))];z.E(0,38.4,2,1.8,RO,rund=1.2)
@wesen("portal",28,38,3)
def portal(z,i): z.E(0,2.6,12.6,2.8,SN,rund=1.4);z.E(0,19,12,16,GO,rund=2.4);z.E(0,19,9.4,13.2,["1c3088","3c68d8","80b8ff","e0f4ff"],rund=5);[z.L([(x-5,19+y-4),(x,19+y),(x+5,19+y+4)],[.4,1.6,.4],["a0d8ff","ffffff"],flach=.8,schatten=0,kontur=False) for x,y in(((-2,(i*3)%9-6)),(2,(i*3+4)%9-3))];z.A(stern4(0,35,2.6,1),["58c0ff","ffffff"],rund=.8)
@wesen("sterntor",52,62,3)
def sterntor(z,i):
    z.E(0,3,23,3.4,SN,rund=1.6);z.R(-20,4.6,40,3,SN,rund=1.2,ton=.05)
    z.E(0,27,15.6,20.6,["141048","2c2c90","5868e0","b0c0ff"],rund=6)
    [z.P(x,y,3 if j%3==0 else 2,3 if j%3==0 else 2,c) for j,(x,y,c) in enumerate(((-8,30,"ffffff"),(5,36,"fff0a0"),(9,22,"ffffff"),(-4,18,"c0d0ff"),(2,28,"ffffff"),(-10,40,"c0d0ff"),(7,12,"fff0a0"),(-6,10,"ffffff"),(0,43,"ffffff"))) if (j+i)%3]
    for sg in(-1,1):
        z.R(sg*17-3.4,7,6.8,25,SN,rund=1.8);z.R(sg*17-4.6,7,9.2,3.4,SN,rund=1.2,ton=.05);z.R(sg*17-4.6,30,9.2,3,SN,rund=1.2,ton=.06);z.E(sg*17,20,1.7,2.4,GO,rund=1)
    z.L([(17*cos(pi*q/12),33+16*sin(pi*q/12)) for q in range(13)],[6.4]*13,SN,rund=1.8);z.L([(17*cos(pi*q/12),33+16*sin(pi*q/12)) for q in range(13)],[1.4]*13,GO,rund=.7,schatten=0)
    z.A(st5(0,51.5,7.6+(.5 if i==1 else 0)),GO,rund=1.8);z.A(st5(0,51.5,3.8),["ffe070","fff8d0","ffffff"],rund=.8,schatten=0)
@wesen("hebel",20,26,4)
def hebel(z,i):
    z.R(-8,0,16,6,SN,rund=1.4);z.R(-6,5,12,3,SN,rund=1,ton=.08);w=(-.72,.72,-.3,.3)[i];z.L([(0,7),(sin(w)*13,7+cos(w)*13)],[2.6,2.2],BK,rund=1);z.E(sin(w)*14,7+cos(w)*14,2.7,2.7,["7c1420","c83038","ff8068","ffd8c0"],rund=1.6);z.E(0,7,2.6,2,GO,rund=1)
@wesen("bluete",28,30,2)
def bluete(z,i):
    z.L([(-1,0),(-2,5),(0,11)],[2.6,2.2,2],["143c1c","2c7434","68b848"],rund=1)
    for sg in(-1,1): z.A([(0,1),(sg*7,5),(sg*11,3),(sg*6,.4)],["143c1c","2c7434","68b848","b0e070"],rund=1.4)
    if i==0: z.E(0,15,5,6.6,["2c4c8c","5088d0","98d0ff","e8f8ff"],rund=2.6);[z.D([(x,10),(x*.4,20)],.5,["2c4c8c","5088d0"],-.3) for x in(-2.4,0,2.4)]
    else:
        for q in range(7): a=q*2*pi/7;z.E(cos(a)*7.4,16+sin(a)*6.2,4,3.4,["a04c10","e89028","ffd060","fff6c0"],rund=2)
        z.E(0,16,4,3.6,["c8e070","f0ffb0","ffffff"],rund=1.6)
@wesen("fahne",30,40,4)
def fahne(z,i):
    z.R(-6,0,12,4,SN,rund=1.4);z.L([(0,3),(0,34)],[2,1.6],BK,rund=1);z.E(0,35,2,2,GO,rund=1)
    P={0:[(1,33),(13,31),(11,28),(13,25),(1,25)],2:[(-1,33),(-13,31),(-11,28),(-13,25),(-1,25)],1:[(-3.6,31),(3.6,31),(3,17),(0,20),(-3,17)],3:[(-3,33),(3,33),(4.4,38),(0,36),(-4.4,38)]}[i];z.A(P,["1c4c7c","3c88c8","90d0f8","e8faff"],rund=1.8)
@wesen("seelenspiegel",26,40,2)
def seelenspiegel(z,i):
    z.R(-9,0,18,4,SN,rund=1.4);z.E(0,20,9.6,15,GO,rund=2);z.E(0,20,7.4,12.6,["28184c","5038a0","a080e8","f0e0ff"] if i else ["48607c","90b8d8","d8f0ff","ffffff"],rund=4,schatten=0);z.L([(-3,26),(1,30)],[.9,.6],["ffffff"]*2,schatten=0);z.E(0,35.5,2.6,2.2,["6c2c90","b060e0","f0c0ff"],rund=1)
@wesen("pendel",18,30,1)
def pendel(z,i): z.L([(0,28),(0,9)],[1.4,1.4],GO,rund=.7);z.E(0,28,2.4,1.6,GO,rund=1);z.E(0,7,6.6,6.6,GO,rund=2.6);z.E(0,7,3.4,3.4,["2c60a0","70b8f0","e0f8ff"],rund=1.4)
@wesen("gussform",34,22,3)
def gussform(z,i):
    z.R(-14,0,28,9,SN,rund=1.8);z.R(-12,8,24,5,SN,rund=1.2,ton=.08);F=(["14141c","24242e"],["d85010","ff9828","ffe070","ffffff"],["5c5038","a89058","e8d898","fffbe0"])[i]
    z.E(-6,10.5,3.4,1.9,F,rund=.8,schatten=0);z.R(-3.4,9.7,11,1.7,F,rund=.5,schatten=0);z.R(5,8.7,1.7,1.6,F,rund=.4,schatten=0)
@wesen("glass",20,28,1)
def sanduhr(z,i): [z.R(-8.4,y,16.8,3.4,GO,rund=1.3) for y in(0,21.6)];[z.L([(x,3),(x,22)],1.8,GO,rund=.8) for x in(-7,7)];z.A([(-5.4,21.4),(5.4,21.4),(5,17),(.9,12.6),(5,8),(5.4,3.4),(-5.4,3.4),(-5,8),(-.9,12.6),(-5,17)],["80b8d8","d8f0fc","ffffff"],rund=2.6);z.A([(-4,18),(4,18),(.5,13.4),(-.5,13.4)],GO,rund=1.2,schatten=.1);z.A([(-4.4,3.8),(4.4,3.8),(0,8.6)],GO,rund=1.2,schatten=.1)
@wesen("kaefig",32,37,2)
def kaefig(z,i): S=["202840","48547c","8894b8","c8d4ec"];z.R(-15,30,30,4,S,rund=1.6);z.R(-15,0,30,3,S,rund=1.2);[z.R(x-1.2,2,2.4,29,S,rund=1.1) for x in((-13.6,-8.2,-2.8,2.8,8.2,13.6) if i==0 else(-13.6,13.6))];i and z.A([(7,2),(12,4),(12,29),(7,31)],S,rund=1.2,ton=-.1)
@wesen("leiter",22,29,1)
def leiter(z,i): [z.R(-7,y,14,2.4,HO,rund=1,ton=.05) for y in(3,8.6,14.2,19.8)];[z.R(x-1.6,0,3.2,26,HO,rund=1.3) for x in(-7.4,7.4)]
@wesen("veil",18,28,3,voll=0)
def schleier(z,i,voll):
    F=["1c0c40","3c1c78","6c40b8","a880f0","e0d0ff"];z.R(-10,-3,20,24,F,rund=1,ton=-.15);[z.A([(x-2,20),(x,25+sin(x+i*2)*1.4),(x+2,20)],F,ton=.05,rund=.9) for x in(-7,-3.5,0,3.5,7)]
    for k in range(-1,5): [z.L([(x,k*6+sin(x*.35+i*2.1+k)*2+q) for x in np.linspace(-10,10,8)],[w]*8,F,rund=1.2,ton=t,schatten=.2,kontur=False) for q,w,t in((0,2.6,.12),(2.6,1,.3))]
    [z.P(x,(y+i*4)%22,1,1,"f0e0ff") for x,y in((-6,3),(4,9),(-1,15),(7,18))]
@wesen("dig",18,14,2)
def grabstelle(z,i): E=R5("4c2c14","84542c","b8845c");z.E(0,5.4,7.8,4.8,E,rund=2);(z.L([(-4,2.6),(4,8.2)],2,RO,rund=.7),z.L([(-4,8.2),(4,2.6)],2,RO,rund=.7)) if i==0 else z.E(0,5.2,5.4,3,SW,flach=1,schatten=0)
@wesen("fishspot",18,14,2)
def fischstelle(z,i): r=(5,7.6)[i];z.L([(cos(q)*r,5.4+sin(q)*r*.42) for q in np.linspace(0,2*pi,24)],.8,["c0e8ff","ffffff"],kontur=False,schatten=0);z.E(0,5.2,3.4,1.5,["143868","2c5c98"],rund=.8,schatten=0,kontur=False);z.A([(-2.6,5.2),(-5,6.6),(-5,3.8)],["143868","2c5c98"],schatten=0,kontur=False);z.P(1.6,5.8,1,1,"c0e8ff")
@wesen("spark",16,16,3)
def funken(z,i): (z.A(stern4(0,6,(4.4,7.4)[i],(1.5,1.3)[i]),["ffe080","ffffff"],flach=.7,kontur=False),i and z.A(stern4(0,6,4.6,1,45),["ffe080","ffffff"],flach=.7,kontur=False)) if i<2 else [z.L([(cos(rad(g))*4.4,6+sin(rad(g))*4.4),(cos(rad(g))*7,6+sin(rad(g))*7)],[1,.4],["ffe080","ffffff"],flach=.7,kontur=False) for g in range(0,360,45)]
@wesen("poof",24,24,4)
def poof(z,i): W=["9890b8","ccc8e0","f4f0ff","ffffff"];[z.E(cos(rad(k*60+i*17))*r,10+sin(rad(k*60+i*17))*r,q,q,W,rund=q*.7,schatten=.2) for r,q in(((2.6,4.4),(6,3.6),(8.4,2),(9.4,1))[i],) for k in range(6)]
@wesen("boom",48,48,4)
def bumm(z,i):
    R=Rn("bo%d"%i);F=["c03010","f87820","ffc848","fff4b0","ffffff"] if i<2 else ["383040","645c70","9890a0","c8c0cc"];r,q,n=((4,6,8),(8,9,12),(11,7,12),(14,4.4,9))[i]
    for k in range(n): g=k*360/n+R.uniform(-9,9);z.E(cos(rad(g))*r,22+sin(rad(g))*r,q*R.uniform(.8,1.1),q*R.uniform(.8,1),F,rund=q*.6,schatten=.2)
    if i<2: z.E(0,22,r,r,["ffe070","ffffff"],rund=4,schatten=0,kontur=False);[z.L([(cos(rad(g))*(r+q),22+sin(rad(g))*(r+q)),(cos(rad(g))*(r+q+4),22+sin(rad(g))*(r+q+4))],[1.6,.4],["ffb030","ffffff"]) for g in range(15,360,45)]
    if i==2: [z.E(R.uniform(-9,9),22+R.uniform(-9,9),2.4,2.2,["d04818","ff9838"],rund=1.2) for _ in range(5)]
@wesen("hearts",9,8,3)
def herzen(z,i):
    z.oy=-.8
    P=[(0,-.9),(-3.6,2.4),(-3.7,4.4),(-2,5.4),(0,4.2),(2,5.4),(3.7,4.4),(3.6,2.4)];D=["180c20","342038","50384c"];z.A(P,D if i<2 else RO,True,rund=1.8);i==1 and z.A([(0,-.9),(-3.6,2.4),(-3.7,4.4),(-2,5.4),(0,4.2)],RO,rund=1.6);i and z.P(-2.5,4.2,2,1,"ffffff");i and z.P(-2.9,3.6,1,1,"ffffff")
# ------------------------------------------------------------ Möbel und Kleinkram
def bett_(n,D):
    @wesen(n,30,43,1)
    def f(z,i):
        z.sx=.93;z.sy=.86;z.R(-14,0,28,42,HO,rund=1.6);z.R(-12.4,2.4,24.8,34,["a8a0b0","dcd8e4","ffffff"],rund=2);z.A([(-14.6,36),(14.6,36),(14.6,43),(12,45.6),(0,46.6),(-12,45.6),(-14.6,43)],HO,rund=1.6,ton=.06);z.A([(-11.4,38),(11.4,38),(11.4,42),(0,44),(-11.4,42)],HO,rund=1,ton=-.14,schatten=.2);z.A(st5(0,40.8,1.9),GO,rund=.6)
        z.A([(-9.8,28.6),(-10.4,32),(-9.6,35),(0,35.8),(9.6,35),(10.4,32),(9.8,28.6),(0,27.6)],["9c98b8","d8d4e8","f8f8ff","ffffff"],True,rund=3);z.D([(-4,31.6),(0,30.6),(3.4,31.4)],[.3,.5,.3],["9c98b8"]);z.A([(-13,1.8),(13,1.8),(13.4,24),(9,25.4),(0,24.6),(-9,25.4),(-13.4,24)],D,rund=3.4);z.A([(-13.4,22),(0,21.4),(13.4,22),(13.4,26),(0,25.4),(-13.4,26)],["9c98b8","d8d4e8","ffffff"],rund=1.4)
        [z.A(st5(x,y,2.5),GO,rund=.8,schatten=.3) for x in(-8.6,0,8.6) for y in(6,14.6)];[z.D(p,[.3,.6,.3][:len(p)],D,-.4) for p in([(-11,18.6),(-7,19.4),(-3,18.4)],[(3,10.6),(7,9.8),(11.4,10.8)])];z.R(-14.6,-.2,29.2,2.6,HO,rund=1,ton=.05)
bett_("bett",["142450","24407c","3c64b0","6c98dc","a8ccf8"]);bett_("bett2",["581428","8c2840","c84c5c","f08890","ffc8c8"]);bett_("bett3",["0c3c30","1c6040","3c8c58","78bc80","b8e8b0"])
@wesen("stove",36,45,2)
def kamin(z,i):
    S=["2c2c3c","4c5064","747a90","a0a8bc","d0d6e4"];R=Rn("ka");z.R(-7,18,14,24,S,rund=2,ton=-.15);steine(z,-7,20,14,22,S,R,3.4,4.8,-.03);steine(z,-15.4,0,30.8,20,S,R,3.4,5.2);z.R(-16.6,18,33.2,3,HO,rund=1.3);z.A([(-8.4,.6),(-8.4,10),(-6,14),(0,15.4),(6,14),(8.4,10),(8.4,.6)],SW,True,flach=1,schatten=0);z.L([(-5.6,1.6),(4.4,3)],2.2,BK,rund=.9);z.L([(5.6,1.6),(-4.4,3)],2.2,BK,rund=.9);flammen(z,0,2,4.8,11,i*2);z.L([(-12.4,21),(-12.4,24)],[1.4,1.2],["d8d0b8","fff8e4"]);z.E(-12.4,25.4,.8,1.3,FE,schatten=0);z.E(12,22.6,1.8,2,["8c3c28","c86840","f0a070"],rund=1.4);z.E(11.4,26.6,1.7,1.5,["c02850","ff70a0"],rund=.8)
def regal_(n,gl):
    @wesen(n,36,41,1)
    def f(z,i):
        R=Rn(n);z.R(-16.4,0,32.8,38,HO,rund=1.6);[z.R(-14.4,y,28.8,9.6,BK,rund=1,ton=-.25) for y in(2,13.6,25.2)]
        for y in(2,13.6,25.2):
            x=-13.8
            while x<12:
                if gl: F=[["80a8c0","d0e8f4","ffffff"],["b05840","e89070","ffd0b0"],RO,LAUB,GO][int(R.integers(5))];z.E(x+2.4,y+3,2.3,2.9,F,rund=1.6);z.R(x+1.4,y+5.4,2,1.8,F,rund=.6);x+=5.4
                else: F=[RO,["142c5c","24508c","4080c0","88b8e8"],["0c3c30","1c6040","3c8c58","78bc80"],GO,["2c1854","502c84","7c4cb4","ac7cdc"],["d0c0a0","f0e8d0"]][int(R.integers(6))];w=R.uniform(2,3.2);h=R.uniform(6,8.6);z.R(x,y,w,h,F,rund=.7,schatten=.15);z.D([(x+.5,y+h*.75),(x+w-.5,y+h*.75)],.5,["ffe8a0"]);x+=w+.15+(R.random()<.12)*2
        z.R(-17,36.4,34,2.6,HO,rund=1,ton=.08)
regal_("regal",False);regal_("regal2",True)
@wesen("lagerkiste",32,30,2)
def lagerkiste(z,i):
    bretter(z,-13,0,26,12,HO,3,-.04)
    if i==0: z.A([(-13.6,11),(13.6,11),(13,17),(9,20),(-9,20),(-13,17)],HO,rund=3,ton=.08);z.D([(-12,14.6),(12,14.6)],.5,HO,-.4);z.R(-14,10.4,28,2.2,["2c3448","5c6c88","94a4bc","d0d8e8"],rund=1)
    else: z.A([(-13.6,13),(13.6,13),(13,25),(9,27.4),(-9,27.4),(-13,25)],HO,rund=3,ton=-.12);z.R(-12,10.6,24,4.4,BK,rund=1,ton=-.3);[z.E(x,13,3.6,2.4,F,rund=1.4) for x,F in((-7,["142c5c","24508c","4080c0","88b8e8"]),(0,["94601c","cc9430","f0c850","fff0a0"]),(7,RO))];z.R(-14,9.4,28,2.2,["2c3448","5c6c88","94a4bc","d0d8e8"],rund=1)
    [z.R(x-1.5,0,3,11 if i else 18,["2c3448","5c6c88","94a4bc","d0d8e8"],rund=1) for x in(-9.4,9.4)];z.R(-2.4,6.4,4.8,5.6,GO,rund=1.2);z.E(0,8.6,.9,1.2,SW,flach=1,schatten=0)
@wesen("andenken_regal",50,44,1)
def andenken_regal(z,i):
    z.R(-23,0,46,39,HO,rund=1.8);[z.R(-20.8,y,41.6,15.6,BK,rund=1,ton=-.22) for y in(3,21)];z.R(-23.6,37.4,47.2,3,HO,rund=1.2,ton=.1);z.R(-23,18,46,3,HO,rund=1,ton=.06);z.R(-23.6,-.2,47.2,3,HO,rund=1.1,ton=.02);z.A(st5(0,40.6,2.6),GO,rund=.8)
@wesen("andenken",13,17,7)
def andenken(z,i):
    TOPF=["5c2414","a04c28","d07c48","f0b080"];GL=["6890b0","b0d8ec","e8f8ff","ffffff"]
    topf=lambda:(z.A([(-2.6,0),(2.6,0),(3.6,4.4),(-3.6,4.4)],TOPF,rund=1.2),z.R(-4,3.8,8,1.8,TOPF,rund=.8,ton=.08))
    if i==0: z.A([(-2.2,0),(2.2,0),(2.8,3),(1.6,6),(-1.6,6),(-2.8,3)],GL,rund=1.4);[(z.L([(0,5),(x,y)],.9,LAUB),z.E(x,y+.6,1.9,1.8,F,rund=1),z.P(x-.3,y+.3,1,1,"fff0a0")) for x,y,F in((-3,9,["8c1848","e04070","ffb0c0"]),(3,9.4,["4c3ca0","8c78e0","d0c8ff"]),(0,11.6,["c89020","f8d850","fffbc0"]))]
    elif i==1: z.R(-3.8,0,7.6,2.8,HO,rund=1);z.E(0,7,4.7,4.7,["5888b8","a8d8f4","e8faff","ffffff"],rund=2.6);z.E(0,4.4,3.2,1.2,["e8f4ff","ffffff"],rund=.6,schatten=0,kontur=False);z.A([(-1.6,5),(1.6,5),(0,9.4)],["0c3c30","2c7c54","78c890"],rund=.8);[z.P(x,y,1,1,"ffffff") for x,y in((-2.6,8),(2.4,9.4),(2.6,6.6),(-1,10.4))]
    elif i==2: z.R(-4,0,8,1.8,SA,rund=.8);[z.L([(0,1),(x*.6,5),(x,h)],[2,1.6,1.2],["8c1848","e04070","ff90a0","ffe0e0"],rund=.8) for x,h in((-4,9),(4,10),(0,12.4))]
    elif i==3: z.R(-3.8,0,7.6,2,["2c3448","5c6c88","94a4bc","d0d8e8"],rund=.8);z.R(-3,2,6,7,["a03808","f88020","ffd860","fffbd0"],rund=1.8,schatten=0);[z.R(x,1.6,1.1,8,["2c3448","5c6c88","94a4bc","d0d8e8"],rund=.5) for x in(-3.9,2.8)];z.A([(-4.4,9),(4.4,9),(1.6,12.4),(-1.6,12.4)],["2c3448","5c6c88","94a4bc","d0d8e8"],rund=1);z.E(0,13,1.3,1,["2c3448","5c6c88","94a4bc","d0d8e8"],rund=.6)
    elif i==4: topf();z.R(-2,5,4,7,["1c5430","388c4c","80cc78","c8f0a8"],rund=1.9);z.L([(2,7),(4.2,7.4),(4.2,9.6)],1.6,["1c5430","388c4c","80cc78"],rund=.8);z.A([(-2.8,10.8),(2.8,10.8),(1.8,13.4),(-1.8,13.4)],RO,rund=1);z.E(0,14,1.1,1,["ffffff"],rund=.6)
    elif i==5: z.R(-2.8,0,5.6,1.8,HO,rund=.8);z.L([(0,1),(0,8)],1.3,HO,rund=.6);[z.A([(0,9),(cos(rad(g))*5.4,9+sin(rad(g))*5.4),(cos(rad(g+48))*4.2,9+sin(rad(g+48))*4.2)],F,rund=1) for g,F in((20,RO),(110,["1c4c7c","3c88c8","90d0f8"]),(200,["c89020","f8d850","fffbc0"]),(290,["1c6040","3c8c58","98dca0"]))];z.E(0,9,1,1,GO,rund=.6)
    else: topf();V=["1c5490","38a0d8","80e4f8","e0ffff"];pilz_(z,-.8,5,4.6,8.4,V);pilz_(z,3,4.8,2,4,V)
@wesen("tisch_leer",44,31,1)
def tisch_leer(z,i): [z.R(x-1.8,0,3.6,14,BK,rund=1.3) for x in(-17,17)];bretter(z,-20.6,12.6,41.2,4,HO,1,-.1);bretter(z,-20.6,16,41.2,11.6,HO,4,.1)
@wesen("tisch",44,31,1)
def tisch(z,i): [z.R(x-1.8,0,3.6,14,BK,rund=1.3) for x in(-17,17)];bretter(z,-20.6,12.6,41.2,4,HO,1,-.1);bretter(z,-20.6,16,41.2,11.6,HO,4,.1);z.E(-8,22.6,5,2.7,["b8a888","f0e8d0","ffffff"],rund=1);z.E(-8,23.4,3,1.7,["a06028","dca050","ffe0a0"],rund=1.2);z.E(4,22.6,1.7,1.3,SN);z.L([(4,22),(4,25.4)],3.2,["8c3c28","c86840","f0a070"],rund=1.5);z.L([(10,20),(15,24)],[1,.6],ST);z.E(12.6,20.4,1.7,1.5,RO,rund=1)
@wesen("stuhl",18,23,1)
def stuhl(z,i): [z.R(x-1.2,0,2.4,8,BK,rund=1) for x in(-5.4,5.4)];[z.R(x-1.3,7,2.6,13,HO,rund=1) for x in(-5.6,5.6)];[z.R(-5.6,y,11.2,2.6,HO,rund=1,ton=.03) for y in(12.4,16.6)];z.R(-7,6.4,14,4,HO,rund=1.4,ton=.12);z.R(-5.4,8.4,10.8,2.2,RO,rund=.9)
@wesen("topf",18,21,1)
def topf(z,i): F=["2c4860","4c7894","84b0c4","c8e4ec"];z.A([(-4.4,.4),(-7.4,5),(-7,10.4),(-4,14),(4,14),(7,10.4),(7.4,5),(4.4,.4)],F,True,rund=4.6);z.L([(-4.6,15.4),(4.6,15.4)],2.6,F,rund=1.1,ton=.08);z.D([(-6.8,9),(-3.4,7.4),(0,9),(3.4,7.4),(6.8,9)],.8,["ffffff"]);z.E(0,16,3.2,.8,SW,flach=1,schatten=0,kontur=False)
@wesen("wiege",28,25,1)
def wiege(z,i): z.L([(-11,2.4),(-6,.6),(6,.6),(11,2.4)],2.2,BK,rund=1);bretter(z,-12,4,24,10,HO,3);z.A([(-12.4,13),(-12.4,20),(-9,21.4),(-7.4,13)],HO,rund=1.4,ton=.08);z.R(-8.4,12.6,19.6,6,["6890c8","a8ccf0","e8f4ff"],rund=2);z.E(-5.4,17,3.4,2.4,["d8d0dc","ffffff"],rund=1.4);z.E(-4.4,17.6,2.3,2.1,["d89878","f8ccac"],rund=1.3);z.P(-4.6,18,1,1,"402028");z.P(-3.4,18,1,1,"402028");z.A([(9.6,13),(12.4,13),(12.4,17),(10,18)],HO,rund=1.2)
@wesen("webstuhl",32,39,1)
def webstuhl(z,i): [z.R(x-1.7,0,3.4,35,HO,rund=1.4) for x in(-13,13)];[z.R(-15,y,30,3,HO,rund=1.2,ton=.05) for y in(31.6,3)];[z.L([(x,31.6),(x,18)],.7,["d8d0c0","ffffff"],schatten=.1) for x in np.arange(-10,11,2)];z.R(-11,6,22,13.4,RO,rund=2);[z.D([(-11,y),(11,y)],1,GO) for y in(9,16)];[z.A([(x,10.6),(x+1.8,12.6),(x,14.6),(x-1.8,12.6)],["fff0c0","ffffff"],rund=.6) for x in(-6.6,0,6.6)];z.R(-12.4,18.4,24.8,2,HO,rund=.8,ton=.12)
def teppich_(n,F):
    @wesen(n,64,34,1)
    def f(z,i): [z.D([(s*29,y),(s*31.4,y)],.7,["f0e0c0","ffffff"]) for s in(-1,1) for y in np.arange(1.4,31,2.4)];z.R(-29.4,.2,58.8,30.4,F,rund=1.6,ton=-.05);z.R(-26.6,2.8,53.2,25.2,GO,rund=.8,schatten=.1);z.R(-25.2,4.2,50.4,22.4,F,rund=1,ton=.03,schatten=.1);[z.A([(x,9.6),(x+3.6,15.4),(x,21.2),(x-3.6,15.4)],["e0b050","fff0b0"],rund=1.2,schatten=.15) or z.A([(x,12.6),(x+1.7,15.4),(x,18.2),(x-1.7,15.4)],F,rund=.7,schatten=.1) for x in(-18,-9,0,9,18)];[z.E(x,y,1.2,1.2,GO,rund=.6,schatten=.1) for x in(-22.6,-13.5,-4.5,4.5,13.5,22.6) for y in(6.6,24.2)]
teppich_("teppich",["581428","8c2840","c04858","e88088"]);teppich_("teppich2",["142c5c","24508c","3c78b4","78b0dc"])
@wesen("wreath",28,29,1)
def kranz(z,i): [z.E(cos(rad(g))*9.4,13+sin(rad(g))*9.4,3.6,3.2,LAUB,g=g+90,rund=1.6,ton=.05 if k%2 else -.06,schatten=.3) for k,g in enumerate(range(0,360,24))];[z.E(cos(rad(g))*9.4,13+sin(rad(g))*9.4,1.7,1.7,F,rund=1,schatten=.3) for g,F in((20,RO),(80,["d8d0e8","ffffff"]),(140,GO),(200,RO),(320,["d8d0e8","ffffff"]))];z.A([(0,5),(-5,8),(-5,2.4)],RO,rund=1.2);z.A([(0,5),(5,8),(5,2.4)],RO,rund=1.2);z.E(0,5,1.5,1.5,RO,rund=.9)
@wesen("feather",16,17,1)
def feder(z,i): P=lambda q:[(x*cos(-.7)-y*sin(-.7),7+x*sin(-.7)+y*cos(-.7)) for x,y in q];z.A(P([(0,-5),(-2.2,-2),(-2.2,3),(0,8),(2.2,3),(2,-2)]),GO,True,rund=1.3,ton=.1);z.L(P([(0,-8),(0,6)]),[.8,.4],["a86810"])
@wesen("note_p",16,15,1)
def zettel(z,i): z.A([(-6,2),(5,.6),(6.4,10),(-4.6,11.6)],["b8a070","ecdcb0","fffbe0"],rund=1,ton=.08);[z.D([(-3.8,y),(3.6,y-.7)],.6,["70584c"]) for y in(9.4,7.2,5)]
@wesen("thread",20,13,1)
def faden(z,i): z.L([(-8,3),(-4,8),(-1,3),(2.4,8.6),(5,4),(8,7.4)],1.1,["b01830","ff4860","ffb0b8"],rund=.5)
@wesen("track",16,14,1)
def spur(z,i): [(z.E(x,y,1.5,2,SW,g=-20,rund=.7,kontur=False,schatten=0),z.E(x+.6,y-2.6,1,1,SW,rund=.5,kontur=False,schatten=0)) for x,y in((-4.4,4.4),(0,8),(3.4,3.6),(5.4,9))]
@wesen("vshard",14,20,1)
def vscherbe(z,i): F=["2c1060","6830b8","b078f0","f0d8ff"];z.A([(-4,2),(-4.6,11),(0,17),(4.6,11),(4,2),(0,.4)],F,rund=2);z.A([(-4,2),(-4.6,11),(0,17),(-.6,9)],F,ton=.18,schatten=0,kontur=False,flach=.6)
def bild_(n,k):
    @wesen(n,46,37,1)
    def f(z,i):
        P=["a8784c","dcb078","f0d0a0","fff0d0"];z.R(-21.6,0,43.2,34,HO,rund=1.8);z.R(-19.4,2.2,38.8,29.6,P,rund=1.6,flach=.3,ton=.05,schatten=.2);D=["50282c","804038"];BL=["1c3c5c","3c6c94"];RT=["8c2c28","c85040"];Y=["d08820","f8c840"];o=dict(schatten=0,kontur=False,flach=.6);Fi=lambda x,F:(z.A([(x-3.6,8),(x+3.6,8),(x+2,16),(x-2,16)],F,**o),z.E(x,18.4,2.2,2.2,F,**o));z.D([(-17,7.4),(17,7.4)],.8,D)
        if k==1: z.L([(0,8),(0,18)],1.4,D,**o);z.A(st5(0,19,4.4),Y,**o);[z.A(st5(cos(rad(g))*13,14+sin(rad(g))*12,2.2),F,**o) for g,F in zip((0,30,60,120,150,180),(RT,Y,BL,RT,Y,BL))]
        if k==2: Fi(-8,BL);Fi(8,RT);z.D([(-5,13),(5,13)],.8,RT);[z.D([(-8+cos(rad(g))*3.4,20+sin(rad(g))*3.4),(-8+cos(rad(g))*6,20+sin(rad(g))*6)],.7,Y) for g in(30,60,90,120,150)]
        if k==3: Fi(-11,BL);z.A([(-1,14),(2,23),(9,26),(16,22),(17,13),(12,8.4),(4,8.4)],["1c1030","382058"],True,**o);[z.E(x,18,1.3,1.6,["e02840"],**o) for x in(6,11)];z.D([(-8,13),(-1,15)],.8,RT)
        if k==4: Fi(-7,BL);Fi(7,RT);z.A(st5(0,24,3.6),Y,**o);z.D([(-4.6,14),(0,17),(4.6,14)],1,RT)
for k in(1,2,3,4): bild_("mural%d"%k,k)
# ------------------------------------------------------------ Geschosse, Klingen, Schilde
@wesen("proj",16,16,20)      # 20 Bilder: shot.gd teilt das Blatt durch 20
def geschoss(z,i):
    y=6;LI_=["4830b0","a068f0","f0b8ff","ffffff"];pf=lambda sp:(z.L([(-6.6,y),(4,y)],1.4,HO,rund=.6),z.A([(3.4,y-2.4),(7.4,y),(3.4,y+2.4)],sp,rund=1),[z.A([(-7.4,y+s*2.6),(-4.4,y+s*2.4),(-3.4,y),(-6.4,y)],RO,rund=.7) for s in(-1,1)]);strahl=lambda F:(z.L([(-9,y),(9,y)],5,F,rund=2.4,kontur=False),z.L([(-9,y),(9,y)],2,["ffffff"],flach=1,schatten=0,kontur=False));kug=lambda r,F:(z.E(0,y,r,r,F,rund=r*.7),z.P(-r*.5,y+r*.6,2,2,"ffffff"))
    if i==0: pf(ST)
    if i in(1,5): strahl(["3c9ce0","88d8ff","e0f8ff"])
    if i==2: kug(4.8,LI_)
    if i==3: z.E(0,y-.6,4.6,4.4,BR_,rund=3);z.L([(0,y+3.4),(1,y+6.6)],1.6,LAUB);z.D([(-2.4,y+.6),(2.4,y)],.6,BR_,-.4)
    if i==4: kug(6,FE)
    if i==6: kug(6.4,EI)
    if i==7: kug(4.6,EI)
    if i==8: kug(4.6,FE);z.D([(-3,y-1),(0,y+1),(3,y-1)],.7,["701008"])
    if i==9: z.A([(-4.4,y-2),(-4,y+3),(0,y+4.8),(4.2,y+2.6),(4.4,y-2.4),(0,y-4.6)],SA,rund=2.6)
    if i==10: z.L([(-6,y+6),(6,y-6)],3.4,KN,rund=1.6);[z.E(x,q,1.7,1.7,KN,rund=1.1) for x,q in((-6,y+4.6),(-4.8,y+6),(6,y-4.6),(4.8,y-6))]
    if i==11: t=np.linspace(0,4*pi,30);z.L([(cos(q)*(1+q*.48),y+sin(q)*(1+q*.42)) for q in t],1.6,["48a898","a0ecd8","ffffff"],rund=.7)
    if i==12: z.A(stern4(0,y,7.2,4),["100820","301850","6c3ca0"],rund=2);z.E(0,y,3.6,3.6,["801058","f048b0","ffc0e8"],rund=2)
    if i==13: z.A([(-7,y),(-3,y+4.4),(2,y+4.6),(5.6,y+1.4),(5,y-3),(1,y-4.8),(-3,y-3.4)],["584c90","9c90d8","e0d8ff","ffffff"],True,rund=3) if 0 else z.A([(7.4,y+.6),(3,y+2),(1,y+5),(-3,y+5),(-6.4,y+2),(-6,y-3),(-2,y-5),(2,y-3.4)],["584c90","9c90d8","e0d8ff","ffffff"],True,rund=3);[z.P(x,y+1.6,1,3,"181028") for x in(-3.6,-1)]
    if i==14: z.L([(-7,y),(-2,y)],2.2,HO,rund=.9);z.L([(-1.6,y-2.4),(-1.6,y+2.4)],1.4,GO);z.A([(-1,y-1.6),(5,y-1.4),(7.4,y),(5,y+1.4),(-1,y+1.6)],ST,rund=1,ton=.1)
    if i in(15,16): F=FE if i==15 else EI;pf(F);z.E(4,y,3.4,3.4,F,rund=2);z.P(3,y+1.6,2,1,"ffffff")
    if i==19: z.E(0,y,4.8,4.8,["88a8d0","c8dcf4","ffffff"],rund=3);z.E(-1.6,y+1.4,1.2,1,["ffffff"],schatten=0,kontur=False)
    if i==17: strahl(["d09018","ffd850","fff4b0"])
    if i==18: z.A(stern4(0,y,6,2.6),["f0b030","fff080","ffffff"],rund=1.4);z.A(stern4(0,y,4,1.6,45),["f0b030","fff080","ffffff"],rund=1)
# ------------------------------------------------------------ Läden und Werkstätten
KO=["0c0c14","1c1c28","34343f","585864"]
def theke_(n,waren):
    @wesen(n,64,30,1)
    def f(z,i):
        z.R(-28.6,0,57.2,15,BK,rund=1.6,ton=-.05);bretter(z,-27,1.6,54,12,HO,5,-.02,senk=True);[z.R(x-1.4,.6,2.8,14,HO,rund=1,ton=.08) for x in(-27.6,-9.4,9.4,27.6)]
        z.R(-30.4,14,60.8,2.6,HO,rund=1,ton=-.06);z.R(-30.4,16.4,60.8,7.4,HO,rund=1.4,ton=.16);[z.D([(-29.6,y),(29.6,y)],.4,HO,-.3) for y in(18.8,21.2)];waren(z)
def _schwert(z,x,y,l,F,G): z.A([(x,y-1),(x+l*.82,y-.9),(x+l,y),(x+l*.82,y+.9),(x,y+1)],F,rund=1,ton=.1);z.R(x-1.2,y-2.2,1.4,4.4,G,rund=.6);z.L([(x-4.6,y),(x-1.2,y)],1.4,BK,rund=.6);z.E(x-5,y,.9,.9,G,rund=.5)
def _waage(z,x,y): z.E(x,y,2.6,1.1,GO,rund=.8);z.L([(x,y+.6),(x,y+8)],1,GO,rund=.4);z.L([(x-5,y+7.2),(x,y+8.2),(x+5,y+7.2)],.9,GO,rund=.4);[(z.D([(x+q*5,y+7),(x+q*5,y+3.6)],.4,GO,-.3),z.E(x+q*5,y+3,2.2,1,GO,rund=.7)) for q in(-1,1)]
def _flasche(z,x,y,F,k=1.): z.E(x,y+2.2*k,2.3*k,2.3*k,F,rund=1.7);z.R(x-.8*k,y+4*k,1.6*k,2*k,F,rund=.6);z.R(x-.9*k,y+5.8*k,1.8*k,1.1*k,BK,rund=.4);z.P(x-1.2*k,y+3*k,1,1,"ffffff")
def w_schmied(z): _schwert(z,-19,20.4,15,ST,GO);z.E(3.4,20.4,3.9,3,ST,rund=2);z.E(3.4,20.6,1.3,1,GO,rund=.7);[z.R(x,18.6+q,5.4,2,["70402c","b06a48","e8a884"] if q else ST,rund=.7) for x,q in((10,0),(12,2))];_waage(z,23,19)
def w_kraut(z): [_flasche(z,x,18.6,F,k) for x,F,k in((-24,RO,1),(-18.6,["2868b8","60a8f0","c0e8ff"],1),(-13.4,LAUB,.9))];z.A([(-2.6,17.6),(-3.6,21.6),(3.6,21.6),(2.6,17.6)],SN,rund=2);z.L([(1,21),(4.6,26)],[1.7,1.2],SN,rund=.7);[z.L([(10+k*1.7,18),(9+k*2.1,22.6)],[.7,1.7],LAUB,rund=.7,ton=.03*k) for k in range(4)];z.L([(10,19),(15.6,19)],1,RO,rund=.4);z.R(20,17.6,7,5,["d0c0a0","f0e8d0","ffffff"],rund=.6);z.D([(21,20.8),(26,20.8)],.4,BK);z.D([(21,19.2),(25,19.2)],.4,BK)
def _dose(z,x,y,F,w=4.4,h=6): z.R(x-w/2,y,w,h,F,rund=1.6);z.R(x-w/2-.3,y+h-1,w+.6,1.6,BK,rund=.5)
def w_laden(z): z.E(-22,20.6,4.4,2.6,["a06028","dca050","ffe0a0"],rund=2);[z.D([(-24.4+k*2,19.8),(-23.8+k*2,21.8)],.5,["7c4418"]) for k in range(3)];z.E(-13.6,20,3.6,2.8,["d89018","f8c840","fff098"],rund=2);z.A([(-13.6,20.4),(-10.2,21.8),(-10.2,18.6)],["fff0b0","ffffff"],rund=.8);[_dose(z,x,18.4,F) for x,F in((-4,RO),(1.4,["2868b8","60a8f0","c0e8ff"]),(6.8,LAUB))];_waage(z,20,19)
SPICE=[["b04808","f08820","ffd060"],["7c1018","c83028","ff7850"],["8c6c10","d8b428","fff080"],["2c5418","68983c","b8d870"],["4c2010","84401c","c07840"]]
def w_gewuerz(z):
    for x,F in zip((-24.4,-16.6,-8.8,-1),SPICE): z.A([(x-3.4,18),(x-3.8,20.6),(x+3.8,20.6),(x+3.4,18)],GO,rund=1.2);z.A([(x-3.2,20.8),(x,24.6),(x+3.2,20.8)],F,True,rund=1.4)
    z.L([(6,18.6),(7,23)],[2,1.2],GO,rund=.8);z.E(6,19.4,2.2,1.8,GO,rund=1);_waage(z,20,19)
def w_stern(z): [(z.A(stern4(x,21+q,r,r*.4),["f0b030","fff080","ffffff"],rund=1.2)) for x,q,r in((-24,0,4),(-17,.6,3),(-10.6,-.4,3.6))];_schwert(z,1,20.4,14,["7030b0","d090f8","fff0ff","ffffff"],GO);z.R(20,17.8,8,5,["2c1854","502c84","ac7cdc"],rund=.8);z.A(stern4(24,20.4,1.8,.8),["fff080"],rund=.3)
def w_magie(z): [_flasche(z,x,18.4,F) for x,F in((-24.6,["482070","8850b8","e0b0ff"]),(-19,["1c5c68","38a8b0","b0f4f0"]),(-13.4,["8c1c60","e050a0","ffb8e0"]))];[z.A([(x-1.6,18.4),(x-1.8,q),(x,q+2.4),(x+1.8,q),(x+1.6,18.4)],["3868c0","80b8f8","e0f4ff"],rund=1) for x,q in((-3,23),(1,25),(4.6,22))];z.R(12,17.8,13,5,["3c1c58","683890","a070d0"],rund=.8);z.A([(12.8,18.6),(12.8,23),(18.4,22.4),(24.2,23),(24.2,18.6),(18.4,18)],["d0c0a0","f0e8d0","ffffff"],rund=.8);z.D([(18.4,18.2),(18.4,22.2)],.4,BK)
def w_hafen(z): _schwert(z,-19,21.4,9,ST,GO);_schwert(z,-17,18.8,9,ST,RO);z.E(1,20.6,4.6,3.4,GO,rund=1.4);z.E(1,20.8,3.2,2.2,["80b0d8","d0ecff","ffffff"],rund=1.2);t=np.linspace(0,4*pi,26);z.L([(14+cos(q)*(3.6-q*.1),20.4+sin(q)*(2.1-q*.06)) for q in t],1.2,["908060","d0c098","fff4d0"],rund=.5);z.E(24,19.8,2.6,1.4,GO,rund=.8);z.E(24,20.8,2.6,1.4,GO,rund=.8,ton=.08)
for n_,w_ in(("laden",w_laden),("gewuerz",w_gewuerz),("stern",w_stern),("magie",w_magie),("hafen",w_hafen)): theke_("theke_"+n_,w_)
@wesen("auslage",52,34,1)
def auslage(z,i):
    R=Rn("au");[z.R(x-1.4,0,2.8,20,BK,rund=1) for x in(-22,22)];FR=[RO,LAUB,["b85c08","f89028","ffd088"],["8c6c10","e8c030","fff490"],["482070","8850b8","d0a0f0"],["7c4418","c08040","f0c080"]]
    for r,y in enumerate((15,3)):
        bretter(z,-24.6,y-1,49.2,7,HO,2,-.02)
        for c in range(3):
            x0=-23+c*15.6;z.R(x0,y+5,14.6,7,SW,flach=1,schatten=0,rund=1);F=FR[r*3+c]
            for k in range(11): z.E(x0+2.2+(k%4)*3.3+(k//4%2)*1.4+R.uniform(-.3,.3),y+6.6+k//4*2+R.uniform(-.2,.2),1.9,1.7,F,rund=1.4,ton=R.uniform(-.06,.1),schatten=.25)
        z.R(-24.8,y+3.6,49.6,2.8,HO,rund=1,ton=.1);[z.R(x-1,y+3.6,2,8.6,HO,rund=.8,ton=.05) for x in(-24,-8.4,7.4,23.4)]
@wesen("gewuerzsack",44,24,1)
def gewuerzsack(z,i):
    S=["7c5c38","b08c58","dcbc88","fcecc4"]
    for k,x in enumerate((-14,0,14)): F=SPICE[(0,2,1)[k]];z.A([(x-6,.4),(x-7,5),(x-5.6,11),(x+5.6,11),(x+7,5),(x+6,.4)],S,True,rund=3.6);z.A([(x-5,11.6),(x-2,15.6),(x,17),(x+2,15.4),(x+5,11.6)],F,True,rund=2);z.L([(x-5.4,11.4),(x,10.6),(x+5.4,11.4)],2.2,S,rund=1,ton=.12)
@wesen("kristalle",34,34,1)
def kristalle(z,i):
    z.E(0,2.6,13,2.8,SN,rund=1.6)
    for x,h,b,g,F in((-8,16,3,-.22,["3868c0","80b8f8","e0f4ff"]),(8.4,14,2.8,.26,["482070","9860d0","e8c0ff"]),(-3,27,4,-.05,["482070","9860d0","e8c0ff","ffffff"]),(4,21,3.4,.1,["3868c0","80b8f8","e0f4ff","ffffff"]),(-12,8,2,-.3,["8c1c60","e050a0","ffb8e0"]),(1,9,2.4,.05,["8c1c60","e050a0","ffb8e0"])): t=g*h;z.A([(x-b*.8,2),(x+t-b,h*.74),(x+t,h),(x+t+b,h*.74),(x+b*.8,2)],F,rund=2);z.D([(x,3),(x+t*.9,h*.8)],.5,["ffffff"])
@wesen("anker",30,38,1)
def anker(z,i): z.L([(0,3),(0,30)],3,SN,rund=1.4);z.L([(-11,11),(-9,5),(-4,2),(0,1.4),(4,2),(9,5),(11,11)],[1.8,2.6,3,3.2,3,2.6,1.8],SN,rund=1.4);[z.A([(q*13.4,10),(q*11,15.6),(q*7.6,9.4)],SN,rund=1) for q in(-1,1)];z.R(-7,24.6,14,2.8,SN,rund=1);z.L([(cos(q)*3,32.4+sin(q)*3) for q in np.linspace(0,2*pi,14)],1.7,SN,rund=.7);z.L([(2,31),(8,24),(6,14),(11,3)],1.4,["908060","d0c098","fff4d0"],rund=.6)
@wesen("schatzkiste",30,24,1)
def schatzkiste(z,i): z.R(-12,0,24,11,HO,rund=2);z.A([(-12.6,12),(-12,20),(-8,22),(8,22),(12,20),(12.6,12)],BK,rund=2.4,ton=.05);z.A([(-10.6,11),(-7,14.4),(0,15.6),(7,14.4),(10.6,11)],GO,rund=2);[z.E(x,y,1.5,1.1,GO,rund=.8,ton=.12) for x,y in((-6,12.6),(-1,14),(4,12.8),(7.6,12))];z.E(1.6,12.4,1.6,1.6,RO,rund=1);[z.R(x-1.2,0,2.4,11,GO,rund=.8) for x in(-9.4,9.4)];z.R(-2,6,4,4.4,GO,rund=.8);z.P(-.2,7,1,2,"281808")
theke_("theke_schmied",w_schmied);theke_("theke_kraut",w_kraut)
@wesen("esse",62,56,4)
def esse(z,i,G1=None):
    S=["2c2c3c","4c5064","747a90","a0a8bc","d0d6e4"];R=Rn("es");gl=(0,.08,.03,.1)[i];z.R(-9,30,18,23,S,rund=2,ton=-.15);steine(z,-9,31,18,21,S,R,3.4,5,-.05);z.A([(-22,22),(-10,36),(10,36),(22,22)],S,rund=2.4,ton=-.04);z.D([(-15,27),(15,27)],.5,S,-.35);z.D([(-11.4,31.6),(11.4,31.6)],.5,S,-.35);z.R(-23,20.4,46,3,GO,rund=1,ton=-.12)
    steine(z,-24,0,48,13,S,R,4,6);z.R(-20.4,12,40.8,9,SW,flach=1,schatten=0);z.R(-25,11.6,50,3,S,rund=1,ton=.12)
    z.A([(-18,13.4),(-15,16.6),(-7,18.4),(3,18),(12,17),(18,13.4)],G1 or ["901808","e04010","ff9020","ffe080"],True,rund=2,ton=gl);q=np.random.default_rng(i+3);[z.E(x+q.uniform(-1,1),14.6+q.uniform(0,2.4),1.5,1.1,KO if k%3 else (G1 or [0,0,"ff9020","ffe890"])[2:],rund=.8,schatten=.2) for k,x in enumerate(np.arange(-15,16,2.7))];not G1 and (flammen(z,-4,16,3.2,6.4,i),flammen(z,5,15.6,2.4,4.8,i,2));G1 and [z.A(stern4(x+sin(i*1.57+x),18+h+(i%2),r,r*.34),["ffffff","ffffff"],rund=.4,schatten=0) for x,h,r in((-6,3,2.6),(4,1.4,2),(9,4,1.5))]
    z.R(-6,2,12,6.4,SW,flach=1,schatten=0);z.E(0,3.6,4.6,1.7,(G1 or ["b02808","f06018","ffa830"])[:3],rund=1,ton=gl);z.L([(11,20),(24,17)],[1.4,1.4],ST,rund=.6)
    b=(0,.8,1.6,.8)[i];z.A([(23.4,4),(29.6,6-b),(29.6,12+b),(23.4,11)],["4c2418","843c28","bc6444"],rund=1.6);z.R(29,3,1.4,13,HO,rund=.6);z.R(23,2,6,2,HO,rund=.7)
@wesen("waffenstand",48,42,1)
def waffenstand(z,i):
    z.R(-22,0,3,36,HO,rund=1.3);z.R(19,0,3,36,HO,rund=1.3);bretter(z,-20,4,40,28,BK,4,-.1,senk=True);[z.R(-22.6,y,45.2,3,HO,rund=1.1,ton=.08) for y in(9,24.6)]
    def senk(x,F,G,l=22): z.A([(x-1.5,30-l*.0),(x-1.4,12),(x,8),(x+1.4,12),(x+1.5,30)],F,rund=1.1,ton=.1);z.D([(x,28),(x,12)],.4,F,-.3);z.R(x-3.4,29.6,6.8,1.7,G,rund=.7);z.L([(x,31),(x,35)],1.6,BK,rund=.6);z.E(x,36,1.1,1.1,G,rund=.6)
    senk(-15,ST,GO);senk(-7,["2c70b0","78c4f0","e4faff"],GO);z.L([(2,4),(2,37)],1.6,HO,rund=.7);z.A([(2.4,34),(8.4,36.6),(9,29),(2.4,30)],ST,rund=1.4);z.A([(1.6,33.4),(-1.6,34.4),(-1.6,30),(1.6,31)],ST,rund=1);z.L([(14,3),(14,35)],1.4,HO,rund=.7);z.A([(12,33),(14,40),(16,33),(14,31.6)],ST,rund=1,ton=.1);z.R(-22.6,.2,45.2,3.4,HO,rund=1.1,ton=.1)
@wesen("ruestung",26,40,1)
def ruestung(z,i): z.L([(-7,1),(0,4)],1.8,BK,rund=.8);z.L([(7,1),(0,4)],1.8,BK,rund=.8);z.L([(0,2),(0,24)],2,HO,rund=.9);z.L([(-9.4,23),(9.4,23)],2,HO,rund=.8);z.A([(-8,24.6),(-3,25.6),(3,25.6),(8,24.6),(6.6,17),(5.6,10),(0,8.4),(-5.6,10),(-6.6,17)],ST,rund=3.4,ton=.04);z.D([(0,25),(0,9)],.5,ST,-.32);z.R(-6,12.4,12,2,BK,rund=.8);z.R(-1.2,12.2,2.4,2.4,GO,rund=.6);[z.E(x,23.6,3.2,2.8,ST,rund=1.8,ton=.08) for x in(-8.2,8.2)];z.A([(-4.4,28),(-4.8,32),(-2.6,36),(0,37),(2.6,36),(4.8,32),(4.4,28),(0,26.8)],ST,rund=2.6,ton=.06);z.A([(-3.4,31.4),(3.4,31.4),(3,29.8),(-3,29.8)],SW,flach=1,schatten=0);z.L([(0,36.4),(0,31.6)],.9,GO,rund=.4)
@wesen("loeschfass",20,24,1)
def loeschfass(z,i): fass(z,i);z.E(0,14.6,4.4,1.2,WASS,rund=.6,schatten=.1);z.L([(2.4,14),(5.4,21)],1.1,SN,rund=.5);z.L([(3.4,14),(3.8,21.4)],1.1,SN,rund=.5)
@wesen("kohle",32,20,1)
def kohle(z,i):
    R=Rn("ko");z.A([(-13,.4),(-9,7),(-2,11),(5,9),(12,.4)],KO,rund=4)
    for k in range(34):
        x=R.uniform(-12,11);y=R.uniform(.6,max(1.4,10.6-abs(x+1)*.85));z.A([(x-1.7,y),(x-.6,y+1.5),(x+1.4,y+1),(x+1.6,y-.7),(x-.4,y-1.2)],KO,rund=1,ton=R.uniform(-.05,.2),schatten=.3)
    z.L([(4,5),(12.4,16)],1.5,HO,rund=.7);z.A([(1,2),(3,7),(6.4,6),(5.4,1.4)],SN,rund=1.2)
@wesen("schleifstein",32,28,1)
def schleifstein(z,i): [z.L([(x,0),(x*.55,12)],2,HO,rund=.9) for x in(-10,10)];z.R(-11,9.6,22,2.4,HO,rund=1);z.E(0,13.6,9,9.4,["5c5c6c","8c8c9c","bcbccc","e0e0ec"],rund=2.6);z.E(0,13.6,6.6,7,["5c5c6c","8c8c9c","bcbccc"],rund=1,ton=-.06,schatten=.1);z.E(0,13.6,1.7,1.7,BK,rund=.8);z.L([(0,13.6),(8.6,8),(12.4,8)],1.3,SN,rund=.6);z.R(-14,12,4,7,BK,rund=1);z.E(-12,19,2,.8,WASS,rund=.4)
@wesen("kessel",38,42,4)
def kessel(z,i,G=None):
    K=["101018","242430","444454","70708a"];Gr=G is None;G=G or ["1c6028","40a838","98e858","e8ffb0"];[z.L([(x,2),(-x*.4,5)],2.6,BK,rund=1.1) for x in(-10,10)];flammen(z,-4,2.4,3.6,7,i);flammen(z,4,2.4,3.6,7.6,i,1)
    z.A([(-12,9),(-14,15),(-12.4,22),(12.4,22),(14,15),(12,9),(6,6),(-6,6)],K,True,rund=6);z.L([(-13,22.6),(13,22.6)],3,K,rund=1.2,ton=.08);z.E(0,23.4,11,2.4,G,rund=1.4);[z.E(x,23.4+h,r,r*.9,G,rund=.9,ton=.14) for x,h,r in(((-6,1,1.8),(3,.6,2.4),(7,.4,1.2)),((-4,1.6,2.2),(5,1,1.5),(-8,.4,1)),((-7,.6,1.3),(0,1.8,2.6),(7,1,1.6)),((-2,.8,1.6),(6,1.6,2.3),(-8,1,1.4)))[i]];[z.E(-15.2*q,18,1.7,2.2,SN,rund=.8) for q in(-1,1)]
    [z.E(x+sin(i*1.57+k)*1.6,28+k*4+(i%2),1.9-k*.4,1.6-k*.3,(["88d858","d0f8a0"] if Gr else G[2:]),rund=1,schatten=0,kontur=False) for k,x in enumerate((-3,2,-1))];z.L([(6,22),(12,33)],1.5,HO,rund=.7)
variante("sternesse","esse",G1=["1c2c90","4070e8","a0d0ff","ffffff"]);variante("kessel2","kessel",G=["3c1068","8030c0","d080ff","fbe0ff"])
@wesen("kraeuter",58,34,1)
def kraeuter(z,i):
    z.L([(-26,29),(26,29)],2,HO,rund=.9);[z.L([(x,29),(x,32.6)],1,BK,rund=.4) for x in(-22,0,22)];R=Rn("kr")
    for k,x in enumerate((-21.6,-13,-4.4,4.4,13,21.6)):
        F=[LAUB,["6c5424","a88c3c","e0cc78"],["482070","8850b8","d0a0f0"],LAUB,["7c1830","d05060","ffa8a0"],["1c4c40","3c8c70","98d8b0"]][k];z.L([(x,28.4),(x,25)],.7,["d8c8a0"],rund=.3);[z.L([(x,25),(x+d*.7,18),(x+d*1.3,11-R.uniform(0,3))],[1.2,2.4,.7],F,rund=1,ton=R.uniform(-.1,.12)) for d in(-3,3,-1.4,1.4,0)];z.L([(x-1.5,24),(x+1.5,24)],1.2,RO,rund=.4)
@wesen("luke",34,22,1)
def luke(z,i): z.R(-14.6,0,29.2,18,BK,rund=1.4);z.R(-12,2.4,24,13.4,SW,flach=1,schatten=0);[z.R(x-1.1,1.6,2.2,17.6,HO,rund=.8,ton=.06) for x in(-7,7)];[z.R(-7,y,14,1.7,HO,rund=.7) for y in(4.6,9.6,14.4)]
@wesen("blade",26,7,8,rows=8)
def klingen(z,i,rows):
    L=(17,18,20,21,20.4,22,9,22)[i];K=[["70441c","b07838","e4b46c"],["5c6c90","a8b8d0","f0f6ff","ffffff"],["2c70b0","78c4f0","e4faff","ffffff"],["7030b0","d090f8","fff0ff","ffffff"],["4c5cb0","a8b8f8","f0f4ff","ffffff"],["b07810","ffd048","fffbd0","ffffff"],["5c6c90","a8b8d0","f0f6ff","ffffff"],["d05010","ffa028","fff0a0","ffffff"]][i];G=[HO,GO,["1c4c90","4888d8","a8d4ff"],GO,["4048a0","8090e8","d0d8ff"],["3c80c0","88d0ff","e0f8ff"],HO,FE][i];y=1.5;x0=-7.4
    z.A([(x0,y-1.35),(x0+L*.86,y-1.25),(x0+L,y),(x0+L*.86,y+1.25),(x0,y+1.35)],K,rund=1.1,ton=.12);z.D([(x0+1,y),(x0+L*.8,y)],.4,K,-.32);z.L([(-12.2,y),(-7.6,y)],1.7,LE_,rund=.7);z.R(-8.1,y-3,1.7,6,G,rund=.7);z.E(-12.2,y,.8,1.1,G,rund=.6)
LE_=R5("4c2814","84502c","b87c48")
def zeichne2(n):
    kw=ALLE[n][4];a=zeichne(n)
    if "rows" in kw: cw,ch,k=ALLE[n][:3];r=kw["rows"];s=k//r*cw*2;a=np.concatenate([a[:,q*s:(q+1)*s] for q in range(r)],0)
    if kw.get("voll")==0 or "rand" in kw:   # Kacheln ohne Lücke am Rand
        pass
    return a
# ------------------------------------------------------------ 2.8.0: Grubenbahn, Wächter und was nach den Tempeln wächst
def blume_(z,x,y,h,F,g=1.): z.L([(x,y),(x+.3,y+h*.6),(x,y+h)],[.9,.8,.6],LAUB,rund=.5,kontur=False);[z.E(x+cos(q)*1.25*g,y+h+sin(q)*1.05*g,1.05*g,.95*g,F,rund=.9,schatten=.15) for q in np.linspace(0,2*pi,6)[:-1]];z.E(x,y+h,.8*g,.7*g,["d88820","ffd860","fff8c0"],flach=1,schatten=0,kontur=False)
def beet(name,F):
    @wesen(name,34,20,1)
    def f(z,i):
        R=Rn(name);[z.L([(x,.6),(x+R.uniform(-1,1),R.uniform(3,6))],[1.3,.4],LAUB,rund=.5,ton=-.1,kontur=False) for x in np.linspace(-13,13,15)]
        for k,(x,y,h) in enumerate(sorted([(-12,1,6),(-7.5,3,8),(-3,.8,7),(1.4,3.4,9),(5.4,1,6.4),(9.4,3,8.4),(13,.8,5.6),(-10,5,8),(6.6,5.4,8.6),(-1,6,8.4)],key=lambda q:-q[1])): blume_(z,x,y,h*.8,F[k%len(F)],1.1+R.uniform(0,.35))
beet("blumen0",[["a02c50","f06890","ffc0d4","ffffff"],["8848b0","c890f0","f0dcff","ffffff"]]);beet("blumen1",[["b86010","f8a030","ffe080","fffad0"],["a02c50","f06890","ffc0d4","ffffff"]]);beet("krokus",[["4c38a0","8c78e8","c8bcff","ffffff"],["8c98c8","d0dcf8","ffffff","ffffff"]]);beet("nachtblume",[["1c6ca0","40c8f0","b0f8ff","ffffff"],["6c48c0","b090ff","e8dcff","ffffff"]])
@wesen("falter",22,30,4)
def falter(z,i):
    b=(5,3.2,1.4,3.2)[i];y=20+(0,1,1.4,.6)[i]
    for s in(-1,1): z.A([(s*.4,y),(s*b,y+4.4),(s*(b+1),y+1.4),(s*b*.7,y-.6)],["b85810","ffa830","ffe890"],rund=1.2);z.A([(s*.4,y),(s*b*.8,y-1),(s*b*.6,y-3.6),(s*.5,y-1.6)],["a04010","f08828","ffd070"],rund=1)
    z.L([(0,y-3),(0,y+2)],[1.1,.9],SW)
@wesen("seerose",30,16,1)
def seerose(z,i):
    G=["0c4838","1c7850","40a868","90dc90"]
    for x,y,r in((-7,4,5.6),(6,3,6.4),(0,8,5)): z.E(x,y,r,r*.5,G,rund=1.6);z.D([(x,y),(x+r*.8,y+.8)],.6,G,-.4)
    for a in(-4,-2,0,2,4): z.A([(1+a*.3,5),(1+a*1.1-1,8+2.6-abs(a)*.4),(1+a*1.2,11.4-abs(a)*.5),(1+a*1.1+1,8)],["c04880","f898c0","ffe0ee","ffffff"],True,rund=1)
    z.E(1,7,1.4,1,GO,rund=.6)
@wesen("segelboot",54,62,1)
def segelboot(z,i):
    z.L([(0,10),(0,56)],[2.2,1.6],BK,rund=1);z.A([(2,54),(20,20),(18,17),(2,18)],["9890b0","d4d0e4","f8f4ff","ffffff"],rund=4);z.A([(-2,48),(-14,20),(-2,19)],R5("1c5098","4898e0","b8e0ff"),rund=3);z.L([(-15,18),(20,17)],1.6,BK,rund=.7);z.A([(0,59),(9,57.4),(0,55)],RO,rund=.9)
    z.A([(-24,14),(-16,12.6),(16,12.6),(25,16),(19,4),(13,.6),(-13,.6),(-20,5)],HO,rund=4);[z.D([(-20+q*.8,12-q*2.8),(20-q*.5,12-q*2.8)],.5,HO,-.42) for q in(1,2.2,3.2)];z.L([(-24,14.4),(-15,13),(15,13),(25,16.2)],2,GO,rund=.9);z.E(14,6.4,2,2,["305068","70a8c8","d0f0ff"],rund=1)
@wesen("windrad",30,46,4)
def windrad(z,i):
    z.R(-5,0,10,3.4,SN,rund=1.2);z.L([(0,3),(0,30)],[2.4,1.8],BK,rund=1)
    for k in range(4):
        g=rad(k*90+i*22.5);X=lambda u,v:(cos(g)*u-sin(g)*v,31+sin(g)*u+cos(g)*v);z.A([X(0,0),X(12,0),X(11,5.4),X(3,4)],[RO,R5("1c5098","4898e0","b8e0ff"),GO,["9890b0","d4d0e4","ffffff"]][k],rund=1.6)
    z.E(0,31,2,2,GO,rund=1)
@wesen("rauch",26,54,4)
def rauch(z,i):
    for k in range(5):
        q=(k+i/4)/5;z.E(sin(q*7)*3+q*3,8+q*36,2.6+q*5.4,2.4+q*4.6,["5c5468","847c90","b0a8b8","dcd8e0"] if q<.7 else ["847c90","a8a0b0","ccc8d4","e8e4ec"],rund=3,schatten=.15,kontur=False) if q<.92 else None
@wesen("wimpel",84,46,1)
def wimpel(z,i):
    for x in(-38,38): z.L([(x,0),(x,42)],[2.6,2],BK,rund=1);z.E(x,43,2,2,GO,rund=1)
    P=[(x,38-10*(1-(x/38)**2)) for x in np.linspace(-38,38,15)];z.L(P,[.9]*15,BK,rund=.4);F=[RO,GO,R5("1c5098","4898e0","b8e0ff"),["1c5434","3c843c","90d860"],["8848b0","c890f0","f0dcff"]]
    for k in range(1,14): x,y=P[k];z.A([(x-2.5,y),(x+2.5,y),(x,y-6.4)],F[k%5],rund=1)
@wesen("sprossen",30,18,1)
def sprossen(z,i):
    R=Rn("sp");[z.E(x,1.6,5,1.6,["1c1418","342428","4c383c"],rund=1) for x in(-7,4)]
    for x,h in((-10,7),(-5,10),(0,7.4),(5,11),(10,6.4)): z.L([(x,1),(x+.4,h)],[1.2,.8],LAUB,rund=.6);[z.A([(x,h-1),(x+s*3.6,h+2.4),(x+s*4.4,h+.4)],LAUB,True,rund=1,ton=.1) for s in(-1,1)]
@wesen("marktstand",56,48,1)
def marktstand(z,i):
    for x in(-22,22): z.L([(x,0),(x,34)],[2.4,2.2],BK,rund=1)
    z.R(-25,8,50,8,HO,rund=1.6);z.R(-25,0,50,8.4,HO,rund=1,ton=-.25);R=Rn("ms")
    for k,x in enumerate(np.linspace(-20,20,8)): z.E(x,17.6+(k%2),2.9,2.5,[RO,["b86010","f8a030","ffe080"],["3c7028","84c040","d8f088"],["7c2c70","b858a8","f0a8e0"]][k%4],rund=1.4)
    for k in range(7): x=-28+k*8;z.A([(x+1,42),(x+7,42),(x+8,32),(x+4,29.4),(x,32)],RO if k%2 else ["b0a088","e8dcc4","fff8e8","ffffff"],rund=2)
@wesen("lore",32,28,1)
def lore(z,i):
    for x in(-7.4,7.4): z.E(x,3.4,3.6,3.4,["14141c","343848","6c7488","b0b8c8"],rund=1.4);z.E(x,3.4,1.2,1.2,GO,rund=.6)
    z.A([(-14,20),(14,20),(11,5),(-11,5)],["2c1c18","5c3c2c","8c6044","bc8c60"],rund=3);z.L([(-14.6,20),(14.6,20)],2.6,SN,rund=1);z.L([(-11.6,6),(11.6,6)],2,SN,rund=.9);[z.L([(x,19),(x*.84,6)],1.5,SN,rund=.7) for x in(-9,9)];[z.E(x,13,.8,.8,GO,rund=.5) for x in(-9,9)];z.A([(-12.6,21.4),(12.6,21.4),(12,23.6),(-12,23.6)],SW,flach=1,schatten=0)
@wesen("waechter",34,50,2)
def waechter(z,i):
    S=["241c2c","4c4054","7c6c7c","b0a0a4","dcd0c8"];z.R(-12,0,24,5,S,rund=1.4);z.A([(-10,5),(10,5),(8.6,24),(11,31),(-11,31),(-8.6,24)],S,rund=5)
    for s in(-1,1): z.L([(s*9.4,30),(s*9.8,20),(s*3,19)],[5,4.4,3.6],S,rund=2,ton=.04);z.A([(s*3,46),(s*7.6,48),(s*7,40)],S,True,rund=1.4)
    z.L([(-3,19),(4,33)],[1.8,1.6],GO,rund=.8);z.E(4.6,34,2.4,2.4,GO,rund=1);z.A([(-7,46),(7,46),(8,37),(4,32),(-4,32),(-8,37)],S,rund=4,ton=.06);z.R(-7.6,43.4,15.2,2.2,GO,rund=.8);z.A([(-2.4,37),(2.4,37),(1.4,33),(-1.4,33)],S,True,rund=1.2,ton=-.12)
    for s in(-1,1): z.E(s*3.4,40,1.9,1.2,["ff6020","ffc040","fff8c0"] if i else SW,flach=1,schatten=0)
    [z.R(-8,y,16,1,S,ton=-.35,schatten=0,kontur=False) for y in(10,14)]
if __name__=="__main__":
    z0=tiere.zeichne;zeichne=z0;tiere.zeichne=zeichne2;N=sys.argv[1:] or [n for n in ALLE if n not in NEU];H=[n for n in N if ALLE[n][0]>=80];tiere.alles(H,"/tmp/u1.png",1800) if H else None;tiere.alles([n for n in N if n not in H],"/tmp/u2.png",1800)
