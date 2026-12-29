"""Backt den Untergrund jeder Karte (organische Wege, Ufer, Mauern) nach assets/maps."""
from pix import *
import json,sys
from scipy.ndimage import distance_transform_edt as edt, gaussian_filter as gf
M=json.load(open("data/maps.json"));T=16
GR={"mystic":ramp("20305c","2c4470","345c80","487c94"),"coast":ramp("48884c","60a458","84bc68","acd484"),"void":ramp("1c1430","281c40","342650","483868"),"village":ramp("3c7c44","4c944c","5ca854","74bc60"),"forest":ramp("28604c","347450","428858","5ca064"),"lake":ramp("2c7464","3c8c70","54a47c","78c48c"),"snow":ramp("a8c4dc","c8dcec","e0eef8","ffffff"),"ash":ramp("3c3038","4c3c44","5c4a50","74606a"),"desert":ramp("bc9050","cca462","d8b478","e8cc94"),"sky":ramp("48905c","60ac68","7cc47c","a8e098")}
PAS={"mystic":ramp("40386c","645c94","7c74ac","a49ccc"),"coast":ramp("b08c58","e0c890","f0dcac","fff0cc"),"void":ramp("30203c","503858","684a6c","8c6888"),"ash":ramp("5c4844","786058","90786c","ac9484"),"desert":ramp("a87840","dcbc80","e8cc98","f4e0b4"),"sky":ramp("848ca4","a4acc4","b8c0d4","d4dcec"),"snow":ramp("6c80a0","8ca0bc","a8bcd0","c8d8e4"),"lake":ramp("a88c58","ccb078","e4cc94","f8e8bc")}
PA0=ramp("946840","b48854","cca468","e0c088")
DUNP={"crystal":(ramp("181440","30286c","504c9c","7c80cc","a8b8f0","e4f0ff"),ramp("343c70","404a84","4e5c98","6878b8"),ramp("5838a0","8460d8","c0a0ff")),"tomb":(ramp("18101c","302434","4c3c4c","705c64","98848c","c8b8b0"),ramp("342c3c","403848","4c4454","5c5464"),ramp("3c3458","54488c","7c70c0")),
"mine":(ramp("181014","34262a","54403c","786058","a08478","ccb09c"),ramp("3c3234","4a3e3c","584a44","6a5a50"),ramp("6c4c14","a87820","e0b848")),"moon":(ramp("141c44","283468","445494","6c80c0","a0b4e8","e0ecff"),ramp("303c70","3c4a82","4a5c96","6076b4"),ramp("2c6c94","4ca0c0","98dcec")),"star":(ramp("201c40","3c3868","605c94","908cc0","c4c0e8","f8f4ff"),ramp("44406c","504c7c","605c8c","7874a4"),ramp("a07c28","d8b040","f8e090")),"soul":(ramp("14102c","282050","443878","6858a0","988cc8","d0c8f0"),ramp("2c2850","383464","444076","58548c"),ramp("4c2c78","7048a0","a47cd0")),"fort":(ramp("100a14","241824","40283c","644058","8c6478","c0a0a8"),ramp("281c28","342634","403040","524050"),ramp("581828","882438","c04450")),"forge":(ramp("180c10","301c20","503030","784840","a06c54","d0a07c"),ramp("34282c","44343a","524046","645054"),ramp("2c1c1c","3c2624","4c302c")),"pyramid":(ramp("38240c","5c4020","8c6838","b89054","d8b878","f8e4ac"),ramp("8c6c44","9c7c50","ac8c5c","c4a474"),ramp("a87c3c","c89c54","e4c080")),"storm":(ramp("202848","384468","5c6c98","8c9cc4","b8c8e4","ecf4ff"),ramp("50608c","60719c","7084ac","88a0c4"),ramp("4c9c94","74c4b4","b4ecdc")),
"forest":(ramp("181828","2a2c44","40465f","5c6680","7c889c","a4b0b8"),ramp("343850","444a62","525a72","626c82"),ramp("24483c","356848","508850")),
"chrono":(ramp("1c1828","342c44","5c4c50","8c7458","b89c68","e4cc90"),ramp("2c3c5c","3c5070","4c6484","5c7898"),ramp("3c6488","5488ac","84b4cc")),
"water":(ramp("10202c","183848","285868","3c7c84","60a4a0","a0d4c0"),ramp("1c404c","28545c","34686c","447c7c"),ramp("1c5848","2c7858","4ca070"))}
ICE=ramp("5c9cc4","84c0dc","a4d8ec","ccf0fc","ffffff")
PA=ramp("946840","b48854","cca468","e0c088");LAV=ramp("901808","d84010","f87820","ffb838","fff4a8");SKYB=ramp("5c9cdc","78b4ec","98ccf8","c4e4ff","ffffff")
WA=ramp("1c4484","2860a4","3c80c0","68acdc","c8ecf8")
SW=ramp("181828","2a2c44","40465f","5c6680","7c889c","a4b0b8");FLR=ramp("343850","444a62","525a72","626c82");MOS=ramp("24483c","356848","508850")
def stone_face(a,x0,y0,rng,moss=.35):
    for y in range(16):
        for x in range(16):
            r=y//5;q=(x+x0+(r%2)*5)%10
            l=3+(y%5==0)*1-(y%5==4)*2-(q==9)*2+(q==0)*.6-(y>12)*1+(rng.random()>.9)*-1
            a[y0+y,x0+x]=SW[int(np.clip(l,0,5))]
    a[y0+15,x0:x0+16]=SW[0];a[y0,x0:x0+16]=SW[5];a[y0+1,x0:x0+16]=SW[4]
    if rng.random()<moss:
        cx=rng.integers(2,12)
        for i in range(rng.integers(4,9)): 
            h=rng.integers(2,9);x=min(15,cx+i);a[y0:y0+h,x0+x]=MOS[1];a[y0+h-1,x0+x]=MOS[2]
