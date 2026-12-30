from dinge import *
import dinge
SN=["34384c","5c6480","8c96b0","bcc6d8","e8eef8"];BR=["24140e","44281a","6c4228","946038","bc8850"]
R=np.random.default_rng(5)
def truhe():
    gr(26,26);z=Z();z.R(-8.6,0,17.2,8.6,HO,rund=3)
    for y in(2.8,5.6): z.D([(-8.4,y),(8.4,y)],[.3,.3],HO,ton=-.45)
    z.A([(-9,8),(-9,11.4),(-7,14.6),(-3.4,16),(3.4,16),(7,14.6),(9,11.4),(9,8)],HO,rund=4,ton=.04)
    for y in(10.8,13.2): z.D([(-8.4+(y-10.8)*.6,y),(8.4-(y-10.8)*.6,y)],[.3,.3],HO,ton=-.42)
    for x in(-9,6.8): z.R(x,0,2.2,8.4,GO,rund=.7)
    for s in(-1,1): z.A([(s*9.1,8),(s*9.1,11.5),(s*7.1,14.8),(s*5.2,15.6),(s*5.2,13.8),(s*6.9,11.2),(s*6.9,8)],GO,rund=.7)
    z.R(-9.3,7.4,18.6,1.5,GO,rund=.6);z.R(-9.2,-.1,18.4,1.1,GO,rund=.5,ton=-.1);z.A([(-2,10),(2,10),(2,5.6),(0,4.6),(-2,5.6)],GO,rund=1);z.E(0,7.9,.65,.7,["100810"],schatten=0);z.A([(-.35,7.8),(.35,7.8),(.45,6.2),(-.45,6.2)],["100810"],schatten=0,kontur=False)
    for x in(-7.9,7.9):
        for y in(2,5): z.E(x,y,.45,.45,GO,rund=.4,ton=.3,schatten=.2)
    return z.bild()
def fass():
    gr(24,24);z=Z();z.A([(-5.4,.4),(-7,4),(-7.4,8.4),(-7,12.8),(-5.6,16),(5.6,16),(7,12.8),(7.4,8.4),(7,4),(5.4,.4),(0,-.1)],HO,rund=5.5)
    for x in(-4.6,-1.6,1.6,4.6): z.D([(x*.82,.6),(x*1.05,8),(x*.84,15)],[.35]*3,HO,ton=-.45)
    for y,b in((3.4,6.9),(12.4,7)): z.L([(-b,y+.4),(0,y-.5),(b,y+.4)],[1.5]*3,SN,rund=.6,ton=-.05);z.E(-b*.55,y-.2,.4,.4,SN,ton=.4,rund=.3,schatten=.1);z.E(b*.5,y-.2,.4,.4,SN,ton=.4,rund=.3,schatten=.1)
    z.E(0,16,5.8,1.9,HO,rund=.8,ton=.12);z.E(0,16,4.8,1.3,HO,flach=.8,ton=-.05,schatten=0)
    for x in(-2,0,2): z.D([(x,15),(x,17)],[.3,.3],HO,ton=-.45)
    return z.bild()
def laternenpfahl():
    gr(24,42);z=Z();z.A([(-3.4,0),(3.4,0),(2.2,2),(1.6,4),(-1.6,4),(-2.2,2)],SN,rund=1.2);z.R(-.95,3,1.9,21,SN,rund=.9)
    for y in(9,17,23): z.R(-1.5,y,3,1.2,SN,rund=.6,ton=.1)
    z.L([(-4,24.4),(-2.4,25.4),(2.4,25.4),(4,24.4)],[.8]*4,SN,rund=.4);z.R(-3.6,26,7.2,7,["d07818","ffb838","ffe47c","fffbe0"],rund=3.4,ton=.18)
    for x in(-3.9,-.35,3.2): z.R(x,25.6,.7,7.6,SN,rund=.4,schatten=.1,ton=-.1)
    z.A([(-5,33),(5,33),(2.4,36.4),(-2.4,36.4)],SN,rund=1.4);z.R(-4.4,25.2,8.8,1.1,SN,rund=.5);z.E(0,37.2,1,1,GO,rund=.7);a=z.bild();px(a,-1.9,30.8,2,5,"ffffff");px(a,1.1,30.8,2,5,"ffffff");return a
