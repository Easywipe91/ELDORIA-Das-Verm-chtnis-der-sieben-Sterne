"""Untergründe aller Karten in Stil 2 (doppelte Auflösung) nach assets/hd/maps. Gleiche Felder und Farben wie gen_maps.py."""
import os,sys,re,json;D_=os.path.dirname(os.path.abspath(__file__));os.chdir(os.path.join(D_,"..",".."));sys.path[:0]=[D_,"tools"]
from pix import *
from PIL import ImageFilter
from scipy.ndimage import distance_transform_edt as edt,gaussian_filter as gf,label
from multiprocessing import Pool
src=open("tools/gen_maps.py").read();exec("\n".join(l for l in src[:src.index("def stone_face")].split("\n") if not l.startswith(("from","import","M=json"))))
M=json.load(open("data/maps.json"));T=32
for k_,v_ in json.load(open("data/lagen.json")).items():
    for z_,t_ in v_.items(): M["%s__%s"%(k_,z_)]={**M[k_],"tiles":t_,"saat":k_}
# Waldtempel: Wo in einem anderen Zustand ein Abgrund ist, tragen Wurzeln statt Steinboden
WURZEL={}
for k_,v_ in json.load(open("data/lagen.json")).items():
    if k_.startswith("t_"):
        al={k_:M[k_]["tiles"],**{"%s__%s"%(k_,z_):t_ for z_,t_ in v_.items()}}
        for n_,t_ in al.items(): WURZEL[n_]=[(x,y) for y in range(11) for x in range(20) if t_[y][x]=="." and any(o[y][x]=="g" for o in al.values())]