def stube(k,m):
    """Wohnraum: Dielen, verputzte Wände mit Balken, Tür unten."""
    rng=np.random.default_rng(sum(map(ord,k)));h,w=176,320;a=new(w,h);D=ramp("6c4430","8c5c3c","a87048","c08858");rot=rng.random()
    PZ=[ramp("b8a07c","dcc8a0","f0e4c4"),ramp("8ca0a8","b8ccd0","dcecec"),ramp("b89080","dcb8a0","f4dcc8"),ramp("94a07c","bcc89c","e0e8c4"),ramp("9488ac","bcb0d0","e0d8ec")][int(rng.integers(5)) if k!="haus0" else 0];BK=ramp("38241c","5c3c28","84583c","a87c54")
    for y in range(h):
        r=y//8
        for x in range(w):
            q=(x+(r*37)%64)%64;l=1+((r*7+(x+(r*37)%64)//64*3)%3==0)
            if y%8==7: l=0
            elif q==0: l=0
            elif y%8==0: l+=1
            a[y,x]=D[min(3,l)]
    for _ in range(260): x,y=rng.integers(16,w-24),rng.integers(34,h-18);a[y,x:x+rng.integers(3,9)]=D[1]
    rect(a,0,0,w,30,PZ[1]);rect(a,0,0,w,5,BK[1]);rect(a,0,5,w,1,BK[0]);rect(a,0,24,w,6,BK[2]);rect(a,0,24,w,1,BK[3]);rect(a,0,29,w,1,BK[0]);s=a[30:36,:,:3];s[:]=(s*.62).astype(np.uint8)
    for x in range(0,w,40): rect(a,x+14,5,5,19,BK[1]);rect(a,x+14,5,1,19,BK[3])
    for x in(60,220): # Fenster
        rect(a,x,7,26,15,BK[0]);rect(a,x+2,8,22,12,hexc("98c8e8"));rect(a,x+2,8,22,4,hexc("d0ecff"));rect(a,x+12,8,2,12,BK[2]);rect(a,x-2,21,30,3,BK[3])
        for i in range(12): rect(a,x+2+i*2,17+(i%2),2,2,hexc(("508850","78b060")[i%2]))
    for x0 in(0,w-12): rect(a,x0,0,12,h,BK[1]);rect(a,x0+(11 if x0==0 else 0),0,1,h,BK[0]);rect(a,x0+(2 if x0==0 else 9),0,1,h,BK[2])
    rect(a,0,h-14,w,14,BK[1]);rect(a,0,h-14,w,1,BK[3]);rect(a,9*16,h-14,32,14,D[2]);rect(a,9*16,h-6,32,6,hexc("fff0b8"));rect(a,9*16+4,h-22,24,9,hexc("a03848"));rect(a,9*16+6,h-20,20,5,hexc("d06858"))
    for sx in(9*16-3,11*16): rect(a,sx,h-14,3,14,BK[3])
    a[...,3]=255;save(a,f"assets/maps/{k}.png")
def bake(k,m):
    if m.get("home"): return stube(k,m)
    global SW,FLR,MOS,PA,WA
    WA=ramp("1c4484","2860a4","3c80c0","68acdc","c8ecf8")
    SW,FLR,MOS=DUNP[m.get("pal","chrono" if m["theme"]=="snow" else "forest")];PA=PAS.get(m["theme"],PA0)
    if m["theme"]=="ash": SW,_,MOS=DUNP["forge"]
    if m["theme"]=="desert": SW,_,MOS=DUNP["pyramid"]
    if m["theme"]=="sky": SW,_,MOS=DUNP["storm"]
    if m["theme"]=="mystic": SW,_,MOS=DUNP["soul"]
    if m["theme"]=="void": SW,_,MOS=DUNP["fort"]
    if m["theme"]=="snow": SW=DUNP["forest"][0];MOS=DUNP["chrono"][2]
    rng=np.random.default_rng(sum(map(ord,k)));t=m["tiles"];H,W=len(t),len(t[0]);g=np.array([list(r) for r in t]);h,w=H*T,W*T
    a=new(w,h);up=lambda c:np.kron(np.isin(g,list(c)),np.ones((T,T),bool));wat=None
    if m["theme"]!="temple":
        G=np.array(GR[m["theme"]],np.uint8);n=vnoise(h,w,38,rng)*.6+vnoise(h,w,13,rng)*.4
        i=np.clip((n*2.2+.45).astype(int),0,2)
        a[:]=G[i]
        for _ in range(h*w//70): # Halme
            x,y=rng.integers(1,w-2),rng.integers(2,h-1);j=i[y,x];c=G[min(3,j+1)] if rng.random()<.6 else G[max(0,j-1)]
            a[y,x]=c;a[y-1,x+rng.integers(-1,2)]=c
            if rng.random()<.4:a[y,x+1]=c
        wob=(vnoise(h,w,6,rng)-.5)*.75+(rng.random((h,w))-.5)*.12
        p=gf(up(":O").astype(float),4.2)+wob*.42;pm=p>.5
        pn=vnoise(h,w,9,rng)+(rng.random((h,w))-.5)*.35;P=np.array(PA,np.uint8);a[pm]=P[np.clip((pn*2+.9).astype(int),1,2)][pm]
        d=edt(pm);a[pm&(d<=1.2)]=PA[0];sh=pm&(d>1.2)&(d<2.4);a[sh]=PA[1]
        ys,xs=np.where(pm&(d>4))
        for _ in range(len(ys)//130):
            q=rng.integers(len(ys));x,y=xs[q],ys[q];r=rng.random()
            if r<.5: a[y,x:x+2]=PA[3];a[y+1 if y+1<h else y,x:x+2]=PA[0]
            else: a[y,x]=PA[0]
        # Blumen
        ys,xs=np.where(~pm&up(".")) 
        for _ in range(W*H//(7 if k=="hainfurt" else 60 if m["theme"] in("snow","ash","desert") else 900 if m["theme"]=="void" else 9 if m["theme"]=="sky" else 12)):
            q=rng.integers(len(ys));x,y=xs[q],ys[q]
            if not(3<x<w-4 and 3<y<h-4): continue
            c=[hexc(v) for v in("f8f0f8","f8d850","f07890","90b0f8")][rng.integers(4)]
            for _ in range(rng.integers(1,4)):
                fx=int(np.clip(x+rng.integers(-6,7),2,w-3));fy=int(np.clip(y+rng.integers(-5,6),2,h-4));a[fy+1,fx]=G[0];a[fy+2,fx]=G[0]
                for dx,dy in((0,-1),(1,0),(-1,0),(0,1)): a[fy+dy,fx+dx]=c
                a[fy,fx]=hexc("fff4a0")
        # Wasser
        for LQ,WA_ in(("~",WA),("l",LAV)):
            wm=gf(up(LQ).astype(float),3.5)+wob*.25>.5
            if not wm.any(): continue
            if wat is None: wat=new(w,h)
            WA=WA_;d=edt(wm);o=edt(~wm);a[(~wm)&(o<=2.5)]=PA[0];a[(~wm)&(o>2.5)&(o<=4)]=PA[2]
            for f in(0,1):
                A=a if f==0 else wat;keep=A.copy();n=vnoise(h,w,7,np.random.default_rng(3+f))
                l=np.clip(1+(n>.62)*1-(d>12)*(n<.35),0,2).astype(int);A[wm]=np.array(WA,np.uint8)[l][wm]
                A[wm&(d<=2+f)]=WA[3];A[wm&(d<=1)]=WA[4]
                top=wm&~np.roll(wm,5,0);A[top]=WA[0];A[wm&~np.roll(wm,2,0)]=PA[0]
                for _ in range(int(wm.sum())//160):
                    ys,xs=np.where(wm&(d>5));
                    if len(ys)==0: break
                    q=rng.integers(len(ys));A[ys[q],xs[q]:xs[q]+rng.integers(2,6)]=WA[3]
                if f: A[~wm]=keep[~wm]
        qs=gf(up("s").astype(float),3.0)+wob*.3>.5   # Treibsand
        if qs.any():
            yy,xx=np.mgrid[0:h,0:w];rip=np.sin(np.hypot((xx%112-56),(yy%80-40)*1.5)*.55+wob*5)
            Q=np.array(ramp("a87838","c08c48","d4a45c"),np.uint8);a[qs]=Q[np.clip(((rip+1)*1.5).astype(int),0,2)][qs]
        gm=gf(up("g").astype(float),2.6)+wob*.2>.5   # Himmel unter den Inseln
        if gm.any():
            yy,xx=np.mgrid[0:h,0:w];n=vnoise(h,w,46,rng)*.6+vnoise(h,w,17,rng)*.4;a[gm]=np.array((SKYB if m["theme"]!="void" else ramp("0c0818","140e28","20143c","341c54","5c3080")),np.uint8)[np.clip((n*7-1.6).astype(int),0,4)][gm]
            for q in range(18):  # Felsunterseite
                e=gm&np.roll(~gm,q+1,0)&(yy>q)
                lim=11+(vnoise(h,w,7,np.random.default_rng(4))*9).astype(int)
                e&=q<lim;fresh=e&(np.roll(~gm,q,0)==False) if q else e
                a[fresh]=ramp("7c5c40","64483c","503838","40303a")[min(3,q//4)]
                if q%3==1: a[fresh&((xx+q)%7==0)]=hexc("9c7850")
            ed=gm&np.roll(~gm,1,0);a[ed]=GR[m["theme"]][0]
            top=(~gm)&np.roll(gm,1,0);a[top]=GR[m["theme"]][3]
        im=gf(up("i").astype(float),3.0)+wob*.2>.5   # Eis
        if im.any():
            d=edt(im);n=vnoise(h,w,16,rng);I=np.array(ICE,np.uint8);yy,xx=np.mgrid[0:h,0:w]
            a[im]=I[np.clip(1+(n>.45)*1+(((xx+yy*2)%61)<4)*1,0,4)][im];a[im&(d<=2)]=ICE[3];a[im&(d<=1)]=ICE[4]
            ys,xs=np.where(im&(d>4))
            for _ in range(len(ys)//260):
                q=rng.integers(len(ys));x,y=xs[q],ys[q]
                for _ in range(rng.integers(5,14)): x=int(np.clip(x+rng.integers(-1,3),1,w-2));y=int(np.clip(y+rng.integers(-1,2),1,h-2)); a[y,x]=ICE[0] if im[y,x] else a[y,x]
        # Schatten unter Bäumen
        for y in range(H):
            for x in range(W):
                if g[y,x]=="T" or g[y,x] in "bBLFc":
                    r=11 if g[y,x]=="T" else 6;yy,xx=np.mgrid[y*T+8:min(h,y*T+22),max(0,x*T-6):min(w,x*T+T+6)];mm=((xx-x*T-7.5)/r)**2+((yy-y*T-14.5)/(4. if r>6 else 2.6))**2<1;s=a[yy[mm],xx[mm]];s[:,:3]=(s[:,:3]*.68).astype(np.uint8);a[yy[mm],xx[mm]]=s
    else:
        F=np.array(FLR,np.uint8);n=vnoise(h,w,30,rng)
        for y in range(H):
            for x in range(W):
                X,Y=x*T,y*T;b=1+(rng.random()<.3);a[Y:Y+T,X:X+T]=FLR[b];a[Y,X:X+T]=FLR[3];a[Y:Y+T,X]=FLR[min(3,b+1)];a[Y+15,X:X+T]=FLR[0];a[Y:Y+T,X+15]=FLR[0]
                if rng.random()<.16: line(a,X+rng.integers(3,8),Y+2,X+rng.integers(4,12),Y+9,FLR[0])
        cx,cy=w//2,h//2 # Bodenmosaik
        yy,xx=np.mgrid[0:h,0:w];dd=np.hypot(xx-cx+.5,(yy-cy+.5));an=np.arctan2(yy-cy+.5,xx-cx+.5)
        R=46 if k[2:] in("boss","mini") else 27
        ring=(abs(dd-R)<1.6);a[ring]=SW[5];a[abs(dd-R-3)<1]=FLR[0];st=(dd<R*.8)&(dd<R*.34+R*.46*abs(((an*7/(2*np.pi))%1)-.5)*2);a[st]=hexc({"crystal":"8c70e0","tomb":"705090","mine":"a87830","moon":"88a8e8","star":"d0a840","chrono":"b08c4c","water":"4ca8a0","forge":"b85028","pyramid":"5888a8","storm":"90a4cc","soul":"8060c0","fort":"8c2c40"}.get(m.get("pal"),"6a7ca4") if k!="t_boss" else "7c5470");a[st&(dd<R*.2)]=hexc({"crystal":"e0d0ff","tomb":"b8a0d8","mine":"f0c860","moon":"f0f8ff","star":"fff0b0","chrono":"f0dc9c","water":"b0f0dc","forge":"ffc060","pyramid":"f8d868","storm":"d8e4f8","soul":"e0c8ff","fort":"f0a060"}.get(m.get("pal"),"a8bcd8") if k!="t_boss" else "c08890")
        mo=(vnoise(h,w,24,rng)*.7+vnoise(h,w,5,rng)*.3+(rng.random((h,w))-.5)*.12)>.68;a[mo]=MOS[1];mo2=mo&(rng.random((h,w))<.2);a[mo2]=MOS[2]
        for LQ,WA_ in(("~",WA),("l",LAV)):
            wm=up(LQ)
            if not wm.any(): continue
            wat=new(w,h);WA=WA_;d=edt(wm)
            for f in(0,1):
                A=a if f==0 else wat;n=vnoise(h,w,6,np.random.default_rng(f));A[wm]=np.array(WA,np.uint8)[(n>.6)*1][wm];A[wm&(d<=1.5)]=WA[3]
                A[wm&~np.roll(wm,4,0)]=SW[2]
    if m["theme"]=="temple":
        im=up("i")
        if im.any():
            n=vnoise(h,w,14,rng);yy,xx=np.mgrid[0:h,0:w];a[im]=(np.array(ICE,np.uint8)*np.array([.72,.76,.82,1])).astype(np.uint8)[np.clip((n>.45)*1+0+(((xx+yy*2)%53)<4)*1,0,4)][im];d=edt(im);a[im&(d<=1)]=ICE[4]
            g2=(im)&((xx%16==0)|(yy%16==0));a[g2]=ICE[0]
    if m["theme"]=="temple":
        yy,xx=np.mgrid[0:h,0:w];qs=up("s")
        if qs.any():
            rip=np.sin((xx+np.sin(yy*.2)*6)*.35+yy*.5);a[qs]=np.array(ramp("a87838","c08c48","d4a45c"),np.uint8)[np.clip(((rip+1)*1.5).astype(int),0,2)][qs]
        gm=up("g")
        if gm.any():
            n=vnoise(h,w,30,rng);a[gm]=np.array(ramp("28345c","344878","486498","6c8cc0") if m.get("pal")=="storm" else ramp("0c0818","140e28","20143c","341c54"),np.uint8)[np.clip((n*5-.8).astype(int),0,3)][gm]
            for q in range(9): e=gm&np.roll(~gm,q+1,0)&(yy>q);f2=e&~(np.roll(~gm,q,0)) if q else e;a[f2]=SW[max(0,4-q//2)]
            a[(~gm)&np.roll(gm,-1,0)&(yy<h-1)]=SW[5]
        for z in m.get("wind",[]):   # Laufband / Windgitter
            if m["pal"] not in("forge","mine"): continue
            x0,y0,b_,h_=(int(v)*T for v in z[:4])
            for y in range(y0,y0+h_):
                for x in range(x0,x0+b_):
                    if up("#")[y,x]: continue
                    up_=abs(z[5])>abs(z[4]);u,v=((y if z[5]>0 else -y),x) if up_ else ((x if z[4]>0 else -x),y)
                    k_=(u+abs((v%16)-8))%16;a[y,x]=SW[2] if k_>2 else SW[4]
                    if v%16 in(0,15): a[y,x]=SW[1]
    isw=np.isin(g,list("#"));
    face=lambda x,y:y+1<H and not isw[y+1,x]
    def lauf(x,y): # senkrechter Mauerrest ohne Anschluss an Wände: wird als Säulenreihe gezeichnet
        a0=y
        while a0>0 and isw[a0-1,x]: a0-=1
        b0=y
        while b0<H-1 and isw[b0+1,x]: b0+=1
        return a0>0 and b0<H-1 and not any(isw[q,x-1] or isw[q,x+1] for q in range(a0,b0+1))
    for y in range(H):
        for x in range(W):
            if not isw[y,x] : continue
            X,Y=x*T,y*T;pil=m["theme"]=="temple" and 0<x<W-1 and 0<y<H-1 and lauf(x,y)
            if pil:
                for px in range(1,15):
                    l=[2,3,4,5,4,4,3,3,3,2,2,2,1,1][px-1];a[Y-6:Y+16,X+px]=SW[l]
                a[Y-8:Y-3,X:X+16]=SW[4];a[Y-8,X:X+16]=SW[5];a[Y-3,X:X+16]=SW[1];a[Y+12:Y+16,X:X+16]=SW[3];a[Y+12,X:X+16]=SW[5];a[Y+15,X:X+16]=SW[0]
                for q in range(4): z=rng.integers(1,14);a[Y-3:Y+rng.integers(1,9),X+z]=MOS[rng.integers(3)]
                s=a[Y+16:Y+20,X:X+16,:3];s[:]=(s*.62).astype(np.uint8);continue
            if face(x,y): stone_face(a,X,Y,rng)
            else:
                a[Y:Y+T,X:X+T]=SW[1]
                if m["theme"]=="snow": a[Y:Y+T,X:X+T]=ICE[3]
                v=rng.random((T,T));z=a[Y:Y+T,X:X+T];z[v>.93]=SW[2];z[v<.04]=SW[0]
    # Kanten & Schatten
    for y in range(H):
        for x in range(W):
            X,Y=x*T,y*T
            if isw[y,x] and not face(x,y) and not(m["theme"]=="temple" and 0<x<W-1 and 0<y<H-1 and lauf(x,y)):
                if x+1<W and not isw[y,x+1]: a[Y:Y+T,X+13:X+16]=[SW[4],SW[3],SW[0]]
                if x>0 and not isw[y,x-1]: a[Y:Y+T,X:X+3]=[SW[0],SW[4],SW[3]]
                if y>0 and not isw[y-1,x]: a[Y:Y+4,X:X+T]=np.array([SW[0],SW[5],SW[4],SW[2]],np.uint8)[:,None]
            if not isw[y,x] and y>0 and isw[y-1,x] and g[y,x]!="O":
                s=a[Y:Y+5,X:X+T,:3];s[:]=(s*.6).astype(np.uint8)
            if not isw[y,x] and x>0 and isw[y,x-1] and m["theme"]=="temple":
                s=a[Y:Y+T,X:X+4,:3];s[:]=(s*.72).astype(np.uint8)
            if g[y,x]=="O": a[Y:Y+T,X:X+T]=hexc("0c0a16");a[Y+12:Y+16,X:X+T]=SW[2];a[Y+12,X:X+T]=SW[4]
    fr=[q for q in sorted(m.get("warp",{})) if g[int(q.split(",")[1]),int(q.split(",")[0])]=="O"]
    if fr: # Portal
        X,Y=(int(v)*T for v in fr[0].split(","))
        for sx in(X-6,X+32): rect(a,sx,Y-12,6,28,SW[4]);rect(a,sx,Y-12,1,28,SW[5]);rect(a,sx+5,Y-12,1,28,SW[1]);rect(a,sx-1,Y-14,8,3,SW[5])
        rect(a,X-8,Y-19,48,6,SW[4]);rect(a,X-8,Y-19,48,1,SW[5]);rect(a,X-8,Y-14,48,1,SW[1]);rect(a,X,Y-13,32,14,hexc("0c0a16"));blob(a,X+16,Y-17,4,4,ramp("3858b8","68a8f0","c0f0ff"))
        for q in range(22): z=int(rng.integers(X-44,X+76));a[max(0,Y-30):max(0,Y-30)+rng.integers(6,26),max(0,min(w-1,z))]=MOS[rng.integers(3)]
    if m["theme"]=="temple": # Türrahmen
        for d in m["doors"]:
            if d in"ns":
                y=0 if d=="n" else h-16
                for sx in(9*T-4,11*T): rect(a,sx,y,4,16,SW[4]);rect(a,sx,y,1,16,SW[5]);rect(a,sx+3,y,1,16,SW[1])
                for q in range(6): r=(q if d=="n" else 15-q);a[y+r,9*T:11*T,:3]=(a[y+r,9*T:11*T,:3]*(.25+q*.12)).astype(np.uint8)
            else:
                x=0 if d=="w" else w-16
                for q in range(8): c=x+(q if d=="w" else 15-q);a[5*T:6*T,c,:3]=(a[5*T:6*T,c,:3]*(.25+q*.09)).astype(np.uint8)
    a[...,3]=255;save(a,f"assets/maps/{k}.png")
    if wat is not None: save(wat,f"assets/maps/{k}_w.png")
for k,m in M.items(): bake(k,m)
# Risse, Felsen
S="assets/sprites/"
def rock():
    a=new(18,18);R=np.random.default_rng(1);blob(a,9,11,8,7,ramp("484c60","687084","8c98a4","b8c4c8"),.1,R);line(a,9,5,7,10,SW[0]);line(a,7,10,11,13,SW[0]);line(a,7,10,4,12,SW[0]);return outline(a)
def crackw():
    a=new(16,16);stone_face(a,0,0,np.random.default_rng(3),0);line(a,8,1,6,6,SW[0]);line(a,6,6,10,10,SW[0]);line(a,10,10,8,15,SW[0]);line(a,6,6,2,8,SW[0]);line(a,10,10,14,9,SW[0]);b=new(18,18);paste(b,a,1,1);return b
save(sheet([rock(),crackw()]),S+"crack.png")
if len(sys.argv)>1:
    def comp(k):
        a=np.array(Image.open(f"assets/maps/{k}.png"));m=M[k];t=m["tiles"];h=len(t)
        im=lambda n:np.array(Image.open(S+n+".png"));P=[(y,x,c) for y,r in enumerate(t) for x,c in enumerate(r)]
        L=[]
        for y,x,c in P:
            if c=="T": tr=m.get("trees",["tree0","tree1"]);n=tr[(x*7+y*13)%len(tr)];s=im(n);L.append((y*16+15,s,x*16+8-s.shape[1]//2,y*16+15-s.shape[0]))
            if c in"bBLF,": s=im({"b":"bush","B":"barrel","L":"lamp","F":"fence",",":"grass"}[c]);s=s[:,:16] if c=="," else s;L.append((y*16+15,s,x*16+8-s.shape[1]//2,y*16+16-s.shape[0]))
        for e in m["ent"]:
            if e[0]=="house": s=im(e[1]);L.append((e[3]*16+47,s,e[2]*16-4,e[3]*16+49-s.shape[0]))
        for _,s,x,y in sorted(L,key=lambda q:q[0]): paste(a,s,x,y)
        Image.fromarray(a).resize((a.shape[1]*2,a.shape[0]*2),0).save(f"/tmp/{k}.png")
    for k in sys.argv[1:]: comp(k)
