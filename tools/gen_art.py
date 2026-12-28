"""Erzeugt alle Sprites in assets/sprites. Alles eigenständig, keine Fremdgrafik."""
from pix import *
S="assets/sprites/"; rng=np.random.default_rng(7)
# ---------- Figuren ----------
DOWN=["....hhhhhh....","..hhhiihhhhh..",".hhiiihhhhhhh.",".hhihhhhhhhhH.",".hhhhshhhshhH.",".hhsssssssshH.",".hsswessewssH.",".SsskessekssS.","..SsssssssssS.","...SSssssSS...",
"...cicccccc...","..tCccccccCt..",".tittttttttTt.",".ttTttttttTTt.",".ss.llgglL.ss.","...tittttTT...","...tttTtttT...","...ppp..ppP...","...bbb..bbB...","...bbb..bbB..."]
UP=["....hhhhhh....","..hhhiihhhhh..",".hhiiihhhhhhh.",".hhihhhhhhhhH.",".hhhhhhhhhhhH.",".hhhhhhhhhhhH.",".hhhhhhhhhhHH.",".ShhhhhhhhHHS.","..hHhhHhhHHh..","...HHhHHhHH...",
"...ccicccccC..","..tccccccccCt.",".ttttcCttttTt.",".ttTtcCtttTTt.",".ss.lcClll.ss.","...titCttTT...","...tttttttT...","...ppp..ppP...","...bbb..bbB...","...bbb..bbB..."]
SIDE=["....hhhhhh....","..hhiiihhhhh..",".hhiihhhhhhhh.",".hhihhhhhhhhh.",".Hhhhhhhhhshh.",".Hhhhhhsssss..",".Hhhhssssesw..","..HhhsSssess..","..HHhSssssss..","...HHSSsssS...",
"..cccicccc....","ccCccccccC....","cC..tittttT...","....ttssttT...","....llsslg....","....tittttT...","....tttttTT...","....ppppP.....","....bbbbbb....","....bbbbbb...."]
LEG={ # Beinreihen je Schritt
"f":[["...ppp..ppP...","...bbb..bbB...","...bbb..bbB..."],["...ppp..ppP...","...bbb..bbB...","...bbb........"],["...ppp..ppP...","...bbb..bbB...","........bbB..."]],
"s":[["....ppppP.....","....bbbbbb....","....bbbbbb...."],["...ppp.ppP....","..bbb...bbbb..","..bb....bbbb.."],["....ppPP......","....bbbBB.....",".....bbbb....."]]}
def pal(hair,cloth,scarf,skin="e8b088",pants=("4a4068","342c50"),boots=("7a4a30","543020"),belt=("8a5a34","5e3a24"),eye="2a2440"):
    p=dict(h=hexc(hair[1]),H=hexc(hair[0]),i=hexc(hair[2]),t=hexc(cloth[1]),T=hexc(cloth[0]),c=hexc(scarf[1]),C=hexc(scarf[0]),p=hexc(pants[0]),P=hexc(pants[1]),b=hexc(boots[0]),B=hexc(boots[1]),l=hexc(belt[0]),L=hexc(belt[1]),g=hexc("f4d060"),s=hexc(skin),w=hexc("fff4e8"),e=hexc(eye),k=hexc("e8987c"))
    r=hexc(skin);p['S']=(int(r[0]*.8),int(r[1]*.7),int(r[2]*.72),255);return p
HL={}
def body(tpl,legs,p,over=None,bob=0):
    rows=list(tpl[:17])+legs
    if over:
        for y,r in over.items(): rows[y]="".join(o if o!='_' else c for o,c in zip(r,rows[y]))
    a=asc(rows,p,14)
    # Glanzfarbe 'i' im Stoff/Schal passend zur Umgebung einfärben
    for y in range(10,17):
        for x in range(14):
            if rows[y][x]=='i':
                b=p['c'] if y<12 else p['t'];a[y,x]=tuple(min(255,int(v*1.25)+14) for v in b[:3])+(255,)
    c=new(16,24);paste(c,a,1,3+bob);return outline(c)
def char(name,p,od=None,ou=None,os=None,post=None):
    R=[]
    for tpl,k,o,d in((DOWN,"f",od,"d"),(UP,"f",ou,"u"),(SIDE,"s",os,"s")):
        fr=[body(tpl,LEG[k][i],p,o,b) for i,b in((0,0),(1,-1),(0,0),(2,-1))]
        if post: fr=[post(f,d) for f in fr]
        R.append(np.concatenate(fr,1))
    a=np.concatenate(R,0);save(a,S+name+".png");return a
