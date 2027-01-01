"""Alle menschlichen Figuren in Stil 2. Farben kommen aus gen_figuren.py, Schnitt, Frisur und Zubehör stehen hier."""
import os,sys,re
D_=os.path.dirname(os.path.abspath(__file__));os.chdir(os.path.join(D_,"..",".."));sys.path.insert(0,D_);sys.path.insert(0,os.path.join(D_,".."))
from rig import *
import multiprocessing as mp
AUS="assets/hd/sprites/"
def farben():
    q=open("tools/gen_figuren.py").read();a=q.index("def P(");b=q.index("# --- Kael: eigenes Blatt");R={}
    env={"hexc":lambda h:hx(h)};exec(q[a:b],env)
    env["kael"]=lambda n,p,*r:R.__setitem__(n,p);env["R_"]=R
    env["fig"]=lambda n,p,*r:R.__setitem__(n,p)
    def mage(n,h,c,s,e): p=env["P"](h,c,s,skin=("4c4070","786ca0","a8a0c8"),pants=(c[0],c[1]),boot=(c[0],c[1],c[2]));p["M"]=hx(e);R[n]=p
    env["mage"]=mage;env["merge"]=lambda *a:None
    m=re.findall(r'^DARK=.*$|^SK=.*$',q,re.M);exec("\n".join(m),env)
    class Leer(dict):
        def __missing__(s,k): return None
    for z in q.split("\n"):
        for t in re.findall(r'(?:^|;)((?:fig|mage|SCH=|SCH\[|SK2=)(?:.(?!;fig\())*.)',z) if z.startswith(("fig(","mage(","SCH=","SCH[")) else []:
            t=t.strip().rstrip(";")
            for nm in("BD","BS","LD","LU","LS_","AP","HD","HU","HS","SD","SU","SS"): env.setdefault(nm,{})
            try: exec(t,env)
            except Exception as e: print("Farbe?",t[:80],e)
    return R
def pal(p):
    k=dict(haar=ramp5(p["1"],p["2"],p["3"],p["4"]),kleid=ramp5(p["5"],p["6"],p["7"]),tuch=ramp5(p["r"],p["R"],p["q"]),haut=ramp5(p["a"],p["b"],p["c"]),hose=ramp5(p["P"],p["p"]),stiefel=ramp5(p["K"],p["k"],p["j"]),gurt=ramp5(p["l"],p["L"],np.array(p["L"])*1.35),gold=ramp5("9c6018","e0a830","ffe070"),hemd=ramp5("a8a0b0","e0dce4","ffffff"),iris="%02x%02x%02x"%tuple(int(v) for v in p["e"][:3]),ruest=ramp5(p["P"],p["p"],np.clip(np.array(p["p"])*1.5+20,0,255)))
    if max(hx(k["iris"]))<100: k["iris"]="6c5040" if p["1"][0]>p["1"][2] else "4a6484"      # dunkle Augen bekommen etwas Farbe
    k["glut"]="%02x%02x%02x"%tuple(int(v) for v in p["M"][:3]);k["busch"]=k["tuch"];k["umhang"]=k["tuch"];return k
# Zierrat auf der Brust
def zier_leder(s,sw,Sh,tz,v,ww):
    for sg in(-1,1): s.E(sg*sw*.86,Sh-.2,1.7,1.25,"z",rund=1.1,ton=.1)
    if v: s.L([(-1.4,Sh-1.6),(0,Sh-3),(1.4,Sh-1.6)],[.6]*3,"z",rund=.4)
    for x in(-1.8,0,1.8): s.D([(x,tz+3.4),(x,tz+1)],[.35,.35],"kleid",-.35)
def zier_fell(s,sw,Sh,tz,v,ww):
    for i in range(7): x=-sw*.95+i*sw*1.9/6;s.E(x,Sh-.7-(1-abs(x)/sw)*.7*v,1.35,1.2,"z",rund=1,schatten=.3)
    for i in range(6): x=-ww-.7+i*(2*ww+1.4)/5;s.E(x,s.HIP*.62,1.05,.9,"z",rund=.8,schatten=.2)
    if v: s.D([(0,Sh-1.8),(0,tz+.8)],[.4,.4],"kleid",-.35)
