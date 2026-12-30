"""Zauber und magische Geschosse als Energiefelder: jedes Bild ist ein Helligkeitsfeld aus Kernen, Schweif und Rauschen,
das auf eine kleine Farbtreppe gerundet wird. Blatt zauber.png: je Zeile eine Art, 6 Bilder im Kreis, Flug nach rechts.
Blatt einschlag.png: je Zeile ein Einschlag, 7 Bilder. Zelle 40x28 bzw. 40x40 Spielpunkte, gezeichnet in doppelter Auflösung."""
import numpy as np,os
from PIL import Image
from math import pi
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
rng=np.random.default_rng(11)
NZ=rng.random((64,64))
def rausch(x,y):      # weiches, kachelndes Rauschen
    xi=np.floor(x).astype(int);yi=np.floor(y).astype(int);fx=x-xi;fy=y-yi;fx=fx*fx*(3-2*fx);fy=fy*fy*(3-2*fy);g=lambda a,b:NZ[b%64,a%64]
    return (g(xi,yi)*(1-fx)+g(xi+1,yi)*fx)*(1-fy)+(g(xi,yi+1)*(1-fx)+g(xi+1,yi+1)*fx)*fy
C=lambda h:[int(h[i:i+2],16) for i in(0,2,4)]
PAL={"fire":["6c1408","b82c0c","f06014","ffa028","ffe068","fffbe0"],"frost":["1c3c80","3070c8","60b0f0","a0e0ff","e0f8ff","ffffff"],"orb":["2c1060","5828a8","9050e0","c890ff","f0d0ff","ffffff"],
"time":["183c60","2870a0","50b0d8","98e4f4","e0fcff","ffffff"],"water":["103870","2060b0","3c98e0","80ccf8","d0f0ff","ffffff"],"bolt":["28308c","4868e0","78b0ff","c0e4ff","f4fcff","ffffff"],
"gust":["2c7468","50b098","90e0c8","c8f8e8","f4fffa","ffffff"],"shadow":["140828","381860","782890","d040a8","ff90d0","fff0fa"],"soul":["383878","6868b8","a0a4e8","d0d8ff","f4f4ff","ffffff"],
"sand":["684018","a06c30","d0a058","ecc888","fce8b8","fffbe8"],"lorb":["885008","d08818","ffc030","ffe478","fff8c8","ffffff"],"ember":["701408","c03008","f86818","ffa838","ffe880","fffce0"],"stone":["3c2c20","6c5038","a08058","ccac80","ecd8b0","fffbe8"]}
STUFEN=(.16,.30,.46,.62,.78,.92)
def farbe(v,p,alpha=(.62,.9,1,1,1,1)):
    a=np.zeros(v.shape+(4,),np.uint8)
    for s,c,q in zip(STUFEN,PAL[p],alpha): m=v>s;a[m,:3]=C(c);a[m,3]=int(255*q)
    return a
W,H=80,56
Y,X=np.mgrid[0:H,0:W].astype(float);X=(X-W/2+.5)/2;Y=(Y-H/2+.5)/2      # Spielpunkte, Mitte 0
def komet(ph,r=5.2,l=13,zunge=1.,kx=4.,dicht=1.6,schub=1.):
    """Kopf rechts, flackernder Schweif nach links"""
    d=np.hypot(X-kx,Y);kopf=np.clip(1.28-d/r,0,1.2)
    u=np.clip((kx-X)/l,0,1);n=rausch(X*.34+ph*64/6*schub,Y*.52+7)*.65+rausch(X*.7+ph*128/6*schub,Y*1.0+31)*.35
    br=r*(1-u*.82)*(.72+.75*n*zunge);sch=np.clip(1.1-np.abs(Y+np.sin(X*.5+ph*2*pi/6*2)*u*1.4)/np.maximum(br,.3),0,1)*(1-u**1.3)*(.42+n*dicht*.62)*(X<=kx+1)*(X>kx-l)
    return np.clip(np.maximum(kopf,sch*1.05),0,1)
def funken(a,p,ph,n,xs,ys,seed):
    q=np.random.default_rng(seed)
    for k in range(n):
        x0,y0,o=q.uniform(*xs),q.uniform(*ys),q.integers(0,6);t=((ph+o)%6)/6;x=int((x0-t*9)*2+W/2);y=int((y0*(1+t*.6)-t*2)*2+H/2);g=2 if t<.5 else 1
        if 0<=x<W-2 and 0<=y<H-2: a[y:y+g,x:x+g]=C(PAL[p][3 if t<.4 else 2])+[255 if t<.7 else 150]
    return a
