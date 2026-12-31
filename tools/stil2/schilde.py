"""Kaels Schilde (worn.png) und die Lichtpfeile. Spalten: Rücken von vorn, von hinten, von der Seite; Block vorn, hinten, Seite. Zeilen: fünf Schilde."""
import figuren as fg,puppe,tiere,os,schraeg
from rig import *
from PIL import Image
AUS="assets/hd/sprites/";HO=ramp5("5c341c","8c5830","c89458");ST=ramp5("3c4868","7c88a8","c0cce0");GO=ramp5("9c6018","e0a830","ffe070")
ART=[(HO,ramp5("3c2814","6c4820","a87c44"),ST),(ST,GO,GO),(["5878c0","a8d0f8","f0f8ff","ffffff"],["7c50b8","c898f0","f4d8ff"],["d090f0","ffffff"]),(["2c5078","5890c0","b0dcf8","ffffff"],["88a8c8","d8ecfc","ffffff"],["d8ecfc","ffffff"]),(["1c2c78","3c58c0","88a8ff","ffffff"],GO,GO)]
def flaeche(s,a,cy):
    F,R,W=a;S=lambda k:[(-5.7*k,cy+5.6*k),(0,cy+6.5*k),(5.7*k,cy+5.6*k),(5.5*k,cy-.4*k),(3.4*k,cy-4.6*k),(0,cy-6.9*k),(-3.4*k,cy-4.6*k),(-5.5*k,cy-.4*k)]
    s.A(S(1),R,rund=1);s.A(S(.8),F,rund=2.6)
    if F is HO: [s.D([(x,cy+4.4),(x*.8,cy-3.4)],[.35,.35],F,-.42) for x in(-2.6,2.6)]
    s.L([(0,cy+5.4),(0,cy-5.4)],[1.5,1.3],W,rund=.6);s.L([(-4.4,cy+1),(4.4,cy+1)],[1.4,1.4],W,rund=.6);s.E(0,cy+1,1.7,1.7,W,rund=1.2,ton=.08)
def kante(s,a,cx,cy,m):
    F,R,W=a;q=lambda x,y:(cx+x*m,cy+y)
    s.A([q(-1.1,6),q(.6,6),q(1.9,2.7),q(2.05,-.5),q(1.25,-4),q(-.5,-6.8),q(-1.2,-3.6),q(-.7,0),q(-.7,3)],R,rund=1.3);s.D([q(1.05,3.4),q(1.3,0),q(.65,-3.6)],[.6,.7,.4],F,.12);s.E(*q(2.1,.8),1,1.6,W,rund=.8,ton=.05)
def worn():
    s=fg.kael("",0,0);Sh=s.SH-.75;Z=[]
    for a in ART:
        z=[]
        for c in range(6):
            s.z=Puppe();s.st=[];s.dx=0;s.dy=-.6 if c>2 else 0;s.ri=c%3
            if c==0: flaeche(s,a,Sh-3.4)
            if c==1: flaeche(s,a,Sh-4.9);Y=s.SH;s.L([(-.8,Y-1.0),(-1.3,Y-3.6),(-1.2,Y-6.2)],[1.6,1.9,.9],"tuch",ton=-.05);s.L([(.7,Y-1.0),(1.1,Y-3.1),(1.4,Y-5.0)],[1.4,1.6,.8],"tuch",ton=.03);s.E(0,Y-.7,1.5,1.2,"tuch",rund=1,ton=.08)
            if c==2: kante(s,a,-4.,Sh-3.5,-1)
            if c==3: flaeche(s,a,Sh-4.6)
            if c==4: flaeche(s,a,Sh-3.6)
            if c==5: kante(s,a,5.6,Sh-4,1)
            z.append(raster(s.z,2))
        # schräg: Rücken von vorn und von hinten, Block von vorn und von hinten
        for h,cx,cy,k,m in((0,-3.0,-3.6,0,.74),(1,-1.4,-5.2,1,.8),(0,3.4,-4.8,2,.84),(1,4.2,-2.8,3,.8)):
            q=schraeg.neu("",0,0);q.h=h;q.ri=h;q.z=Puppe();q.st=[];q.dx=0;q.dy=-.6 if k>1 else 0;q.haende=[];g=(.09 if k in(0,3) else -.09)
            q._w=lambda P,cx=cx,m=m,g=g,y0=Sh+cy:[(x*m+cx,y+x*g) for x,y in P]
            flaeche(q,a,Sh+cy)
            if k==1:      # Schal: Knoten am Hals, nur die Enden hängen über den Schild
                del q._w;Y=s.SH;q.L([(-1.5,Y-1.0),(-2.3,Y-3.6),(-2.7,Y-6.2)],[1.6,1.9,.9],"tuch",ton=-.05);q.L([(-.7,Y-1.0),(-.9,Y-3.1),(-.6,Y-5.0)],[1.4,1.6,.8],"tuch",ton=.03);q.E(-1.1,Y-.7,1.5,1.2,"tuch",rund=1,ton=.08)
            z.append(raster(q.z,2))
        Z.append(np.concatenate(z,1))
    W=np.concatenate(Z,0);Image.fromarray(W).save(AUS+"worn.png",optimize=True);Image.fromarray(W[::2,::2]).save("assets/sprites/worn.png")
