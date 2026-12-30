import puppe,numpy as np
from puppe import *
from PIL import ImageFont
def gr(w,h): puppe.W,puppe.H=w,h;puppe.S=16 if w<60 else 8
def rot(pts,g,c=(0,8)):
    a=np.radians(g);return [(c[0]+(x*np.cos(a)-y*np.sin(a)),c[1]+(x*np.sin(a)+y*np.cos(a))) for x,y in pts]
class Z:
    def __init__(s): s.p=Puppe()
    def A(s,pts,f,glatt=False,**k): s.p.add(maske(pts,glatt),f,**k)
    def L(s,pts,ws,f,**k): s.p.add(strang(pts,ws),f,**k)
    def E(s,x,y,rx,ry,f,**k): t=np.linspace(0,2*np.pi,25)[:-1];s.p.add(maske([(x+np.cos(q)*rx,y+np.sin(q)*ry) for q in t]),f,**k)
    def R(s,x,y,w,h,f,**k): s.A([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],f,**k)
    def D(s,pts,ws,f,ton=0.): s.p.add(strang(pts,ws),f,ton=ton,schatten=0,kontur=False)      # Detail ohne Schatten
    def bild(s): return raster(s.p,2)
def px(a,x,y,w,h,f,al=1.):
    X=int(round((x+puppe.W/2)*2));Y=int(round((puppe.H-2-y)*2));z=a[Y:Y+h,X:X+w];z[...,:3]=(z[...,:3]*(1-al)+hx(f)*al);z[...,3]=255
def stern(cx,cy,r,r2=None,n=5,g=90): r2=r2 or r*.45;return [(cx+np.cos(np.radians(g+i*180/n))*(r if i%2==0 else r2),cy+np.sin(np.radians(g+i*180/n))*(r if i%2==0 else r2)) for i in range(2*n)]
GO=["7c4410","c08020","f0c040","fff0a0","ffffff"];ST=["283048","586484","98a8c4","d4e0f0","ffffff"];HO=["341a10","5c341c","8c5830","bc8448","e4b474"];LE=["341c14","6c3c24","a0643c","d09458"];RO=["5c1028","a02038","e04050","ff8878","ffd0c0"];BL=["182858","2c50a0","4c88e0","90c8ff","e8f8ff"];GL=["6890b0","a8d0e8","e0f4ff","ffffff"];GR=["143820","286034","4c9444","88c858","d0f090"];LI=["341860","6830b0","a060e8","d8a8ff","ffffff"]
def schwert(kl,gr_,st,sonne=False):
    z=Z();G=-45;r=lambda p:rot(p,G,(-1.2,6.8))
    b=1.35 if not sonne else 1.6
    z.A(r([(-b,.8),(-b*.92,10.4),(0,13),(b*.92,10.4),(b,.8)]),kl,rund=1.3,ton=.2);z.A(r([(-.3,1),(-.25,9.6),(.25,9.6),(.3,1)]),kl,schatten=0,kontur=False,ton=-.32)
    z.L(r([(0,.2),(0,-4.2)]),[1.3,1.3],st,rund=.6)
    for y in(-1.2,-2.3,-3.4): z.D(r([(-.7,y),(.7,y+.4)]),[.35,.35],st,ton=-.35)
    if sonne: z.A(r([(-4.2,1.4),(-2.2,-.2),(0,-.9),(2.2,-.2),(4.2,1.4),(2.4,1.2),(0,1.8),(-2.4,1.2)]),gr_,rund=.9)
    else: z.L(r([(-3.6,.9),(-1.6,.1),(1.6,.1),(3.6,.9)]),[1.3,1.3,1.3,1.3],gr_,rund=.7)
    z.E(*r([(0,-5)])[0],1.15,1.15,gr_,rund=.8);z.E(*r([(0,.25)])[0],.85,.85,RO if sonne else BL,rund=.6);a=z.bild();return a
def eisenschwert(): return schwert(ST,GO,LE)
def sonnenklinge():
    a=schwert(["a03808","f07810","ffc030","fff0a0","ffffff"],GO,["501018","902028","c84038"],True)
    for x,y in((5.2,15.6),(-1,14.6),(7.2,9.6)): px(a,x,y,1,1,"fff4b0");px(a,x-.5,y-.5,3,1,"ffd050");px(a,x,y-1,1,1,"ffd050")
    return a