def schrein():
    gr(30,44);z=Z();z.A([(-11.4,0),(11.4,0),(11.4,3.4),(10.6,4.4),(-10.6,4.4),(-11.4,3.4)],SN,rund=1.6);z.A([(-8.4,4.2),(8.4,4.2),(8.4,7.4),(7.8,8.2),(-7.8,8.2),(-8.4,7.4)],SN,rund=1.5);z.A([(-4.8,8),(4.8,8),(3.8,10.4),(3.8,18),(5,20),(-5,20),(-3.8,18),(-3.8,10.4)],SN,rund=2.4)
    for x,y in((-9,2),(-3,2.2),(4,1.8),(8.6,2.4),(-5.6,6),(1.4,6.4),(6,6)): z.D([(x,y),(x+1.8,y+.1)],[.35,.3],SN,ton=-.35)
    for y in(11.4,14,16.6): z.D([(-1.1,y),(0,y+1),(1.1,y)],[.45,.45,.45],["2060a8","60c8ff","d0f8ff"],ton=.3)
    for x,y in((-10,4.4),(-8.6,4.6),(7,8.2),(9.4,4.4),(-7,8.1)): z.E(x,y,1.5,.8,GR,rund=.8)
    z.E(0,20.6,3.6,1.1,GO,rund=.7);z.A(stern(0,30.6,9.4,2.3,4),["2c6cc0","5cb4f4","b0e8ff","ffffff"],rund=2.4,ton=.05);z.A(stern(0,30.6,5,2,4,45),["2c6cc0","5cb4f4","b0e8ff","ffffff"],rund=1.4,schatten=.1,ton=.1);z.E(0,30.6,1.7,1.7,["e8fcff","ffffff"],flach=1,schatten=0,kontur=False);return z.bild()
def baum():
    gr(46,48);z=Z();z.A([(-2.6,12),(-2.4,4),(-6,.4),(-2.6,1.2),(0,-.2),(2.6,1.2),(6.4,.2),(2.6,4),(2.8,12)],BR,rund=2.4)
    for x in(-1.2,.6): z.D([(x,11),(x*1.2,3)],[.4,.3],BR,ton=-.4)
    G=["0c3028","1c5434","3c843c","78b83c","c0e458"]
    for x,y,r_,t in((-10,16,7,-.2),(9.6,16,7,-.24),(0,14,8,-.22),(-13,23,7,-.05),(12.6,23,7,-.12),(0,22,10,-.05),(-8.6,30,7.6,.04),(8,30,7.6,-.02),(-.6,34.4,8,.08)):
        z.E(x,y,r_,r_*.84,G,rund=5,ton=t,schatten=.5)
        for k in range(int(r_*3.4)):
            q=R.uniform(0,2*np.pi);w=r_*np.sqrt(R.uniform(0,.92));X,Y=x+np.cos(q)*w,y+np.sin(q)*w*.8;h=(-np.cos(q)*.4+np.sin(q)*.75)*w/r_;z.L([(X-.9,Y-.15),(X,Y+.45),(X+.9,Y-.15)],[.5,1,.5],G,rund=.7,ton=t+h*.42+R.uniform(-.06,.1),schatten=.16,kontur=False)
    for x,y in((-9,26),(5,20),(10.4,28),(-3,31),(-13,20)): z.E(x,y,1.2,1.2,RO,rund=.9,schatten=.4)
    return z.bild()
