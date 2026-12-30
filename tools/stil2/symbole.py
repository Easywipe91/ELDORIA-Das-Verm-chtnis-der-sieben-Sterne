"""Alle Gegenstands-Symbole in Stil 2 (32x32 Bildpunkte je Symbol)."""
import os,sys,json;D_=os.path.dirname(os.path.abspath(__file__));os.chdir(os.path.join(D_,"..",".."));sys.path.insert(0,D_)
import dinge as d,puppe
from dinge import *
from rig import ramp5
K=.9;tr=lambda x,y:(x*K,8+(y-8)*K)
class Z2(d.Z):
    def A(s,pts,f,glatt=False,**k): s.p.add(maske([tr(*q) for q in pts],glatt),f,**k)
    def L(s,pts,ws,f,**k): s.p.add(strang([tr(*q) for q in pts],[w*K for w in ws]),f,**k)
    def D(s,pts,ws,f,ton=0.): s.L(pts,[max(w,.45) for w in ws],f,ton=ton,schatten=0,kontur=False)
    def E(s,x,y,rx,ry,f,**k): t=np.linspace(0,2*np.pi,25)[:-1];s.A([(x+np.cos(q)*rx,y+np.sin(q)*ry) for q in t],f,**k)
d.Z=Z2;Z=Z2;px0=d.px
def px(a,x,y,w,h,f,al=1.): x,y=tr(x,y);X=int(round((x+puppe.W/2)*2));Y=int(round((puppe.H-2-y)*2));(0<=X and X+w<=a.shape[1] and 0<=Y and Y+h<=a.shape[0]) and px0(a,x,y,w,h,f,al)
d.px=px
R5=ramp5
EIS=R5("2c5c98","5ca8e0","b8ecff");TUER=R5("145860","2ca098","8cecd8");WEI=["8c88b0","c4c4e4","f0f0ff","ffffff"];NAC=R5("241850","4c38a0","8c78e8");SCH=R5("180c2c","3c2068","7044b0")
def klinge(kl,gr_,st,kn,br=1.35,l=13,par=None,bruch=False):
    z=Z();r=lambda p:rot(p,-45,(-1.2,6.8));b=br;t=l-2.6
    z.A(r([(-b,.8),(-b*.92,t),(0,l),(b*.92,t),(b,.8)] if not bruch else [(-b,.8),(-b,5.4),(-.4,7.2),(.2,5.6),(b,7.8),(b,.8)]),kl,rund=1.3,ton=.18);z.A(r([(-.3,1),(-.25,t-1 if not bruch else 4),(.25,t-1 if not bruch else 4),(.3,1)]),kl,schatten=0,kontur=False,ton=-.32)
    if bruch: z.A(r([(-1,9.4),(.4,12.6),(1,10.6),(.2,8.8)]),kl,rund=1,ton=.1)
    z.L(r([(0,.2),(0,-4.2)]),[1.4,1.4],st,rund=.6)
    for y in(-1.2,-2.5,-3.8): z.D(r([(-.7,y),(.7,y+.4)]),[.4,.4],st,ton=-.35)
    if par: z.A(r(par),gr_,rund=.9)
    else: z.L(r([(-3.6,.9),(-1.6,.1),(1.6,.1),(3.6,.9)]),[1.4]*4,gr_,rund=.7)
    z.E(*r([(0,-5)])[0],1.2,1.2,gr_,rund=.8);z.E(*r([(0,.25)])[0],.9,.9,kn,rund=.6);return z
FL=[(-4.4,2),(-2.2,-.2),(0,-.9),(2.2,-.2),(4.4,2),(2.4,1.3),(0,1.8),(-2.4,1.3)]
glanz=lambda a,*P:[ (px(a,x,y,1,1,"ffffff"),px(a,x-.55,y,1,1,c),px(a,x+.55,y,1,1,c),px(a,x,y+.55,1,1,c),px(a,x,y-.55,1,1,c)) for x,y,c in P] and a
def holzschwert(): return klinge(R5("70441c","b07838","e4b46c"),HO,LE,HO,1.5,12).bild()
def sternschwert(): return glanz(klinge(R5("7050b0","c090f0","f4dcff"),GO,LE,BL,1.4,13,FL).bild(),(5,15.4,"f0c0ff"))
def sternklinge(): return glanz(klinge(R5("c08820","ffd850","fffbc8"),R5("2c4ca0","5c8ce8","b8d8ff"),BL,RO,1.7,13.4,FL).bild(),(4.4,15.6,"fff090"),(-2,13.6,"fff090"),(7.4,8.6,"fff090"))
def bruchklinge(): return klinge(ST,GO,LE,BL,1.35,13,None,True).bild()
def messer():
    z=Z();r=lambda p:rot(p,-45,(-1,7));z.A(r([(-1.2,.6),(-1.3,6),(.6,10.4),(1.1,6),(1.1,.6)]),ST,rund=1.1,ton=.15);z.L(r([(0,.4),(0,-4.6)]),[1.9,1.7],HO,rund=.7);z.L(r([(-1.6,.6),(1.6,.6)]),[1,1],GO,rund=.4);z.E(*r([(0,-2)])[0],.4,.4,GO);z.E(*r([(0,-3.8)])[0],.4,.4,GO);return z.bild()
SCHI=lambda k:[(-6.6*k,14.6-(1-k)*6),(0,15.6-(1-k)*7),(6.6*k,14.6-(1-k)*6),(6.4*k,8),(4*k,3+(1-k)*3.6),(0,.4+(1-k)*6),(-4*k,3+(1-k)*3.6),(-6.4*k,8)]
def holzschild():
    z=Z();z.A(SCHI(1),R5("3c2814","6c4820","a87c44"),rund=1);z.A(SCHI(.82),HO,rund=3)
    for x in(-3,0,3): z.D([(x,13.6),(x*.7,3.6+abs(x)*.3)],[.4,.4],HO,ton=-.42)
    z.L([(-5.4,10.2),(5.4,10.2)],[1.5,1.5],ST,rund=.6);z.E(0,9.6,2,2,ST,rund=1.4)
    for x in(-4.4,4.4): z.E(x,10.2,.45,.45,ST,ton=.3)
    return z.bild()