def spiegelschild():
    z=Z();P=lambda k:[(-6.6*k,14.6-(1-k)*6),(0,16-(1-k)*7),(6.6*k,14.6-(1-k)*6),(6.4*k,8-(1-k)*1),(4*k,3+(1-k)*3.6),(0,.4+(1-k)*6),(-4*k,3+(1-k)*3.6),(-6.4*k,8-(1-k)*1)]
    z.A(P(1),GO,rund=1.1);z.A(P(.8),["5068b0","88b4ec","c4e4ff","ffffff"],rund=3,ton=.02)
    z.A([(-4.6,13),(-2.4,13.8),(-4.6,8.4)],GL,flach=1,ton=.4,schatten=0,kontur=False);z.A([(-1,14.2),(.2,14.4),(-4,5.6),(-4.4,6.8)],GL,flach=1,ton=.4,schatten=0,kontur=False)
    z.A(stern(0,8.8,3.8,1.5,4),LI,rund=1,ton=.25);z.E(0,8.8,1,1,BL,rund=.7);return z.bild()
def sternenbogen():
    z=Z();B=["202c70","4058c0","80a0f0","d0e4ff","ffffff"]
    z.D([(-3.4,15.6),(-2.6,8),(-3.4,.6)],[.55,.55,.55],["d8e8ff","ffffff"]);z.L([(-3.6,15.8),(1.6,14.4),(4,11.4),(3.8,8.1),(4,4.8),(1.6,1.8),(-3.6,.4)],[1,2,2.2,2,2.2,2,1],B,rund=1,ton=.12)
    z.L([(3.9,9.8),(3.8,8.1),(3.9,6.4)],[2,2.2,2],LE,rund=.9);z.A(stern(3.3,13.2,1.9),GO,rund=.7);z.A(stern(3.3,3,1.9),GO,rund=.7)
    z.L([(-6.6,8.1),(6.2,8.1)],[.6,.6],GO,rund=.3);z.A([(8,8.1),(5.6,9.6),(5.6,6.6)],ST,rund=.8);z.A([(-7.4,9.4),(-5,8.6),(-5,7.6),(-7.4,6.8),(-6.6,8.1)],RO,rund=.6);return z.bild()
def bombe():
    z=Z();z.E(-.6,6,5.8,5.8,["10121e","282c44","4c5474","8890b4","e0e8ff"],rund=5);z.A([(1.4,11.4),(3.8,10),(5,12),(2.6,13.4)],ST,rund=.8);z.L([(4,12.4),(5.2,14.2),(6.6,14)],[.7,.7,.6],HO,rund=.3)
    z.D([(-3.6,8.6),(-2.4,9.8)],[1.2,.9],["ffffff"]);a=z.bild()
    for x,y,w,h,f in((6,16.6,2,6,"ffd040"),(5,15.6,6,2,"ffd040"),(6,15.6,2,2,"ffffff"),(5.2,16.4,1,1,"ff8030"),(7.6,14.4,1,1,"ff8030")): px(a,x,y,w,h,f)
    return a
def laterne():
    z=Z();z.L([(-2.6,12.6),(-1.8,15.4),(1.8,15.4),(2.6,12.6)],[.7]*4,ST,rund=.4);z.A([(-3.6,11.4),(-1.8,13.6),(1.8,13.6),(3.6,11.4)],GO,rund=1);z.R(-3.2,3,6.4,8.6,["b05810","f0a020","ffd860","fff8d0"],rund=3.2,ton=.12)
    for x in(-3.3,-.35,2.6): z.R(x,3,.7,8.6,GO,ton=-.3,rund=.4,schatten=.1)
    z.A([(-4.2,1.2),(4.2,1.2),(3.4,3.4),(-3.4,3.4)],GO,rund=.9);z.R(-4.2,11,8.4,.9,GO,rund=.4,ton=.1);a=z.bild();px(a,-1.75,8,2,5,"ffffff");px(a,1,8,2,5,"fff4c0");return a