def zier_glut(s,sw,Sh,tz,v,ww):
    for sg in(-1,1): s.A([(sg*sw*.5,Sh+.3),(sg*(sw+1.4),Sh+.2),(sg*(sw+.6),Sh-1.4),(sg*sw*.5,Sh-1.1)],"z",rund=.9)
    r=ww+.9;s.A([(-r,s.HIP*.62),(-r*.7,s.HIP*.62+1.6),(-r*.4,s.HIP*.62+.5),(0,s.HIP*.62+2),(r*.4,s.HIP*.62+.5),(r*.7,s.HIP*.62+1.6),(r,s.HIP*.62)],"z",rund=1,schatten=.1,ton=.05)
    if v: s.E(0,Sh-2.4,.85,.85,"tuch",rund=.6)
def zier_stern(s,sw,Sh,tz,v,ww):
    for sg in(-1,1): s.E(sg*sw*.9,Sh-.2,1.7,1.2,"gold",rund=1,ton=.05)
    if v: s.A(st5(0,Sh-2.6,1.5),"gold",rund=.6)
    r=ww+.9;s.L([(-r,s.HIP*.62),(-r*.4,s.HIP*.56),(0,s.HIP*.62+1),(r*.4,s.HIP*.56),(r,s.HIP*.62)],[.6]*5,"gold",rund=.4)
    for x,y in((-1.9,-4.4),(2,-4),(-1.4,-1.8)): s.P(x,Sh+y,1,1,"90b0ff")