def pfeil(art,i):
    puppe.W,puppe.H,puppe.S=28,16,8;z=tiere.T();y=6;f=sin(i*pi/2);L=[["1c58c0","48a8f8","a8ecff","ffffff"],["b06808","f0b020","ffec80","ffffff"],["3870c0","78c0f0","d0f4ff","ffffff"]][art];sp=[["2868d0","58b4f8","a8ecff"],["c07810","f8c030","fff0a0"],["4888d0","90d0f8","e0faff"]][art]
    for k,(o,l) in enumerate(((0,12.6),(2.1,8.6),(-2.1,9.4))): z.L([(-1-(k>0)*1.5,y+o*.5),(-l*.6,y+o+f*.5*(1 if k%2 else -1)),(-l-f*.6,y+o*1.2-f*.6)],[1.5-(k>0)*.5,1-(k>0)*.3,.2],sp,rund=.6,kontur=False,schatten=0,ton=-.05)
    if art<2:
        z.L([(-5,y),(6,y)],[1.2,1.2],["c08020","f8d060","fff8c8"],rund=.6);[z.A([(-2.6,y),(-4.4,y+g*2.7),(-7.4,y+g*2.9),(-5.6,y)],L,rund=.9,ton=.05) for g in(-1,1)]
        z.A([(5,y+2.7),(12,y),(5,y-2.7),(6.4,y)],L,rund=1.2,ton=.12);z.A([(6.6,y+.9),(10.4,y),(6.6,y-.9)],["ffffff"],flach=1,schatten=0,kontur=False)
    else:      # Frost: Eissplitter statt Pfeil
        [z.A([(-3,y+g*.6),(-4.6,y+g*3.6),(1.6,y+g*1.8)],L,rund=.9,ton=-.04) for g in(-1,1)];z.A([(-6,y),(-1,y+2.7),(4,y+2),(12,y),(4,y-2),(-1,y-2.7)],L,rund=1.8,ton=.04);z.A([(-6,y),(-1,y+2.7),(4,y+2),(12,y),(0,y+.3)],L,ton=.2,schatten=0,kontur=False,flach=.6)
    z.P(-8+i*1.7,y+3.6,1,1,"ffffff");z.P(-3-i*1.7,y-3.4,1,1,"ffffff");a=z.bild();puppe.W=puppe.H=32;return a