def kamin():
    gr(44,56);z=Z();S_=["2c2c3c","4c5064","747a90","a0a8bc","d0d6e4"]
    z.R(-8,24,16,22,S_,rund=3,ton=-.05);z.R(-16,0,32,25,S_,rund=3)
    for (x0,x1,y0,y1) in((-15.6,15.6,.4,22),(-7.6,7.6,26.6,45)):
        for i,y in enumerate(np.arange(y0,y1-2.4,3.7)):
            x=x0-(i%2)*2.6
            while x<x1:
                w=R.uniform(4.6,6.2);a_,b=max(x,x0),min(x+w-.35,x1)
                if b-a_>1: z.A([(a_+.3,y),(b-.3,y),(b,y+.5),(b,y+2.9),(b-.3,y+3.3),(a_+.3,y+3.3),(a_,y+2.9),(a_,y+.5)],S_,rund=.9,ton=R.uniform(-.1,.1),schatten=.1)
                x+=w
    z.R(-17.4,22.6,34.8,3.4,HO,rund=1.3);z.D([(-16,24.6),(16,24.6)],[.3,.3],HO,ton=-.3)
    z.A([(-9.4,1),(-9.4,12),(-6.6,16.4),(0,18),(6.6,16.4),(9.4,12),(9.4,1)],["08060c","181018"],True,schatten=0,flach=1)
    for a_,b in(((-6,2),(4.6,3.6)),((6,2),(-4.6,3.8))): z.L([a_,b],[2.4,2.2],BR,rund=.9)
    z.A([(0,14.4),(-1.8,11),(-4.4,9),(-6,5.6),(-5,3),(0,2),(5,3),(6,5.6),(4.2,9.4),(2.4,8.4)],["a82008","ec5818","ffa030"],rund=2.4,ton=.1,schatten=0);z.A([(0,10.8),(-2,8),(-3.4,5.4),(-2.4,3),(0,2.4),(2.4,3),(3.4,5.4),(1.6,7.6)],["ffa828","ffe070","fffbd0"],schatten=0,kontur=False,ton=.1)
    z.L([(-13,26),(-13,30)],[1.4,1.2],["d8d0b8","fff8e4"],rund=.5);z.E(-13,31.4,.8,1.3,["ff9020","ffe880"],schatten=0);z.E(12.6,28,1.8,2,["8c3c28","c86840","f0a070"],rund=1.4);z.L([(12.6,30),(11.4,33)],[.4,.3],GR);z.E(11.2,33.4,1.3,1.2,["c02850","ff70a0"],rund=.8);return z.bild()
def bett():
    gr(38,54);z=Z();z.R(-14,0,28,42,HO,rund=1.6);z.R(-12.4,2.4,24.8,34,["a8a0b0","dcd8e4","ffffff"],rund=2)
    z.A([(-14.6,36),(14.6,36),(14.6,43),(12,45.6),(0,46.6),(-12,45.6),(-14.6,43)],HO,rund=1.6,ton=.06);z.A([(-11.4,38),(11.4,38),(11.4,42),(0,44),(-11.4,42)],HO,rund=1,ton=-.14,schatten=.2);z.A(stern(0,40.8,1.9),GO,rund=.6)
    z.A([(-9.8,28.6),(-10.4,32),(-9.6,35),(0,35.8),(9.6,35),(10.4,32),(9.8,28.6),(0,27.6)],["9c98b8","d8d4e8","f8f8ff","ffffff"],True,rund=3);z.D([(-4,31.6),(0,30.6),(3.4,31.4)],[.3,.5,.3],["9c98b8"])
    D_=["142450","24407c","3c64b0","6c98dc","a8ccf8"];z.A([(-13,1.8),(13,1.8),(13.4,24),(9,25.4),(0,24.6),(-9,25.4),(-13.4,24)],D_,rund=3.4);z.A([(-13.4,22),(0,21.4),(13.4,22),(13.4,26),(0,25.4),(-13.4,26)],["9c98b8","d8d4e8","ffffff"],rund=1.4)
    for x in(-8.6,0,8.6):
        for y in(6,14.6): z.A(stern(x,y,2.5,1.1),GO,rund=.8,schatten=.3)
    for p in([(-11,18.6),(-7,19.4),(-3,18.4)],[(3,10.6),(7,9.8),(11.4,10.8)],[(-11,3.6),(-6,4)]): z.D(p,[.3,.6,.3][:len(p)],D_,ton=-.4)
    z.R(-14.6,-.2,29.2,2.6,HO,rund=1,ton=.05);return z.bild()