def eisenschild():
    z=Z();z.A(SCHI(1),GO,rund=1);z.A(SCHI(.82),ST,rund=3);z.A([(-1,14),(1,14),(1,3.6),(0,2.4),(-1,3.6)],GO,rund=.8,ton=-.04);z.A([(-5,10.8),(5,10.8),(5,9),(-5,9)],GO,rund=.8,ton=-.04);z.E(0,9.9,1.5,1.5,RO,rund=1);return z.bild()
def bogen():
    z=Z();z.D([(-3.4,15.4),(-2.6,8),(-3.4,.6)],[.6]*3,["e0f0ff","ffffff"]);z.L([(-3.6,15.6),(1.6,14.2),(4,11.2),(3.8,8.1),(4,4.8),(1.6,1.9),(-3.6,.5)],[1,2,2.2,2,2.2,2,1],GO,rund=1,ton=.05);z.L([(3.9,10),(3.8,8.1),(3.9,6.2)],[2.2,2.4,2.2],LE,rund=.9)
    z.L([(-5.6,8.1),(5,8.1)],[1,1],["58c8f0","a8f0ff","ffffff"],rund=.6,ton=.15);z.A([(7.6,8.1),(5,10),(5.4,8.1),(5,6.2)],["58c8f0","a8f0ff","ffffff"],rund=.8,ton=.1);return z.bild()
def haken():
    z=Z();r=lambda p:rot(p,-45,(0,8))
    for i in range(5): x,y=r([(0,-7+i*1.7)])[0];z.E(x,y,1.1,1.1,ST,rund=.5,ton=-.1 if i%2 else .1);z.E(x,y,.4,.4,["202438"],flach=1,schatten=0,kontur=False)
    z.L(r([(0,1),(0,6)]),[1.9,1.9],GO,rund=.8)
    for sg in(-1,1): z.L(r([(0,5),(sg*3.4,6.6),(sg*4.2,3.4),(sg*3.2,2)]),[1.8,1.8,1.5,.3],ST,rund=.9,ton=.12)
    z.A(r([(-1,6),(0,9),(1,6)]),ST,rund=.8,ton=.1);return z.bild()
def hammer():
    z=Z();r=lambda p:rot(p,-45,(-.6,7.4));z.L(r([(0,-8),(0,4)]),[1.6,1.6],HO,rund=.7);[z.D(r([(-.7,y),(.7,y+.5)]),[.4,.4],HO,ton=-.35) for y in(-6.6,-5.4,-4.2)]
    z.A(r([(-4.8,3),(-4.8,7.6),(4.8,7.6),(4.8,3)]),ST,rund=1.8,ton=.05)
    for sg in(-1,1): z.A(r([(sg*4.4,2.4),(sg*4.4,8.2),(sg*6,7.8),(sg*6,2.8)]),GO,rund=.9)
    z.E(*r([(0,5.3)])[0],1.3,1.3,R5("a05818","f09830","ffe080"),rund=.9);return z.bild()
def angel(g=False):
    z=Z();z.L([(-6.6,.8),(0,8.6),(5.4,15.2)],[1.7,1.2,.6],GO if g else HO,rund=.6);z.L([(-6.6,.8),(-4.4,3.4)],[2.1,1.9],LE,rund=.7);z.D([(5.4,15.2),(6.2,10),(5.8,5.6)],[.45]*3,["dce8f4","ffffff"]);z.E(-2.2,4.4,1.5,1.5,ST,rund=1);z.E(5.8,4.4,1.3,1.5,RO if not g else BL,rund=1);z.A([(4.5,4.6),(7.1,4.6),(6.8,5.9),(4.8,5.9)],WEI,rund=.6);return z.bild()
def umhang(f,s):
    z=Z();z.A([(-2.6,13.4),(2.6,13.4),(4.4,9),(6.8,1.4),(4.2,.4),(2,1.4),(0,.3),(-2.2,1.4),(-4.4,.4),(-6.8,1.4),(-4.4,9)],f,rund=3.2)
    for x in(-3.4,-1.2,1.2,3.4): z.D([(x*.45,11.4),(x*1.2,2)],[.35,.75],f,ton=-.32)
    z.A([(-3.4,13),(-2.6,15.4),(0,14.4),(2.6,15.4),(3.4,13),(0,11.2)],f,rund=1,ton=.12);z.L([(-2.4,12.4),(0,11.4),(2.4,12.4)],[.9]*3,GO,rund=.4);z.E(0,11.2,1.3,1.3,s,rund=.9);z.L([(-6.6,1.6),(-4.4,.7),(-2.2,1.6),(0,.6),(2,1.6),(4.2,.7),(6.6,1.6)],[.7]*7,GO,rund=.4);return z.bild()
def trank(f,gross=False,kork=HO):
    z=Z();k=1 if not gross else 1.12
    P=[(-1.5,13.4),(-1.6,10.4),(-5*k,7.6),(-5.8*k,4.6),(-4.4*k,1.4),(0,.4),(4.4*k,1.4),(5.8*k,4.6),(5*k,7.6),(1.6,10.4),(1.5,13.4)];h=6.7 if not gross else 8.2
    z.A(P,GL,True,rund=2.5,ton=-.05);z.A([(-4.9*k,h),(4.9*k,h),(5.1*k,4.6),(3.9*k,1.9),(0,1),(-3.9*k,1.9),(-5.1*k,4.6)],f,rund=3.6,ton=.04);z.A([(-4.6*k,h),(-2.4,h+.7),(0,h-.2),(2.6,h+.6),(4.6*k,h),(0,h-.8)],f,ton=.4,schatten=0,kontur=False)
    z.R(-1.9,12.2,3.8,1.2,GL,rund=.5);z.A([(-1.4,13.2),(1.4,13.2),(1.6,15.8),(-1.6,15.8)],kork,rund=.9);z.L([(-1.9,10.8),(1.9,10.8)],[.8,.8],GO,rund=.3)
    if gross: z.A(stern(0,4.6,2,.9),GO,rund=.7,ton=.1)
    a=z.bild()
    for x,y,w,h_ in((-4,6.2,1,3),(-3.5,7.4,1,2),(1.8,4.4,2,2),(3,5.8,1,1)): px(a,x,y,w,h_,"ffffff",.85 if x<0 else .6)
    return a
