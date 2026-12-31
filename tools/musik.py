"""Orchestermusik aus echten Klangaufnahmen (VSCO 2 Community Edition, CC0) mit eigenen Kompositionen.
Aufnahmen liegen nicht im Repo: VSCO=/pfad/zu/VSCO-2-CE python3 tools/musik.py <ziel> [stück ...]
Notenschrift: Ton:Schläge, Akkorde mit +, Pause -, Taktstriche zur Zierde."""
import numpy as np,subprocess,os,re,sys,glob
from scipy.signal import butter,sosfilt,fftconvolve
SR=44100;V=os.environ.get("VSCO","/tmp/vsco/v");R=np.random.default_rng(7)
N={n:i for i,n in enumerate("C C# D D# E F F# G G# A A# B".split())}
def midi(n): m=re.match(r"([A-G]#?)(-?\d)",n);return N[m[1]]+12*int(m[2])+12
hz=lambda m:440*2**((m-69)/12)
def lade(p): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-f","f32le","-ac","2","-ar",str(SR),"-"],capture_output=True).stdout,np.float32).reshape(-1,2).astype(float)
def filt(x,c,art="low"): return sosfilt(butter(2,c/(SR/2),art,output="sos"),x,axis=0)
# Name: Ordner, Muster, Oktavversatz der Dateinamen, Lautstärke, Einschwingen, Ausklang, Stereo-Ort, gehalten
INS={"harfe":("Strings/Harp",r"_([A-G]#?\d)_m?[fp]",0,.9,.002,1.6,-.25,0),"geigen":("Strings/Violin Section/susVib",r"_([A-G]#?\d)_v1",1,.8,.12,.5,-.4,1),"geigen_f":("Strings/Violin Section/susVib",r"_([A-G]#?\d)_v2",1,.8,.05,.35,-.4,1),
"pizz":("Strings/Violin Section/Pizz",r"_([A-G]#?\d)_v1_rr1",1,.9,.002,.4,-.35,0),"bratschen":("Strings/Viola Section/susvib",r"_([A-G]#?\d)_v1",1,.8,.12,.5,.15,1),"celli":("Strings/Cello Section/susvib",r"_([A-G]#?\d)_v1",1,.85,.1,.5,.4,1),
"cellopizz":("Strings/Cello Section/pizzT",r"_([A-G]#?\d)_v1_RR1",1,.9,.002,.5,.35,0),"bass":("Strings/Solo Contrabass/Pizz",r"_([A-G]#?\d)_v1_rr1",1,1.,.002,.6,.2,0),"bassb":("Strings/Solo Contrabass/SusVib",r"_([A-G]#?\d)_v1",1,.8,.1,.5,.3,1),
"geige":("Strings/Solo Violin/Arco Vib",r"_([A-G]#?\d)_p",0,.8,.05,.3,-.15,1),"floete":("Woodwinds/Flute/susvib",r"_([A-G]#?\d)_v1_1",1,.8,.03,.25,-.1,1),"klarinette":("Woodwinds/Clarinet/susLong",r"_([A-G]#?\d)_v1",1,.8,.03,.2,.12,1),
"oboe":("Woodwinds/Oboe/Vib",r"_([A-G]#?\d)_v1",1,.75,.03,.2,.05,1),"fagott":("Woodwinds/Bassoon/vib",r"_([A-G]#?\d)_v2",1,.8,.03,.2,.2,1),"horn":("Brass/F Horn/sus",r"_([A-G]#?\d)_v1",1,.85,.05,.35,-.3,1),
"glocken":("Percussion/Glock",r"_([A-G]#?\d)",1,.5,.001,2.5,.3,0),"marimba":("Percussion/Marimba",r"_([A-G]#?\d)_",1,.9,.001,.8,.25,0),"geigen_st":("Strings/Violin Section/Spic",r"_([A-G]#?\d)_v2_rr1",1,.8,.002,.25,-.4,0),"bratschen_st":("Strings/Viola Section/spic",r"_([A-G]#?\d)_v2_rr1",1,.8,.002,.25,.1,0),"celli_st":("Strings/Cello Section/spic",r"_([A-G]#?\d)_v2_RR1",1,.9,.002,.3,.4,0),
"horn_f":("Brass/F Horn/sus",r"_([A-G]#?\d)_v2",1,.85,.03,.3,-.3,1),"posaune":("Brass/Tenor Trombone/sus",r"_([A-G]#?\d)_v1",1,.8,.04,.3,.3,1),"posaune_f":("Brass/Tenor Trombone/sus",r"_([A-G]#?\d)_v2",1,.8,.02,.25,.3,1),"trompete":("Brass/Trumpet/sus",r"_([A-G]#?\d)_v1",1,.75,.03,.25,.05,1),
"klavier":("Keys/Upright Piano",r"dyn1_rr1_(\d+)",0,1.,.002,.7,-.1,0)}
_B={}
def grundton(x,m0):      # Dateinamen zählen Oktaven verschieden: am Klang nachmessen
    a=x[int(.25*SR):int(.25*SR)+16384].mean(1);a=a-a.mean()
    if len(a)<16384: a=np.pad(a,(0,16384-len(a)))
    s=np.fft.irfft(np.abs(np.fft.rfft(a*np.hanning(len(a)),32768))**2);best=None
    for o in(-12,0,12,24):
        for c in np.linspace(-.6,.6,49):
            l=SR/hz(m0+o+c)
            if 4<l<len(s)//2: i=int(l);v=s[i]+(s[i+1]-s[i])*(l-i);best=max(best,(v,o,c)) if best else (v,o,c)
    return best
def feinton(x,m):      # Abweichung in Halbtönen aus acht Perioden zugleich, sonst zu grob bei hohen Tönen
    a=x[int(.2*SR):int(.2*SR)+24000].mean(1);a=a-a.mean()
    if len(a)<9000: return 0.
    s=np.fft.irfft(np.abs(np.fft.rfft(a*np.hanning(len(a)),131072))**2,524288);u=2;c=np.linspace(-.3,.3,121);w=[]      # vierfach feiner abgetastet
    f=len(s)/131072
    for q in c:
        l=SR/hz(m+q)*f;w.append(sum(np.interp(k*l,np.arange(int(k*l)-2,int(k*l)+4),s[int(k*l)-2:int(k*l)+4]) for k in range(1,9)))
    i=int(np.argmax(w));return float(c[i]) if 0<i<120 else 0.