kael=pal(("2c2a4c","4a4a78","7c84b4"),("24487c","3870a8"),("8c2438","d04048"))
sheets=[char("kael",kael)]
LONG_D={7:"H_"+"_"*10+"_H",8:"hH__________Hh".replace(" ","_"),9:"hH__________Hh",10:"hH__________Hh",11:"hH__________HH",12:"_H__________H_"}
LONG_U={9:"..hhHhhHhhHH..",10:"..hhhhhhhhHH..",11:"..hhHhhhHhHH..",12:"_thhhhhHhhHHt_",13:"_t_hHhhhhHH_t_",14:"____hHhhHH____"}
LONG_S={7:".HHhhs________",8:".HHhh_________",9:".HHhhH________",10:".Hhhh_________",11:".HHhh_________",12:"..HH__________"}
BEARD_D={7:"_hskessekshH__",8:"_hhhssssshhH__",9:"..hhhhhhhHH...",10:"...hhihhhH....",11:"_____hhhh_____"}
BEARD_S={7:"_____hh_______",8:"_____hhhhsh___",9:"____HhhhhhH___",10:"______hhhh____"}
APRON={12:"____wwww______",13:"____wwwww_____",15:"____wwwwww____",16:"____wwwwww____"}
LONG_D[7]="H____________H"
def npc(n,h,c,s,o=(None,None,None),**k): sheets.append(char(n,pal(h,c,s,**k),*o))
npc("rurik",("70707c","a8a8b4","dcdce4"),("4c5460","76828c"),("3c5c38","5c8c4c"),(BEARD_D,None,BEARD_S))
npc("torben",("5c3418","8c5428","c08040"),("7c5420","b88434"),("54306c","80489c"),(APRON,None,None))
npc("fynn",("a04818","d87028","f8a850"),("386030","589048"),("b88830","e8c058"),pants=("7c5c40","5c4030"))
npc("greta",("8c8494","c4bccc","f0ecf4"),("643c70","905c98"),("3c7068","58a090"),(LONG_D,LONG_U,LONG_S))
npc("brom",("1c1820","3c343c","645858"),("5c3428","884c38"),("4c4c54","74747c"),(BEARD_D|{13:"____LLLLL_____",15:"____LLLLLL____",16:"____LLLLLL____"},None,BEARD_S),skin="c88860")
npc("oskar",("4c4030","78684c","a89870"),("486c74","6c98a0"),("a87838","d8a854"))
npc("lina",("6c2028","a83438","e06050"),("a04c70","d87898"),("e0d0a8","f8ecd0"),(LONG_D,LONG_U,LONG_S))
npc("elira",("c0a058","f0d888","fff8d0"),("b0b4d8","e8ecfc"),("5c80c8","8cb8f0"),(LONG_D,LONG_U,LONG_S),pants=("d0d4ec","a0a8cc"),boots=("c8a050","947034"),eye="3868b0")
# Gegner-Humanoide
BONE=("a09880","e0dcc4","fffcec")
SK_D={0:"....hhhhhh....",1:"..hhhiihhhhh..",2:".hhiiihhhhhhh.",3:".hhihhhhhhhhH.",4:".hhhhhhhhhhhH.",5:".hheeehheeehH.",6:".hheReHheReHH.",7:"..hheehhehhH..",8:"...hhheehhH...",9:"...hehehehH...",10:"....hHhHhH....",11:"..hh_hhhh_Hh..",12:".hh.HeHeHH.hh.",13:".h..hhhhhH..h.",14:".hh..HeHe..hh.",15:"....hhhhhh....",16:"....h.HH.h...."}
SK_S={4:".Hhhhhhhhhhhh.",5:".Hhhhhhheeehh.",6:".HhhhhhheRehh.",7:"..Hhhhhhheehh.",8:"..HHhhHhhhhh..",9:"....HHhehehe..",10:".....hHhH.....",11:"....hhhhhH....",12:"....HeHehH....",13:"....hhhhhhh...",14:".....HeHehh...",15:"....hhhhhh....",16:"....h..HH....."}
SK_U={k:"."*14 for k in ()}|{9:"...HhhhhhhH...",10:"....hHhHhH....",11:"..hh_hhhh_Hh..",12:".hh.HeHeHH.hh.",13:".h..hhhhhH..h.",14:".hh..HeHe..hh.",15:"....hhhhhh....",16:"....h.HH.h....",7:".hhhhhhhhhhHH."}
def skp(cl=None):
    p=pal(BONE,cl or BONE[:2],BONE[:2],pants=("c8c0a4","8c8468"),boots=("e0dcc4","a09880"));p['R']=hexc("ff5040");return p
sheets.append(char("skeleton",skp(),SK_D,SK_U,SK_S))
q=skp();q['h']=hexc("5c7848");q['H']=hexc("3c5434");q['i']=hexc("88a860")
HOOD_D={4:".hhHeeeeeeHhH.",5:".hHeeeeeeeeHH.",6:".hHeeReeReeHH.",7:".hHeeReeReeHH.",8:"..hHeeeeeeHH..",9:"...hHHHHHHH..."}
HOOD_S={4:".Hhhhhhheeeh..",5:".HhhhhHeeeeH..",6:".HhhhhHeeReH..",7:"..HhhhHeeReH..",8:"..HHhhHeeee...",9:"...HHHHHHH...."}
HOOD_U={7:".hhhhhhhhhhHH.",8:"..hhhhhhhhHH.."}
def hood(n,h,c,s,eye,**k):
    p=pal(h,c,s,**k);p['R']=hexc(eye);p['e']=hexc("181020");sheets.append(char(n,p,HOOD_D,HOOD_U,HOOD_S))
hood("archer",("34502c","547c40","88ac5c"),("5c4428","80643c"),("34502c","547c40"),"ffd040",skin="b09c84")
hood("mage",("3c2068","6438a0","a070dc"),("3c2068","6438a0"),("a88430","e8c458"),"60f0ff",skin="9088b0",pants=("50308c","341c60"),boots=("3c2068","281448"))
HELM_D={0:"....hhRRhh....",1:"..hhhiRihhhh..",4:".hhhhhhhhhhhH.",5:".hHHHHHHHHHHH.",6:".hHeRReeRReHH.",7:".hHHHHeeHHHHH.",8:"..hhhheehhhH..",9:"...hhheehhH..."}
HELM_S={0:"..RRhhhhhh....",1:".RRhiihhhhhh..",4:".Hhhhhhhhhhhh.",5:".HhhhhhHHHHHH.",6:".HhhhhhHeRReH.",7:"..HhhhhHHHHHe.",8:"..HHhhhhhehe..",9:"...HHhhhhheh.."}
HELM_U={0:"....hhRRhh....",1:"..hhhRRihhhh..",2:".hhiiRRhhhhhh.",3:".hhihRRhhhhhH.",7:".hhhhhhhhhhHH."}
p=pal(("48485c","84889c","c8d0dc"),("48485c","6c7088"),("5c2430","8c3440"),pants=("5c6074","404458"),boots=("6c7088","484c60"));p['R']=hexc("d83c44")
sheets.append(char("guard",p,HELM_D,HELM_U,HELM_S))
# ---------- Tiere / Schleim ----------
G=ramp("185048","208060","38b068","80dc70","d8f8a8")
def slime(w,h,z=0):
    a=new(20,18);blob(a,10,17-h/2-z,w/2,h/2,G,flat=1.1)
    y=int(17-h*.55-z)
    for x in(7,12): rect(a,x,y,1,3,hexc("102830"));a[y,x]=hexc("f8fff0")
    rect(a,9,y+3,2,1,hexc("186048"));rect(a,int(10-w*.28),int(17-h*.82-z),2,1,hexc("f8fff0"));return outline(a)