def flasche():
    z=Z();z.E(0,6,6,5.8,GL,rund=3,ton=-.04);z.A([(-5.4,6.6),(5.4,6.6),(4.6,3),(2,.9),(-2,.9),(-4.6,3)],BL,rund=3.4);z.A([(-5,6.6),(-2.4,7.4),(0,6.4),(2.6,7.3),(5,6.6),(0,5.8)],BL,ton=.4,schatten=0,kontur=False);z.A([(-1.6,11),(1.6,11),(1.4,14),(-1.4,14)],GL,rund=1);z.L([(-2.4,11.2),(2.4,11.2)],[1.2,1.2],GO,rund=.5);z.A([(-1.6,13.6),(1.6,13.6),(1.2,16),(-1.2,16)],GO,rund=.9);z.A(stern(0,4,2.4,1),["ffe070","fffbe0"],flach=.5);a=z.bild();px(a,-4.4,8,1,4,"ffffff",.9);return a
def wams(F,G,saum=None,fell=None,mitte=True):
    z=Z()
    for s in(-1,1): z.A([(s*2.8,13.8),(s*5.2,13.4),(s*7.6,8),(s*5.2,6.6),(s*3.6,9.6)],F,rund=1.6);z.A([(s*7.7,8.3),(s*5.1,6.9),(s*5.4,5.8),(s*8,7.2)],fell or G,rund=.7)
    z.A([(-3.2,14.4),(3.2,14.4),(3.9,9.4),(4.8,1.4),(2.2,.6),(0,1.4),(-2.2,.6),(-4.8,1.4),(-3.9,9.4)],F,rund=2.6)
    if mitte: z.D([(0,12),(0,2)],[.5,.5],F,ton=-.4)
    if fell: [z.E(x,13.6-abs(abs(x)-3)*.5,1.5,1.35,fell,rund=1) for x in(-3.2,-1.6,0,1.6,3.2)];[z.E(x,1.4,1.2,1,fell,rund=.8) for x in(-4,-2,0,2,4)]
    else: z.A([(-3,14.8),(-1.2,14.9),(0,12.6),(1.2,14.9),(3,14.8),(1,10.6),(-1,10.6)],G,rund=.7)
    z.R(-4,6.8,8,1.4,saum or LE,rund=.5);z.A([(-1,8.4),(1,8.4),(1,6.6),(-1,6.6)],GO,rund=.5);return z
def sternrobe(): z=wams(["8078b8","b8b4e0","e8e8ff","ffffff"],GO,R5("2c4ca0","5c8ce8","b8d8ff"));z.A(stern(0,3.8,1.7,.8),GO,rund=.6);return glanz(z.bild(),(-5,15.4,"b8d0ff"),(6,14.6,"ffe890"))
def stiefel(B,G,extra=None):
    z=Z()
    for dx,t in((3,-.2),(-1.6,0)): z.A([(dx-2,13),(dx+1.6,13),(dx+1.7,6),(dx+4.8,4),(dx+4.8,1.6),(dx-2.2,1.6),(dx-2.2,6)],B,rund=1.6,ton=t);z.R(dx-2.4,.7,7.4,1.2,LE if G is None else G,rund=.5,ton=t);z.R(dx-2.4,11.8,4.4,1.8,G or B,rund=.7,ton=t+.12);z.D([(dx-1.4,8.6),(dx+1.2,8.2)],[.5,.5],B,ton=-.35)
    if extra: extra(z)
    return z.bild()
def welle(z): z.L([(-4.6,4.6),(-2.8,6.2),(-1,4.8),(.8,6.2),(2.4,4.8)],[.9]*5,["b0fff0","ffffff"],rund=.4)
def flocke_(z): z.D([(-3.4,8.4),(-.4,8.4)],[.6,.6],WEI,ton=.3);z.D([(-1.9,10),(-1.9,6.8)],[.6,.6],WEI,ton=.3)
def ring(f,g=GO):
    z=Z();t=np.linspace(0,2*np.pi,40);z.L([(np.cos(q)*4.4,5+np.sin(q)*4.4) for q in t],[2.1]*40,g,rund=1);z.A([(-2.8,9.2),(2.8,9.2),(2,10.8),(-2,10.8)],g,rund=.7);z.A([(-3,12.8),(-1.6,15.2),(1.6,15.2),(3,12.8),(0,9.4)],f,rund=2);z.A([(-1.2,12.8),(1.2,12.8),(0,9.6)],f,ton=.24,schatten=0,kontur=False);z.D([(-1.8,14.2),(-.4,14.4)],[.8,.6],["ffffff"]);return z.bild()
def amulett(f,form=0,g=GO,riss=False):
    z=Z();z.L([(-5.4,15.6),(-4.4,11.6),(-1.6,8.8),(1.6,8.8),(4.4,11.6),(5.4,15.6)],[1]*6,g if not riss else LE,rund=.4)
    if form==0: z.A(stern(0,4.8,4.8,3.4,8),g,rund=1);z.E(0,4.8,3,3,f,rund=2.6);z.A(stern(0,4.8,2.1,.7,4),["ffffff"],flach=1,schatten=0,kontur=False)
    if form==1: z.A([(0,9.6),(4,6.6),(3,2),(0,.4),(-3,2),(-4,6.6)],g,rund=1);z.A([(0,8.4),(2.8,6.2),(2.1,2.8),(0,1.6),(-2.1,2.8),(-2.8,6.2)],f,rund=2.2);z.D([(-1.2,6.4),(-.2,7)],[.8,.5],["ffffff"])
    if form==2: z.E(0,5,4.6,4.6,g,rund=1.4);z.E(0,5,3.2,3.2,f,rund=2);z.A([(0,3),(-1.7,5),(-1,6.4),(0,5.6),(1,6.4),(1.7,5)],RO,rund=.8)
    if riss: z.A([(-.4,10),(.8,6.6),(-.4,4.6),(.6,.2),(1.6,.2),(.8,4.6),(2,6.8),(.8,10)],["181420"],flach=1,schatten=0)
    return z.bild()