# --- Schilde der Gegner: Block von vorn, hinten, Seite; Kante für den freien Arm, wenn die Deckung offen ist
GEG=[(ramp5("682028","a83840","e87068"),ST,GO),(ramp5("7c4c14","b88028","f0c860"),ramp5("5c3410","986020","d8a040"),GO),(["6888b0","b0d0ec","ffffff"],GO,GO),(["341c58","6838a0","b080f0"],["505870","98a4c0","e0e8f8"],["60c0d8","c8ffff"]),(["120c20","281c40","483468"],["301c4c","5c3888","9868c8"],["a02060","ff50a0"])]
def gegner():
    s=fg.kael("",0,0);Sh=s.SH-.75;Z=[]
    for n,a in enumerate(GEG):
        z=[]
        for c in range(4):
            s.z=Puppe();s.st=[];s.dx=0;s.dy=-.6 if c<3 else 0
            if c<2:
                cy=Sh-(4.6,3.6)[c];flaeche(s,a,cy)
                if n==1 and c==0: s.E(0,cy+1,3.6,3.6,["a8a498","e8e4d8","ffffff"],rund=1);s.L([(0,cy+1),(0,cy+3.6)],[.7,.6],["302018"]*3);s.L([(0,cy+1),(1.9,cy+.2)],[.7,.6],["302018"]*3)
            if c==2: kante(s,a,5.6,Sh-4,1)
            if c==3: kante(s,a,0,12,-1)
            z.append(raster(s.z,2))
        Z.append(np.concatenate(z,1))
    a=np.concatenate(Z,0);Image.fromarray(a).save(AUS+"gegner_schild.png",optimize=True);Image.fromarray(a[::2,::2]).save("assets/sprites/gegner_schild.png")
# --- Waffen: waagerecht, der Griff liegt bei (0,10)
STL=["5c6c90","a8b8d0","f0f6ff","ffffff"];LED=ramp5("4c2814","84502c","b87c48")
def klinge(z,F,G,l=14,b=1.4,form=0):
    y=10
    if form==1: z.A([(1.6,y-1.2),(6,y-1.7),(10,y-1.1),(l,y+2.6),(l-2.6,y+2.4),(9,y+1.3),(5,y+.9),(1.6,y+1.2)],F,rund=1.1,ton=.1)      # Säbel
    elif form==2: z.A([(1.6,y-.8),(5,y-.8),(7,y-2.6),(11,y-2.6),(l,y+1),(10.6,y-.2),(7.6,y-.4),(6,y+1),(1.6,y+.9)],F,rund=1,ton=.1)      # Sichelschwert
    elif form==3: z.L([(1,y),(l-3,y)],[1.4,1.1],F,rund=.6);z.A([(l-5,y-2.2),(l,y),(l-5,y+2.2),(l-4,y)],F,rund=.8,ton=.1)      # Uhrzeiger
    else: z.A([(1.6,y-b),(l*.84,y-b*.9),(l,y),(l*.84,y+b*.9),(1.6,y+b)],F,rund=1.1,ton=.12);z.D([(3,y),(l*.75,y)],.4,F,-.3)
    z.L([(-2.6,y),(1.6,y)],1.6,LED,rund=.7);z.R(.9,y-2.7,1.6,5.4,G,rund=.7);z.E(-2.8,y,1,1,G,rund=.6)
def stab(z,F,form):
    y=10;z.L([(-9,y),(8,y)],[1.5,1.5],LED,rund=.7)
    if form==0: z.L([(7,y),(9.6,y-2.8),(12.6,y-2.4)],[1.3,1.1,.6],LED,rund=.5);z.L([(7,y),(9.6,y+2.8),(12.6,y+2.4)],[1.3,1.1,.6],LED,rund=.5);z.E(11,y,2.3,2.3,F,rund=1.8,ton=.08)
    if form==1: z.A([(7,y-1.6),(10,y-2.6),(15,y),(10,y+2.6),(7,y+1.6)],F,rund=1.6,ton=.08);[z.A([(7,y+g),(10.6,y+g*4.2),(9.4,y+g*1.4)],F,rund=.8) for g in(-1,1)]
    if form==2: z.R(7,y-2.4,2.2,4.8,GO,rund=.8);z.A([(9,y-2.2),(12,y-2.6),(16,y+.4),(12.4,y+1),(11.6,y+2.8),(9,y+2)],F,rund=1.6,ton=.1)
    if form==3: t=np.linspace(.5,2*pi-.5,16);z.L([(11.4-cos(q)*3,y+sin(q)*3) for q in t],1.3,GO,rund=.6);z.E(11.4,y,1.3,1.3,F,rund=1)