def bank(n):
    if n in _B: return _B[n]
    d,mu,ok,*_=INS[n];o={}
    for p in sorted(glob.glob(f"{V}/{d}/*.wav")):
        g=re.search(mu,os.path.basename(p))
        if not g: continue
        m=21+2*int(g[1]) if n=="klavier" else midi(g[1])+12*ok
        x=lade(p);e=np.abs(x).max(1);x=x[max(0,np.argmax(e>e.max()*.03)-60):]
        fein=0.
        if n not in("klavier","glocken","marimba"):
            fein=feinton(x,m)
        k=x[:int(3*SR)];x=x/max(1e-6,np.sqrt((k**2).mean())*(6 if INS[n][7] else 9));o[m]=(x[:int(16*SR)].astype(np.float32),fein)
    assert o,n;_B[n]=o;return o
def ton(n,m,d,v):
    B=bank(n);q=min(B,key=lambda k:abs(k-m)+.1*(k<m));x,fein=B[q];r=2**((m-q-fein)/12);_,_,_,lv,at,rel,_,halt=INS[n]
    n_=int((d+rel)*SR)
    if halt and n_*r>len(x)-2000:      # langer Ton: Mittelteil weich wiederholen
        a,b=int(len(x)*.3),int(len(x)*.72);u=min(int(.25*SR),(b-a)//3);w=np.linspace(0,1,u)[:,None];y=x[:b]
        while len(y)<n_*r+2000: y=np.concatenate([y[:-u],y[-u:]*np.sqrt(1-w)+x[a:a+u]*np.sqrt(w),x[a+u:b]])
        x=y
    t=np.arange(min(n_,int((len(x)-2)/r)))*r;i=t.astype(int);f=(t-i)[:,None];y=x[i]*(1-f)+x[i+1]*f
    e=np.ones(len(y));a=min(len(e),max(2,int(at*SR)));e[:a]=np.sin(np.linspace(0,np.pi/2,a))**1.5
    k=min(len(e),int(d*SR));e[k:]*=np.exp(-np.arange(len(e)-k)/SR/(rel/4.5));z=min(400,len(e));e[-z:]*=np.linspace(1,0,z)
    return y*e[:,None]*lv*v
SCHLAG={"pauke":"Percussion/Timpani/Timpani1_Hit_v1_rr1_Sum.wav","trommel":"Percussion/BDrumNewhit_v2_rr1_Sum.wav","conga":"Percussion/Conga-HitN_v2_rr1_Sum.wav","tap":"Percussion/Conga-Tap1_v1_rr1_Sum.wav","quinto":"Percussion/Quinto-HitN_v2_rr1_Sum.wav","schelle":"Percussion/Tamb1-Hit_v1_rr1_Sum.wav",
"holz":"Percussion/LogDrumHi_MedM_v1_rr1_Sum.wav","holztief":"Percussion/LogDrumLo_MedM_v1_rr1_Sum.wav","gloeckchen":"Percussion/Sleighbells_Hit_v1_rr1_Mid.wav","windspiel":"Percussion/BellTree_Stroke1_v1_Sum.wav","amboss":"Percussion/Anvil_Hit1_v1_Sum.wav","snare":"Percussion/Snare2-HitSN_v3_rr1_Sum.wav"}
def raum(s=2.4,hell=4200):
    n=int(s*SR);t=np.arange(n)/SR;x=R.normal(size=(n,2))*np.exp(-t*6.9/s)[:,None];x[:int(.018*SR)]=0;return filt(filt(x,hell),180,"high")*.055
TON=[None]
def stueck(ziel,name,bpm,takte,spuren,schlag=(),zaehl=4,hall=.45,saal=2.4,leiser=1.):
    q=60/bpm;L=int(takte*zaehl*q*SR);o=np.zeros((L*2+SR*8,2))
    for ins,vol,txt,*opt in spuren:
        t=0.;ort=INS[ins][6];l,r=np.sqrt((1-ort)/2)*1.41,np.sqrt((1+ort)/2)*1.41;bogen=opt[0] if opt else 1.
        for tok in txt.replace("|"," ").split():
            n,d=tok.split(":") if ":" in tok else (tok,"1");d=float(d)
            if n!="-":
                be=1.07 if t%zaehl<.01 else 1.
                for j,k in enumerate(n.split("+")):
                    x=ton(ins,midi(k),d*q*bogen,vol*be*R.uniform(.88,1.06)*.1);i=max(0,int((t*q+R.normal(0,.007)+j*(.012 if ins in("harfe","klavier") else .004))*SR));o[i:i+len(x)]+=x*[l,r]
            t+=d
        assert abs(t-takte*zaehl)<.01,(name,ins,t,takte*zaehl)
    for nm,vol,mu,ort in schlag:
        x=lade(f"{V}/{SCHLAG[nm]}");e=np.abs(x).max(1);x=x[max(0,np.argmax(e>e.max()*.05)-40):][:int(3*SR)];
        if nm=="pauke" and TON[0] is not None:      # auf den Grundton des Stücks stimmen
            y=x[2000:2000+32768].mean(1);F=np.abs(np.fft.rfft(y*np.hanning(len(y)),1<<18));fr=np.fft.rfftfreq(1<<18,1/SR);b_=(fr>60)&(fr<220);m0=69+12*np.log2(fr[b_][np.argmax(F[b_])]/440);v=(TON[0]-m0+6)%12-6;r_=2**(v/12);t_=np.arange(int((len(x)-2)/r_))*r_;i_=t_.astype(int);f_=(t_-i_)[:,None];x=x[i_]*(1-f_)+x[i_+1]*f_
        x=x/np.abs(x).max()*.35*vol;x[-2000:]*=np.linspace(1,0,2000)[:,None];l,r=np.sqrt((1-ort)/2)*1.41,np.sqrt((1+ort)/2)*1.41;n=len(mu)//zaehl if len(mu)%zaehl==0 else 4;lang=len(mu)/n
        k=0
        while k/n<takte*zaehl:
            c=mu[k%len(mu)]
            if c!=".": i=max(0,int((k/n*q+R.normal(0,.005))*SR));o[i:i+len(x)]+=x*[l,r]*(1 if c=="X" else .55)*R.uniform(.85,1.05)
            k+=1
    w=np.stack([fftconvolve(o[:,c],h)[:len(o)] for c,h in enumerate(raum(saal).T)],1);o=o+w*hall*6
    o[:L]+=o[L:2*L];o=filt(o[:L],35,"high") if 0 else o[:L];o=o/np.sqrt((o**2).mean())*.135*leiser;o=np.tanh(o*1.1)/1.1
    p=f"{ziel}/{name}.ogg";subprocess.run(["ffmpeg","-y","-v","error","-f","f32le","-ar",str(SR),"-ac","2","-i","-","-c:a","libvorbis","-q:a","2",p],input=o.astype("<f4").tobytes(),check=True);print(name,round(L/SR,1),"s, Spitze",round(float(np.abs(o).max()),2))
AK={"C":"C3 G3 C4 E4","Dm":"D3 A3 D4 F4","D":"D3 A3 D4 F#4","Em":"E3 B3 E4 G4","E":"E3 B3 E4 G#4","F":"F3 C4 F4 A4","F#m":"F#3 C#4 F#4 A4","G":"G3 D4 G4 B4","Gm":"G3 D4 G4 A#4","A":"A3 E4 A4 C#5","Am":"A3 E4 A4 C5","Bb":"A#3 F4 A#4 D5","Bm":"B3 F#4 B4 D5","Eb":"D#3 A#3 D#4 G4","Cm":"C3 G3 C4 D#4",
"Dsus":"D3 A3 D4 E4","Asus":"A3 E4 A4 D5","Gadd":"G3 D4 A4 B4","Cadd":"C3 G3 D4 E4","Emadd":"E3 B3 F#4 G4","Dadd":"D3 A3 E4 F#4","Bmadd":"B2 F#3 C#4 D4"}
def tief(n,o=1): return re.sub(r"(-?\d)$",lambda g:str(int(g[1])-o),n)
def zupf(cs,mu,l=.5,o=0): return " ".join((tief(AK[c].split()[int(i)],o) if i!="." else "-")+f":{l}" for c in cs.split() for i in mu)
def flaeche(cs,l=4,st=(1,2,3),o=0): return " ".join("+".join(tief(AK[c].split()[i],o) for i in st)+f":{l}" for c in cs.split())
def grund(cs,mu="r:4",o=1): return " ".join(mu.replace("r",tief(AK[c].split()[0],o)).replace("f",tief(AK[c].split()[1],o)) for c in cs.split())
# ---------------------------------------------------------------- Partitur
import json
NO=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"noten.json")))      # Stücke aus gen_audio.py und gen_klang.py
AK.update({"C#m":"C#3 G#3 C#4 E4","B":"B3 D#4 F#4 B4","F#":"F#3 C#4 F#4 A#4","Fm":"F3 C4 F4 G#4","Ab":"G#3 D#4 G#4 C5"})
def stk(name,bpm,c,mel,arp,bass="r:4",z=4,schlag=None,l=.5):
    n=len(c.split());b=bass if sum(float(x.split(":")[1]) for x in bass.split())==z else f"r:{z}"
    NO[name]=dict(bpm=bpm,takte=n,zaehl=z,spuren=[["p",.6,zupf(c,arp,l)],["s",.5,flaeche(c,z)],["b",.6,grund(c,b)],["f",.6,mel]],schlag=[schlag,.5] if schlag else None)