def eis():
    z=Z();E_=["3878c8","70b8f0","c0ecff","ffffff"]
    for g in(90,30,150): c=lambda r,o=0:(np.cos(np.radians(g+o))*r,8+np.sin(np.radians(g+o))*r);z.L([c(-7.4),c(7.4)],[1.6,1.6],E_,rund=.8,ton=.08)
    for g in range(30,390,60):
        c=lambda r,o=0:(np.cos(np.radians(g+o))*r,8+np.sin(np.radians(g+o))*r)
        for sg in(-1,1): z.L([c(4.2),c(6.4,sg*22)],[1.2,.9],E_,rund=.6,ton=.1)
    z.A(stern(0,8,2.6,2.2,6),E_,rund=1.2,ton=.15);return glanz(z.bild(),(6,15,"c0ecff"))
def sanduhr():
    z=Z();z.A([(-4.4,13.6),(4.4,13.6),(4,10.6),(.7,8),(4,5.4),(4.4,2.4),(-4.4,2.4),(-4,5.4),(-.7,8),(-4,10.6)],GL,rund=2.6,ton=-.02);z.A([(-3.4,11.4),(3.4,11.4),(.4,8.4),(-.4,8.4)],GO,rund=1.4);z.L([(0,8.6),(0,4)],[.6,.6],GO);z.A([(-3.6,2.6),(0,5.4),(3.6,2.6)],GO,rund=1.2)
    for y in(1.6,14.4): z.A([(-5.8,y-1),(5.8,y-1),(5.8,y+1),(-5.8,y+1)],HO,rund=.9)
    for x in(-5,5): z.L([(x,2),(x,14)],[1,1],HO,rund=.5)
    a=z.bild();px(a,-3.2,12.6,1,3,"ffffff",.8);return glanz(a,(6.4,12,"a0e8ff"))
def strahl():
    z=Z();r=lambda p:rot(p,-45,(0,8));z.L(r([(0,-8.4),(0,8.4)]),[4.6,4.6],["d8a020","ffd850","fff4b0"],rund=2,ton=.05);z.L(r([(0,-8.4),(0,8.4)]),[2.2,2.2],["fff4c0","ffffff"],flach=.8,schatten=0,kontur=False);a=z.bild();return glanz(a,(-5.6,11.4,"ffe880"),(5.6,4.4,"ffe880"),(-1.4,14.6,"ffe880"))
def erde():
    z=Z();E_=R5("4c3420","805c38","bc9460")
    for p,t in(([(-6.6,4),(-5.6,8.6),(-3,9.4),(-1.6,5)],0),([(1.6,5),(2.8,10.6),(5.4,9),(6.8,4)],-.05),([(-2.6,5),(-1.4,13.6),(.6,14.8),(2.4,10.6),(3,5)],.05)): z.A(p,R5("4c4858","807c90","bcb8cc"),rund=1.8,ton=t)
    z.E(0,3.4,7.6,2.8,E_,rund=2);z.A([(-6,3.6),(-3,4.4),(-1,3.2),(1.6,4.6),(4,3.4),(6,3.8),(3,2.4),(.6,3),(-2,1.9)],["200c08","581c0c","e06020"],rund=.8,flach=.4,schatten=0);return z.bild()
def pfeil(sp,fe,flamme_=False):
    z=Z();r=lambda p:rot(p,-45,(0,8));z.L(r([(0,-6),(0,5)]),[1.1,1.1],HO,rund=.5);z.A(r([(-1.9,4),(0,9),(1.9,4),(0,5)]),sp,rund=1.2,ton=.1)
    for sg in(-1,1): z.A(r([(sg*.3,-3.4),(sg*2.2,-4.8),(sg*2.2,-8),(sg*.3,-6.6)]),fe,rund=.8,ton=.05*sg)
    if flamme_: z.A(r([(-2.4,3),(-3,6),(-1.4,8.4),(0,11),(1.2,8.6),(3,6.4),(2.2,3),(0,2)]),["d03010","ff7820","ffc040"],True,rund=1.6,ton=.05);z.A(r([(-1,4),(0,8),(1,4)]),["fff0a0","ffffff"],flach=.8,schatten=0,kontur=False)
    return z.bild()
def koecher():
    z=Z()
    for x,h in((-2,15.6),(0,14.8),(2,15.8)): z.L([(x*.8,8),(x,h-1.4)],[.8,.8],HO,rund=.4);z.A([(x-1.1,h-2.6),(x-1,h-.4),(x,h-1),(x+1,h-.4),(x+1.1,h-2.6)],RO,rund=.6)
    z.A([(-3.6,11.6),(3.6,11.6),(2.9,.8),(0,.1),(-2.9,.8)],LE,rund=2.6);z.L([(-3.7,11),(3.7,11)],[1.5,1.5],GO,rund=.6);z.L([(-3.2,3.6),(3.2,3.6)],[1.1,1.1],GO,rund=.5);z.D([(-1.8,9.4),(-1.4,4.8)],[.4,.4],LE,ton=.35);return z.bild()
def beutel():
    z=Z();z.A([(-2.6,11),(-5.4,8.4),(-6.6,4.4),(-4.6,1),(0,.2),(4.6,1),(6.6,4.4),(5.4,8.4),(2.6,11)],LE,True,rund=4);z.A([(-3,11),(-3.6,14.2),(-1.4,13),(0,15),(1.4,13),(3.6,14.2),(3,11)],LE,rund=1.2,ton=.08);z.L([(-3.1,11),(3.1,11)],[1.1,1.1],GO,rund=.4);z.E(0,5,2.7,2.7,["181c30","3c4468","9098c0"],rund=2);z.L([(1.4,7),(2.6,8.4)],[.6,.5],HO);return glanz(z.bild(),(2.8,9,"ffc040"))
