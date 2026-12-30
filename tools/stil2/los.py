from fig import *
def px(a,D,x,y,w,h,f,al=1.):          # Rechteck in Bildpunkten, Mitte x=0 in Spielpixeln
    X=int(round((x+W/2)*D));Y=int(round((H-2-y)*D));z=a[Y:Y+h,X:X+w,:3].astype(float);a[Y:Y+h,X:X+w,:3]=(z*(1-al)+hx(f)*al).astype(np.uint8)
def gesicht(a,p,D,stil):
    g=p.g;y=g["my"]-g["hh"]*.05;ex=g["hw"]*.42;c=p.c;ir=c["iris"];dk=c["haar"][0]
    mund=lambda x,yy,b,f:(px(a,D,x+1/D,yy,b,1,f),px(a,D,x,yy+1/D,1,1,f),px(a,D,x+(b+1)/D,yy+1/D,1,1,f))      # Lächeln
    if stil=="eins":
        for s in(-1,1): px(a,D,s*2.6-.5-.5+(0 if s<0 else 0),y+1,1,2,"141830");px(a,D,s*2.6-.5-.5+(1 if s<0 else -1)*0+(-1 if s<0 else 1),y+1,1,2,"ffffff")
        px(a,D,-1,g["kinn"]+1.6,2,1,"b8604c")
    if stil=="fein":                                                 # 2x: 4x5
        for s in(-1,1):
            x=s*ex-1.0;px(a,D,x,y+1.0,4,1,dk);px(a,D,x+(-.5 if s<0 else 2),y+.5,1,1,dk);px(a,D,x,y+.5,4,4,"ffffff")
            o=.5;px(a,D,x+o,y+.5,2,4,ir);px(a,D,x+o,y+.5,2,2,"141c3c");px(a,D,x+o,y+.5,1,1,"ffffff");px(a,D,x+o,y-1,2,1,"a8d8f8" if not p.w else "b0e098")
            px(a,D,x+(.0 if s<0 else .5),y+2.2,3,1,c["haar"][1])
        px(a,D,0,y-1.7,1,1,c["haut"][1]);mund(-1,g["kinn"]+g["hh"]*.1,2,"a04c40")
        for s in(-1,1): px(a,D,s*ex*1.45-.5,y-1.7,2,1,"f08c70",.55)
    if stil=="real":
        for s in(-1,1):
            x=s*ex-.75;px(a,D,x,y+1,3,1,dk);px(a,D,x,y+.5,3,2,"f8f4f0");px(a,D,x+.5,y+.5,1,2,ir);px(a,D,x+.5,y+.5,1,1,"101828");px(a,D,x,y+1.9,3,1,c["haar"][1])
        px(a,D,0,y-.9,1,2,c["haut"][1]);mund(-1,g["kinn"]+g["hh"]*.13,2,"a85448")
    if stil=="anime":
        for s in(-1,1):
            x=s*ex-1.5;px(a,D,x,y+2.0,6,1,dk);px(a,D,x+(-.5 if s<0 else 3),y+1.5,1,2,dk);px(a,D,x,y+1.5,6,7,"ffffff");o=.5
            px(a,D,x,y+1.5,1,1,c["haut"][3]);px(a,D,x+2.5,y+1.5,1,1,c["haut"][3])
            px(a,D,x+o,y+1.5,4,7,ir);px(a,D,x+o,y+1.5,4,3,"16204c");px(a,D,x+o,y-1,4,1,"a8e0ff" if not p.w else "c8f0a0");px(a,D,x+o,y-.5,4,1,"6aa8f0" if not p.w else "80c870");px(a,D,x+o,y+1.5,2,2,"ffffff");px(a,D,x+o+1.5,y-.5,1,1,"ffffff");px(a,D,x+.5,y-2,4,1,c["haut"][1])
            px(a,D,x+(.5 if s<0 else .5),y+3.2,5,1,c["haar"][1])
        px(a,D,0,y-2.6,1,1,c["haut"][1]);mund(-1,g["kinn"]+g["hh"]*.09,2,"b04c44")
        for s in(-1,1): px(a,D,s*ex*1.5-1,y-2.4,3,1,"ff8c78",.6)
    return a