def trank():
    z=Z();z.A([(-1.5,13.4),(-1.6,10.4),(-5,7.6),(-5.8,4.6),(-4.4,1.4),(0,.4),(4.4,1.4),(5.8,4.6),(5,7.6),(1.6,10.4),(1.5,13.4)],GL,True,rund=2.5,ton=-.05)
    z.A([(-4.9,6.7),(4.9,6.7),(5.1,4.6),(3.9,1.9),(0,1),(-3.9,1.9),(-5.1,4.6)],RO,rund=3.6,ton=.04);z.A([(-4.9,6.7),(-2.4,7.4),(0,6.5),(2.6,7.3),(4.9,6.7),(0,5.9)],RO,ton=.4,schatten=0,kontur=False)
    z.R(-1.9,12.2,3.8,1.2,GL,rund=.5);z.A([(-1.4,13.2),(1.4,13.2),(1.6,15.8),(-1.6,15.8)],HO,rund=.9)
    z.L([(-1.9,10.8),(1.9,10.8)],[.7,.7],GO,rund=.3);a=z.bild()
    for x,y,w,h in((-4,6.2,1,4),(-3.5,7.4,1,2),(1.5,4.4,2,2),(-.5,3.2,1,1),(3,5.8,1,1)): px(a,x,y,w,h,"ffffff",.85 if x<0 else .6)
    return a
def eintopf():
    z=Z();z.A([(-7,8),(7,8),(6.4,4),(3.6,1),(-3.6,1),(-6.4,4)],HO,True,rund=3);z.R(-2.8,.3,5.6,1.2,HO,rund=.5,ton=-.15);z.E(0,8.2,7.2,2.4,HO,rund=.9,ton=.12);z.E(0,8.2,6,1.7,["8c3810","d06820","f0a040","ffd080"],flach=.5,ton=.05)
    z.E(-2.8,8.6,1.4,.9,["a02818","e85030","ff9870"],rund=.6);z.E(1,7.7,1.3,.8,["c89030","ffe080","fff8d0"],rund=.6);z.E(3.2,8.8,1.1,.7,GR,rund=.5);z.D([(-.6,9.2),(.4,9.5)],[.6,.5],GR,ton=.2);a=z.bild()
    for x,y in((-2,11.5),(-2.5,12.5),(-2,13.5),(-1.5,14.5),(1.5,12),(2,13),(1.5,14),(1,15)): px(a,x,y,1,2,"ffffff",.75)
    return a
def feuerrobe():
    z=Z();F=["50101c","982018","dc4818","ff8c30","ffd070"]
    for s in(-1,1): z.A([(s*2.8,13.6),(s*5,13),(s*7.6,7.4),(s*5.2,5.8),(s*3.6,9)],F,rund=1.6);z.A([(s*7.7,7.7),(s*5.1,6.1),(s*5.5,5.1),(s*8,6.7)],GO,rund=.5)
    z.A([(-3,14.4),(3,14.4),(3.8,9.4),(5.4,1.2),(2.4,.2),(0,1),(-2.4,.2),(-5.4,1.2),(-3.8,9.4)],F,rund=2.6)
    z.A([(-3,14.8),(-1.2,14.9),(0,12.6),(1.2,14.9),(3,14.8),(1,10.4),(-1,10.4)],GO,rund=.7);z.R(-3.5,7.6,7,1.3,GO,rund=.5);z.E(0,8.2,1.1,1.1,RO,rund=.7)
    z.A([(-3.6,1.2),(-3,4.6),(-2,3),(-1,5.8),(0,3.2),(1,5.8),(2,3),(3,4.6),(3.6,1.2),(0,1.4)],["f09020","ffd040","fff4a0"],flach=.5,schatten=0,kontur=False,ton=-.1);return z.bild()
def sturmstiefel():
    z=Z();B=["1c2464","3c4cb0","6c84e4","b0c8ff"];
    for dx,t in((3,-.2),(-1.6,0)):
        z.A([(dx-2,13),(dx+1.6,13),(dx+1.7,6),(dx+4.8,4),(dx+4.8,1.6),(dx-2.2,1.6),(dx-2.2,6)],B,rund=1.6,ton=t);z.R(dx-2.4,.7,7.4,1.2,GO,rund=.5,ton=t);z.R(dx-2.4,11.8,4.4,1.7,ST,rund=.7,ton=t+.1);z.R(dx-2.3,5.4,4.2,.9,GO,rund=.4,ton=t)
    W_=["b0c4e8","e4eeff","ffffff"]
    for i,(l,y) in enumerate(((5.6,14.6),(4.8,12.4),(3.6,10.4))): z.A([(-3,9.6-i*.6),(-3.4-l*.6,y+.6),(-3.4-l,y+1.4),(-3-l*.5,y-1.4),(-2.6,8-i*.6)],W_,rund=.9,ton=.35)
    return z.bild()