def wetzstein():
    z=Z();z.A([(-7,5.2),(-5,7.6),(7,7.6),(7,2.6),(5,.8),(-7,.8)],ST,rund=1.6,ton=-.1);z.A([(-7,5.2),(-5,7.6),(7,7.6),(5,5.2)],ST,ton=.24,schatten=0,rund=1);z.L([(-5.6,9),(6.6,14.6)],[2.2,.8],ST,rund=.9,ton=.2);z.L([(-7.4,8.2),(-5.4,9.1)],[2,2],LE,rund=.7);return glanz(z.bild(),(1,10,"ffe080"),(3.4,9.4,"ffb040"))
def lang_(): return glanz(klinge(["58a0f0","a8d8ff","ffffff"],GO,LE,BL,1.1,14.4).bild(),(6.4,13,"b8e0ff"))
def fokus():
    z=Z();z.L([(-6,1),(1.4,9)],[1.5,1.3],HO,rund=.6)
    for sg in(-1,1): z.L([(1.2,8.8),(3+sg*2.4,10.6-sg*2.2),(3.8+sg*2.6,14-sg*1.8)],[1.2,1.1,.3],GO,rund=.6)
    z.E(4,12,2.9,2.9,["207888","40c8d8","b0ffff","ffffff"],rund=2.2);a=z.bild();px(a,2.8,13.4,2,1,"ffffff");return glanz(a,(-1,13.6,"a0f8ff"))
def barren(f):
    z=Z()
    for x,y,t in((3,1,-.12),(-3.6,1,0),(-.4,5.6,.06)): z.A([(x-4,y),(x+4,y),(x+3,y+3),(x-3,y+3)],f,rund=1.2,ton=t-.06);z.A([(x-3,y+3),(x+3,y+3),(x+2.2,y+4.4),(x-2.2,y+4.4)],f,ton=t+.26,schatten=0,rund=.8)
    return z.bild()
def erz():
    z=Z();z.A([(-6.8,3.4),(-5.4,8.6),(-1.6,11.6),(3.4,11),(6.8,6.6),(6,2),(2,.4),(-4,.6)],R5("241c40","483c74","7c6cb0"),rund=3.4)
    for p in([(-5.4,8.4),(-1.6,11.4),(-.6,7)],[(3.4,10.8),(6.6,6.6),(2.2,6)]): z.A(p,R5("241c40","483c74","7c6cb0"),ton=.2,schatten=0,kontur=False,flach=.5)
    for x,y,r_ in((-3,5.4,2),(2.4,8,1.6),(3.4,3.4,1.9),(-1,2.4,1.1)): z.A(stern(x,y,r_,r_*.5,4),["f0a020","ffe060","fffbd0"],rund=.8,ton=.1)
    return glanz(z.bild(),(-4,12.6,"ffe890"))
def leder():
    z=Z();z.A([(-3.4,12.6),(-6.8,15),(-7.4,12.4),(-4.8,9.4),(-4.8,6.4),(-7.4,3.4),(-6,1),(-3,3.2),(0,1.4),(3,3.2),(6,1),(7.4,3.4),(4.8,6.4),(4.8,9.4),(7.4,12.4),(6.8,15),(3.4,12.6),(0,13.6)],R5("6c4424","a87844","dcb47c"),rund=2);[z.E(x,y,r_,r_*.7,R5("4c2c14","7c5030","a87844"),flach=.6,schatten=0,kontur=False) for x,y,r_ in((-1.6,9.4,1.4),(2,7.4,1.7),(-1,5,1.1))];return z.bild()
def mondblume():
    z=Z();z.L([(.4,.4),(0,4),(0,7)],[.9,.9,.8],GR,rund=.4);z.A([(0,3),(3.4,4.4),(4.6,3),(2.4,1.8)],GR,True,rund=1)
    for i in range(6): g=60*i+90;z.A(rot([(0,0),(1.9,2.2),(1.4,4.8),(0,5.6),(-1.4,4.8),(-1.9,2.2)],g-90,(0,9.8)),["9098d8","d0d8ff","ffffff"],True,rund=1.6,ton=.05)
    z.E(0,9.8,1.7,1.7,GO,rund=1);return glanz(z.bild(),(6,14.6,"d0d8ff"))
def brief(s=RO,offen=False):
    z=Z();P_=["b09c78","e0d0ac","fff4d8","ffffff"];z.A([(-7,12.4),(7,12.4),(7,2.4),(-7,2.4)],P_,rund=1.6,ton=.02);z.A([(-7,2.4),(0,8.4),(7,2.4)],P_,rund=1.4,ton=.1,schatten=.3);z.A([(-7,12.4),(7,12.4),(0,6)],P_,rund=1.4,ton=.14);z.E(0,6.8,1.9,1.9,s,rund=1.2);z.A(stern(0,6.8,1,.5),s,ton=.3,schatten=0,kontur=False);return z.bild()
def rolle_(inh="linien",s=RO):
    z=Z();P_=["b08c58","e0c890","f8ecc4","fffbe8"];z.A([(-5.6,13),(5.6,13),(5.4,3),(-5.4,3)],P_,rund=1.6,flach=.3,ton=.08)
    if inh=="linien": [z.D([(-3.6,y),(3.4 if i%2 else 2.2,y)],[.6,.6],["804c30"]) for i,y in enumerate((11,9.2,7.4,5.6))]
    if inh=="plan":
        for x,y,w,h in((-4,8.4,3,3),(-.4,8.8,4,2.4),(-2.6,4.4,4.6,2.8)): z.A([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],BL,rund=.6,ton=-.05,schatten=.1)
        z.D([(-1,10),(-.4,10)],[.6,.6],["804c30"]);z.D([(-2,8.4),(-1.4,7)],[.6,.6],["804c30"]);z.E(3.6,5.4,.8,.8,RO)
    if inh=="wirbel": t=np.linspace(0,4.6*np.pi,30);z.L([(np.cos(q)*(.3+q*.24),8+np.sin(q)*(.3+q*.24)) for q in t],[.8]*30,BL,rund=.4)
    if inh=="siegel": [z.D([(-3.6,y),(3,y)],[.6,.6],["804c30"]) for y in(11,9.2,7.4)];z.E(2,5,1.7,1.7,s,rund=1.1)
    for y in(14,2): z.L([(-6.6,y),(6.6,y)],[2.2,2.2],P_,rund=1,ton=-.06);[z.E(x,y,1,1.3,HO,rund=.7) for x in(-7,7)]
    return z.bild()