def haus():
    gr(98,86);z=Z();P_=["94784c","c8a870","e8d0a0","fff0cc"];D_=["142c4c","20507c","3478a8","5ca4d0","98d4f0"]
    z.R(-36,0,72,34,P_,rund=5,flach=.4)
    for _ in range(46): x,y=R.uniform(-34,34),R.uniform(7,30);z.D([(x,y),(x+R.uniform(.8,2),y+.2)],[.5,.4],P_,ton=-.22)
    for i,y in enumerate((0,3)):
        x=-36.6-(i*2.6)
        while x<36.4: w=R.uniform(4.6,6.6);a_,b=max(x,-36.6),min(x+w-.4,36.6);b-a_>1 and z.A([(a_+.4,y),(b-.4,y),(b,y+.6),(b-.2,y+2.9),(a_+.2,y+2.9),(a_,y+.6)],SN,rund=1,ton=R.uniform(-.14,.06)-.08,schatten=.1);x+=w
    for x in(-36.6,-17,13.8,33): z.R(x,5.6,3.4,28.6,BR,rund=1.2,ton=.05);z.D([(x+1.2,7),(x+1.5,20),(x+1.1,32)],[.3]*3,BR,ton=-.35)
    z.R(-36.6,17,72.6,2.6,BR,rund=1,ton=.05)
    for cx in(-24.8,24.8):
        z.R(cx-6.4,11.4,12.8,13,BR,rund=1);z.R(cx-5,12.8,10,10.2,["d88820","ffc850","fff0a0","ffffff"],rund=4,ton=.12,schatten=.2);z.R(cx-.5,12.8,1,10.2,BR,rund=.5,schatten=.1);z.R(cx-5,17.4,10,1,BR,rund=.5,schatten=.1);z.R(cx-7.4,9,14.8,2.8,HO,rund=1)
        for k in range(9): x=cx-6.4+k*1.6;z.E(x,12+(k%2)*.7,1.2,1,GR,rund=.8,schatten=.2);k%2 and z.E(x,13.3,.9,.9,RO if k%4==1 else ["b06090","ffb0d8","ffffff"],rund=.7,schatten=.2)
    z.A([(-8.6,0),(-8.6,20),(-6,24.6),(0,26.4),(6,24.6),(8.6,20),(8.6,0)],BR,True and False,rund=1.2);T_=["142048","243c7c","3c60b4","6c94e0"];z.A([(-6.4,0),(-6.4,19),(-4,22.6),(0,24),(4,22.6),(6.4,19),(6.4,0)],T_,rund=2)
    for x in(-3.2,0,3.2): z.D([(x,.6),(x,22)],[.35,.35],T_,ton=-.4)
    for y in(4.6,16): z.L([(-6.2,y),(2.4,y)],[1.1,.8],SN,rund=.4)
    z.E(4.4,10.6,1.1,1.1,GO,rund=.7);z.R(-9.6,-.4,19.2,1.8,SN,rund=.8,ton=.1)
    z.R(16,60,12,20,SN,rund=2,ton=-.08)
    for y in(62,66,70,74): z.D([(16.4,y),(27.6,y)],[.35,.35],SN,ton=-.35);z.D([(20+(y%8),y),(20+(y%8),y+4)],[.35,.35],SN,ton=-.35)
    z.R(14.8,79,14.4,3,SN,rund=1)
    U=lambda y:44.6-max(0,(y-46))*.42                                         # halbe Dachbreite je Höhe
    z.A([(-44,31),(-44.6,36),(-U(72),72),(U(72),72),(44.6,36),(44,31)],D_,rund=5,ton=-.2)
    for r_,y in enumerate(np.arange(67.4,30,-4.2)):
        b=U(y+2);x=-b-(r_%2)*3
        while x<b:
            a_,e=max(x,-b),min(x+5.8,b)
            if e-a_>1.4: z.A([(a_+.1,y+5.2),(e-.1,y+5.2),(e-.1,y+1.2),((a_+e)/2+1.4,y),((a_+e)/2-1.4,y),(a_+.1,y+1.2)],D_,rund=1.4,ton=R.uniform(-.1,.08)-x*.0035+.02,schatten=.34)
            x+=6
    z.L([(-U(72)-1,72.4),(U(72)+1,72.4)],[3,3],D_,rund=1.3,ton=.1)
    z.R(-11,27.4,22,8.4,HO,rund=1.4)
    for p in([(-10,29.8),(10,29.8)],[(-10,33),(10,33)]): z.D(p,[.3,.3],HO,ton=-.35)
    z.L([(-5,29.6),(4.6,33.4)],[1.3,.6],ST,rund=.6,ton=.2);z.L([(-4.2,31.6),(-2.6,28.6)],[1,1],GO,rund=.5);return z.bild()