save(sheet([slime(14,11),slime(16,9),slime(11,14)]),S+"slime.png")
WO=dict(a=hexc("342c4c"),b=hexc("544c78"),c=hexc("7c74a4"),d=hexc("acA8cc".lower()),r=hexc("ff5058"),w=hexc("f4f0ff"),k=hexc("181024"))
W0=["....................b.b...","...................bb.bb..","...................bcbbb..",".b...............bbbbbrbb.",".bb.......bbb..bbcccbbbbbk",".bbb..bbbbcccbbbccccbbbwb.","..bbbbbcccccccccccccbbkk..","...bbbbbbbbccbbbbbbbbba...","....abbbbbbbbbbbbbbba.....",".....abbbbaaaabbbbba......",".....abbaa.....abba......."]
WL=[["....bba.........bba.......","....ba..........ba........","....bb..........bb........"],["...bba...........bba......","..bba.............bba.....","..bb...............bb....."],[".....bba.......bba........","......ba......bba.........","......bb......bb.........."]]
save(sheet([outline(np.pad(asc(W0+l,WO,26),((2,1),(1,1),(0,0)))) for l in WL]),S+"wolf.png")
BA=dict(a=hexc("301c48"),b=hexc("5c3884"),c=hexc("8c5cb8"),r=hexc("ffe060"),w=hexc("ffffff"))
B1=["b..............b","bb...b....b...bb","bcb..bb..bb..bcb","bccb.bbbbbb.bccb",".bccbbrbbrbbccb.","..bacbbbbbbcab..","...a.bwbbwb.a...","......bbbb......",".......bb......."]
B2=["................",".....b....b.....",".....bb..bb.....","....bbbbbbbb....","..bbbbrbbrbbbb..",".bcccbbbbbbcccb.","bcca.bwbbwb.accb","bca...bbbb...acb","ba.....bb.....ab"]
save(sheet([outline(np.pad(asc(b,BA,16),((1,1),(1,1),(0,0)))) for b in(B1,B2)]),S+"bat.png")
D=dict(a=hexc("a87848"),b=hexc("e8c890"),c=hexc("fff4dc"),k=hexc("302028"),r=hexc("d84850"))
DG=["..........bb..","..........abb.","..b......bbkbb","..bb.....bccbk","...bbbbbbrccc.","...bcbbbbrbb..","...bccbbbba...","...ab.....ba..","...ab.....ba.."]
DG2=DG[:7]+["..ab.....ba...",".ab.......ba.."]
save(sheet([outline(np.pad(asc(d,D,14),((1,1),(1,1),(0,0)))) for d in(DG,DG2)]),S+"dog.png")
# ---------- Moosritter ----------
ST=ramp("282c3c","40485c","606c80","8c9cac","c8d4d8");MO=ramp("20402c","2f6034","4c8c3c","84b84c")
def mini(step,arm):
    a=new(36,40)
    for sx,d in((12,step),(20,-step)): blob(a,sx+2,35-max(0,d),4,5,ST)
    blob(a,18,25,10,9,ST);blob(a,18,29,8,5,ST,bias=-.15)
    blob(a,8,21,5,5,ST);blob(a,28,21,5,5,ST)
    blob(a,18,12,8,9,ST);rect(a,12,12,12,3,hexc("141020"));rect(a,14,13,2,1,hexc("ffe060"));rect(a,20,13,2,1,hexc("ffe060"));rect(a,17,14,2,6,hexc("282c3c"))
    for x,y,r in((8,18,4),(28,18,3.5),(14,5,4),(20,4,3.5),(24,8,2.5),(14,28,2.5),(22,22,2)): blob(a,x,y,r,r*.7,MO,.25,rng)
    for x in(6,9,27,13,23): a[21:24,x]=MO[1]
    blob(a,6,29+arm,3,4,ST);blob(a,30,29-arm,3,4,ST);return outline(a)