def muschel():
    z=Z();M=R5("b06070","f0a0a0","ffdcd0");z.A([(-2,1.4),(2,1.4),(3,3),(-3,3)],M,rund=1);z.A([(0,2),(-5,4.4),(-7,8.6),(-5.6,12.4),(-2.4,14.4),(2.4,14.4),(5.6,12.4),(7,8.6),(5,4.4)],M,True,rund=3.4);[z.D([(x*.12,3),(x,13.2-abs(x)*.45)],[.35,.6],M,ton=-.38) for x in(-4.6,-2.2,0,2.2,4.6)];return z.bild()
def note():
    z=Z();N_=NAC;z.L([(-1.8,3.4),(-1.8,13.6)],[1.2,1.2],N_,rund=.5);z.L([(4.6,4.8),(4.6,14.8)],[1.2,1.2],N_,rund=.5);z.A([(-2.3,14.4),(5.2,15.8),(5.2,13),(-2.3,11.6)],N_,rund=1,ton=.05);z.E(-3.6,3,2.5,1.9,N_,rund=1.5);z.E(2.8,4.4,2.5,1.9,N_,rund=1.5);return glanz(z.bild(),(-5.6,12,"c0b0ff"))
def gewuerz():
    z=Z();z.A([(-6.8,7.4),(6.8,7.4),(5.8,3),(3.4,.8),(-3.4,.8),(-5.8,3)],R5("5c3c20","98683c","d4a464"),True,rund=3);z.L([(-6.8,7.4),(6.8,7.4)],[1.3,1.3],GO,rund=.6);z.A([(-5.6,8),(-3,11.6),(0,14.2),(3,11.4),(5.6,8)],["a03010","e06018","ffa040"],True,rund=2.6);z.D([(-2,11),(0,12.8),(1.6,11.2)],[.5,.7,.5],["ffd080"]);return z.bild()
def feder():
    z=Z();r=lambda p:rot(p,-42,(0,8));z.A(r([(0,-5),(-2.4,-2.6),(-3,1.6),(-2,6),(.6,9.4),(2.4,5.4),(2.6,.6),(1.8,-3)]),GO,True,rund=1.8,ton=.06);z.L(r([(0,-8.6),(.1,0),(.5,8)]),[.8,.6,.3],["a86810","e0a020"],rund=.3);[z.D(r([(.1,y),(sg*2.2,y+1.8)]),[.3,.4],GO,ton=-.36) for y in(-3,-.6,1.8,4.2) for sg in(-1,1)];return z.bild()
def schluessel(f,s,bart=0):
    z=Z();t=np.linspace(0,2*np.pi,30)
    if bart==2: z.A(stern(-4,9,4,3,6),f,rund=1.2);z.E(-4,9,1.6,1.6,s,rund=1.1)
    else: z.L([(np.cos(q)*2.9+-4,9+np.sin(q)*2.9) for q in t],[1.9]*30,f,rund=.8);s and z.E(-4,9,1.4,1.4,s,rund=1)
    z.L([(-.9,9),(7,9)],[1.8,1.8],f,rund=.8);[z.R(x-.5,9-h-.4,1.3,h,f,rund=.5) for x,h in((3.2,3),(5.2,2.2),(6.6,3.4))];return z.bild()
def fragment():
    z=Z();t=np.linspace(-.6,3.6,24);z.L([(np.cos(q)*4+-.4,8+np.sin(q)*4) for q in t],[2.6]*24,GO,rund=1.1);z.L([(3,6),(6.4,4.4),(6.8,2.6)],[2,1.8,.4],GO,rund=.8);return z.bild()
def kompass():
    z=Z();z.E(0,7.4,7,7,GO,rund=1.8);z.E(0,7.4,5.3,5.3,["b0a890","e8e0c8","fffbec","ffffff"],rund=2,flach=.4,ton=.08);z.A(rot([(0,4.6),(1.4,0),(-1.4,0)],-30,(0,7.4)),RO,rund=.8);z.A(rot([(0,-4.6),(1.4,0),(-1.4,0)],-30,(0,7.4)),BL,rund=.8);z.E(0,7.4,.8,.8,GO,rund=.5);z.E(0,15,1.3,1,GO,rund=.6);return z.bild()
def altsiegel():
    z=Z();z.E(0,8,7,6.8,R5("4c3420","8c6438","c89c60"),rund=2.4);z.E(0,8,4.7,4.6,["8c2c08","d85c18","ff9c40","ffd080"],rund=2.8);z.A(stern(0,8,3,1.2,4),["ffe0a0","ffffff"],flach=.7,schatten=.2);z.A([(3,14.6),(1.6,11.4),(3.4,9),(2.4,8.6),(.8,11.4),(1.8,14.8)],["1c1008"],flach=1,schatten=0);return z.bild()
def spieluhr():
    z=Z();z.A([(-6.4,7.4),(6.4,7.4),(6,.8),(-6,.8)],HO,rund=2);z.A([(-6.8,8),(-6,12.8),(6,12.8),(6.8,8)],HO,rund=1.8,ton=.08);z.L([(-6.6,7.8),(6.6,7.8)],[1.1,1.1],GO,rund=.5);z.R(-1.4,5.6,2.8,3,GO,rund=.8);z.L([(6.4,4),(8,4),(8,6.4)],[.9,.9,.9],ST,rund=.4);z.D([(-4,3.4),(-4,6)],[.6,.6],GO,ton=.2);z.E(-4.6,3.2,.8,.6,GO);z.E(0,14.6,1.4,1.2,["ffb0c8","ffffff"],rund=.8);return z.bild()