def dorngar():
    gr(88,84);z=Z();B=["1c1014","3c2420","64402c","94663c","c89858"];G=["0c3028","1c5434","3c843c","78b83c","c0e458"]
    for s in(-1,1):
        z.L([(s*14,56),(s*20,64),(s*18,72),(s*21,78)],[5,3.6,2.4,.4],B,rund=2);z.L([(s*20,65),(s*27,67),(s*31,71)],[2.8,2,.3],B,rund=1.2)
        for p,w in(([(s*20,34),(s*32,38),(s*39,31),(s*40,20)],[11,9,6,.6]),([(s*20,24),(s*31,23),(s*36,14),(s*38,5)],[10,8,5,.5]),([(s*14,14),(s*23,12),(s*27,5),(s*27,0)],[9,7,4.4,.5])):
            z.L(p,w,B,rund=3.4,ton=-.04)
            for a_,b in zip(p[:-1],p[1:]): mx,my=(a_[0]+b[0])/2,(a_[1]+b[1])/2;z.L([(mx,my+2),(mx+s*2.4,my+6)],[1.8,.2],["7c6450","c8b088","f4e8c8"],rund=.7)
    z.A([(-20,8),(-25,22),(-24,38),(-17,50),(-7,56),(7,56),(17,50),(24,38),(25,22),(20,8),(10,2.4),(0,1),(-10,2.4)],B,True,rund=13)
    for k in range(34):
        x=R.uniform(-21,21);y=R.uniform(6,46);l=R.uniform(4,10)
        if abs(x)<14 and 20<y+l/2<42: continue
        z.D([(x,y),(x+R.uniform(-1,1),y+l/2),(x*1.03,y+l)],[.4,.8,.3],B,ton=-.34 if k%3 else .22)
    z.A([(-15,31),(-9,39),(0,41.6),(9,39),(15,31),(9,24),(0,21.4),(-9,24)],["0c0608","24100c"],True,flach=1,schatten=0);z.E(0,31.2,9.6,8.4,["d89040","ffe08c","fffbe0","ffffff"],rund=6,schatten=.3);z.E(0,31,5.6,6.6,["7c0c24","d02030","ff5c40","ffb060"],rund=4,schatten=.2);z.E(0,31,1.7,5.4,["100408"],schatten=0)
    for g in range(0,360,40): z.D([(np.cos(np.radians(g))*6.4,31.2+np.sin(np.radians(g))*6.2),(np.cos(np.radians(g+6))*9,31.2+np.sin(np.radians(g+6))*7.8)],[.3,.6],["e04838"])
    z.L([(-15.6,31.6),(-9,40),(0,43),(9,40),(15.6,31.6)],[2,4.4,5,4.4,2],B,rund=2,ton=.06);z.L([(-15,30.6),(-9,23),(0,20),(9,23),(15,30.6)],[1.6,3,3.4,3,1.6],B,rund=1.6)
    z.A([(-16,15.4),(-8,12.8),(0,12),(8,12.8),(16,15.4),(12,8.4),(5,6),(-5,6),(-12,8.4)],["0c0608","2c0c14"],True,flach=1,schatten=0)
    for i,x in enumerate(np.arange(-12,12.5,4)): h=3.6-abs(x)*.1;z.A([(x-1.5,14.4-(12-abs(x))*.16),(x+1.5,14.4-(12-abs(x))*.16),(x+.2,14-h-(12-abs(x))*.14)],["a89878","ece0c0","ffffff"],rund=1,schatten=.1);z.A([(x+.7,6.6+abs(x)*.12),(x+3.3,6.6+abs(x)*.12),(x+2,9.4+abs(x)*.12)],["a89878","ece0c0","ffffff"],rund=1,schatten=.1)
    for x,y,r_ in((-19,47,6),(19,47,6),(-13,53,7),(13,53,7),(-5,58,7),(5,58.6,7),(0,61,6.4),(-23,40,4),(23.4,40,4)):
        z.E(x,y,r_,r_*.8,G,rund=4,schatten=.5)
        for k in range(int(r_*3)): q=R.uniform(0,2*np.pi);w=r_*np.sqrt(R.uniform(0,.9));X,Y=x+np.cos(q)*w,y+np.sin(q)*w*.78;h=(-np.cos(q)*.4+np.sin(q)*.75)*w/r_;z.L([(X-1,Y-.2),(X,Y+.5),(X+1,Y-.2)],[.5,1.1,.5],G,rund=.7,ton=h*.42+R.uniform(-.04,.1),schatten=.16,kontur=False)
    for x,y in((-15,54),(-3,63),(9,58),(20,48),(-22,43),(4,54)):
        for i in range(5): g=np.radians(90+72*i);z.E(x+np.cos(g)*1.5,y+np.sin(g)*1.4,1.15,1.1,["a83068","f078a8","ffd0e4"],rund=.8,schatten=.25,kontur=False)
        z.E(x,y,.8,.8,GO,rund=.5,schatten=0)
    return z.bild()