def gemalt(p,D=4):                                                    # Gesicht als weiche Formen, dann ohne Raster
    g=p.g;y=g["my"]-g["hh"]*.05;ex=g["hw"]*.42;c=p.c
    def E(x,y,rx,ry,f,ton=0.): t=np.linspace(0,2*np.pi,24)[:-1];p.add(maske([(x+np.cos(q)*rx,y+np.sin(q)*ry) for q in t]),f,flach=.9,schatten=0,kontur=False,ton=ton)
    for s in(-1,1):
        E(s*ex,y,.88,1.1,["e8e4f0","ffffff"]);E(s*ex+.04,y-.03,.6,.95,[c["haar"][0],c["iris"],"90c8f8"]);E(s*ex+.04,y+.05,.3,.5,["0c1024"]);E(s*ex-.22,y+.5,.24,.3,["ffffff"])
        p.add(strang([(s*ex-.95,y+.75),(s*ex,y+1.2),(s*ex+.95,y+.75)],[.2,.38,.2]),[c["haar"][0]],schatten=0,kontur=False)
        p.add(strang([(s*ex-1.0,y+2.35),(s*ex,y+2.75),(s*ex+1.0,y+2.4)],[.15,.3,.15]),[c["haar"][1]],schatten=0,kontur=False)
    p.add(strang([(-1.1,g["kinn"]+g["hh"]*.145),(0,g["kinn"]+g["hh"]*.1),(1.1,g["kinn"]+g["hh"]*.145)],[.12,.3,.12]),["a04c40"],schatten=0,kontur=False)
    L=p.licht();out=np.zeros((H*S,W*S,3));al=np.zeros((H*S,W*S))
    for e,v in zip(p.l,L):
        f=np.array(e["f"]);n=len(f);q=np.clip(v*(n-1)*1.12,0,n-1.001);i=q.astype(int);t=np.clip(((q-i)-.5)*2.2+.5,0,1)[...,None]
        col=f[i]*(1-t)+f[np.minimum(i+1,n-1)]*t;m=gf(e["m"].astype(float),1.5)[...,None];out=out*(1-m)+col*m;al=np.maximum(al,m[...,0])
    a=al>.5;kante=gf(a.astype(float),S*.3);lk=np.clip((a-np.roll(np.roll(kante,int(S*.5),0),int(S*.5),1))*1.3-.12,0,1)[...,None]*a[...,None];out=out*(1-lk*.5)+np.array([255,232,190])*lk*.5
    au=np.clip(gf(a.astype(float),S*.12)*3,0,1);out=np.where((al>.5)[...,None],out,np.array([26,20,44]))
    im=np.dstack([out,np.maximum(al,au*.9)*255]).astype(np.uint8);return np.array(Image.fromarray(im).resize((W*D,H*D),Image.LANCZOS))
def alt(w):
    a=np.array(Image.open("/home/claude/dev/assets/sprites/%s.png"%w).convert("RGBA"))[:32,:32];o=np.zeros((H,W,4),np.uint8);k=(32-W)//2;ys=np.where(a[...,3]>0)[0].max();q=a[:ys+1,k:k+W];o[H-1-ys-1:H-1]=q;return o      # Füße auf y=0
def feinschliff(w):
    """Gleiche Auflösung wie jetzt: mehr Farbstufen, warmes Licht oben links, kühle Schatten unten rechts, Iris, Mund, Wangen."""
    a=alt(w);z=a[...,:3].astype(float);m=a[...,3]>0;dunkel=z.sum(2)<170;innen=m&~dunkel;ys,xs=np.where(m);y0,y1=ys.min(),ys.max()
    out=z.copy();kopf=y0+13
    for y,x in zip(ys,xs):
        c=z[y,x]
        if dunkel[y,x]:
            aussen=not all(0<=y+j<H and 0<=x+i<W and m[y+j,x+i] for i,j in((1,0),(-1,0),(0,1),(0,-1)))
            if aussen and (x<W/2 and y<kopf or y<y0+4): out[y,x]=c*1.0+np.array([26,20,34])
            continue
        q=(y-y0)/(kopf-y0) if y<kopf else (y-kopf)/(y1-kopf);u=.5-q*.55-(x-W/2)/W*.75
        out[y,x]=np.clip(c*(1+u*(.34 if c.min()<150 else .16))+np.array([14,4,-4])*u,0,255)
        ob=y>0 and dunkel[y-1,x] or x>0 and dunkel[y,x-1] and x<W/2
        if ob and x<W/2+3 and c.min()<150: out[y,x]=np.clip(out[y,x]*1.12+np.array([26,20,10]),0,255)
    aug=[(y,x) for y,x in zip(ys,xs) if y0+7<y<y0+12 and dunkel[y,x] and any(0<=x+i<W and z[y,x+i].min()>235 for i in(-1,1))]
    if aug:
        yu=max(y for y,x in aug)
        for y,x in aug:
            if y==yu: out[y,x]=hx(PAL[w]["iris"])*.85
        xs_=sorted({x for y,x in aug});mx=(xs_[0]+xs_[-1])//2
        for x in(mx,mx+1): out[yu+2,x]=hx("b05848")
        for x in(xs_[0]-1,xs_[-1]+1): out[yu+1,x]=out[yu+1,x]*.55+hx("ff8468")*.45
    a[...,:3]=np.clip(out,0,255);return a