save(sheet([mini(0,0),mini(2,-1),mini(-2,1)]),S+"mini.png")
sh=new(18,22);blob(sh,9,10,8,10,ST);blob(sh,9,10,3,3,ramp("8c6420","d8a838","fff0a0"));blob(sh,5,4,3,2,MO,.2,rng);blob(sh,13,16,3,2.5,MO,.2,rng);save(outline(sh),S+"mini_shield.png")
# ---------- Dorngar ----------
BK=ramp("241820","3c2830","5c4038","846048","b08c5c");LF=ramp("183824","285c30","44883c","78b448","b8dc68")
def boss(mode,ph=0):
    a=new(80,72)
    for i,(x,y,ex,ey) in enumerate([(20,52,2,66),(28,58,16,70),(52,58,64,70),(60,52,78,66),(18,40,1,44-ph),(62,40,79,44+ph)]):
        n=14
        for k in range(n):
            t=k/n;blob(a,x+(ex-x)*t,y+(ey-y)*t-np.sin(t*3.1)*5,5*(1-t)+1.5,5*(1-t)+1.5,BK)
    blob(a,40,42,25,24,BK,.12,rng)
    for x in range(20,62,5):
        for y in range(26,64,1):
            if a[y,x+int(np.sin(y*.3+x)*1.5),3]: a[y,x+int(np.sin(y*.3+x)*1.5)]=BK[1]
    for sx in(-1,1):  # Geweih aus Ästen
        line(a,40+sx*14,24,40+sx*24,8-ph//2,BK[2],3);line(a,40+sx*19,16,40+sx*30,14,BK[3],2);line(a,40+sx*24,9,40+sx*21,2,BK[3],2)
    for x,y,r in((24,24,8),(34,18,9),(46,18,9),(56,24,8),(40,14,8),(18,32,5),(62,32,5)): blob(a,x,y+ph*.5,r,r*.72,LF,.3,rng)
    for x,y in((30,16),(48,13),(58,23),(22,23),(40,9)): blob(a,x,y,1.8,1.8,ramp("a02850","f06890","ffd0d8"))
    ey=40
    if mode==0: # zu
        blob(a,40,ey,13,9,BK,bias=-.1);line(a,29,ey+1,40,ey+4,BK[0],2);line(a,40,ey+4,51,ey+1,BK[0],2)
    else:
        blob(a,40,ey,14,11,ramp("241820","3c2830","5c4038"));blob(a,40,ey,11.5,8.5 if mode==1 else 9.5,ramp("c89838","f8e070","fffce0"))
        r=5 if mode==1 else 3;blob(a,40,ey,r,r+1.5,ramp("60103c","c02850","ff6870"));rect(a,39,ey-3,2,7,hexc("180818"));rect(a,36,ey-4,2,2,hexc("ffffff"))
    for x in range(27,54,4): # Zahnmaul
        rect(a,x,55,4,4,hexc("180c18"));rect(a,x+1,55,2,3 if x%8==3 else 2,hexc("e8dcb8"))
    return outline(a)
save(sheet([boss(0),boss(0,2),boss(1),boss(2)]),S+"dorngar.png")
# ---------- Natur ----------
def tree(r,w=36,h=46,tone=0):
    a=new(w,h);cx=w/2
    for y in range(h-16,h-1):
        k=3.5+max(0,(y-(h-6)))*.8
        for x in range(int(cx-k),int(cx+k)): a[y,x]=BK[min(4,max(0,int(3.6-(x-cx+k)/(2*k)*3.4+(rng.random()-.5))))]
    L=r;R=np.random.default_rng(tone+3)
    for x,y,q in((cx,h*.5,13),(cx-8,h*.44,9),(cx+8,h*.44,9),(cx-7,h*.28,9),(cx+7,h*.29,9),(cx,h*.2,9.5),(cx-1,h*.36,11)): blob(a,x,y,q,q*.84,L,.34,R,bias=.02)
    # Blattbüschel
    for _ in range(46):
        x=int(R.integers(5,w-6));y=int(R.integers(3,int(h*.68)))
        if a[y,x,3] and a[y+2,x+2,3] and a[y+2,x-2,3]:
            c=L[int(np.clip(3.4-y/(h*.7)*2.6-(x-cx)/w*2+R.random(),1,4))];a[y,x-1]=c;a[y,x]=c;a[y,x+1]=c;a[y+1,x]=c;a[y+2,x-1]=L[0];a[y+2,x+1]=L[0]
    return outline(a,(16,28,32,255))
T1=ramp("173a34","20583c","348048","5cac4c","a8d860");T2=ramp("143440","1c4c48","2c7058","48986c","88c87c")
save(tree(T1),S+"tree0.png");save(tree(T1,34,44,5),S+"tree1.png");save(tree(T2,36,48,9),S+"tree2.png")
def pine():
    a=new(32,46);rect(a,14,38,5,7,BK[2]);rect(a,14,38,1,7,BK[3]);R=np.random.default_rng(4)
    for y0,w in((40,14),(31,12),(22,9.5),(13,6.5)):
        for y in range(y0-13,y0+1):
            k=w*(y-(y0-14))/14
            for x in range(int(16-k),int(16+k)+1):
                l=3.2-(x-16+k)/(2*k+.1)*2.2-((y0-y)<2)*1.2+(R.random()-.5)*1.3;a[y,min(31,x)]=T2[int(np.clip(l,0,4))]
            if y==y0:
                for x in range(int(16-k),int(16+k),3): a[y,min(31,x)]=(0,0,0,0)
    return outline(a,(16,28,32,255))
save(pine(),S+"tree3.png")
def grass(cut):
    a=new(16,18);R=np.random.default_rng(2)
    if cut:
        for x in range(2,14,2): line(a,x,16,x,14-(x%3),LF[1]);
        return a
    for i in range(24):
        x=R.integers(2,14);h=R.integers(6,13);line(a,x,16,x+R.integers(-2,3),16-h,LF[1+int(R.integers(0,4)*(.6+h/30))%4])
    return outline(a,(20,52,40,255))
save(sheet([grass(0),grass(1)]),S+"grass.png")
def bush():
    a=new(18,16)
    for x,y,q in((6,10,5),(12,10,5),(9,6,5.5)): blob(a,x,y,q,q*.85,T1,.3,rng)
    for x,y in((5,8),(12,11),(10,4)): rect(a,x,y,2,2,hexc("e04858"));a[y,x]=hexc("ffb0a8")
    return outline(a)
save(bush(),S+"bush.png")
# ---------- Häuser ----------
def house(rf,door,sign=None):
    W,H=88,74;a=new(W,H);wd=ramp("442c24","6c4830","94683c");pl=ramp("b09870","d8c498","f0e4c0")
    rect(a,8,40,72,32,pl[1])
    for y in range(40,72):
        for x in range(8,80):
            v=rng.random();a[y,x]=pl[1] if v>.12 else pl[0]
            if y<45: a[y,x]=pl[0]
            if y>67: a[y,x]=ramp("585468","787488")[(x//6+y//3)%2]
    for x in(8,28,56,76): rect(a,x,40,4,28,wd[1]);rect(a,x,40,1,28,wd[2]);rect(a,x+3,40,1,28,wd[0])
    rect(a,8,54,72,2,wd[1]);rect(a,36,48,16,24,wd[0]);rect(a,38,50,12,22,door[1])
    for x in(41,45): rect(a,x,50,1,22,door[0])
    rect(a,38,50,12,1,door[2]);rect(a,47,61,2,2,hexc("f8d860"))
    for x in(15,63):
        rect(a,x-1,47,12,11,wd[0]);rect(a,x,48,10,9,hexc("f8d878"));rect(a,x,48,10,3,hexc("fff4b8"));rect(a,x+4,48,1,9,wd[1]);rect(a,x,52,10,1,wd[1]);rect(a,x-2,58,14,2,wd[2])
        for i in range(6): rect(a,x-1+i*2,56+(i%2),2,2,LF[2]);a[56,x-1+i*2]=hexc(("f06880","f8e070")[i%2])
    for y in range(2,42): # Dach mit Schindeln
        k=30+min(12,(y-2)*.6);x0=int(44-k-2);x1=int(44+k+2);row=(y-2)//5
        for x in range(max(1,x0),min(W-1,x1)):
            q=(x+(row%2)*4)%8;s=(y-2)%5
            l=2+(x<44-k*.6)*1-(x>44+k*.6)*1
            if s==4: l=0
            elif q==0: l-=1
            elif s==0: l+=1
            a[y,x]=rf[int(np.clip(l+(rng.random()>.93)*-1,0,4))]
    rect(a,14,2,60,3,rf[4]);rect(a,14,4,60,1,rf[1]);rect(a,2,41,84,2,wd[0])
    rect(a,60,0,9,14,ramp("585468","787488","a09cac")[1]);rect(a,60,0,3,14,hexc("a09cac"));rect(a,59,0,11,3,hexc("484458"))
    if sign:
        rect(a,33,38,22,9,wd[0]);rect(a,34,39,20,7,wd[2]);
        if sign=="s": line(a,39,44,48,40,hexc("e8f0f8"),1);rect(a,38,43,3,2,hexc("f8d860"))
        if sign=="p": blob(a,44,43,3,2.6,ramp("a02850","f06890"));rect(a,43,39,2,2,hexc("fff0d0"))
        if sign=="c": blob(a,44,42.5,3,3,ramp("b88020","f8d860","fff8c0"))
    return outline(a)
RED=ramp("5c1c28","8c3034","b84c40","d87450","f0a070");BLU=ramp("203050","30507c","4878a4","74a4c4","a8d0dc");GRN=ramp("24443c","346450","508c60","7cb070","b0d490");PUR=ramp("38244c","583870","7c5498","a47cb8","ccacd8");ORA=ramp("60341c","905024","bc7830","dca04c","f4cc80")
DB=ramp("5c3420","885030","b07848");DG_=ramp("284838","3c6c50","60946c");DU=ramp("28385c","3c5488","6080b4")
for n,r,d,s in(("house0",RED,DB,None),("house1",BLU,DU,"s"),("house2",PUR,DG_,"p"),("house3",ORA,DB,"c"),("house4",GRN,DU,None)): save(house(r,d,s),S+n+".png")
# ---------- Objekte ----------
WD=ramp("4c2c1c","7c4c28","ac7438","d8a858");GD=ramp("8c5c18","d09828","f8d858","fff8c0")
def chest(o,big=0):
    a=new(18,18)
    if o:
        rect(a,2,3,14,5,hexc("281820"));rect(a,2,1,14,3,WD[1]);rect(a,2,1,14,1,GD[1])
    else:
        rect(a,2,3,14,6,WD[2]);rect(a,3,2,12,1,WD[3]);rect(a,2,5,14,1,WD[1])
    rect(a,2,9,14,7,WD[1]);rect(a,2,12,14,1,WD[0]);rect(a,2,8,14,2,GD[1]);rect(a,2,8,14,1,GD[2])
    for x in(2,14): rect(a,x,9,2,7,GD[1]);rect(a,x,9,1,7,GD[2])
    if not o:
        for x in(2,14): rect(a,x,3,2,5,GD[1])
        rect(a,7,7,4,5,GD[2]);rect(a,8,9,2,2,hexc("402010"))
    return outline(a)
save(sheet([chest(0),chest(1)]),S+"chest.png")
a=new(18,20);rect(a,8,12,3,7,WD[1]);rect(a,1,3,16,10,WD[2]);rect(a,1,3,16,1,WD[3]);rect(a,1,12,16,1,WD[0])
for y in(6,8,10): rect(a,4,y,10-(y%3)*2,1,WD[0])
save(outline(a),S+"sign.png")
SN=ramp("303048","4c5070","747c9c","a8b4cc","e0ecf4")
def shrine(f):
    a=new(24,36);rect(a,2,28,20,6,SN[1]);rect(a,2,28,20,2,SN[3]);rect(a,5,24,14,4,SN[2]);rect(a,5,24,14,1,SN[4]);rect(a,8,16,8,8,SN[2]);rect(a,8,16,2,8,SN[3]);rect(a,14,16,2,8,SN[1])
    c=ramp("3858b8","68a8f0","c0f0ff","ffffff");cy=8-f
    for i in range(-7,8):
        w=max(0,int(3-abs(i)*.42));rect(a,12-w,cy+i if cy+i>=0 else 0,2*w or 1,1,c[1+(i<0)])
        w=max(0,int(3-abs(i)*.42));rect(a,12+i if i<0 else 11+i,cy-w,1,2*w+1 if w else 1,c[1+(i<2)])
    rect(a,11,cy-2,2,4,c[3]);return outline(a,(24,30,72,255))
save(sheet([shrine(0),shrine(1)]),S+"shrine.png")
def block():
    a=new(16,20);rect(a,0,0,16,20,SN[1]);rect(a,0,0,16,13,SN[2]);rect(a,0,0,16,1,SN[4]);rect(a,0,0,1,13,SN[3]);rect(a,3,3,10,7,SN[1]);rect(a,4,4,9,6,SN[3])
    for i in range(3): line(a,8,4,8,9,hexc("5878b8"));line(a,5,6,11,6,hexc("5878b8"))
    rect(a,0,13,16,1,SN[0]);rect(a,0,14,16,5,SN[1]);rect(a,1,15,6,3,ramp("60688c")[0]);rect(a,0,19,16,1,OUT);rect(a,0,0,1,20,SN[1]);rect(a,15,0,1,20,SN[0]);return a
save(block(),S+"block.png")
def plate(d):
    a=new(16,16);rect(a,1,2,14,13,SN[0]);rect(a,2,2+d,12,11-d,GD[1] if d else SN[2]);rect(a,2,2+d,12,1,GD[3] if d else SN[4]);rect(a,5,5+d,6,4,GD[2] if d else SN[3]);return a
save(sheet([plate(0),plate(2)]),S+"plate.png")
def crystal(sym,on):
    a=new(18,28);rect(a,3,21,12,5,SN[1]);rect(a,3,21,12,1,SN[3]);c={"moon":ramp("38509c","6890e0","c0dcff"),"sun":ramp("a05818","f0a030","fff0a0"),"star":ramp("70389c","b870e0","f4d0ff")}[sym]
    if not on: c=[tuple(int(v*.45+22) for v in q[:3])+(255,) for q in c]
    for y in range(2,21):
        w=6 if 7<y<15 else max(1,int((y-1)*.9) if y<=7 else int((21-y)*1.0));w=min(w,6)
        for x in range(9-w,9+w): a[y,x]=c[0 if x>10 else 1 if x>6 else 2]
    k=hexc("ffffff") if on else c[2];K=lambda r:[[a.__setitem__((8+y,5+x),k) for x,v in enumerate(q) if v=='#'] for y,q in enumerate(r)]
    K({"moon":["..##....",".##.....",".##.....",".##...#.","..####.."],"sun":["#..#..#.","..###...","#.###.#.","..###...","#..#..#."],"star":["...#....",".#####..","..###...",".##.##..",""]}[sym]);return outline(a)
save(np.concatenate([sheet([crystal(s,0),crystal(s,1)]) for s in("moon","sun","star")],0),S+"crystal.png")
def door(k):
    a=new(32,18);c=WD if k!="gate" else SN
    if k=="gate":
        for x in range(2,32,5): rect(a,x,0,3,17,SN[2]);rect(a,x,0,1,17,SN[4])
        rect(a,0,4,32,2,SN[1]);rect(a,0,12,32,2,SN[1]);return a
    rect(a,0,0,32,17,c[1])
    for x in range(0,32,5): rect(a,x,0,1,17,c[0]);rect(a,x+1,0,1,17,c[2])
    m=GD if k=="key" else ramp("5c1838","a02c54","e05c78","ffb0b8")
    for y in(2,12): rect(a,0,y,32,3,m[1]);rect(a,0,y,32,1,m[2])
    blob(a,16,8.5,5,5,m);rect(a,15,6,2,3,OUT);rect(a,14,9,4,2,OUT);return a
save(np.concatenate([door(k) for k in("key","gate","boss")],0),S+"door.png")
a=new(10,16);rect(a,4,8,2,7,WD[1]);rect(a,3,7,4,2,GD[1]);save(outline(a),S+"torch.png")
FL=ramp("c83818","f88028","ffd850","fffcd0")
def flame(i):
    a=new(10,12)
    for y in range(12):
        w=[0,1,1,2,2,3,4,4,4,3,2,1][y]*.9;c=5+np.sin(y*.8+i*2.1)*(12-y)*.12
        for x in range(int(c-w),int(c+w)+1):
            d=abs(x-c)/(w+.6);a[y,max(0,min(9,x))]=FL[int(np.clip(3.6-d*3-(8-y)*.18,0,3))]
    return a
save(sheet([flame(i) for i in range(4)]),S+"flame.png")
def fence():
    a=new(16,16)
    for x in(2,11): rect(a,x,3,3,12,WD[1]);rect(a,x,3,1,12,WD[2]);rect(a,x,2,3,1,WD[3])
    for y in(6,10): rect(a,0,y,16,2,WD[2]);rect(a,0,y,16,1,WD[3])
    return outline(a)
save(fence(),S+"fence.png")
a=new(16,18);blob(a,8,10,6,8,WD);[rect(a,3,y,11,1,SN[1]) for y in(5,14)];blob(a,8,4,5,2,ramp("7c4c28","ac7438"));save(outline(a),S+"barrel.png")
a=new(12,32);rect(a,5,10,2,21,SN[1]);rect(a,5,10,1,21,SN[2]);rect(a,3,29,6,2,SN[1]);rect(a,2,3,8,8,SN[0]);rect(a,3,4,6,6,hexc("ffe890"));rect(a,4,5,3,3,hexc("ffffff"));rect(a,3,1,6,2,SN[1]);save(outline(a),S+"lamp.png")
# ---------- Icons 16x16 ----------
IC={}
def ic(n,f): a=new(16,16);f(a);IC[n]=outline(a)
def swd(bl,hi,gu,big=0):
    def f(a):
        line(a,5,10,13,2,bl,2);line(a,5,9,12,2,hi,1);line(a,3,7,8,12,gu,2);line(a,2,13,4,11,WD[1],2)
    return f
ic("sword",swd(WD[2],WD[3],WD[1]));ic("iron_sword",swd(hexc("a8b8cc"),hexc("f0f8ff"),GD[1]))
def shd(r,e):
    def f(a):
        for y in range(1,15):
            w=6 if y<8 else max(1,6-(y-7)*.85);rect(a,int(8-w),y,int(2*w),1,r[1]);rect(a,int(8-w),y,2,1,r[2]);rect(a,int(8+w)-1,y,1,1,r[0])
        rect(a,2,1,12,2,e);rect(a,7,3,2,10,e);rect(a,3,6,10,2,e)
    return f
ic("shield",shd(WD,hexc("c8b088")));ic("iron_shield",shd(ramp("505c74","8494ac","c8d8e8"),GD[1]))
def bow(a):
    for t in np.linspace(-1.35,1.35,40): blob(a,5+np.cos(t)*7,8+np.sin(t)*7,1.1,1.1,GD)
    line(a,6,1,6,14,hexc("d8f4ff"));line(a,3,8,13,8,hexc("88d8ff"));rect(a,12,7,2,3,hexc("ffffff"))
ic("lightbow",bow)
def bomb(a): blob(a,7,9.5,5.5,5.5,ramp("181828","303850","586890","b0c0e0"));rect(a,9,3,3,2,SN[3]);line(a,12,3,13,1,WD[3]);rect(a,13,0,2,2,FL[2])
ic("bomb",bomb)
def pot(r,s):
    def f(a): blob(a,8,10,s,s*.92,r);rect(a,6,2,4,4,hexc("c8e0f0"));rect(a,6,1,4,2,WD[2]);rect(a,int(8-s*.5),8,1,3,hexc("ffffff"))
    return f
ic("potion_s",pot(ramp("801c38","d83850","ff8890"),4.4));ic("potion_l",pot(ramp("901838","f04050","ffb0a0"),6));ic("mana_s",pot(ramp("203890","4078e0","98d0ff"),4.4))
ic("slime",lambda a:(blob(a,8,9,5,4.5,G),rect(a,6,7,1,2,OUT),rect(a,10,7,1,2,OUT)))
def iron(a):
    for i in range(6): rect(a,2+i//2,12-i,12-i,1,ramp("505c74","7888a0","a8b8cc","e0ecf8")[min(3,i//2+(i==5))])
ic("iron",iron)
HT=ramp("8c1838","d82c48","ff6870","ffd0d0")
def heart(part):
    def f(a):
        blob(a,5.2,6,4,4,HT);blob(a,10.8,6,4,4,HT)
        for y in range(7,14): w=7.4-(y-6)*1.0;rect(a,int(8-w),y,max(1,int(2*w)),1,HT[1] if y<11 else HT[0])
        rect(a,3,4,2,2,HT[3])
        if part: a[:,9:]=0
    return f
ic("heart_piece",heart(1));ic("heart",heart(0))
def star(c):
    def f(a):
        import math
        for y in range(16):
            for x in range(16):
                dx,dy=x-7.5,y-8;an=math.atan2(dy,dx)+math.pi/2;r=math.hypot(dx,dy);k=(an%(2*math.pi/5))/(2*math.pi/5);R=7.4*(1-1.15*min(k,1-k))
                if r<R: a[y,x]=c[2 if dx+dy<-2 else 1 if dx<2 else 0]
    return f
ic("star_shard",star(ramp("4878c8","88c8f8","f0fcff")));ic("seal_light",star(ramp("c08820","f8d858","fffce0")))
def key(c):
    def f(a): blob(a,5,8,4,4,c);a[7:10,4:6]=0;rect(a,8,7,7,2,c[1]);rect(a,8,7,7,1,c[2]);rect(a,11,9,1,2,c[1]);rect(a,13,9,2,3,c[1])
    return f
ic("key",key(ramp("707890","b0bcd0","f0f8ff")));ic("big_key",key(GD))
def scroll(a): rect(a,3,3,10,10,hexc("e8d8a8"));rect(a,2,2,12,2,WD[3]);rect(a,2,12,12,2,WD[2]);line(a,5,6,10,6,WD[1]);line(a,5,8,11,8,hexc("c04050"));line(a,5,10,8,10,WD[1])
ic("dmap",scroll);ic("spin_scroll",lambda a:(scroll(a),blob(a,8,8,3,3,ramp("3858b8","68a8f0","c0f0ff"))))
ic("compass",lambda a:(blob(a,8,8,6.5,6.5,GD),blob(a,8,8,4.5,4.5,ramp("d8e4e8","f8fcff"),bias=.2),line(a,8,8,11,5,hexc("d83040"),2),line(a,8,8,5,11,hexc("4060a0"),2)))
ic("amulet",lambda a:(line(a,3,1,8,8,GD[1]),line(a,13,1,8,8,GD[2]),blob(a,8,10,4.2,4.2,ramp("3858b8","68a8f0","e0f8ff"))))
ic("coin",lambda a:(blob(a,8,8,5,6,GD),rect(a,7,5,2,6,GD[0])))
ORDER=["sword","iron_sword","shield","iron_shield","lightbow","bomb","potion_s","potion_l","mana_s","slime","iron","heart_piece","star_shard","seal_light","key","big_key","dmap","compass","amulet","spin_scroll","coin","heart"]
save(np.concatenate([IC[k] for k in ORDER],1),S+"icons.png")
import json;json.dump({k:i for i,k in enumerate(ORDER)},open("data/icons.json","w"))
# ---------- Effekte / Kampf ----------
def blade(c):  # zeigt nach rechts, Griff links
    a=new(22,7);rect(a,5,2,14,3,c[1]);rect(a,5,2,14,1,c[2]);rect(a,5,4,13,1,c[0]);rect(a,19,3,2,1,c[2]);rect(a,4,0,2,7,GD[1]);rect(a,1,2,3,3,WD[1]);return outline(a)
save(np.concatenate([blade(WD[1:]),blade(ramp("7080a0","b8c8dc","ffffff"))],0),S+"blade.png")
def heartui(n):
    a=new(9,8);R=[".hh.hh.","hhhhhhh","hhhhhhh",".hhhhh.","..hhh..","...h..."]
    for y,r in enumerate(R):
        for x,c in enumerate(r):
            if c=='h': a[y+1,x+1]=(HT[1] if (x<4 and n>0) or n>1 else hexc("40304c"))
    if n: a[2,2]=HT[3]
    return outline(a)
save(sheet([heartui(i) for i in(0,1,2)]),S+"hearts.png")
def boom(i):
    a=new(48,48);R=np.random.default_rng(i);r=[10,18,22,21][i]
    for _ in range(14):
        t=R.random()*6.28;d=R.random()*r*.7;q=r*[.5,.42,.32,.2][i];blob(a,24+np.cos(t)*d,24+np.sin(t)*d,q,q,(FL if i<2 else ramp("484058","787088","b0a8b8")),.2,R)
    return a
save(sheet([boom(i) for i in range(4)]),S+"boom.png")
def poof(i):
    a=new(24,24)
    for k in range(6):
        t=k*1.05+i*.2;d=3+i*2.4;q=4.5-i*1.05
        if q>.4: blob(a,12+np.cos(t)*d,12+np.sin(t)*d,q,q,ramp("8878a8","c8bce0","ffffff"))
    return a
save(sheet([poof(i) for i in range(4)]),S+"poof.png")
def spark(i):
    a=new(16,16);r=[3,6,7][i]
    for dx,dy in((1,0),(-1,0),(0,1),(0,-1)): line(a,8+dx*(i*2),8+dy*(i*2),8+dx*r,8+dy*r,hexc("ffffff"),2 if i<2 else 1)
    for dx,dy in((1,1),(-1,1),(1,-1),(-1,-1)): line(a,8+dx*i,8+dy*i,8+dx*r*.6,8+dy*r*.6,hexc("ffe880"))
    return a
save(sheet([spark(i) for i in range(3)]),S+"spark.png")
def proj():
    f=[]
    a=new(16,16);line(a,2,8,13,8,WD[2],1);rect(a,12,7,3,3,SN[4]);rect(a,1,7,3,1,hexc("d84850"));rect(a,1,9,3,1,hexc("d84850"));f.append(outline(a))
    a=new(16,16);line(a,1,8,13,8,hexc("88d8ff"),3);line(a,3,8,15,8,hexc("ffffff"),1);f.append(a)
    a=new(16,16);blob(a,8,8,5,5,ramp("50208c","a050e0","f0b0ff","ffffff"));f.append(a)
    a=new(16,16);blob(a,8,8,4,4,ramp("4c2818","905028","d8a048"));rect(a,7,2,2,2,LF[3]);f.append(outline(a))
    return f
save(sheet(proj()),S+"proj.png")
def thorn(i):
    a=new(24,32);h=[0,16,28][i]
    if i==0:
        blob(a,12,27,9,4,ramp("3c2830","5c4038"));blob(a,12,27,5,2,ramp("180c18","241820"));return a
    for sx,k in((-5,.65),(5,.7),(0,1)):
        for y in range(int(h*k)):
            w=max(.6,3.6*(1-y/(h*k)));rect(a,int(12+sx-w),29-y,max(1,int(2*w)),1,BK[2]);a[29-y,int(12+sx-w)]=BK[4]
    return outline(a)
save(sheet([thorn(i) for i in range(3)]),S+"thorn.png")
# Weiches Licht
y,x=np.mgrid[0:128,0:128];d=np.hypot(x-63.5,y-63.5)/64;v=np.clip(1-d,0,1)**1.4;v=np.floor(v*10+((x+y)%2)*.5)/10
l=np.zeros((128,128,4),np.uint8);l[...,:3]=255;l[...,3]=np.clip(v*255,0,255);save(l,S+"light.png")
# Kontaktbogen zur Sichtprüfung
import sys
if len(sys.argv)>1:
    C=new(400,520);rect(C,0,0,400,520,(84,140,84,255));Y=0
    for i,s in enumerate(sheets[:12]): paste(C,s,(i%6)*66,(i//6)*74)
    x=0
    for n in("slime","wolf","bat","dog","mini","mini_shield"): im=np.array(Image.open(S+n+".png"));paste(C,im,x,150);x+=im.shape[1]+4
    paste(C,np.array(Image.open(S+"dorngar.png")),0,194);x=0
    for n in("tree0","tree1","tree2","tree3","grass","bush","house1"): im=np.array(Image.open(S+n+".png"));paste(C,im,x,270);x+=im.shape[1]+3
    x=0
    for n in("chest","sign","shrine","block","plate","crystal","door","torch","flame","fence","barrel","lamp"): im=np.array(Image.open(S+n+".png"));paste(C,im,x,350);x+=im.shape[1]+3
    paste(C,np.array(Image.open(S+"icons.png")),0,436);x=0
    for n in("blade","hearts","poof","spark","proj","thorn"): im=np.array(Image.open(S+n+".png"));paste(C,im,x,456);x+=im.shape[1]+3
    Image.fromarray(C).resize((1200,1560),0).save(sys.argv[1])