SP="/home/claude/dev/assets/sprites/"
def alt(n,x=0,b=None,y=0,h=None): a=Image.open(SP+n+".png").convert("RGBA");return a.crop((x,y,x+(b or a.width),y+(h or a.height)))
if __name__=="__main__":
    L=[("Truhe",alt("chest",0,18),truhe),("Fass",alt("barrel"),fass),("Laterne",alt("lamp"),laternenpfahl),("Schrein",alt("shrine",24,24),schrein),("Baum",alt("tree0"),baum),("Kamin",alt("stove",0,36),kamin),("Bett",alt("bett"),bett),("Haus",alt("house1"),haus),("Boss: Dorngar",alt("dorngar",160,80),dorngar)]
    bg=Image.open("/home/claude/stil/bg.png").convert("RGBA").resize((320,180),0);holz=Image.open("/tmp/stil/holz.png").convert("RGBA") if False else None
    k=4;C=Image.new("RGBA",(1960,1500),(20,18,32,255));d=ImageDraw.Draw(C)
    plan=[(0,0,240,250),(1,250,220,250),(2,480,190,250),(3,680,260,250),(4,950,400,250),(5,1360,310,250),(6,1680,270,250),(7,0,970,420),(8,980,970,420)]
    fl=bg.crop((20,125,120,175))
    for i,x,w,h in plan:
        t,a,f=L[i];Y=0 if i<7 else 330;kk=4 if i<7 else 5;kk=5 if i in(0,1) else 4 if i<7 else 5
        P=Image.new("RGBA",(w,h+20));q=fl.resize((fl.width*kk,fl.height*kk),0)
        for yy in range(0,h+20,q.height):
            for xx in range(0,w,q.width): P.paste(q,(xx,yy))
        b=Image.fromarray(f());a=a.resize((a.width*kk,a.height*kk),0);b=b.resize((b.width*kk//2,b.height*kk//2),0);bb=b.getbbox();b=b.crop(bb);bb=a.getbbox();a=a.crop(bb);u=(w-a.width-b.width)//3
        for q_,xx in((a,u),(b,2*u+a.width)):
            sh=Image.new("RGBA",P.size,(0,0,0,0));ImageDraw.Draw(sh).ellipse([xx-6,P.height-26,xx+q_.width+10,P.height-4],fill=(16,20,36,90));P.alpha_composite(sh);P.alpha_composite(q_,(max(0,xx),max(0,P.height-16-q_.height)),(0,0))
        C.paste(P.convert("RGB"),(x+5,Y+44));d.text((x+9,Y+8),t,font=F(24),fill=(255,214,90))
    C.crop((0,0,1960,820)).convert("RGB").save("/tmp/ELDORIA-Stil-2-Welt.png")