def kiste():
    z=Z();K_=R5("241840","4c3480","7c60b8");z.A([(-6.8,11.4),(6.8,11.4),(6.4,.8),(-6.4,.8)],K_,rund=2.2);z.A([(-7.2,14),(7.2,14),(7,10.6),(-7,10.6)],K_,rund=1.4,ton=.1);z.R(-1,.8,2,13.2,GO,rund=.6);z.R(-6.8,5.4,13.6,1.8,GO,rund=.6);z.E(0,6.4,2.2,2.2,RO,rund=1.4);z.A(stern(0,6.4,1.1,.5,4),["ffd0e0"],flach=1,schatten=0,kontur=False);return z.bild()
def sterne(f,fr=False):
    z=Z();P=stern(0,8,8,3.7);z.A(P,f,rund=3)
    for i in range(5): g=90+72*i;z.A([(0,8),(np.cos(np.radians(g))*7.8,8+np.sin(np.radians(g))*7.8),(np.cos(np.radians(g-36))*3.5,8+np.sin(np.radians(g-36))*3.5)],f,ton=-.16 if i in(0,3,4) else .12,flach=.6,schatten=0,kontur=False)
    if fr: z.A([(1,8.4),(8.6,11.6),(8.6,-1),(2,-1),(-.4,4.6)],["15131f"],flach=1,schatten=0)
    a=z.bild()
    if fr:
        m=maske([tr(*q) for q in [(1.3,8.2),(9.4,11.8),(9.4,-2),(2.2,-2),(-.2,4.6)]],False);k=puppe.S//2;m=m.reshape(m.shape[0]//k,k,m.shape[1]//k,k).mean((1,3))>.3;a[m]=0
    else: px(a,-1,9.4,3,3,"ffffff")
    return a
def siegel(f):
    z=Z();z.E(0,8,7.6,7.6,GO,rund=1.6);z.E(0,8,6,6,[f[0],f[1],f[1]],rund=2,ton=-.25);z.A(stern(0,8,5.6,2.6),f,rund=2.2,ton=.12);a=z.bild();px(a,-.6,9.6,2,2,"ffffff",.8);return a
def sternsiegel(): z=Z();z.E(0,8,7.8,7.8,GO,rund=1.6);z.E(0,8,6.2,6.2,NAC,rund=2);z.A(stern(0,8,5.8,2,8),["58c0e8","b0f0ff","ffffff"],rund=2);z.E(0,8,1.6,1.6,GO,rund=1);return glanz(z.bild(),(5.4,14,"ffffff"))
def herz(teil=False):
    z=Z();P=[(0,1),(-5,5.6),(-7.4,9.6),(-6.4,13.2),(-3.4,14.6),(0,12),(3.4,14.6),(6.4,13.2),(7.4,9.6),(5,5.6)]
    z.A(P,RO if not teil else ["5c1028","a02038","d83848"],True,rund=4)
    if teil: z.A([(0,1),(-5,5.6),(-7.4,9.6),(-6.4,13.2),(-3.4,14.6),(0,12),(1,8.6),(-1,6),(.6,3.6)],RO,rund=3,ton=.1);z.D([(0,12),(1,8.6),(-1,6),(.6,3.6),(0,1.2)],[.7]*5,["3c0818"])
    z.D([(-4.8,11.4),(-3.4,12.8)],[1.6,1.2],["ffffff"]);return z.bild()
def muenze(f=GO,alt=False):
    z=Z();z.E(.6,7.6,6.4,7,f,rund=1.4,ton=-.2);z.E(-.4,8,6.4,7,f,rund=1.6)
    z.E(-.4,8,4.6,5.2,f,rund=1,ton=-.12,schatten=.2)
    if alt: z.A([(-1.8,9.6),(1,9.6),(1,6.4),(-1.8,6.4)],["1c1420"],flach=1,schatten=0);[z.D(p,[.6,.6],f,ton=.3) for p in([(-3.8,8),(-3,8)],[(2.2,8),(3,8)],[(-.4,11.6),(-.4,12.2)],[(-.4,3.8),(-.4,4.4)])]
    else: z.A(stern(-.4,8,3.3,1.5),f,rund=1,ton=.2)
    return z.bild()
def artefakt():
    z=Z();z.A([(-3.4,1.6),(-4.6,8),(-3,13.4),(0,15.2),(3,13.4),(4.6,8),(3.4,1.6)],GO,True,rund=2.4);z.A([(-2.2,4),(-2.8,8),(-1.8,11.6),(0,12.8),(1.8,11.6),(2.8,8),(2.2,4)],["186878","38b8c8","a8ffff","ffffff"],True,rund=2);z.R(-5.4,.4,10.8,1.8,GO,rund=.7,ton=-.05);z.A(stern(0,8.2,1.9,.6,4),["ffffff"],flach=1,schatten=0,kontur=False);return z.bild()
def wiederkristall():
    z=Z();P_=R5("a03078","f078b8","ffd0e8")
    for p,t in(([(3,.8),(2.6,6),(4.8,9),(6.6,5.6),(5.8,1.4)],-.1),([(-3.4,.8),(-6,2.4),(-6.2,6),(-4.2,8.4),(-2.4,5)],-.05),([(-2.8,.6),(-3.6,9),(0,15.6),(3.6,9.6),(2.8,.6)],0)): z.A(p,P_,rund=2,ton=t)
    z.A([(-2.8,.6),(-3.6,9),(0,15.6),(-.6,8.6),(-.2,.6)],P_,ton=.24,schatten=0,kontur=False,flach=.6);z.A([(0,8.6),(-1.6,7.2),(-1,5.4),(0,4.4),(1,5.4),(1.6,7.2)],["ffffff"],flach=1,schatten=0,kontur=False) if 0 else None;return glanz(z.bild(),(5.4,12.6,"ffc0e0"),(-5.6,11.6,"ffc0e0"))