def alle():
    r={}
    for w in("kael","lina"):
        r["1",w]=feinschliff(w),1
        p=figur(w,hw=5.4,kinn=15.6);r["2",w]=gesicht(raster(p,2),p,2,"fein"),2
        p=figur(w,hip=12.4,sh=21.6,kinn=22.2,top=31.4,hw=3.9,sw=4.4 if w=="kael" else 3.7,ww=3.0 if w=="kael" else 2.4,bein=1.75 if w=="kael" else 1.5,arm=1.3 if w=="kael" else 1.05);r["3",w]=gesicht(raster(p,2,dither=False),p,2,"real"),2
        p=figur(w,hip=6.8,sh=13.0,kinn=12.6,top=27.6,hw=6.9,sw=3.7,ww=2.7,bein=1.6,arm=1.2);r["4",w]=gesicht(raster(p,2,kontur="selbst",rand=True),p,2,"anime"),2
        p=figur(w,hip=10.2,sh=18.6,kinn=18.6,top=29.6,hw=4.7,sw=4.2 if w=="kael" else 3.6,ww=2.9 if w=="kael" else 2.5,bein=1.7);r["5",w]=gemalt(p),4
    return r
if __name__=="__main__":
    from PIL import ImageFont
    r=alle();r["0","kael"]=alt("kael"),1;r["0","lina"]=alt("lina"),1
    F=lambda n:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",n)
    bg=Image.open("/home/claude/stil/bg.png").convert("RGBA")                       # Spielbild 1280x720 = 4 Bildschirmpunkte je Spielpixel
    TI=["Jetzt","1  Feinschliff","2  Doppelte Auflösung","3  Erwachsen","4  Anime","5  Gemalt"]
    pw,ph=640,560;C=Image.new("RGBA",(3*pw+40,2*(ph+70)+10),(20,18,32,255));d=ImageDraw.Draw(C)
    def setz(ziel,a,D,x,y,k):       # Fußpunkt x,y in Zielpunkten, k Zielpunkte je Spielpixel
        im=Image.fromarray(a).resize((W*k,H*k),0 if D<4 else 1);sh=Image.new("RGBA",ziel.size,(0,0,0,0));ImageDraw.Draw(sh).ellipse([x-6*k,y-1.5*k,x+7*k,y+2*k],fill=(20,20,40,90));ziel.alpha_composite(sh);ziel.alpha_composite(im,(int(x-W*k/2),int(y-(H-2)*k)))
    for i in range(6):
        P=bg.crop((90,360,90+pw//2,360+ph//2)).resize((pw,ph),0)
        for j,w in enumerate(("kael","lina")): a,D=r[str(i),w];setz(P,a,D,190+j*250,ph-70,12)
        X,Y=10+(i%3)*(pw+10),10+(i//3)*(ph+70);C.paste(P.convert("RGB"),(X,Y+56));d.text((X+8,Y+8),TI[i],font=F(34),fill=(255,214,90))
    C.convert("RGB").save("/tmp/ELDORIA-Figurenstile.png")
    G=bg.copy()
    for i in range(6):
        for j,w in enumerate(("kael","lina")): a,D=r[str(i),w];setz(G,a,D,130+i*200+j*76,452,4)
        ImageDraw.Draw(G).text((130+i*200+20,484),"jetzt" if i==0 else str(i),font=F(24),fill=(255,255,255),stroke_width=3,stroke_fill=(20,18,32))
    G.convert("RGB").save("/tmp/ELDORIA-Figurenstile-im-Spiel.png")