def wurzeln(a,k,rng):
    F=fein(ramp("24180f","3a2818","54391f","745230"),9);G=fein(ramp("1c4828","2c7038","4ca044","90d860"),8);Z=set(WURZEL[k]);senk=(min(Z)[0]-1,min(Z)[1]) not in Z and a[min(Z)[1]*32+16,min(Z)[0]*32-10,:3].sum()<170
    xs=[q[0] for q in Z];ys=[q[1] for q in Z];x0,x1,y0,y1=min(xs)*32,max(xs)*32+32,min(ys)*32,max(ys)*32+32;b=(x1-x0) if senk else (y1-y0);l=((y1-y0) if senk else (x1-x0));n=b//7+1
    def setz(u,v,c):
        X,Y=(x0+v,y0+u) if senk else (x0+u,y0+v)
        if 0<=X<a.shape[1] and 0<=Y<a.shape[0]: a[int(Y),int(X),:3]=c
    for v in range(2,b-2):      # dunkle Lage dazwischen, damit die Brücke trägt
        for u in range(-2,l+2): setz(u,v,F[1+((u*3+v*5)%11==0)])
    for i in list(range(0,n,2))+list(range(1,n,2)):
        m=(i+.5)*b/n;ph=rng.random()*6;am=2+rng.random()*3.5;d=3.4+rng.random()*1.8
        for u in range(-9,l+9):
            r=d*(1-max(0,-u,u-l+1)/14);c=m+np.sin(u*.075+ph)*am+np.sin(u*.21+ph*2)*.9
            for v in np.arange(np.ceil(c-r),c+r):
                q=(v-c)/r;setz(u,int(v),F[0] if abs(q)>.82 else F[int(np.clip(5.4-q*3.2+((u+int(v)*3)%13==0)*-1.5,1,8))])
    for i in range(l*b//230):      # Blätter
        u,v=int(rng.integers(-4,l+4)),int(rng.integers(1,b-1));c=int(rng.integers(3,7))
        for du,dv,e in((0,0,1),(1,0,0),(0,1,-1),(1,1,-2),(-1,0,0),(0,-1,1),(2,1,-2)): setz(u+du,v+dv,G[np.clip(c+e,0,7)])
MO=dict(re.findall(r'"(\w+)":"(\w{6})"',src[src.index("a[st]=hexc("):src.index("a[st&(dd<R*.2)]")]));MO2=dict(re.findall(r'"(\w+)":"(\w{6})"',src[src.index("a[st&(dd<R*.2)]"):].split("\n")[0]))
C=lambda c:np.array(c[:3],float)
def fein(R,n=8,k=(20,10,34),h=(255,250,220)):
    """Farbreihe in n Stufen, unten kühl, oben warm verlängert."""
    c=[C(q) for q in R];c=[c[0]*.72+np.array(k)*.16]+c+[c[-1]*.72+np.array(h)*.28];x=np.linspace(0,len(c)-1,n);return np.array([c[int(q)]*(1-q%1)+c[min(len(c)-1,int(q)+1)]*(q%1) for q in x]).clip(0,255).astype(np.uint8)
hell=lambda c,q:tuple(int(v) for v in np.clip(C(c)*q,0,255))
def mal(a,m,F,v): a[...,:3][m]=F[np.clip((v*len(F)).astype(int),0,len(F)-1)][m] if v.shape==m.shape else F[np.clip((v*len(F)).astype(int),0,len(F)-1)]
def dunkel(a,y0,y1,x0,x1,q):
    y0,x0=max(0,y0),max(0,x0);s=a[y0:y1,x0:x1,:3]
    if s.size: s[:]=(s*q).astype(np.uint8)
def stempel(a,x,y,zeilen,pal):
    H,W=a.shape[:2]
    for j,z in enumerate(zeilen):
        for i,c in enumerate(z):
            if c!="." and 0<=y+j<H and 0<=x+i<W: a[y+j,x+i,:3]=pal[c]
BUESCHEL=(["..c....",".bc..c.",".bb.cb.","abb.bba",".abbba."],["...c...",".c.bc..",".bbb.c.","abbbbb.",".aabba."],["c...","bc.c","abbb",".aa."],[".c..c.",".bc.b.","abbbba",".aaaa."],["..c..","..b.c","c.bcb","bbbba",".aaa."])
BLUME=[".pp.",".ppppp"]
def blume(a,x,y,c,G):
    c=hexc(c);h=hell(c,.74);r=[".cc.cc.","ccccccc","ccyyccc",".cyyoc.","cccccco","ccocco.",".oo.o.."];stempel(a,x-3,y-3,r,{"c":c[:3],"o":h,"y":(255,228,110)});stempel(a,x-1,y+4,[".g.","gg."],{"g":tuple(G[1])})
def mauer(h,w,S,seed,hb=10,lb=21,ox=0):
    """Mauerwerk als Helligkeitsfeld 0..1; Fugen liegen auf dem ganzen Bild durchgehend."""
    yy,xx=np.mgrid[0:h,0:w];r=(yy*3)//32;fy=yy-np.ceil(r*32/3).astype(int);hh=np.ceil((r+1)*32/3).astype(int)-np.ceil(r*32/3).astype(int);rng=np.random.default_rng(seed);V=rng.integers(0,lb,512);q=xx+ox+V[r%512]*1+(r%2)*(lb//2);b=q//lb;fx=q-b*lb;Z=rng.random((97,89));t=Z[(r*7+b*3)%97,(b*5+r)%89];lang=t<.32;mf=(fx==0)&~(lang&(Z[(r*3+b)%97,b%89]<.0))
    v=.47+(t-.5)*.2;v=np.where(fy==1,v+.2,v);v=np.where(fx==1,v+.12,v);v=np.where(fy==hh-1,v-.16,v);v=np.where(fx==lb-1,v-.13,v);v=np.where((fy==1)&(fx<=1)|((fy==1)&(fx==lb-1))|((fy==hh-1)&((fx<=1)|(fx==lb-1))),.2,v);n=rng.random((h,w));v=np.where((n>.985),v-.14,v);v=np.where((n<.012),v+.12,v);v=np.where((fy==0)|mf,.1,v);return v
def ranken(a,rng,x0,x1,y,F,n,l=(6,22)):
    H,W=a.shape[:2]
    for _ in range(n):
        x=int(rng.integers(x0,x1));L=int(rng.integers(*l))
        for j in range(L):
            X=x+int(round(np.sin(j*.45+x)*1.1));Y=y+j
            if 0<=Y<H and 0<=X<W-1:
                a[Y,X,:3]=F[3]
                if j%3==0: a[Y,X-1 if j%2 else X+1,:3]=F[5];Y+1<H and a.__setitem__((Y+1,X-1 if j%2 else X+1,slice(0,3)),F[2])
def steinchen(a,x,y,F,r):
    H,W=a.shape[:2];b=2+r;z=[".hh..","hmmm.","mmmmd",".ddd."] if r else [".hm.","hmmd",".dd."];stempel(a,x,y+1,["."+"s"*len(z[0])]*1+[] if 0 else [],{});stempel(a,x,y,z,{"h":F[7],"m":F[5],"d":F[2]})
def bake(k):
    m=M[k]
    if m.get("home"): return stube(k,m)
    th=m["theme"];SW,FLR,MOS=DUNP[m.get("pal","chrono" if th=="snow" else "forest")];PA=PAS.get(th,PA0);WA=ramp("1c4484","2860a4","3c80c0","68acdc","c8ecf8")
    o={"ash":"forge","desert":"pyramid","sky":"storm","mystic":"soul","void":"fort"}.get(th)
    if o: SW,_,MOS=DUNP[o]
    if th=="snow": SW=DUNP["forest"][0];MOS=DUNP["chrono"][2]
    seed=sum(map(ord,m.get("saat",k)));rng=np.random.default_rng(seed);t=m["tiles"];H,W=len(t),len(t[0]);g=np.array([list(r) for r in t]);h,w=H*T,W*T;a=new(w,h);a[...,3]=255;up=lambda c:np.kron(np.isin(g,list(c)),np.ones((T,T),bool));wat=None;yy,xx=np.mgrid[0:h,0:w];S=fein(SW,9);FL=fein(FLR,8);MS=fein(MOS,8);P=fein(PA,8);ICEF=fein(ICE,8,(60,90,140),(255,255,255));isw=g=="#"
    hol=vnoise(h,w,3,rng)
    if th!="temple":
        G=fein(GR[th],9);n=vnoise(h,w,76,rng)*.55+vnoise(h,w,24,rng)*.3+hol*.15;kahl=th in("snow","ash","desert","void")
        v=.36+(np.clip((n-.5)*3.4,-1,1)*1.35).round()*.09;mal(a,np.ones((h,w),bool),G,v)
        if th in("snow","desert"):   # sanfte Wehen statt Halme
            q=np.sin(yy*.16+np.sin(xx*.03+n*9)*2.6+n*7);a[(q>.965)][:]=0 if 0 else 0;e=(q>.95)&(n>.42);a[e,:3]=G[6 if th=="desert" else 7];e2=np.roll(e,2,0)&~e&(n>.42);a[e2,:3]=G[2]
        for _ in range(h*w//(330 if not kahl else 2600)):
            x,y=int(rng.integers(1,w-8)),int(rng.integers(1,h-6));j=int(np.clip(v[y,x]*9,1,5));q=rng.random();stempel(a,x,y,BUESCHEL[int(rng.integers(5))],{"a":G[max(0,j-1)],"b":G[j+1],"c":G[min(8,j+2+(q<.3))]} if q<.75 else {"a":G[max(0,j-2)],"b":G[j-1],"c":G[j+1]})
        if kahl:
            for _ in range(h*w//5200): x,y=int(rng.integers(2,w-8)),int(rng.integers(2,h-8));steinchen(a,x,y,P if th!="snow" else S,int(rng.integers(2)));a[y+4,x+1:x+5,:3]=G[1]
        wob=(vnoise(h,w,12,rng)-.5)*.75+(hol-.5)*.1
        p=gf(up(":O").astype(float),8.4)+wob*.42;pm=p>.5;pn=vnoise(h,w,30,rng)*.6+vnoise(h,w,8,rng)*.4
        if pm.any():
            d=edt(pm);o=edt(~pm);b=.46+(np.clip((pn-.5)*3,-1,1)*1.2).round()*.075;b=np.where(d<=7,b-.07,b);b=np.where(d<=3,b-.09,b);b=np.where(d<=1.2,.12,b);mal(a,pm,P,b)
            nord=pm&~np.roll(pm,4,0);a[nord&(d<=5),:3]=P[1]                                   # Schatten der Grasnarbe
            e=(~pm)&(o<=2.2);a[e,:3]=G[2];e=(~pm)&(o>2.2)&(o<=4)&(hol>.35);a[e,:3]=G[5]
            ys,xs=np.where((~pm)&(o<=2));
            for q in rng.integers(0,max(1,len(ys)),len(ys)//9):
                x,y=int(xs[q]),int(ys[q]);stempel(a,x-3,y-3,BUESCHEL[int(rng.integers(5))],{"a":G[1],"b":G[4],"c":G[6]}) if not kahl or rng.random()<.25 else None
            ys,xs=np.where(pm&(d>7))
            for q in rng.integers(0,max(1,len(ys)),len(ys)//520):
                x,y=int(xs[q]),int(ys[q]);z=rng.random()
                if z<.5: steinchen(a,x,y,P,int(z<.2))
                elif z<.8: a[y,x:x+int(rng.integers(3,9)),:3]=P[3]
                else: a[y,x:x+3,:3]=P[7];a[min(h-1,y+1),x:x+3,:3]=P[2]
        ys,xs=np.where(~pm&up("."))
        if len(ys):
            for _ in range(W*H//(6 if k=="hainfurt" else 60 if th in("snow","ash","desert") else 900 if th=="void" else 9 if th=="sky" else 11)):
                q=int(rng.integers(len(ys)));c=("f4eef8","f8d450","f07898","90b0f8")[int(rng.integers(4))]
                for _ in range(int(rng.integers(1,4))): x,y=int(xs[q]+rng.integers(-13,14)),int(ys[q]+rng.integers(-11,12));6<x<w-7 and 6<y<h-9 and not pm[y,x] and blume(a,x,y,c,G)
        for LQ,WA_ in(("~",WA),("l",LAV)):
            wm=gf(up(LQ).astype(float),7)+wob*.25>.5
            if not wm.any(): continue
            if wat is None: wat=new(w,h)
            WF=fein(WA_,9,(10,16,50) if LQ=="~" else (60,0,0));d=edt(wm);o=edt(~wm);U=P if LQ=="~" else S
            e=(~wm)&(o<=8);mal(a,e,U,np.where(o<=2.4,.2,np.where(o<=4.6,.5,np.where(o<=6.6,.72,.4)))+(hol-.5)*.12)
            sued=(~wm)&(o<=8)&np.roll(wm,8,0);a[sued&(o>5.4),:3]=U[2]
            for q in rng.integers(0,max(1,int(e.sum())),int(e.sum())//150):
                Y,X=np.where(e);steinchen(a,int(X[q]),int(Y[q]),U,int(rng.integers(2)));break
            ey,ex=np.where(e&(o>3))
            for q in rng.integers(0,max(1,len(ey)),len(ey)//110): steinchen(a,int(ex[q]),int(ey[q])-1,S if rng.random()<.6 and LQ=="~" else U,int(rng.integers(2)))
            pads=[]
            if LQ=="~" and th in("village","lake","forest","mystic"):
                py,px_=np.where(wm&(d>16)&(d<44));pads=[(int(px_[q]),int(py[q]),int(rng.integers(5,8)),rng.random()) for q in rng.integers(0,max(1,len(py)),len(py)//4200)] if len(py) else []
            for f in(0,1):
                A=a if f==0 else wat;r2=np.random.default_rng(3+f);n1=vnoise(h,w,15,r2);n2=vnoise(h,w,9,r2);b=.36+(n1>.6)*.09-np.clip((d-10)/40,0,1)*.13
                q=abs(n1*.6+n2*.4-.5);b=np.where((q<.02)&(d>7),.5,b);b=np.where((q<.006)&(d>7),.64,b);b=np.where(d<=10+f*2,.5,b);b=np.where(d<=5+f*1.5+(n2-.5)*4,.74,b);b=np.where(d<=2.2+f,.97,b);mal(A,wm,WF,b);A[wm,3]=255
                nr=wm&~np.roll(wm,9,0);A[nr,:3]=WF[1];nr=wm&~np.roll(wm,6,0);A[nr,:3]=U[1];nr=wm&~np.roll(wm,3,0);A[nr,:3]=U[3];nr=wm&~np.roll(wm,10,0)&np.roll(wm,9,0);A[nr,:3]=WF[7]
                for x,y,rr,z in pads:
                    e=((xx[y-9:y+9,x-12:x+12]-x)/rr/1.3)**2+((yy[y-9:y+9,x-12:x+12]-y)/rr/.8)**2
                    if e.shape!=(18,24): continue
                    s=A[y-9:y+9,x-12:x+12];X=xx[y-9:y+9,x-12:x+12]-x;Y=yy[y-9:y+9,x-12:x+12]-y;ok=(e<1)&~((abs(X)<Y*.5+.6)&(Y>0));s[(e<1.35)&(Y>0)]=(*WF[1],255);s[ok]=(60,132,76,255);s[ok&(X+Y<-2)]=(104,176,92,255);s[ok&(e>.7)&(Y>0)]=(32,92,64,255);z<.45 and stempel(A,x-3,y-5,["..p.p..",".ppppp.","ppyyypp",".pdddp."],{"p":(255,214,232),"y":(255,232,120),"d":(236,140,180)})
        qs=gf(up("s").astype(float),6)+wob*.3>.5
        if qs.any(): r_=np.hypot((xx%224-112),(yy%160-80)*1.5);v=np.sin(r_*.3+wob*5);d=edt(qs);mal(a,qs,fein(ramp("a87838","c08c48","d4a45c"),8),np.where(d<=2,.1,.45+v*.22+(hol-.5)*.12))
        gm=gf(up("g").astype(float),5.2)+wob*.2>.5
        if gm.any():
            HI=fein(SKYB if th!="void" else ramp("0c0818","140e28","20143c","341c54","5c3080"),9);n=gf(vnoise(h,w,84,rng)*.55+vnoise(h,w,40,rng)*.45,4);n=(n-n[gm].mean())/(n[gm].std()+.01);mal(a,gm,HI,np.clip(.42+n*.2,0,.88));E=fein(ramp("40303a","64483c","8c6848"),8);lim=22+vnoise(h,w,14,rng)*22;z=np.full((h,w),99)
            for q in range(44): z=np.where(gm&(z==99)&np.roll(~gm,q+1,0)&(yy>q),q,z)
            e=gm&(z<lim);v=.72-z/44*.7+(vnoise(h,w,7,rng)-.5)*.4;v=np.where(((xx+(z//7)*5)%13==0)|(z%9==8),v-.22,v);mal(a,e,E,v);e=gm&(z<4);a[e,:3]=GR[th][0][:3];o=(~gm)&np.roll(gm,2,0);a[o,:3]=G[7]
            u=gm&(z>=lim)&(z<lim+2);a[u,:3]=E[0]
        im=gf(up("i").astype(float),6)+wob*.2>.5
        if im.any(): eisflaeche(a,im,ICEF,rng,h,w,xx,yy)
        for y in range(H):
            for x in range(W):
                c=g[y,x]
                if c in"TbLFc":      # Fässer nicht: sie lassen sich zerschlagen, ihren Schatten zeichnet prop.gd
                    R=22 if c=="T" else 13;X0,X1=max(0,x*T-14),min(w,x*T+T+14);Y0,Y1=y*T+14,min(h,y*T+46);mm=((xx[Y0:Y1,X0:X1]-x*T-15.5)/R)**2+((yy[Y0:Y1,X0:X1]-y*T-28)/(8.4 if R>13 else 5.4))**2;s=a[Y0:Y1,X0:X1,:3];s[mm<1]=(s[mm<1]*np.array([.64,.68,.78])).astype(np.uint8);q=(mm>=1)&(mm<1.4);s[q]=(s[q]*.86).astype(np.uint8)
    else:
        Z=rng.random((H*2+2,W*2+2));ty,tx=yy//32,xx//32;t_=Z[ty,tx];gr=Z[ty+H,tx]<.2;fy,fx=yy%32,xx%32;v=.42+(t_-.5)*.13+(vnoise(h,w,60,rng)-.5)*.16
        kl=gr&((fy==16)|(fx==16));Fy=np.where(gr,fy%16,fy);Fx=np.where(gr,fx%16,fx);L=np.where(gr,16,32);v=np.where(gr,v+(Z[(yy//16)%(H*2),(xx//16)%(W*2)]-.5)*.12,v)
        v=np.where((Fy==1)|(Fx==1),v+.2,v);v=np.where((Fy==2)|(Fx==2),v+.05,v);v=np.where((Fy==L-1)|(Fx==L-1),v-.14,v);v=np.where((Fy==0)|(Fx==0),.05,v);n=rng.random((h,w));v=np.where(n>.99,v-.12,v);v=np.where(n<.008,v+.12,v);mal(a,np.ones((h,w),bool),FL,v)
        for y in range(H):
            for x in range(W):
                if rng.random()<.13:
                    X,Y=x*T+int(rng.integers(8,24)),y*T+3
                    for j in range(int(rng.integers(8,26))): X=int(np.clip(X+rng.integers(-1,2),x*T+2,x*T+29));a[Y+j,X,:3]=FL[0];a[Y+j,X+1,:3]=FL[5]
        cx,cy=w/2-.5,h/2-.5;dd=np.hypot(xx-cx,yy-cy);an=np.arctan2(yy-cy,xx-cx);R=92 if k[2:] in("boss","mini") else 54;fa=lambda D,s:hexc(D.get(m.get("pal"),s));c1=fa(MO,"6a7ca4") if k!="t_boss" else hexc("7c5470");c2=fa(MO2,"a8bcd8") if k!="t_boss" else hexc("c08890");F1=fein([hell(c1,.6),c1,c2],8)
        sp=dd/(R*.34+R*.46*abs(((an*7/(2*np.pi)+.0)%1)-.5)*2);inn=dd<R-3;a[inn,:3]=(a[inn,:3]*.8).astype(np.uint8);a[abs(dd-R)<3.4,:3]=S[7];a[(abs(dd-R)<3.4)&(xx+yy>cx+cy),:3]=S[5];a[(abs(dd-R-4)<1)|(abs(dd-R+4)<1),:3]=FL[0];a[(abs(dd-R*.86)<1),:3]=F1[4]
        fac=((an*14/(2*np.pi))%2).astype(int);st=sp<1;mal(a,st,F1,.36+fac*.24+(xx+yy<cx+cy)*.08);a[(sp>=1)&(sp<1.07)&(dd<R*.82),:3]=FL[0];q=dd<R*.2;a[q,:3]=c2[:3];a[q&(xx+yy>cx+cy+4),:3]=F1[5];a[abs(dd-R*.2)<1,:3]=F1[0]
        for q in range(14): u=q*2*np.pi/14;X,Y=cx+np.cos(u)*R,cy+np.sin(u)*R;s=(np.hypot(xx-X,yy-Y)<2.2);a[s,:3]=c2[:3]
        fu=(a[...,:3]==FL[0]).all(-1);mo=vnoise(h,w,48,rng)*.66+vnoise(h,w,9,rng)*.34;e=((mo>.665)|((mo>.6)&(v<.08)))&(dd>R+9);mal(a,e,MS,.24+(mo-.665)*2.2+(hol-.5)*.3);e2=e&~np.roll(e,-1,0);a[e2,:3]=MS[1]
        ys,xs=np.where(e)
        for q in rng.integers(0,max(1,len(ys)),len(ys)//140) if len(ys) else []: stempel(a,int(xs[q]),int(ys[q]),BUESCHEL[2+int(rng.integers(3))],{"a":MS[1],"b":MS[5],"c":MS[7]})
        for LQ,WA_ in(("~",WA),("l",LAV)):
            wm=up(LQ)
            if not wm.any(): continue
            wat=new(w,h) if wat is None else wat;WF=fein(WA_,9,(10,16,50) if LQ=="~" else (60,0,0));d=edt(wm);o=edt(~wm);a[(~wm)&(o<=3),:3]=S[7];a[(~wm)&(o>3)&(o<=4.4),:3]=S[2]
            for f in(0,1):
                A=a if f==0 else wat;r2=np.random.default_rng(f);n1=vnoise(h,w,13,r2);n2=vnoise(h,w,8,r2);b=.34+(n1>.6)*.09;q=abs(n1*.6+n2*.4-.5);b=np.where(q<.02,.58,b);b=np.where(q<.007,.76,b);b=np.where(d<=3+f+(n2-.5)*3,.72,b);b=np.where(d<=1.4,.9,b);mal(A,wm,WF,b);A[wm,3]=255;nr=wm&~np.roll(wm,12,0);A[nr,:3]=WF[1];nr=wm&~np.roll(wm,9,0);A[nr,:3]=S[2];nr=nr&((yy%5==0)|((xx+(yy//5)*9)%18==0));A[nr,:3]=S[1]
        im=up("i")
        if im.any(): eisflaeche(a,im,(ICEF*np.array([.76,.8,.86])).astype(np.uint8),rng,h,w,xx,yy);g2=im&((xx%32==0)|(yy%32==0));a[g2,:3]=ICEF[1];g2=im&((xx%32==1)|(yy%32==1));a[g2,:3]=(ICEF[6]*.86).astype(np.uint8)
        qs=up("s")
        if qs.any(): v=np.sin((xx+np.sin(yy*.1)*12)*.17+yy*.26);mal(a,qs,fein(ramp("a87838","c08c48","d4a45c"),8),.45+v*.24+(hol-.5)*.12)
        gm=up("g")
        for x_,y_ in WURZEL.get(k,[]): gm[y_*T:y_*T+T,x_*T:x_*T+T]=True
        if gm.any():
            n=vnoise(h,w,60,rng)*.6+vnoise(h,w,20,rng)*.4;mal(a,gm,fein(ramp("28345c","344878","486498","6c8cc0") if m.get("pal")=="storm" else ramp("0c0818","140e28","20143c","341c54"),8),np.clip((n-.25)*1.6,0,.95));z=np.full((h,w),99)
            for q in range(26): z=np.where(gm&(z==99)&np.roll(~gm,q+1,0)&(yy>q),q,z)
            e=gm&(z<18+vnoise(h,w,8,rng)*8);v=mauer(h,w,S,5)-z*.022;mal(a,e,S,v);e=(~gm)&np.roll(gm,-3,0)&(yy<h-3);a[e,:3]=S[8]
        for zz in m.get("wind",[]):
            if m["pal"] not in("forge","mine"): continue
            x0,y0,b_,h_=(int(v)*T for v in zz[:4]);sl=np.s_[y0:y0+h_,x0:x0+b_];Y,X=yy[sl],xx[sl];senk=abs(zz[5])>abs(zz[4]);u,v=((Y if zz[5]>0 else -Y),X) if senk else ((X if zz[4]>0 else -X),Y);q=(u+abs(v%32-16))%32;b=np.where(q<5,.66,.3);b=np.where(q==5,.12,b);b=np.where(q==0,.85,b);b=np.where((v%32<3)|(v%32>28),.18,b);b=np.where((v%32==3)|(v%32==28),.5,b);ok=~up("#")[sl];s=a[sl];s[ok,:3]=S[np.clip((b*9).astype(int),0,8)][ok]
    face=lambda x,y:y+1<H and not isw[y+1,x]
    def lauf(x,y):
        a0=y
        while a0>0 and isw[a0-1,x]: a0-=1
        b0=y
        while b0<H-1 and isw[b0+1,x]: b0+=1
        return a0>0 and b0<H-1 and not any(isw[q,x-1] or isw[q,x+1] for q in range(a0,b0+1))
    MA=S[np.clip((mauer(h,w,S,3)*9).astype(int),0,8)];n=vnoise(h,w,7,rng);kr=.17+(n-.5)*.12;r=yy//16;q=(xx+(r%2)*11)%22;kr=np.where((yy%16==0)|(q==0),.04,kr);kr=np.where((yy%16==1)|(q==1),kr+.07,kr);KR=(S if th!="snow" else ICEF)[np.clip((np.clip(kr if th!="snow" else .72+(n-.5)*.3,0,.99)*(9 if th!="snow" else 8)).astype(int),0,8 if th!="snow" else 7)]
    temp=th=="temple"
    for y in range(H):
        for x in range(W):
            if not isw[y,x]: continue
            X,Y=x*T,y*T
            if temp and 0<x<W-1 and 0<y<H-1 and lauf(x,y):
                u=(np.arange(28)-13.5)/14;L=np.clip(.62-u*.34-abs(u)**3*.3,0,.95)
                for j in range(-12,32): ri=np.where((np.arange(28)%7)==0,-.16,0)+np.where((np.arange(28)%7)==1,.08,0);a[Y+j,X+2:X+30,:3]=S[np.clip(((L+ri)*9).astype(int),0,8)]
                for y0,y1,xa,xb in((-16,-5,0,32),(22,32,0,32)):
                    a[Y+y0:Y+y1,X+xa:X+xb,:3]=S[5];a[Y+y0:Y+y0+2,X+xa:X+xb,:3]=S[8];a[Y+y0+2,X+xa:X+xb,:3]=S[6];a[Y+y1-2:Y+y1,X+xa:X+xb,:3]=S[1];a[Y+y0:Y+y1,X+xb-2:X+xb,:3]=S[2];a[Y+y0+2:Y+y1-2,X+xa:X+xa+1,:3]=S[7]
                ranken(a,rng,X+3,X+28,Y-5,MS,3,(4,16));dunkel(a,Y+32,Y+40,X,X+32,.62);continue
            if face(x,y):
                a[Y:Y+T,X:X+T,:3]=MA[Y:Y+T,X:X+T];a[Y:Y+3,X:X+T,:3]=S[7];a[Y,X:X+T,:3]=S[8];a[Y+3,X:X+T,:3]=S[1];dunkel(a,Y+25,Y+32,X,X+32,.82);a[Y+30:Y+32,X:X+T,:3]=S[0]
                if th=="snow": a[Y:Y+4,X:X+T,:3]=ICEF[7];[a.__setitem__((slice(Y+4,Y+4+int(rng.integers(1,5))),X+j,slice(0,3)),ICEF[7]) for j in range(32)]
                if rng.random()<.35: ranken(a,rng,X+2,X+29,Y+2,MS,int(rng.integers(2,7)),(5,24))
            else: a[Y:Y+T,X:X+T,:3]=KR[Y:Y+T,X:X+T]
    for y in range(H):
        for x in range(W):
            X,Y=x*T,y*T;kt=isw[y,x] and not face(x,y) and not(temp and 0<x<W-1 and 0<y<H-1 and lauf(x,y))
            if kt:
                if x+1<W and not isw[y,x+1]: a[Y:Y+T,X+26:X+32,:3]=S[[2,6,5,4,1,0]]
                if x>0 and not isw[y,x-1]: a[Y:Y+T,X:X+6,:3]=S[[0,3,7,6,5,2]]
                if y>0 and not isw[y-1,x]: a[Y:Y+7,X:X+T,:3]=S[[0,2,8,7,6,4,1]][:,None]
            if not isw[y,x] and y>0 and isw[y-1,x] and g[y,x]!="O": dunkel(a,Y,Y+6,X,X+T,.56);dunkel(a,Y+6,Y+12,X,X+T,.78)
            if not isw[y,x] and x>0 and isw[y,x-1] and temp: dunkel(a,Y,Y+T,X,X+5,.68);dunkel(a,Y,Y+T,X+5,X+9,.86)
            if g[y,x]=="O": a[Y:Y+T,X:X+T,:3]=(12,10,22);a[Y+23:Y+T,X:X+T,:3]=S[3];a[Y+23:Y+25,X:X+T,:3]=S[7];a[Y+31,X:X+T,:3]=S[1]
    fr=[q for q in sorted(m.get("warp",{})) if g[int(q.split(",")[1]),int(q.split(",")[0])]=="O"]
    def balken(x,y,b,hh):
        if y+hh<=2: return      # Tor am oberen Kartenrand: Balken liegt außerhalb
        x1,y1=max(0,x),max(0,y);a[y1:y+hh,x1:x+b,:3]=S[5];a[y1:max(y1,y+2),x1:x+b,:3]=S[8];a[max(0,y+hh-2):y+hh,x1:x+b,:3]=S[1];a[y1:y+hh,x1:x1+2,:3]=S[7];a[y1:y+hh,max(0,x+b-2):x+b,:3]=S[2]
    a0=a.copy()
    if fr:
        X,Y=(int(v)*T for v in fr[0].split(","))
        a[max(0,Y-26):max(0,Y+2),X:X+64,:3]=(12,10,22)
        for sx in(X-13,X+64):
            balken(sx,Y-24,13,56)
            for j in range(-14,30,11): 0<=Y+j<h and a.__setitem__((Y+j,slice(max(0,sx+1),sx+12),slice(0,3)),S[2])
            balken(sx-2,Y-30,17,7);balken(sx-2,Y+25,17,8)
        balken(X-17,Y-40,98,13);[a.__setitem__((slice(max(0,Y-38),max(0,Y-28)),X-17+j,slice(0,3)),S[2]) for j in range(14,98,14)]
        q=np.hypot(xx-X-31.5,yy-Y+34);[a.__setitem__((q<r_,slice(0,3)),c) for r_,c in((9,(24,22,40)),(8,(176,120,40)),(7,(240,196,88)),(5.6,(36,72,176)),(4.6,(84,152,240)))];a[(np.hypot(xx-X-30,yy-Y+36)<1.8),:3]=(224,246,255)
        ranken(a,rng,X-60,X+124,max(0,Y-40),MS,26,(10,44))
    if wat is not None and not temp: wat[(a!=a0).any(2)|up("#"),3]=0      # Tor, Ranken und Mauer liegen über dem Wasser
    if temp:
        for d in m["doors"]:
            if d in"ns":
                y=0 if d=="n" else h-32
                for sx in(18*16-9,22*16): balken(sx,y,9,32)
                for q in range(12): j=y+(q if d=="n" else 31-q);a[j,18*16:22*16,:3]=(a[j,18*16:22*16,:3]*(.25+q*.06)).astype(np.uint8)
            else:
                x=0 if d=="w" else w-32
                for q in range(16): c=x+(q if d=="w" else 31-q);a[10*16:12*16,c,:3]=(a[10*16:12*16,c,:3]*(.25+q*.045)).astype(np.uint8)
    if k.startswith("v_") and k.endswith("__1"):      # Seelentempel, Welt der Toten: fahl und kalt
        q=a[...,:3].astype(float);g_=q.mean(2,keepdims=True);a[...,:3]=np.clip((q*.25+g_*.75)*np.array([.78,1.12,1.16])+np.array([0,5,8]),0,255).astype(np.uint8)
    if WURZEL.get(k): wurzeln(a,k,np.random.default_rng(7))
    sichern(a,k);wat is not None and sichern(wat,k+"_w")
def eisflaeche(a,im,F,rng,h,w,xx,yy):
    d=edt(im);n=vnoise(h,w,34,rng);v=.42+(n>.5)*.09+(n>.68)*.08;u=(xx+yy*1.6)%120;v=np.where(u<9,v+.13,v);v=np.where((u>14)&(u<17),v+.13,v);v=np.where(d<=5,.72,v);v=np.where(d<=2.2,.97,v);v=np.where(im&~np.roll(im,5,0),.2,v);mal(a,im,F,v);ys,xs=np.where(im&(d>8))
    for _ in range(len(ys)//1500):
        q=int(rng.integers(len(ys)));x,y=int(xs[q]),int(ys[q]);r=rng.random()*6.28
        for j in range(int(rng.integers(10,30))):
            r+=rng.uniform(-.5,.5);x=int(np.clip(x+round(np.cos(r)*1.3),1,w-2));y=int(np.clip(y+round(np.sin(r)*1.1),1,h-3))
            if im[y,x] and im[y+1,x]: a[y,x,:3]=F[1];a[y+1,x,:3]=F[7]
def stube(k,m):
    """Wohnraum: Dielen mit Maserung, verputzte Wände, Balken, Fenster, Tür unten."""
    rng=np.random.default_rng(sum(map(ord,k)));r0=np.random.default_rng(sum(map(ord,k)));r0.random();h,w=352,640;a=new(w,h);a[...,3]=255;yy,xx=np.mgrid[0:h,0:w];D=fein(ramp("6c4430","8c5c3c","a87048","c08858"),9)
    i=int(r0.integers(5)) if k!="haus0" else 0;i=5 if m.get("dach") else i;PZ=[ramp("b8a07c","dcc8a0","f0e4c4"),ramp("8ca0a8","b8ccd0","dcecec"),ramp("b89080","dcb8a0","f4dcc8"),ramp("94a07c","bcc89c","e0e8c4"),ramp("9488ac","bcb0d0","e0d8ec"),ramp("503424","6c4830","8a6242")][i];PZ=fein(PZ,8);B=fein(ramp("38241c","5c3c28","84583c","a87c54"),8)
    r=yy//16;q=xx+(r*74)%128;b=q//128;Z=rng.random((40,12));t=Z[r%40,b%12];fy,fx=yy%16,q%128;n=vnoise(h,w,4,rng);ma=np.sin((yy+np.sin(xx*.045+t*9)*2.6)*1.5+t*20);v=.44+(t-.5)*.2+(ma>.86)*-.1+(n-.5)*.05
    v=np.where(fy==1,v+.14,v);v=np.where(fx==1,v+.1,v);v=np.where((fy==15)|(fx==127),v-.13,v);v=np.where((fy==0)|(fx==0),.07,v);v=np.where(((fx==4)|(fx==123))&((fy==4)|(fy==11)),.1,v);mal(a,np.ones((h,w),bool),D,v)
    if m.get("boden")=="stein":      # Werkstatt: Steinplatten statt Dielen
        S_=fein(ramp("3a3a46","54565f","70727a","8c8e94"),9);r=yy//32;q=xx+(r%2)*36;b=q//72;t=Z[r%40,b%12];fy,fx=yy%32,q%72;n=vnoise(h,w,9,rng)*.6+vnoise(h,w,3,rng)*.4;v=.42+(t-.5)*.2+(n-.5)*.24;v=np.where((fy<3)|(fx<3),v+.12,v);v=np.where((fy>29)|(fx>69),v-.14,v);v=np.where((fy==0)|(fx==0),.06,v);mal(a,np.ones((h,w),bool),S_,v)
    else:
     for _ in range(26): x,y=int(rng.integers(40,w-50)),int(rng.integers(5,20))*16+8;e=((xx-x)/4.4)**2+((yy-y)/2.4)**2;a[e<1,:3]=D[2];a[e<.4,:3]=D[1]
    def bal(x,y,b_,h_,F=B,t=0): x1,y1=max(0,x),max(0,y);s=np.s_[y1:y+h_,x1:x+b_];a[s][...,:3]=F[4+t];m_=(np.sin((xx[s]*.09 if b_>h_ else yy[s]*.09)+(yy[s] if b_>h_ else xx[s])*1.7)>.8);a[s][m_,:3]=F[3+t];a[y1:y1+2,x1:x+b_,:3]=F[6];a[y1:y+h_,x1:x1+1,:3]=F[6];a[y+h_-2:y+h_,x1:x+b_,:3]=F[1];a[y1:y+h_,x+b_-2:x+b_,:3]=F[2]
    s=yy<60;n=vnoise(h,w,26,rng)*.6+vnoise(h,w,6,rng)*.4;mal(a,s,PZ,.55+(n-.5)*.5);dunkel(a,10,18,0,w,.7);dunkel(a,18,24,0,w,.86);bal(0,0,w,11);bal(0,46,w,14);dunkel(a,60,68,0,w,.52);dunkel(a,68,76,0,w,.76)
    for x in range(28,w,80): bal(x,10,10,37)
    for x in(120,440):
        bal(x-2,12,56,34,B,1);X=slice(x+3,x+49);a[16:41,X,:3]=(140,196,232);a[16:24,X,:3]=(206,236,255);[a.__setitem__((slice(max(16,24+int(3*np.sin(j*.35+x))),41),x+3+j,slice(0,3)),(168,214,240)) for j in range(46)];[a.__setitem__((slice(34-int(3*abs(np.sin(j*.5))),41),x+3+j,slice(0,3)),(70,128,76) if j%5 else (112,176,96)) for j in range(46)];bal(x+24,16,4,25);bal(x-7,41,66,7,B,1)
        for j in range(16,41): a[j,x+6+(40-j)//2:x+9+(40-j)//2,:3]=(236,250,255)
        e=(yy>76)&(yy<190)&(abs(xx-(x+26)-(yy-76)*.32)<26+(yy-76)*.1);a[e,:3]=np.clip(a[e,:3]*1.0+np.array([20,15,3])*(1-(yy[e]-76)/114)[:,None]*1.3,0,255).astype(np.uint8)
    bal(0,0,24,h);bal(w-24,0,24,h);dunkel(a,60,h,24,30,.7);dunkel(a,60,h,30,34,.86);bal(0,h-28,w,28)
    if m.get("dach"):      # Dachboden: schräge Sparren, keine Haustür
        for q in range(-40,w+40,84):
            for j in range(62): x1=q+int(j*.55*(1 if q>=w//2 else -1));a[j,max(0,x1):max(0,min(w,x1+12)),:3]=B[4 if j%9 else 3];a[j,max(0,x1):max(0,min(w,x1+2)),:3]=B[6];a[j,max(0,x1+10):max(0,min(w,x1+12)),:3]=B[1]
        bal(0,46,w,14);bal(0,0,24,h);bal(w-24,0,24,h);bal(0,h-28,w,28);sichern(a,k);return
    a[h-28:,288:352,:3]=D[5];a[h-14:,288:352,:3]=(255,236,180);a[h-15,288:352,:3]=D[1];bal(281,h-30,8,30,B,1);bal(351,h-30,8,30,B,1)
    x,y=296,h-46;a[y:y+20,x:x+48,:3]=(112,32,48);a[y+1:y+19,x+1:x+47,:3]=(168,60,76);a[y+4:y+16,x+4:x+44,:3]=(224,176,96);a[y+5:y+15,x+5:x+43,:3]=(184,72,84)
    for q in(10,19,28,37): e=(abs(xx-x-q)+abs(yy-y-9.5)*1.2)<4;a[e,:3]=(248,220,150)
    for q in range(1,48,3): a[y-2:y,x+q,:3]=(236,224,200);a[y+20:y+22,x+q,:3]=(236,224,200)
    sichern(a,k)
def sichern(a,k):
    im=Image.fromarray(a)
    if k.endswith("_w"): im.save(f"assets/hd/maps/{k}.png",optimize=False)
    else: im.convert("RGB").quantize(256,method=Image.Quantize.FASTOCTREE if False else Image.Quantize.MEDIANCUT,dither=0).save(f"assets/hd/maps/{k}.png",optimize=False)
# Nach einem Tempel: Wiese breitet sich in Flecken über den alten Boden aus, dazu Blumen. Raum -> (anderes Thema, Anteil, Blumenfarben, Anzahl)
WELT={"forest":(None,0,["f8a0c0","fff0a0","ffffff","c8a0f8"],420),"winterfels":("village",.34,["a890f8","ffffff","ffe080"],200),"aqualis":(None,0,["ff90b8","fff0a0","ffffff","90c8ff"],380),"glutheim":("forest",.3,["ffb050","ff80a0","fff0a0"],150),"oase":("village",.36,["ffb050","ff80b0","ffffff"],170),"aerion":(None,0,["ffb0d0","fff0a0","ffffff","b0c8ff"],360),"mondhain":(None,0,["80e8ff","c0b0ff","ffffff"],330)}
def aufleben(k):
    b=k[:-3];th,ant,F_,n=WELT[b];P="assets/hd/maps/%s.png";a=np.array(Image.open(P%k).convert("RGB"));T_=M[k]["tiles"];H,W=a.shape[:2];R=np.random.default_rng(len(b)*7)
    frei=np.kron(np.array([[c in ".,bTBLF" for c in r] for r in T_]),np.ones((32,32),bool));f=Image.fromarray((frei*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(9));nah=np.array(f)/255.
    if th:
        M["zz_"+b]={**M[k],"theme":th};bake("zz_"+b);g=np.array(Image.open(P%("zz_"+b)).convert("RGB"));os.remove(P%("zz_"+b))
        for w_ in("zz_"+b+"_w",):
            if os.path.exists(P%w_): os.remove(P%w_)
        q=np.zeros((H,W))
        for s,g_ in((150,1.),(60,.5),(16,.22)):
            z=R.random((H//s+3,W//s+3));q+=g_*np.array(Image.fromarray((z*255).astype(np.uint8)).resize((W+2*s,H+2*s),Image.BICUBIC))[s:s+H,s:s+W]/255.
        q+=(R.random((H//2+1,W//2+1)).repeat(2,0).repeat(2,1)[:H,:W]-.5)*.05;gr=np.quantile(q[frei],1-ant);m=(q>gr)&(nah>.8);rand=(q>gr-.02)&(nah>.77)&~m;a[rand]=(a[rand]*.78).astype(np.uint8);a[m]=g[m];ok=m
    else: ok=nah>.85
    ys,xs=np.nonzero(ok);G=[(20,60,40),(40,110,50)]
    for _ in range(n//5):
        i=int(R.integers(len(ys)));c=F_[int(R.integers(len(F_)))]
        for _ in range(5):
            x,y=int(xs[i]+R.normal()*15),int(ys[i]+R.normal()*11)
            if 6<x<W-7 and 6<y<H-9 and ok[y,x]: blume(a,x,y,c,G)
    sichern(np.dstack([a,np.full((H,W),255,np.uint8)]),k)
if __name__=="__main__":
    os.makedirs("assets/hd/maps",exist_ok=True);N=sys.argv[1:] or list(M)
    with Pool(os.cpu_count()) as p:
        for _ in p.imap_unordered(bake,N,1): pass
    for k in N:
        if k.endswith("__1") and k[:-3] in WELT: aufleben(k)
    print(len(N),"Karten")