def linie(a,p0,p1,c,w=1):
    n=int(max(abs(p1[0]-p0[0]),abs(p1[1]-p0[1]))*2)+1
    for t in np.linspace(0,1,n+1):
        x=int((p0[0]+(p1[0]-p0[0])*t)*2+a.shape[1]/2);y=int((p0[1]+(p1[1]-p0[1])*t)*2+a.shape[0]/2)
        if 0<=x<a.shape[1]-w and 0<=y<a.shape[0]-w: a[y:y+w,x:x+w]=C(c)+[255]
def bild(art,ph):
    w=ph*2*pi/6
    if art=="fire": return funken(farbe(komet(ph,5.6,21,1.7,5,2.3),"fire"),"fire",ph,9,(-2,2),(-5,5),1)
    if art=="ember": return funken(farbe(komet(ph,3.5,12,1.5,3,2.1),"ember"),"ember",ph,4,(-1,2),(-3,3),2)
    if art=="water": return funken(farbe(komet(ph,4.1,13,.7,3,1.7),"water"),"water",ph,5,(-1,2),(-3,3),3)
    if art=="soul":
        a=farbe(komet(ph,4.8,14,.9,4,1.1,.6),"soul",(.4,.6,.85,1,1,1))
        for y in(-1.6,1.4): x=int(5.6*2+W/2);q=int(y*2+H/2);a[q:q+2,x:x+3]=C("28205c")+[255]
        return a
    if art=="shadow":
        a=farbe(komet(ph,5.4,19,1.6,4,2.1),"shadow");return funken(a,"shadow",ph,8,(-2,2),(-5,5),4)
    if art=="orb":
        d=np.hypot(X,Y);an=np.arctan2(Y,X);v=np.clip(1.25-d/5.2,0,1)+np.clip(1-np.abs(d-(3.6+an%(2*pi/3)*1.7)) /1.1,0,1)*.0
        sp=sum(np.clip(1-np.hypot(X-np.cos(w/1+k*2*pi/3)*7.4,Y-np.sin(w+k*2*pi/3)*5.6)/2.3,0,1) for k in range(3));sch=sum(np.clip(1-np.hypot(X-np.cos(w-j*.22+k*2*pi/3)*7.4,Y-np.sin(w-j*.22+k*2*pi/3)*5.6)/(1.9-j*.24),0,1)*(.75-j*.1) for k in range(3) for j in range(1,6))
        return farbe(np.clip(np.maximum(v*(.86+.14*np.sin(an*3+w)),np.maximum(sp,np.clip(sch,0,.7))),0,1),"orb")
    if art=="time":
        d=np.hypot(X,Y);v=np.clip(1-np.abs(d-7)/1.7,0,1)*.95+np.clip(.62-d/16,0,1)*(d<6.6);a=farbe(np.clip(v,0,1),"time",(.5,.75,.95,1,1,1))
        for k in range(12): g=k*pi/6;linie(a,(np.cos(g)*4.9,np.sin(g)*4.9),(np.cos(g)*5.6,np.sin(g)*5.6),"183c60",2 if k%3==0 else 1)
        linie(a,(0,0),(np.cos(w)*4.4,np.sin(w)*4.4),"102848",2);linie(a,(0,0),(np.cos(w/2-1)*2.8,np.sin(w/2-1)*2.8),"102848",2);return a
    if art=="bolt":
        q=np.random.default_rng(40+ph);a=np.zeros((H,W,4),np.uint8);d=np.hypot(X-3,Y);a=farbe(np.clip(1.5-d/4.8,0,1)*(.88+.12*(ph%2)),"bolt")
        for b in range(4):
            x,y=(-13+b*1.5,q.uniform(-4,4)) if b<2 else (3+q.uniform(3,7),q.uniform(-7,7));P=[(3,0)];n=5
            for k in range(1,n): u=k/n;P.append((3+(x-3)*u+q.uniform(-1,1),y*u+q.uniform(-2.2,2.2)))
            P.append((x,y))
            for g,h in zip(P,P[1:]): linie(a,(g[0]-.5,g[1]-.5),(h[0]-.5,h[1]-.5),PAL["bolt"][2],3)
            for g,h in zip(P,P[1:]): linie(a,g,h,PAL["bolt"][5],2 if b<2 else 1)
        linie(a,(1.6,-1),(4.4,-1),"ffffff",3);return a
    if art=="gust":
        v=np.zeros_like(X)
        for k in range(3):
            cx=5-k*6-((ph%3)*2 if k else 0);r=7.6-k*1.5;d=np.hypot((X-cx+r*.72),Y);an=np.arctan2(Y,X-cx+r*.72);dick=(1.9-k*.35)*np.cos(np.clip(an,-1.45,1.45)*1.02);v=np.maximum(v,np.clip(1-np.abs(d-r)/np.maximum(dick,.05),0,1)*(np.abs(an)<1.45)*(1-k*.2))
        v=np.maximum(v,np.clip((rausch(X*.25+ph*64/6,Y*1.3)-.62)*2.2,0,.5)*(X<3)*(X>-15)*(np.abs(Y)<6));return farbe(v,"gust",(.35,.55,.8,1,1,1))
    if art=="sand":
        d=np.hypot(X,Y*1.1);an=np.arctan2(Y,X);v=np.clip(1.15-d/6.6,0,1)*(.45+.8*rausch(an*10.2/2+ph*64/6*.6+40,d*.8))+np.clip(1-np.abs(d-(5.4+np.sin(an*2-w)))/1.1,0,1)*.55*(np.sin(an*2-w*1)>-.2)
        return funken(farbe(np.clip(v,0,1),"sand"),"sand",ph,9,(-3,5),(-6,6),6)
    if art=="lorb":
        d=np.hypot(X,Y);k=10.4+1.4*np.sin(w);st=np.clip(1-(np.abs(X)**.55+np.abs(Y)**.55)/k**.55,0,1)*2.2;c,s=np.cos(pi/4),np.sin(pi/4);x2,y2=X*c-Y*s,X*s+Y*c;s2=np.clip(1-(np.abs(x2)**.55+np.abs(y2)**.55)/(k*.62)**.55,0,1)*2
        return funken(farbe(np.clip(np.maximum(np.maximum(st,s2),1.1-d/4.4),0,1),"lorb"),"lorb",ph,6,(-2,6),(-6,6),7)