def ring():
    z=Z();t=np.linspace(0,2*np.pi,40)
    z.L([(np.cos(q)*4.6,5.2+np.sin(q)*4.6) for q in t],[2]*40,GO,rund=1);z.A([(-2.8,9.4),(2.8,9.4),(2,11),(-2,11)],GO,rund=.7);z.A([(-3,13),(-1.6,15.4),(1.6,15.4),(3,13),(0,9.6)],RO,rund=2);z.A([(-3,13),(-1.2,13),(0,9.8)],RO,ton=-.1,schatten=0,kontur=False);z.A([(-1.2,13),(1.2,13),(0,9.8)],RO,ton=.24,schatten=0,kontur=False);z.D([(-1.8,14.4),(-.4,14.6)],[.7,.5],["ffffff"]);return z.bild()
def amulett():
    z=Z();z.L([(-5.4,15.8),(-4.4,11.6),(-1.6,8.8),(1.6,8.8),(4.4,11.6),(5.4,15.8)],[.8]*6,GO,rund=.4)
    for x,y in((-4.9,13.4),(-3.2,10.2),(3.2,10.2),(4.9,13.4)): z.E(x,y,.8,.8,GO,rund=.5,ton=.1)
    z.A(stern(0,4.6,5,3.4,8),GO,rund=1);z.E(0,4.6,3.1,3.1,BL,rund=2.6);z.A(stern(0,4.6,2.2,.7,4),["d0f0ff","ffffff"],flach=.6,schatten=0,kontur=False);return z.bild()
def flamme():
    z=Z();z.A([(0,16),(-1.4,12.6),(-4,10.6),(-3.8,13),(-6,8.6),(-5.8,4),(-3,.9),(0,.2),(3,.9),(5.8,4),(5.6,8.4),(4.2,11.4),(3.4,9.4),(2,12.6)],["901008","d83010","ff6c18","ff9c30"],rund=3)
    z.A([(.2,12),(-1,9.4),(-3.6,7.4),(-3.8,4),(-2,1.6),(0,1),(2.2,1.6),(3.8,4),(3.2,7),(1.8,8.4)],["f07010","ffa820","ffd848"],schatten=0,kontur=False,ton=.1);z.A([(0,7.6),(-1.6,5),(-1.5,2.8),(0,1.6),(1.6,2.8),(1.5,5)],["fff0a0","ffffff"],flach=.8,schatten=0,kontur=False);a=z.bild()
    for x,y in((-5,14.4),(4.6,14.8),(6,12)): px(a,x,y,2,2,"ffb040")
    return a
def kristall():
    z=Z();K=LI
    for p,t in(([(3.6,.6),(2.2,5.4),(4.4,9.4),(6.6,6.4),(6.4,1.6)],-.1),([(-3.4,.6),(-6.2,2),(-6.6,5.4),(-4.6,8),(-2.4,5)],-.05),([(-2.6,.4),(-3.4,9),(.2,15.8),(3.4,10),(2.8,.4)],0)):
        z.A(p,K,rund=2,ton=t);c=np.mean(p,0)
    z.A([(-2.6,.4),(-3.4,9),(.2,15.8),(-.6,8.6),(-.2,.4)],K,ton=.24,schatten=0,kontur=False,flach=.6);z.A([(.2,15.8),(3.4,10),(-.6,8.6)],K,ton=.02,schatten=0,kontur=False,flach=.7);z.A([(-4.6,8),(-6.6,5.4),(-4.8,4.6)],K,ton=.3,schatten=0,kontur=False);a=z.bild()
    for x,y in((-1.8,10.6),(5.6,13)): px(a,x,y+.5,1,3,"ffffff");px(a,x-.5,y,3,1,"ffffff")
    return a
def kraut():
    z=Z();z.L([(0,.2),(-.2,5),(.4,11)],[1,.9,.5],GR,rund=.4,ton=-.2)
    for x,y,l,g in((0,4,5,28),(0,4.4,5,150),(0,7.4,4.8,42),(0,7.6,4.8,138),(.3,10,5.6,92)):
        z.A(rot([(0,-.3),(l*.35,1.7),(l*.75,1.3),(l,0),(l*.75,-1.3),(l*.35,-1.7)],g,(x,y)),GR,True,rund=1.3);z.D(rot([(.4,0),(l*.8,0)],g,(x,y)),[.3,.2],GR,ton=-.4)
    for x,y in((-2.6,11.8),(2.8,12)): z.E(x,y,1,1,["c84870","ff90b0","ffd8e4"],rund=.7)
    return z.bild()