F=farben();K=lambda a,f,**o:(a,f,o)
M_=dict(sw=3.9);W_=dict(sw=3.4,ww=2.5,wimpern=1,ende=0)
SCHNITT={"ida":K("kleid","zopf",kind=1,**W_),"lasse":K("tunika","glatt",kind=1,weste=1),"berta":K("kleid","dutt",schuerze=1,**W_),"ulf":K("tunika","wuschel",bart="schnurr",riemen=1),"fiete":K("tunika","kahl",bart="voll",weste=1),"friedl":K("robe","kahl",bart="lang",braue=1),"finn":K("tunika","wuschel",kind=1,riemen=1),"rurik":K("tunika","glatt",bart="voll",riemen=1,braue=1),"brom":K("tunika","kahl",bart="lang",schuerze=1,sw=4.4,ww=3.3,braue=1,schal=0),"lina":K("kleid","lang",schuerze=1,puff=1,hemdarm=1,**W_),"oskar":K("tunika","wuschel",weste=1),"fynn":K("tunika","zacken",kind=1),
"torben":K("tunika","glatt",bart="schnurr",schuerze=1,sw=4.2,ww=3.4),"greta":K("kleid","dutt",schuerze=1,**W_),"elira":K("kleid","lang",stern=1,puff=1,band="tuch",umhang=0,**W_),"hilda":K("kleid","zoepfe",schuerze=1,**W_),"nils":K("tunika","wuschel",kind=1),"edda":K("robe","dutt",**W_),"borin":K("tunika","wuschel",bart="lang",weste=1,sw=4.4,ww=3.2),
"sella":K("kleid","zopf",puff=1,**W_),"timo":K("tunika","wuschel",kind=1),"eldrin":K("robe","glatt",bart="lang",braue=1,hut="spitz"),"liora":K("tunika","zopf",riemen=1,**dict(W_,ende=1)),"seren":K("robe","lang",krone=1,**W_),"nym":K("tunika","wuschel",hut="tuch",weste=1,schal=0),"orlan":K("tunika","glatt",bart="voll",hut="stroh"),"taria":K("kleid","locken",puff=1,**W_),
"varek":K("tunika","kahl",bart="voll",schuerze=1,sw=4.4,ww=3.2),"asha":K("tunika","zopf",schuerze=1,**W_),"korb":K("tunika","kahl",bart="kurz",riemen=1,sw=4.6,ww=3.3),"pyra":K("tunika","locken",weste=1,**W_),"rashid":K("robe","glatt",bart="voll",hut="turban"),"samira":K("kleid","lang",hut="tuch",**W_),"jafar":K("robe","glatt",bart="lang",hut="turban"),"malik":K("tunika","glatt",hut="turban",riemen=1),"zahra":K("kleid","dutt",schuerze=1,**W_),"keno":K("tunika","wuschel",kind=1),
"aeris":K("robe","lang",krone=1,**W_),"cirrus":K("tunika","glatt",bart="lang",schuerze=1),"talia":K("kleid","lang",band="gold",puff=1,**W_),"boreas":K("tunika","wuschel",riemen=1,umhang=1),"selene":K("robe","lang",krone=1,**W_),"orwin":K("robe","glatt",bart="voll"),"nara":K("kleid","zoepfe",puff=1,**W_),"vey":K("tunika","wuschel",riemen=1,umhang=1),"elun":K("tunika","glatt",weste=1),
"doran":K("tunika","glatt",bart="voll",weste=1,hut="tuch"),"maren":K("kleid","zopf",schuerze=1,**W_),"yago":K("tunika","glatt",bart="kurz",riemen=1),"enna":K("kleid","lang",puff=1,band="tuch",**W_),"kett":K("tunika","wuschel",kind=1,weste=1),"mira":K("kleid","dutt",schuerze=1,puff=1,**dict(W_,ende=1)),"elenya":K("robe","lang",krone=1,**W_),"arvand":K("robe","glatt",bart="voll",krone=1,sw=4.1),
"mordain":K("robe","glatt",bart="schnurr",hut="spitz"),"alma":K("kleid","lang",**W_),"pip":K("tunika","zacken",kind=1),"lumi":K("kleid","zoepfe",kind=1,**W_),"magus":K("robe","glatt",bart="lang",krone=0),"maga":K("robe","lang",band="gold",**W_),"koenigin":K("robe","locken",krone=1,**W_),"vater":K("tunika","zacken",riemen=1,umhang=1,bart="kurz"),
"hanne":K("kleid","dutt",schuerze=1,**W_),"veit":K("tunika","glatt",bart="voll",hut="stroh"),"gerlind":K("kleid","zoepfe",**W_),"jorin":K("tunika","glatt",bart="kurz",riemen=1),"rosa":K("kleid","dutt",schuerze=1,**W_),"mika":K("tunika","zacken",kind=1),"halima":K("kleid","locken",band="gold",**W_),"wanda":K("tunika","zopf",hut="tuch",weste=1,**W_),"ilse":K("kleid","dutt",schuerze=1,**W_),"trude":K("kleid","dutt",schuerze=1,**W_),"alma2":K("kleid","dutt",**W_),
"jaro":K("tunika","wuschel",bart="voll",hut="stroh",weste=1,riemen=1),"pim":K("tunika","zacken",kind=1),"ottokar":K("tunika","kahl",bart="schnurr",weste=1,riemen=1),"hedda":K("kleid","locken",schuerze=1,**W_),"tamo":K("tunika","wuschel",kind=1,riemen=1),"wilma":K("kleid","dutt",schuerze=1,**W_),"kira":K("tunika","zopf",band="tuch",riemen=1,**W_),
"archer":K("tunika","kapuze",schal=0,riemen=1),"guard":K("ruestung","helm",schal=0),"skyguard":K("ruestung","helm",schal=0,umhang=1),"soulknight":K("ruestung","helm",schal=0,umhang=1),"shadeguard":K("ruestung","helm",schal=0,umhang=1),"fuerst":K("ruestung","helm",schal=0,umhang=1,busch=0,horn=1,sw=4.3),
"skeleton":K("knochen","schaedel",schal=0),"mage":K("robe","kapuze",schal=0),"frostmage":K("robe","kapuze",schal=0),"firemage":K("robe","kapuze",schal=0),"windmage":K("robe","kapuze",schal=0),"wraith":K("robe","kapuze",schal=0),"shademage":K("robe","kapuze",schal=0),"clockman":K("ruestung","uhr",schal=0),"mummy":K("tunika","mumie",schal=0),
"raider":K("tunika","glatt",hut="maske",riemen=1,schal=0),"bandit":K("tunika","glatt",hut="maske",schal=0,weste=0),"pirate":K("tunika","glatt",hut="tuch",bart="kurz",weste=1),"schatten":K("tunika","zacken",auge="glut"),"schattenkael":K("tunika","zacken",auge="glut",riemen=1)}
def figur(n):
    p=F[n];k=pal(p);a,f,o=SCHNITT[n]
    if a=="ruestung" or f in("kapuze","schaedel","mumie","uhr") or o.get("auge")=="glut": k["iris"]=k["glut"] if n not in("archer","skeleton","mummy","schattenkael","schatten") else {"archer":"ffd040","skeleton":"ff4838","mummy":"ff6030","schattenkael":"ff50a0","schatten":"c070ff"}[n]
    if f=="helm": k["ruest"]=ramp5(p["1"],p["2"],p["3"],p["4"])
    if n in("skyguard",): k["ruest"]=ramp5(p["1"],p["2"],p["3"],p["4"])
    if n=="clockman": k["ruest"]=ramp5("503414","88601c","c89834","f0d070");k["haar"]=k["ruest"]
    if n=="skeleton": k["haut"]=ramp5("8c7c60","c4b494","ece0c0","fffbe8");k["kleid"]=ramp5("3c1c24","683038","98505c")
    k["weste"]=ramp5(np.array(p["K"])*1.0,p["k"],p["j"]);k["hut"]=ramp5("a87c30","dcb050","f8dc88") if o.get("hut")=="stroh" else k["tuch"] if o.get("hut") in("tuch","maske","turban") else k["kleid"]
    if o.get("hut")=="turban": k["hut"]=ramp5("a89c80","e0d8c0","fffaf0") if n!="malik" else k["tuch"]
    if o.get("umhang") and n in("fuerst",): k["umhang"]=ramp5("240810","581020","8c1c30")
    if n=="vater": k["umhang"]=ramp5("1c2c5c","34509c","6488d0")
    if f=="kapuze": k["hand"]=k["haut"]
    return Fig(k,a,f,**o)