# Häuser: je Ort eine eigene Stube
stk("haus_hain",132,"G G C G Em Am D D G G C Cm G D G G","G4:1 B4:1 D5:1|G5:2 D5:1|E5:1 C5:1 E5:1|D5:3|B4:1 G4:1 B4:1|C5:1 A4:1 C5:1|A4:2 F#4:1|A4:3|G4:1 B4:1 D5:1|G5:2 B5:1|G5:1 E5:1 C5:1|D#5:2 C5:1|D5:1 B4:1 G4:1|A4:2 F#4:1|G4:3|-:3","032",z=3,l=1)
stk("haus_wint",80,"C Em F C Am Em F G C Em F Fm C G C C","E5:1.5 D5:0.5 C5:2|B4:2 G4:2|A4:1 C5:1 F5:2|E5:4|C5:1.5 D5:0.5 E5:2|G5:2 E5:2|A5:1 G5:1 F5:1 C5:1|D5:4|E5:1.5 D5:0.5 C5:2|B4:1 E5:1 G5:2|A5:2 F5:2|G#5:2 F5:2|G5:2 E5:1 C5:1|D5:2 B4:2|C5:4|-:4","02313231")
stk("haus_aqua",96,"F Dm Bb C F Am Bb C Dm Am Bb F Gm C F F","C5:1.5 A4:0.5 C5:1|F5:2 D5:1|D5:1.5 C5:0.5 A#4:1|G4:3|A4:1 C5:1 F5:1|E5:2 C5:1|D5:1 F5:1 A#5:1|G5:3|F5:1.5 E5:0.5 D5:1|C5:2 E5:1|D5:1 A#4:1 D5:1|C5:3|A#4:1 D5:1 G5:1|E5:2 C5:1|F5:3|-:3","012321",z=3)
stk("haus_glut",104,"Gm Eb F Gm Gm Cm D D Eb Bb F Gm Cm D Gm Gm","G3:1 A#3:1 D4:1.5 C4:0.5|A#3:2 G3:2|A3:1 C4:1 F4:2|D4:4|G3:1 A#3:1 D4:1 G4:1|D#4:2 C4:2|D4:1 C4:1 A3:1 F#3:1|A3:4|A#3:1.5 D#4:0.5 G4:2|F4:2 D4:2|C4:1 F4:1 A4:1 F4:1|G4:2 D4:2|D#4:1 D4:1 C4:2|D4:2 F#3:1 A3:1|G3:4|-:4","0.23.232","r:2 f:2")
stk("haus_oase",84,"Dm Gm A Dm Bb Gm A A Dm F Gm Dm Bb A Dm Dm","A4:1.5 A#4:0.5 A4:1 F4:1|G4:2 D5:2|C#5:1 D5:0.5 C#5:0.5 A4:2|D5:4|F5:1.5 E5:0.5 D5:2|A#4:1 D5:1 G5:2|E5:1 F5:0.5 E5:0.5 C#5:2|A4:4|D5:1 F5:1 A5:2|G5:1 F5:1 C5:2|A#4:1 D5:1 G5:1 A#5:1|A5:4|F5:1.5 D5:0.5 A#4:2|C#5:1 E5:1 G5:1 E5:1|D5:4|-:4","0.231.23","r:3 f:1",schlag="t..h..t.")
stk("haus_aeri",108,"D G D A Bm F#m G A D G Em A G A D D","F#5:2 A5:1|B5:2 G5:1|A5:1 F#5:1 D5:1|E5:3|D5:1 F#5:1 B5:1|A5:2 F#5:1|G5:1 B5:1 D6:1|C#6:3|D6:2 A5:1|B5:1 G5:1 D5:1|E5:1 G5:1 B5:1|A5:3|G5:1 B5:1 D6:1|C#6:1 A5:1 E5:1|D5:3|-:3","023232",z=3)
stk("haus_mond",66,"Am F C G Am Dm E E F C Dm Am F E Am Am","A3:3 C4:1|F3:2 A3:2|G3:3 E4:1|D4:4|C4:2 E4:2|D4:1 F4:1 A4:2|G#4:3 E4:1|B3:4|A3:1 C4:1 F4:2|E4:2 G4:2|F4:1 E4:1 D4:2|C4:3 A3:1|A3:2 C4:2|B3:2 G#3:2|A3:4|-:4","02321232")
stk("haus_silb",144,"A D A E A D E A F#m D A E D E A A","E5:1 C#5:1 A4:1|D5:1 F#5:1 D5:1|E5:2 C#5:1|B4:3|C#5:1 E5:1 A5:1|F#5:1 A5:1 F#5:1|G#5:1 E5:1 B4:1|A4:3|F#5:2 C#5:1|D5:1 F#5:1 A5:1|E5:2 C#5:1|B4:1 E5:1 G#4:1|A4:1 D5:1 F#5:1|E5:1 D5:1 B4:1|A4:3|-:3","032",z=3,l=1,schlag="t.h.h.")
# Wildnis
stk("adlerpass",84,"D C G D Bm G A A D C G Bm Em C D D","A3:3 D4:1|E4:2 C4:2|D4:1 G4:1 B4:2|A4:4|F#4:2 D4:2|B3:1 D4:1 G4:2|E4:3 C#4:1|A3:4|D4:3 F#4:1|G4:2 E4:2|B4:3 G4:1|F#4:4|G4:1 F#4:1 E4:2|G4:2 C4:2|D4:4|-:4","0.2.3.2.","r:3 f:1",schlag="T.......t...h...")
stk("aschenstrasse",76,"Dm Dm Eb Dm Gm Eb A A Dm Bb Gm A Eb A Dm Dm","D3:2 F3:1 D3:1|A3:3 G#3:1|G3:2 D#3:2|D3:4|G3:2 A#3:2|D#4:2 A#3:2|C#4:3 A3:1|E3:4|F3:2 A3:2|D4:2 A#3:2|D4:1 A#3:1 G3:2|A3:4|A#3:2 G3:2|E3:1 A3:1 C#4:2|D4:4|-:4","0..2..1.","r:1.5 r:0.5 r:2",schlag="T..tT...T..tT.s.")
stk("wolkensteg",100,"G A G Bm Em A D D G A F#m Bm Em A D D","D5:1 G5:1 B5:2|A5:2 E5:1 C#5:1|B4:1 D5:1 G5:2|F#5:4|G5:1 F#5:1 E5:2|C#5:1 E5:1 A5:2|F#5:3 E5:1|D5:4|B5:2 G5:2|C#6:1 B5:1 A5:2|A5:1 F#5:1 C#5:2|D5:4|E5:1 G5:1 B5:2|A5:1 G5:1 E5:2|D5:4|-:4","01232321","r:3 f:1",schlag="h...h...")
stk("nebelpfad",63,"Em F Em B Am Em F B Em C Am B F B Em Em","E4:3 G4:1|F4:2 C4:2|B3:4|-:2 D#4:1 F#4:1|A4:3 C5:1|B4:2 G4:2|A4:1 F4:1 C4:2|B3:4|G4:2 B4:2|C5:3 G4:1|A4:2 E4:2|F#4:4|A4:1 C5:1 F5:2|D#5:2 B4:2|E4:4|-:4","0...3.2.")
stk("schilfufer",88,"Am D Am D C G Am Am F C D D F G Am Am","E5:2 C5:1 A4:1|F#4:1 A4:1 D5:2|C5:1 B4:1 A4:2|A4:4|G4:1 C5:1 E5:2|D5:2 B4:2|C5:1 E5:1 A5:2|E5:4|F5:2 C5:2|E5:1 G5:1 C5:2|D5:1 F#5:1 A5:2|F#5:4|A5:1 F5:1 C5:2|B4:1 D5:1 G5:2|A4:4|-:4","01321.32","r:2 f:2")
stk("klippen",100,"Em D C D Em G D D Am Em C Bm C D Em Em","E5:2 G5:1|F#5:2 D5:1|E5:1 C5:1 G4:1|A4:3|B4:1 E5:1 G5:1|B5:2 G5:1|A5:1 F#5:1 D5:1|F#5:3|A5:2 C6:1|B5:2 G5:1|E5:1 G5:1 E5:1|D5:2 F#5:1|G5:1 E5:1 C5:1|A4:1 D5:1 F#5:1|E5:3|-:3","012321",z=3,schlag="T....h")
stk("maskental",72,"E F E E Am Dm E E F E Am E F Dm E E","E4:1 F4:0.5 E4:0.5 B3:2|C4:1 A3:1 F4:2|E4:1 G#4:1 B4:2|E4:4|C5:1.5 B4:0.5 A4:2|F4:1 A4:1 D5:2|B4:1 A4:0.5 G#4:0.5 E4:2|G#4:4|A4:1 C5:1 F5:2|E5:1 D5:0.5 B4:0.5 G#4:2|A4:2 C5:1 E5:1|B4:4|C5:1 A4:1 F4:2|D4:1 F4:1 A4:2|G#4:4|-:4","0.23.2.1",schlag="T..t..t.T..t.h..")
stk("obsidian",108,"Cm Cm Ab G Cm Fm G G Ab Eb Fm Cm Ab G Cm Cm","C4:1.5 C4:0.5 G4:2|D#4:1 D4:1 C4:2|G#3:1 C4:1 D#4:2|D4:4|C4:1.5 D#4:0.5 G4:2|G#4:1 F4:1 C4:2|B3:1 D4:1 G4:2|G4:4|D#4:1.5 G#4:0.5 C5:2|A#4:1 G4:1 D#4:2|F4:1 G#4:1 C5:2|G4:4|G#4:2 D#4:2|D4:1 G4:1 B3:2|C4:4|-:4","0.0.1.2.","r:1.5 r:0.5 r:1 f:1",schlag="T..sT.s.T..sTsss")
stk("stillstand",56,"C G Am Em F C Dm G Am Em F C F G C C","G5:2 -:2|D5:1 B4:1 -:2|C5:2 E5:2|B4:2 -:2|A4:1 C5:1 F5:2|E5:2 -:2|D5:1 F5:1 A5:2|G5:2 -:2|E5:2 C5:2|G5:1 E5:1 B4:2|C5:1 F5:1 A5:2|G5:4|F5:2 A4:2|B4:1 D5:1 G5:2|C5:4|-:4","0...2...")
stk("lichterhain",92,"E A E B C#m A B B A E A B A B E E","B4:1 E5:1 G#5:1|A5:2 E5:1|G#5:1 E5:1 B4:1|D#5:3|E5:1 G#5:1 C#6:1|A5:2 C#5:1|B4:1 D#5:1 F#5:1|B5:3|A5:1 C#6:1 A5:1|G#5:2 E5:1|C#5:1 E5:1 A5:1|F#5:3|E5:1 A5:1 C#6:1|B5:1 F#5:1 D#5:1|E5:3|-:3","013231",z=3)
stk("sternwarte",70,"Bb F Gm Dm Eb Bb C C F Dm Bb Gm Eb C F F","D5:2 F5:2|C5:3 A4:1|A#4:1 D5:1 G5:2|F5:4|G5:2 D#5:2|D5:1 F5:1 A#5:2|G5:3 E5:1|C5:4|A5:3 F5:1|D5:1 F5:1 A5:2|A#5:2 D5:2|G5:1 A#5:1 D5:2|D#5:2 G5:2|E5:1 G5:1 C5:2|F5:4|-:4","02313231")
# Nebendungeons und Höhlen
stk("kristall",84,"F#m D A E Bm F#m D E D E F#m C#m D E F#m F#m","C#5:1 F#5:1 A5:2|F#5:2 D5:2|E5:1 C#5:1 A4:2|B4:4|D5:1 F#5:1 B5:2|A5:2 F#5:2|A5:1 F#5:1 D5:2|G#5:4|F#5:2 A5:2|G#5:1 E5:1 B4:2|C#5:2 F#5:2|E5:4|A5:1 F#5:1 D5:2|B4:1 E5:1 G#5:2|F#5:4|-:4","0.321.32")
stk("grabmal",56,"Gm Eb Cm D Gm Bb Eb D Cm Gm Eb Bb Cm D Gm Gm","G3:3 A#3:1|D#4:2 A#3:2|C4:1 D#4:1 G3:2|F#3:4|A#3:2 D4:2|F4:3 D4:1|D#4:1 D4:1 A#3:2|A3:4|C4:2 D#4:2|D4:2 A#3:2|G3:1 A#3:1 D#4:2|D4:4|C4:1 D4:1 D#4:2|D4:2 F#3:2|G3:4|-:4","0...2.1.",schlag="T.......t.......")
stk("pruefung",116,"Am Em F G Am Em Dm E F G Em Am Dm E Am Am","A4:1 C5:1 E5:1 C5:1|B4:1 G4:1 E4:2|F4:1 A4:1 C5:1 F5:1|D5:2 B4:2|E5:1 A5:1 E5:1 C5:1|B4:1 E5:1 G5:2|F5:1 D5:1 A4:2|G#4:4|A5:1 F5:1 C5:2|B4:1 D5:1 G5:2|E5:1 B4:1 G4:2|A4:4|D5:1 F5:1 A5:2|G#5:1 E5:1 B4:2|A4:4|-:4","01230123","r:1 r:1 f:1 r:1",schlag="T..h..t.T..h.hs.")
stk("mine",92,"Em Em C B Em Am B B C G Am Em C B Em Em","E3:1 G3:1 B3:1 G3:1|E3:2 B3:2|C4:1 G3:1 E3:2|F#3:4|G3:1 B3:1 E4:2|C4:1 A3:1 E3:2|F#3:1 B3:1 D#4:2|B3:4|E4:1 C4:1 G3:2|D4:1 B3:1 G3:2|C4:1 E4:1 A3:2|B3:4|C4:2 G3:2|B3:1 D#4:1 F#3:2|E3:4|-:4","0.2.1.3.","r:1.5 r:0.5 f:2",schlag="t..ht.h.t..hS.h.")
stk("mondbrunnen",60,"C#m A E B F#m C#m A B A E F#m C#m A B C#m C#m","G#4:3 C#5:1|E5:2 C#5:2|B4:1 E5:1 G#5:2|F#5:4|A5:2 F#5:2|E5:1 G#5:1 C#5:2|C#5:1 E5:1 A5:2|D#5:4|C#5:2 A4:2|B4:2 G#5:2|A5:1 F#5:1 C#5:2|E5:4|E5:1 C#5:1 A4:2|B4:1 D#5:1 F#5:2|C#5:4|-:4","02132123")
stk("hoehle",72,"Cm Gm Ab Cm Fm Cm G G Cm Eb Ab Gm Fm G Cm Cm","C4:2 D#4:2|D4:3 A#3:1|C4:1 D#4:1 G#4:2|G4:4|F4:2 G#4:2|G4:1 D#4:1 C4:2|D4:2 B3:2|G3:4|D#4:2 G4:2|A#4:3 G4:1|G#4:1 C5:1 D#5:2|D5:4|C5:1 G#4:1 F4:2|D4:1 G4:1 B4:2|C4:4|-:4","0..2..1.")
stk("riss",60,"Dm Bb Gm A Dm Bb Gm A Gm Dm Bb F Gm A Dm Dm","F5:2 E5:1 D5:1|D5:2 A#4:2|A#4:1 D5:1 G4:2|A4:4|F5:2 G5:1 A5:1|F5:2 D5:2|G5:1 F5:1 D5:2|C#5:4|A#4:1 D5:1 G5:2|F5:2 D5:2|D5:1 F5:1 A#5:2|A5:4|G5:1 F5:1 D5:2|E5:2 C#5:2|D5:4|-:4","0.2.3.2.")
# Besetzung: a Zupfinstrument, l1/l2 Melodie im ersten/zweiten Durchgang, fl Flächen, ba Bass, sch Schlagwerk (t,s,h), art leise|weg|tempel|kampf
F0=("geigen","bratschen","celli");F1=("bratschen","bratschen","celli");F2=("celli","celli","bassb")
def B(a,l1,l2,fl=F0,ba="bass",sch=("trommel","tap","schelle"),art="weg",hall=.45,saal=2.4,**k): return dict(a=a,l1=l1,l2=l2,fl=fl,ba=ba,sch=sch,art=art,hall=hall,saal=saal,**k)
KA=dict(art="kampf",hall=.3,saal=1.8,ba="celli_st",sch=("pauke","snare","schelle"))
BES={"title":B("harfe","horn","geigen",ba="bassb",hall=.6,saal=3),"village":B("harfe","floete","oboe",sch=("holztief","tap","schelle")),"forest":B("harfe","horn","floete"),"temple":B("harfe","klarinette","oboe",ba="bassb",art="tempel",hall=.8,saal=3.6),
"boss":B("harfe","horn_f","trompete",**KA),"boss2":B("harfe","trompete","horn_f",**KA),"mountain":B("harfe","horn","geigen",sch=("pauke","tap","gloeckchen"),hall=.6,saal=3),"snowtown":B("harfe","floete","klarinette",sch=("holztief","tap","gloeckchen"),glanz=1),
"chrono":B("pizz","glocken","klarinette",ba="cellopizz",sch=("holztief","holz","holz"),art="tempel",hall=.6,saal=3),"lake":B("harfe","klarinette","floete"),"deep":B("harfe","horn","celli",ba="bassb",art="tempel",hall=.9,saal=4),
"ash":B("harfe","horn","posaune",fl=F1,ba="bassb",sch=("pauke","snare","tap")),"glut":B("marimba","horn","klarinette",sch=("trommel","tap","schelle")),"forge":B("marimba","posaune","horn_f",fl=F1,ba="celli_st",sch=("pauke","amboss","holz"),art="tempel",hall=.5),
"desert":B("harfe","oboe","klarinette",sch=("conga","quinto","schelle")),"oasis":B("harfe","floete","oboe",sch=("conga","tap","schelle")),"tomb":B("harfe","oboe","fagott",fl=F2,ba="bassb",art="tempel",hall=.8,saal=3.8),
"sky":B("harfe","horn","geigen",sch=("trommel","tap","schelle"),hall=.6,saal=3),"aerion":B("harfe","floete","geige",glanz=1,hall=.6,saal=3),"storm":B("pizz","horn","geigen_f",ba="celli_st",sch=("pauke","snare","schelle"),art="tempel",hall=.6,saal=3),
"whisper":B("harfe","klarinette","floete",art="tempel",hall=.8,saal=3.6),"moontown":B("klavier","geige","floete",hall=.6,saal=3),"souls":B("harfe","geige","klarinette",ba="bassb",art="tempel",hall=.9,saal=4),"harbor":B("pizz","klarinette","geige",sch=("trommel","tap","schelle")),
"void":B("harfe","posaune","celli",fl=F2,ba="bassb",sch=("pauke","trommel","tap"),art="tempel",hall=.9,saal=4),"fortress":B("harfe","horn_f","trompete",ba="celli_st",sch=("pauke","snare","snare")),"finale":B("harfe","trompete","horn_f",**KA),"ending":B("klavier","horn","geigen",hall=.6,saal=3),
"wiese":B("harfe","oboe","geige",sch=("holztief","tap","schelle")),"moor":B("harfe","fagott","klarinette",fl=F1,ba="bassb",art="tempel",hall=.7,saal=3.4),
"b_dorngar":B("harfe","horn_f","posaune_f",**KA),"b_aion":B("pizz","horn_f","glocken",**{**KA,"sch":("pauke","holz","holz")}),"b_neryx":B("harfe","floete","horn_f",**KA),"b_ignar":B("marimba","posaune_f","horn_f",**{**KA,"sch":("pauke","amboss","schelle")}),"b_kharum":B("harfe","oboe","trompete",**{**KA,"sch":("pauke","conga","schelle")}),
"b_zephar":B("harfe","trompete","geigen_f",**KA),"b_veyra":B("harfe","geige","klarinette",**KA),"b_morvath":B("harfe","horn_f","trompete",**KA),"b_vaelkor":B("harfe","posaune_f","trompete",**KA),"b_vitra":B("glocken","geige","floete",**KA),"b_nefrun":B("harfe","oboe","posaune_f",**{**KA,"sch":("pauke","conga","schelle")}),
"b_grahl":B("harfe","posaune_f","horn_f",**{**KA,"sch":("pauke","amboss","snare")}),"b_lunara":B("harfe","floete","geigen_f",**KA),"b_astraios":B("harfe","trompete","horn_f",**KA),"minikampf":B("harfe","horn_f","geigen_f",**KA),"duell":B("klavier","geige","celli",**KA),"flucht":B("harfe","geigen_f","trompete",**KA),
"haus_hain":B("pizz","klarinette","geige",fl=None,ba="cellopizz",art="haus"),"haus_wint":B("klavier","geige","klarinette",fl=F1,art="haus"),"haus_aqua":B("harfe","oboe","floete",fl=F1,art="haus"),"haus_glut":B("marimba","fagott","klarinette",fl=None,art="haus"),"haus_oase":B("harfe","klarinette","oboe",fl=F1,sch=("conga","tap","tap"),art="haus"),
"haus_aeri":B("harfe","glocken","floete",fl=F0,art="haus"),"haus_mond":B("klavier","celli","geige",fl=F1,art="haus"),"haus_silb":B("pizz","geige","klarinette",fl=None,ba="cellopizz",sch=("holztief","tap","schelle"),art="haus"),
"adlerpass":B("harfe","horn","celli",ba="bassb",sch=("pauke","tap","gloeckchen"),hall=.8,saal=3.6),"aschenstrasse":B("marimba","fagott","posaune",fl=F2,ba="bassb",sch=("pauke","snare","tap")),"wolkensteg":B("harfe","floete","geigen",sch=("tap","tap","glocke"),glanz=1,hall=.7,saal=3.4),
"nebelpfad":B("harfe","klarinette","fagott",ba="bassb",hall=.9,saal=4),"schilfufer":B("harfe","oboe","floete",fl=F1),"klippen":B("harfe","geige","horn",ba="bassb",sch=("pauke","tap","schelle"),hall=.6,saal=3),"maskental":B("marimba","klarinette","oboe",fl=F2,ba="bassb",sch=("conga","quinto","schelle"),hall=.6,saal=3),
"obsidian":B("cellopizz","horn_f","posaune",fl=F1,ba="celli_st",sch=("pauke","snare","snare")),"stillstand":B("klavier","glocken","floete",ba="bassb",hall=1.,saal=4.2),"lichterhain":B("harfe","floete","geige",glanz=1,hall=.8,saal=3.6),"sternwarte":B("klavier","floete","geige",glanz=1,hall=.8,saal=3.6),
"kristall":B("harfe","glocken","floete",ba="bassb",art="tempel",hall=.9,saal=4),"grabmal":B("harfe","posaune","horn",fl=F2,ba="bassb",sch=("pauke","trommel","tap"),art="tempel",hall=.9,saal=4),"pruefung":B("pizz","geigen_f","trompete",ba="celli_st",sch=("pauke","snare","holz"),art="tempel"),
"mine":B("cellopizz","fagott","klarinette",fl=F1,ba="bass",sch=("holztief","amboss","holz"),art="tempel",hall=.6,saal=3),"mondbrunnen":B("harfe","floete","celli",ba="bassb",art="tempel",glanz=1,hall=.9,saal=4),"hoehle":B("harfe","klarinette","fagott",fl=F2,ba="bassb",art="tempel",hall=.9,saal=4),"riss":B("klavier","geige","floete",ba="bassb",art="tempel",hall=1.,saal=4.4)}
SCHLAG["glocke"]=SCHLAG["gloeckchen"]
LAUT={"leise":.62,"haus":.62,"weg":.82,"tempel":.72,"kampf":1.05}
UMF={"glocken":(79,103),"floete":(60,96),"oboe":(58,88),"klarinette":(50,88),"fagott":(34,67),"horn":(41,74),"horn_f":(41,74),"posaune":(38,70),"posaune_f":(38,70),"trompete":(55,82),"celli":(38,72),"geige":(57,96),"geigen":(57,93),"geigen_f":(57,93),"pizz":(55,86),"geigen_st":(55,93),"bratschen":(48,81),"bratschen_st":(48,81),"celli_st":(36,67),"cellopizz":(36,65),"marimba":(41,90),"bass":(27,52),"bassb":(27,52),"harfe":(30,100),"klavier":(28,100)}
NAMEN=list(N)
def nam(m): return NAMEN[m%12]+str(m//12-1)
def toene(t): return [(x.split(":")[0],float(x.split(":")[1])) for x in t.replace("|"," ").split()]
def lege(t,ins,ganz=True):      # in den Umfang des Instruments: ganze Oktaven für die ganze Melodie, Ausreißer einzeln
    lo,hi=UMF[ins];T=toene(t);a=[midi(k) for n,_ in T if n!="-" for k in n.split("+")];v=0
    if a and ganz: v=min((-36,-24,-12,0,12,24,36),key=lambda o:(sum(max(0,lo-x-o)+max(0,x+o-hi) for x in a),abs(o)))
    def f(m):
        m+=v
        while m<lo: m+=12
        while m>hi: m-=12
        return nam(m)
    return " ".join(("-" if n=="-" else "+".join(f(midi(k)) for k in n.split("+")))+f":{d}" for n,d in T)
def kurz(T): return " ".join(f"{n}:{d}" for n,d in T)
def stimme(t,i): return kurz([("-" if n=="-" else n.split("+")[min(i,len(n.split("+"))-1)],d) for n,d in toene(t)])
def ruhig(t,g):      # nur die tragenden Töne: je Raster der Ton, der dort liegt
    o=[];p=0.
    for n,d in toene(t): o.append((p,n,d));p+=d
    r=[];q=0.
    while q<p-.01:
        c=[n for a,n,d in o if a<=q+.01<a+d][0]
        if r and r[-1][0]==c and r[-1][1]<g*2: r[-1][1]+=g
        else: r.append([c,g])
        q+=g
    return kurz(r)
def halb(t):      # jeder zweite Zupfton, doppelt so lang
    T=toene(t);return kurz([(T[i][0],T[i][1]+(T[i+1][1] if i+1<len(T) else 0)) for i in range(0,len(T),2)])
def spiele(z,name):
    nacht=name.endswith("_n");q=name[:-2] if nacht else name;n=NO[q];b=BES[q];sp={k:(v,t) for k,v,t in n["spuren"]};L=n["takte"]*n["zaehl"];ru=f"-:{L}";bpm=n["bpm"];mel=[sp[k][1] for k in("h","f") if k in sp];m1=mel[0];m2=mel[-1];TON[0]=midi([x for x,_ in toene(sp["b"][1]) if x!="-"][0])%12
    if m1.split()[0]==f"-:{L//2}" : m1,m2=m2,m1
    o=[];mal=2 if L*60/bpm<50 and not nacht else 1;zwei=lambda t:" ".join([t]*mal)
    if nacht:      # Nachtfassung: langsamer, ausgedünnt, ohne Schlagwerk
        NL={"village":("harfe","floete"),"snowtown":("klavier","geige"),"lake":("harfe","oboe"),"glut":("harfe","klarinette"),"oasis":("harfe","floete"),"aerion":("klavier","glocken"),"moontown":("harfe","celli"),"harbor":("harfe","geige"),"wiese":("harfe","klarinette")}[q]
        g=2 if n["zaehl"]==4 else n["zaehl"];m=ruhig(m2 if len(mel)>1 else m1,g);o=[(NL[0],.75,lege(halb(sp["p"][1]),NL[0]),2.),("celli",.4,lege(ruhig(sp["b"][1],n["zaehl"]),"celli")),("bratschen",.3,lege(stimme(sp["s"][1],0),"bratschen")),("geigen",.24,lege(stimme(sp["s"][1],1),"geigen")),(NL[1],.5,lege(m,NL[1])),("bassb",.25,lege(ruhig(sp["b"][1],n["zaehl"]),"bassb"))]
        return stueck(z,name,min(72,bpm*.66),n["takte"],o,(),n["zaehl"],.7,3.2,.6)
    ka=b["art"]=="kampf";haus=b["art"]=="haus";sv={"kampf":.75,"haus":.26,"tempel":.42,"weg":.36}[b["art"]]
    if "p" in sp: o.append((b["a"],(.8 if not ka else .35) if b["a"]!="glocken" else .3,zwei(lege(sp["p"][1],b["a"])),1.4))
    fl=("geigen_st","bratschen_st","celli_st") if ka else b["fl"]
    if fl:
        for i,ins in enumerate(fl): o.append((ins,sv*(1 if i else .85),zwei(lege(stimme(sp["s"][1],2-i),ins))))
    bv=.9 if ka else .8 if b["ba"] in("bass","cellopizz","celli_st") else .5
    o.append((b["ba"],bv,zwei(lege(sp["b"][1],b["ba"]))))
    if ka: o.append(("bassb",.45,zwei(lege(ruhig(sp["b"][1],n["zaehl"]),"bassb"))));o.append(("posaune",.3,zwei(lege(ruhig(stimme(sp["s"][1],0).replace("-:","-:"),n["zaehl"]),"posaune"))))
    mv={"glocken":.5,"geigen":.62,"geigen_f":.7,"celli":.75}.get
    v1,v2=mv(b["l1"],.68)*(1.15 if ka else 1),mv(b["l2"],.68)*(1.15 if ka else 1)
    gegen=ruhig(stimme(sp["s"][1],2),n["zaehl"]/2 if n["zaehl"]==4 else n["zaehl"])
    if mal==2:
        o+=[(b["l1"],v1,lege(m1,b["l1"])+" "+ru),(b["l2"],v2,ru+" "+lege(m1 if len(mel)<2 else (m2 if ru not in m2 and not m2.startswith("-:32") else m1),b["l2"]))]
        if len(mel)>1: o.append((b["l2"] if b["l2"] not in("horn_f","posaune_f","trompete") else "geigen",.34,lege(m2,b["l2"] if b["l2"] not in("horn_f","posaune_f","trompete") else "geigen")+" "+ru))
        if not haus: o.append(("geigen" if b["l2"] not in("geigen","geigen_f") else "bratschen",.3,ru+" "+lege(gegen,"geigen" if b["l2"] not in("geigen","geigen_f") else "bratschen")))
    else:
        o.append((b["l1"],v1,lege(m1,b["l1"])))
        if len(mel)>1: o.append((b["l2"],v2*.62,lege(m2,b["l2"])))
    if b.get("glanz"): o.append(("glocken",.2,(ru+" " if mal==2 else "")+lege(ruhig(m1,2 if n["zaehl"]==4 else 3),"glocken")))
    s=[]
    if n["schlag"]:
        P,v=n["schlag"]
        for k,nm,vo,ort in zip("tsh",b["sch"],((1.5 if ka else .8),(.55 if ka else .45),.3),(0,.2,-.4)):
            mu="".join((c.upper() if c.isupper() else "x") if c.lower()==k else "." for c in P).replace(k.upper(),"X")
            if mu.strip("."): s.append((nm,vo*v*1.2,mu,ort))
        s=[(a,v_*(.8 if haus else 1),m,r) for a,v_,m,r in s]
    stueck(z,name,bpm,n["takte"]*mal,o,s,n["zaehl"],b["hall"] if not haus else .28,b["saal"] if not haus else 1.4,LAUT[b["art"]])
def pruefe():      # Melodien gegen die Akkorde: betonte Töne sollen passen
    for k,n in NO.items():
        sp={a:t for a,_,t in n["spuren"]};ak=[];p=0.
        for x,d in toene(sp["s"]): ak.append((p,x));p+=d
        for l in("f","h"):
            if l not in sp or "x" in k: continue
            p=0.;f=[]
            for x,d in toene(sp[l]):
                if x!="-" and p%2==0 and d>=1:
                    a=[y for q,y in ak if q<=p+.01 and y!="-"][-1:] or [ak[0][1]];pc={midi(w)%12 for w in a[0].split("+")};i=midi(x)%12
                    if min((i-c)%12 for c in pc) and any((i-c)%12 in(1,11) for c in pc): f.append((int(p//n["zaehl"])+1,x,a[0]))
                p+=d
            assert abs(p-n["takte"]*n["zaehl"])<.01,(k,l,p)
            if f: print("Reibung",k,l,f[:6])
NACHT=["village","snowtown","lake","glut","oasis","aerion","moontown","harbor","wiese"]
def alle(): return list(BES)+[n+"_n" for n in NACHT]+["duenenmeer","klingel"]
def duenenmeer(z):      # eigene Partitur: Oboe über Bordun, Trommeln
    c="D D Eb D D Gm Eb D Gm Cm Eb D Gm Eb D D  D D Eb D Cm Gm Eb D"
    m=("-:8 -:4 -:2 A4:1 A#4:1 | A4:1.5 G4:0.5 F#4:1 D#4:1 D4:3 F#4:1 G4:1.5 A4:0.5 A#4:1 D5:1 C5:1 A#4:1 A4:2 | A#4:1.5 C5:0.5 D5:2 D#5:1 D5:1 C5:2 A#4:1 A4:1 G4:1 A#4:1 A4:4 | G4:1 A#4:1 D5:2 D#5:1 D5:0.5 C5:0.5 A#4:2 A4:1 G4:0.5 F#4:0.5 D#4:1 F#4:1 D4:4 |")
    b="-:8 D#5:2 C5:1 A#4:1 A4:4 G4:1 C5:1 D#5:1 D5:1 D5:2 A#4:2 C5:1 A#4:1 A4:1 G4:1 F#4:2 D4:2"
    stueck(z,"duenenmeer",96,24,[("celli",.5,"D3+A3:4 "*24),("bassb",.45,grund(c,"r:4",1)),("cellopizz",.6,zupf(c,"0.12.021",.5)),("harfe",.4,zupf(c,"..3.2.3.",.5)),("oboe",.62,m+b),("bratschen",.25,flaeche(c,4,(2,3)))],
      [("conga",.7,"X..x..x.",.3),("quinto",.45,"...x..xx",-.3),("schelle",.3,"..x...x.",-.5),("trommel",.6,"X.......",0)],hall=.4,saal=2.2,leiser=.82)
def klingel(z):      # kurze Fanfaren: erste Belegung aus gen_audio.py mit echten Instrumenten
    for n,bpm,tr in(("j_item",150,[("trompete",.6,"G4:0.5 C5:0.5 E5:0.5 G5:2"),("harfe",.9,"C4:0.5 E4:0.5 G4:0.5 C5+E5+G5:2"),("glocken",.45,"-:1.5 G6:2")]),("j_victory",132,[("trompete",.65,"D5:0.5 D5:0.5 D5:0.5 G5:1.5 F#5:0.5 G5:0.5 A5:3"),("horn_f",.6,"B3:0.5 B3:0.5 B3:0.5 D4:1.5 D4:0.5 E4:0.5 F#4:3"),("geigen_f",.5,"G4+B4:1.5 G4+D5:1.5 A4+C5:1 A4+D5:3"),("celli",.6,"G2:3 C3:1 D3:3")]),
        ("j_over",70,[("celli",.7,"A2+E3:1.5 F2+C3:1.5 E2+B2:2"),("bratschen",.4,"C4+E4:1.5 A3+C4:1.5 G#3+E4:2"),("geige",.6,"E5:1.5 C5:1.5 B4:2")]),("j_secret",170,[("harfe",1.,"B4:0.5 D5:0.5 F#5:0.5 A5:0.5 C#6:0.5 E6:1.5"),("glocken",.4,"-:2 C#7:0.5 E6:1.5")])):
        q=60/bpm;o=np.zeros((SR*8,2));e=0
        for ins,v,t in tr:
            p=0.;r=INS[ins][6]
            for x,d in toene(t):
                if x!="-":
                    for k in x.split("+"): y=ton(ins,midi(k),d*q,v*.1);i=int(p*q*SR);o[i:i+len(y)]+=(y*[np.sqrt((1-r)/2)*1.41,np.sqrt((1+r)/2)*1.41])[:len(o)-i]
                p+=d
            e=max(e,p*q)
        o+=np.stack([fftconvolve(o[:,c],h)[:len(o)] for c,h in enumerate(raum(1.8).T)],1)*2.4;L=int((e+1.1)*SR);o=o[:L];o[-SR:]*=np.linspace(1,0,SR)[:,None]**1.5;o*=.62/np.abs(o).max()
        subprocess.run(["ffmpeg","-y","-v","error","-f","f32le","-ar",str(SR),"-ac","2","-i","-","-c:a","libvorbis","-q:a","4",f"{z}/{n}.ogg"],input=o.astype("<f4").tobytes(),check=True)
def eins(a):
    z,n=a
    try: klingel(z) if n=="klingel" else duenenmeer(z) if n=="duenenmeer" else spiele(z,n)
    except Exception as e: import traceback;print("FEHLER",n,traceback.format_exc()[-500:])
if __name__=="__main__":
    from multiprocessing import Pool
    z=sys.argv[1];os.makedirs(z,exist_ok=True);pruefe()
    with Pool(3,maxtasksperchild=3) as p: p.map(eins,[(z,n) for n in(sys.argv[2:] or alle())],chunksize=1)