def bogen(z,F,G,zug):
    y=10;t=2.2 if not zug else 1.2;z.L([(t-3.4-zug*.6,y+8.4),(-.2,y+5.4),(1.2,y+2.4),(.6,y),(1.2,y-2.4),(-.2,y-5.4),(t-3.4-zug*.6,y-8.4)],[.8,1.5,1.7,1.7,1.7,1.5,.8],F,rund=.7);z.L([(.7,y+1.5),(.7,y-1.5)],[2.1,2.1],G,rund=.8)
    e=t-3.4-zug*.6;[z.L([(e,y+g*8.2),(e-zug*4.4,y)],[.5,.5],["e8e8f0"]*3,kontur=False,schatten=0) for g in(-1,1)]
    if zug: z.L([(e-4.6,y),(6,y)],[.9,.9],LED,rund=.4);z.A([(5,y+1.7),(9,y),(5,y-1.7)],STL,rund=.7)
def hammer(z): y=10;z.L([(-3,y),(15,y)],[2,2],LED,rund=.8);z.A([(12,y-7),(19,y-7),(19.6,y),(19,y+7),(12,y+7)],ramp5("4c546c","8c94a8","d8e0ec"),rund=2.4,ton=.05);[z.R(11.6,y+g-.9,8,1.8,GO,rund=.6) for g in(-4,4)]
VI=["401870","8848d0","d8a0ff","ffffff"];WF=[lambda z:klinge(z,["6c4c3c","a88c78","d8ccb8"],ramp5("503020","84563c","b8865c"),13,1.3),lambda z:klinge(z,STL,GO,15,1.6),lambda z:klinge(z,STL,GO,14,1.4,1),lambda z:klinge(z,GO,ramp5("5c3410","986020","d8a040"),16,1.4,3),lambda z:klinge(z,["5898d0","b0e0ff","ffffff"],GO,16,1.5),lambda z:klinge(z,["3c2068","7c50b8","c8a0f8","ffffff"],["505870","98a4c0","e0e8f8"],16,1.7),lambda z:klinge(z,["780c48","e03088","ff98d0","ffffff"],["301c4c","5c3888","9868c8"],15,1.4),lambda z:klinge(z,GO,ramp5("2c5878","4890b0","90d8e8"),14,1.4,2),
lambda z:stab(z,VI,0),lambda z:stab(z,["3068b0","78c0f8","e0f8ff","ffffff"],1),lambda z:stab(z,["b03008","ff8c20","ffe070","ffffff"],2),lambda z:stab(z,["48a090","90e8d0","f0fff8"],3),lambda z:stab(z,["601048","d03090","ffa8e0"],0),
lambda z:bogen(z,LED,ramp5("3c5c24","689038","a0c860"),0),lambda z:bogen(z,LED,ramp5("3c5c24","689038","a0c860"),1),lambda z:bogen(z,["2868c0","68b8f8","d0f4ff","ffffff"],GO,1),lambda z:bogen(z,GO,["8040c0","c890ff","ffffff"],1),hammer]
def waffen():
    puppe.W,puppe.H,puppe.S=44,20,8;Z=[]
    for f in WF: z=tiere.T();z.ox=-10;f(z);Z.append(z.bild())
    a=np.concatenate(Z,0);Image.fromarray(a).save(AUS+"waffen.png",optimize=True);Image.fromarray(a[::2,::2]).save("assets/sprites/waffen.png");puppe.W=puppe.H=32
def haende():
    """Handpositionen je Blickrichtung und Bild, in Spielpunkten vom Fußpunkt: [Waffenhand x, y, freie Hand x, y]"""
    import json;s=fg.kael("",0,0);R=[]
    for ri in range(3):
        z=[]
        for f in range(31):
            s.bild(ri,f);h=s.haende or [(0,8)];w=h[-1] if ri==2 else max(h) if ri==0 else min(h);g=h[0] if ri==2 else min(h) if ri==0 else max(h);z.append([round(float(v),1) for v in(w[0],-w[1],g[0],-g[1])])
        R.append(z)
    json.dump(R,open("data/hand.json","w"),separators=(",",":"))
if __name__=="__main__":
    puppe.W=puppe.H=32;puppe.S=8;worn();gegner();haende();waffen();a=np.concatenate([np.concatenate([pfeil(k,i) for i in range(4)],1) for k in range(3)],0);Image.fromarray(a).save(AUS+"lichtpfeil.png",optimize=True);Image.fromarray(a[::2,::2]).save("assets/sprites/lichtpfeil.png")