E_=lambda n:getattr(d,n)
ALLE={"sword":holzschwert,"iron_sword":E_("eisenschwert"),"star_sword":sternschwert,"star_blade":sternklinge,"sun_blade":E_("sonnenklinge"),"broken_blade":bruchklinge,"knife":messer,"shield":holzschild,"iron_shield":eisenschild,"mirror_shield":E_("spiegelschild"),"lightbow":bogen,"star_bow":E_("sternenbogen"),"bomb":E_("bombe"),"hook":haken,"hammer":hammer,"lantern":E_("laterne"),"rod":angel,"gold_rod":lambda:angel(True),
"shadow_cloak":lambda:umhang(SCH,R5("a02070","f050a8","ffc0e0")),"wind_cloak":lambda:umhang(R5("1c5c50","50b098","b0f0d8"),BL),"light_cloak":lambda:umhang(R5("b08830","f0d068","fffbd8"),WEI),"potion_s":lambda:trank(RO),"potion_l":lambda:trank(RO,True,GO),"mana_s":lambda:trank(BL),"mana_flask":flasche,"soup":E_("eintopf"),
"clothes":lambda:wams(R5("1c3c74","2c68ac","5ca4dc"),RO).bild(),"leather":lambda:wams(R5("4c2814","885028","c48c50"),R5("5c3418","a87040","e0b070"),HO).bild(),"frostcoat":lambda:wams(R5("3c6c98","78b4d8","c0ecfc"),GO,LE,["a0b0d0","dce8f8","ffffff"]).bild(),"firerobe":E_("feuerrobe"),"star_robe":sternrobe,
"boots":lambda:stiefel(R5("4c2c1c","84502c","c08850"),None),"tide_boots":lambda:stiefel(TUER,GO,welle),"storm_boots":E_("sturmstiefel"),"frost_boots":lambda:stiefel(EIS,["a0b0d0","dce8f8","ffffff"],flocke_),"ring_str":lambda:ring(RO),"ring_life":lambda:ring(R5("a03078","f078b8","ffd0e8")),"ring_treasure":lambda:ring(R5("a05810","f0a030","ffe090")),"ring_shadow":lambda:ring(SCH,ST),
"amulet":lambda:amulett(BL),"amu_wise":lambda:amulett(LI,1),"amu_soul":lambda:amulett(R5("1c8060","60e0a8","d8fff0"),1,ST),"medallion":lambda:amulett(R5("a07020","f0c050","fff0b0"),2),"broken_amulet":lambda:amulett(R5("185c38","40a868","a0f0b0"),1,LE,True),"fire":E_("flamme"),"frost":eis,"chrono":sanduhr,"ray":strahl,"earth":erde,
"arrow":lambda:pfeil(ST,RO),"arrow_fire":lambda:pfeil(ST,GO,True),"arrow_frost":lambda:pfeil(["3878c8","70c0f0","d0f4ff","ffffff"],WEI),"quiver":koecher,"bombbag":beutel,"whet1":wetzstein,"long":lang_,"focus":fokus,"iron":lambda:barren(R5("444858","747c90","acb4c8")),"steel":lambda:barren(R5("345080","6c94c8","c8e4ff")),"star_ore":erz,"magic_crystal":E_("kristall"),"hide":leder,"herb":E_("kraut"),
"moonflower":mondblume,"letter":brief,"reply":lambda:rolle_("siegel",BL),"seal_shadow":lambda:siegel(LI),"seal_fire":lambda:siegel(R5("a02808","f06820","ffc070")),"seal_earth":lambda:siegel(R5("6c4818","b88c38","f0d080")),"seal_wind":lambda:siegel(R5("187850","48c890","c0ffe0")),"seal_time":lambda:siegel(R5("186880","40b8d8","c0f8ff")),"seal_water":lambda:siegel(R5("1c3ca8","4c80f0","b8d8ff")),"seal_light":lambda:siegel(R5("a87c10","f8d040","fffbc0")),
"shell":muschel,"note":note,"spice":gewuerz,"feather":feder,"spin_scroll":lambda:rolle_("wirbel"),"scroll":rolle_,"dmap":lambda:rolle_("plan"),"key":lambda:schluessel(ST,None),"big_key":lambda:schluessel(GO,RO),"vault_key":lambda:schluessel(GO,LI,2),"village_key":lambda:schluessel(R5("4c3018","84582c","b88850"),None),"ruin_key":lambda:schluessel(R5("5c5c40","94946c","d0d0a8"),TUER,2),"key_frag":fragment,"compass":kompass,"old_seal":altsiegel,"old_map":E_("karte"),"heirloom":spieluhr,"sealed_box":kiste,
"star_fragment":lambda:sterne(R5("186880","40b8d8","c0f8ff"),True),"star_seal":sternsiegel,"star_shard":lambda:sterne(["2868b0","58b0f0","a8e4ff","ffffff"]),"heart_piece":lambda:herz(True),"heart":herz,"revive":wiederkristall,"old_coin":lambda:muenze(R5("5c3818","986434","d8a468"),True),"coin":muenze,"artifact":artefakt}
if __name__=="__main__":
    I=json.load(open("data/icons.json"));n=max(I.values())+1;alt=Image.open("assets/sprites/icons.png").convert("RGBA");C=alt.resize((n*32,32),0);puppe.S=16;it=json.load(open("data/items.json"))
    for k,f in ALLE.items():
        if k not in I: print("kein Platz",k);continue
        puppe.W,puppe.H=16,18;C.paste(Image.fromarray(f()).crop((0,0,32,32)),(I[k]*32,0))
    fehlt=[k for k in list(it)+["coin","heart","scroll"] if k not in ALLE];print("fehlt:",fehlt);C.save("assets/hd/sprites/icons.png",optimize=True)
    T=Image.new("RGBA",(20*72,((len(ALLE)-1)//20+1)*72),(34,30,58,255))
    for i,k in enumerate(ALLE):
        if k in I: T.alpha_composite(C.crop((I[k]*32,0,I[k]*32+32,32)).resize((64,64),0),(i%20*72+4,i//20*72+4))
    T.save("/tmp/sym.png")