def einschlag(art,i):
    """0 Aufblitzen, 1-3 Ausbreiten, 4-6 Verfliegen"""
    n=80;yy,xx=np.mgrid[0:n,0:n].astype(float);x=(xx-n/2+.5)/2;y=(yy-n/2+.5)/2;d=np.hypot(x,y);an=np.arctan2(y,x);u=i/6;q=np.random.default_rng(sum(map(ord,art)));a=None
    if art in("fire","shadow","ember","sand","stone","soul"):
        R=(5+12*(1-(1-u)**2.4))*(.72 if art in("ember","soul","sand") else 1);nz=rausch(np.cos(an)*3+20+d*.22-i*.35,np.sin(an)*3+20+i*.3)*.6+rausch(x*.42+i,y*.42+3)*.4
        rand=R*(.62+.62*nz);v=np.clip(1.2-d/rand,0,1.1)
        loch=np.clip((d-(u-.28)*1.5*R)/3.2,0,1) if u>.28 else 1;v=v*loch*(1-max(0,u-.45)*1.05)+(.25*(1-u) if 0 else 0)*(v>0)
        if i==0: v=np.clip(1.5-d/6,0,1)
        a=farbe(np.clip(v*1.25,0,1),art if art!="stone" else "stone")
    elif art in("frost","lorb"):
        v=np.zeros_like(x);R=4+13*(1-(1-u)**2.6);m=9
        for k in range(m):
            g=k*2*pi/m+.2;l=R*(.7+.4*q.random());px,py=np.cos(g),np.sin(g);s=x*px+y*py;t=np.abs(-x*py+y*px);inn=max(0,(u-.25)*1.15)*l
            v=np.maximum(v,np.clip(1.25-t/np.maximum(.2,(1.9 if art=="frost" else 1.3)*(1-np.abs(s-(inn+l)/2)/max(.5,(l-inn)/2))),0,1)*(s>inn)*(s<l))
        v=np.maximum(v,np.clip((1.3-d/(7*(1-u)+.1)),0,1)) if i<4 else v;v=np.maximum(v,np.clip(1-np.abs(d-R)/1.3,0,1)*.55*(1-u));a=farbe(v*(1-max(0,u-.55)),art,(.5,.8,1,1,1,1))
    elif art in("water","gust","time","orb"):
        R=4+13*(1-(1-u)**2.2);v=np.clip(1-np.abs(d-R)/(2.8*(1-u)+.7),0,1)*(.72+.5*np.sin(an*(6 if art!="gust" else 3)+i*.6+d*(.5 if art=="gust" else 0)))
        if art=="water": v=np.clip(1-np.abs(d-R*(.75+.5*rausch(np.cos(an)*4+9,np.sin(an)*4+9)))/(3.2*(1-u)+.6),0,1)*(.55+.9*rausch(np.cos(an)*7+30,np.sin(an)*7+30))
        v=np.maximum(v,np.clip(1.4-d/(7.4*(1-u)+.1),0,1)) if i<3 else v;a=farbe(np.clip(v,0,1),art,(.5,.8,1,1,1,1))
    elif art=="bolt":
        a=farbe(np.clip(1.5-d/(8*(1-u)+.1),0,1),"bolt")
        if i<6:
            for k in range(7):
                g=k*2*pi/7+i*.5;P=[(0,0)];l=6+11*u**.5
                for s in range(1,5): P.append((np.cos(g+q.uniform(-.25,.25))*l*s/4,np.sin(g+q.uniform(-.25,.25))*l*s/4))
                for g0,h in list(zip(P,P[1:]))[(1 if i>2 else 0)+(1 if i>4 else 0):]: linie(a,(g0[0],g0[1]+.5),(h[0],h[1]+.5),PAL["bolt"][1 if i<5 else 0],3);linie(a,g0,h,PAL["bolt"][4 if i<5 else 2],1)
    p="fire" if art=="ember" else art
    for k in range(14 if art!="ember" else 8):      # Splitter fliegen nach außen
        g=q.uniform(0,2*pi);v_=q.uniform(8,18);r=v_*(1-(1-u)**2);X_=int(np.cos(g)*r*2+n/2);Y_=int((np.sin(g)*r+u*u*(5 if art in("water","stone","frost","sand") else -4))*2+n/2);s=3 if u<.35 else 2 if u<.75 else 1
        if i and 0<=X_<n-3 and 0<=Y_<n-3: a[Y_:Y_+s,X_:X_+s]=C(PAL[p][4 if u<.4 else 3 if u<.7 else 2])+[255]
    return a