RU={"":(dict(riemen=1),("1c3c74","2c68ac","5ca4dc"),None),"leather":(dict(zier=zier_leder),("4c2814","885028","c48c50"),("5c3418","a87040","e0b070")),"frostcoat":(dict(zier=zier_fell),("3c6c98","78b4d8","c0ecfc"),("a8b8d0","e0ecf8","ffffff")),"firerobe":(dict(zier=zier_glut),("701c10","c0401c","f88c38"),("c07818","f0b830","fff090")),"star_robe":(dict(zier=zier_stern),("8c88c0","ccccf0","ffffff"),None)}
def kael(a,tide,cape):
    o,c,z=RU[a];k=dict(haar=[hx(q) for q in("16163a","24306e","3a56a4","6a90d8","a8d0f8")],haut=[hx(q) for q in("8c4434","cc7c54","f0ac7c","fcd0a4","ffe8c8")],tuch=ramp5("801c34","d03444","ff7c68"),kleid=ramp5(*c),hose=ramp5("342c4c","5c5480"),stiefel=ramp5("185860","2c9ca0","90ecdc") if tide else ramp5("4c2c24","804c30","b87848"),gurt=ramp5("4c2814","885028","c48c50"),gold=ramp5("9c6018","e0a830","ffe070"),iris="3c78d0",hemd=ramp5("a8a0b0","e0dce4","ffffff"),umhang=ramp5("1c5c50","50b098","b0f0d8"))
    k["ruest"]=k["kleid"]
    if z: k["z"]=ramp5(*z)
    return Fig(k,"tunika","zacken",umhang=cape,**o)
def mach(j):
    if j[0]=="kael": n="kael"+("_"+j[1] if j[1] else "")+("_tide" if j[2] else "")+("_cape" if j[3] else "");b=blatt(kael(*j[1:]));L=kael(*j[1:]);Image.fromarray(np.concatenate([np.concatenate([L.bild(ri,f) for f in [*range(31,39),*range(47,55)]],1) for ri in range(3)],0)).save(AUS+n+"_laden.png",optimize=True);Image.fromarray(np.concatenate([np.concatenate([L.bild(ri,f) for f in range(39,47)],1) for ri in range(3)],0)).save(AUS+n+"_rennen.png",optimize=True);Image.fromarray(np.concatenate([np.concatenate([L.bild(ri,60+f) for f in range(9)],1) for ri in range(3)],0)).save(AUS+n+"_hieb.png",optimize=True)
    else: n=j[1];b=blatt(figur(n))
    Image.fromarray(b).save(AUS+n+".png",optimize=True);return n
if __name__=="__main__":
    os.makedirs(AUS,exist_ok=True);w=sys.argv[1:]
    J=[("kael",a,t,c) for a in RU for t in(0,1) for c in(0,1)]+[("fig",n) for n in SCHNITT if n in F]
    if w: J=[j for j in J if (j[0]=="kael" and "kael" in w) or j[1] in w]
    fehlt=[n for n in F if n not in SCHNITT];fehlt and print("ohne Schnitt:",fehlt)
    with mp.Pool(2) as P_: print(len(list(P_.imap_unordered(mach,J))),"Figuren")