def schluessel():
    z=Z();t=np.linspace(0,2*np.pi,30);z.L([(np.cos(q)*3+-4,9+np.sin(q)*3) for q in t],[1.7]*30,GO,rund=.8);z.L([(-1,9),(7,9)],[1.6,1.6],GO,rund=.8)
    for x,h in((3.4,3),(5.2,2.2),(6.8,3.4)): z.R(x-.5,9-h-.4,1.1,h,GO,rund=.5)
    z.R(-.9,7.7,1.1,2.6,GO,rund=.5,ton=.1);z.E(-4,9,1.4,1.4,RO,rund=1);a=z.bild();return a
def splitter():
    z=Z();z.A(stern(0,8,8,3.7),["2868b0","58b0f0","a8e4ff","ffffff"],rund=3)
    for i in range(5): g=90+72*i;z.A([(0,8),(np.cos(np.radians(g))*7.8,8+np.sin(np.radians(g))*7.8),(np.cos(np.radians(g-36))*3.5,8+np.sin(np.radians(g-36))*3.5)],["2868b0","58b0f0","a8e4ff","ffffff"],ton=-.16 if i in(0,3,4) else .12,flach=.6,schatten=0,kontur=False)
    a=z.bild();px(a,-1,9.4,3,3,"ffffff");return a
def karte():
    z=Z();P_=["8c6438","c8a068","ecd4a0","fff0cc"];z.A([(-7,13.6),(-2.4,12.6),(2.2,14),(7,13),(6.8,2.2),(2.4,3),(-2.2,1.8),(-6.8,2.8)],P_,rund=1.6,flach=.3,ton=.1)
    for x,y0,y1 in((-2.3,12.4,2),(2.3,13.8,3)): z.D([(x,y0),(x,y1)],[.4,.4],P_,ton=-.35)
    z.D([(-5.4,4.6),(-4,7),(-1,6.4),(1,9)],[.5]*4,BL);z.A([(-5.4,9.4),(-4.2,11.8),(-3,9.4)],GR,schatten=.2);z.A([(-3.8,9),(-2.8,11),(-1.8,9)],GR,schatten=.2)
    for a_,b in(((3.4,11.6),(5.6,9.4)),((5.6,11.6),(3.4,9.4))): z.D([a_,b],[.8,.8],["c02030"])
    a=z.bild()
    for x,y in((1.5,9.5),(2.3,10),(4,7),(4.5,6),(3.8,5)): px(a,x,y,1,1,"a03028")
    return a
IT=[("Eisenschwert","iron_sword",eisenschwert),("Sonnenklinge","sun_blade",sonnenklinge),("Spiegelschild","mirror_shield",spiegelschild),("Sternenbogen","star_bow",sternenbogen),("Bombe","bomb",bombe),("Laterne","lantern",laterne),
("Heiltrank","potion_s",trank),("Eintopf","soup",eintopf),("Feuerrobe","firerobe",feuerrobe),("Sturmstiefel","storm_boots",sturmstiefel),("Ring der Stärke","ring_str",ring),("Sternenamulett","amulet",amulett),
("Feuerzauber","fire",flamme),("Kristall","magic_crystal",kristall),("Kraut","herb",kraut),("Großer Schlüssel","big_key",schluessel),("Sternensplitter","star_shard",splitter),("Alte Karte","old_map",karte)]
F=lambda n:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",n)
if __name__=="__main__":
    import json
    I=json.load(open('/home/claude/dev/data/icons.json'));ic=Image.open('/home/claude/dev/assets/sprites/icons.png').convert('RGBA');gr(20,20)
    pw,ph=330,190;C=Image.new("RGBA",(6*pw+10,3*(ph+40)+10),(20,18,32,255));d=ImageDraw.Draw(C)
    for i,(t,k,f) in enumerate(IT):
        X,Y=10+(i%6)*pw,8+(i//6)*(ph+40);d.text((X+4,Y+2),t,font=F(21),fill=(255,214,90))
        for j in range(2): d.rectangle([X+j*160,Y+34,X+j*160+152,Y+34+ph-14],fill=(34,30,58),outline=(200,160,80) if j else (90,84,120),width=2)
        a=ic.crop((I[k]*16,0,I[k]*16+16,16)).resize((128,128),0);C.alpha_composite(a,(X+12,Y+34+24));b=Image.fromarray(f()).resize((160,160),0);C.alpha_composite(b,(X+160-4,Y+34+8))
    C.convert("RGB").save("/tmp/ELDORIA-Stil-2-Items.png")