ARTEN=["fire","frost","orb","time","water","ember","bolt","gust","shadow","soul","sand","lorb"]
EIN=["fire","frost","orb","time","water","ember","bolt","gust","shadow","soul","sand","lorb","stone"]
def eis(ph):      # Eisspeer mit Nebelschweif
    a=farbe(komet(ph,3.4,16,1.1,1,1.2),"frost",(.35,.55,.75,.9,1,1));import tiere,puppe
    puppe.W,puppe.H,puppe.S=40,28,8;z=tiere.T();y=12;K=PAL["frost"][1:5]
    [z.A([(-4,y+g*.8),(-6.4+(ph%2)*.6,y+g*4.6),(3,y+g*2.2)],K,rund=.9,ton=-.04) for g in(-1,1)];z.A([(-7,y),(-1,y+3),(6,y+2.2),(14.5,y),(6,y-2.2),(-1,y-3)],K,rund=2,ton=.04);z.A([(-7,y),(-1,y+3),(6,y+2.2),(14.5,y),(1,y+.4)],K,ton=.22,schatten=0,kontur=False,flach=.6)
    g=(ph*3)%14-2;z.L([(g,y+1.8),(g+1.6,y-.4)],[.8,.3],["ffffff"],flach=1,schatten=0,kontur=False);b=z.bild();puppe.W=puppe.H=32;m=b[...,3]>0;a[m]=b[m];return funken(a,"frost",ph,7,(-3,2),(-5,5),9)
if __name__=="__main__":
    import sys;sys.path.insert(0,"tools/stil2")
    Z=np.concatenate([np.concatenate([eis(p) if k=="frost" else bild(k,p) for p in range(6)],1) for k in ARTEN],0);E=np.concatenate([np.concatenate([einschlag(k,i) for i in range(7)],1) for k in EIN],0)
    for n,b in(("zauber",Z),("einschlag",E)): Image.fromarray(b).save(f"assets/hd/sprites/{n}.png",optimize=True);Image.fromarray(b[::2,::2]).save(f"assets/sprites/{n}.png");print(n,b.shape)
