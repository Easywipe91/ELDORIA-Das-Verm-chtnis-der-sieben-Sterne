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
"glocken":("Percussion/Glock",r"_([A-G]#?\d)",1,.5,.001,2.5,.3,0),"marimba":("Percussion/Marimba",r"_([A-G]#?\d)_",1,.9,.001,.8,.25,0),"klavier":("Keys/Upright Piano",r"dyn1_rr1_(\d+)",0,1.,.002,.7,-.1,0)}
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
        k=x[:int(3*SR)];x=x/max(1e-6,np.sqrt((k**2).mean())*(6 if INS[n][7] else 9));o[m]=(x,fein)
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
        x=lade(f"{V}/{SCHLAG[nm]}");e=np.abs(x).max(1);x=x[max(0,np.argmax(e>e.max()*.05)-40):][:int(3*SR)];x=x/np.abs(x).max()*.35*vol;x[-2000:]*=np.linspace(1,0,2000)[:,None];l,r=np.sqrt((1-ort)/2)*1.41,np.sqrt((1+ort)/2)*1.41;n=len(mu)//zaehl if len(mu)%zaehl==0 else 4;lang=len(mu)/n
        k=0
        while k/n<takte*zaehl:
            c=mu[k%len(mu)]
            if c!=".": i=max(0,int((k/n*q+R.normal(0,.005))*SR));o[i:i+len(x)]+=x*[l,r]*(1 if c=="X" else .55)*R.uniform(.85,1.05)
            k+=1
    w=np.stack([fftconvolve(o[:,c],h)[:len(o)] for c,h in enumerate(raum(saal).T)],1);o=o+w*hall*6
    o[:L]+=o[L:2*L];o=filt(o[:L],35,"high") if 0 else o[:L];o=o/np.sqrt((o**2).mean())*.165*leiser;o=np.tanh(o*1.1)/1.1
    p=f"{ziel}/{name}.ogg";subprocess.run(["ffmpeg","-y","-v","error","-f","f32le","-ar",str(SR),"-ac","2","-i","-","-c:a","libvorbis","-q:a","4",p],input=o.astype("<f4").tobytes(),check=True);print(name,round(L/SR,1),"s, Spitze",round(float(np.abs(o).max()),2))
AK={"C":"C3 G3 C4 E4","Dm":"D3 A3 D4 F4","D":"D3 A3 D4 F#4","Em":"E3 B3 E4 G4","E":"E3 B3 E4 G#4","F":"F3 C4 F4 A4","F#m":"F#3 C#4 F#4 A4","G":"G3 D4 G4 B4","Gm":"G3 D4 G4 A#4","A":"A3 E4 A4 C#5","Am":"A3 E4 A4 C5","Bb":"A#3 F4 A#4 D5","Bm":"B3 F#4 B4 D5","Eb":"D#3 A#3 D#4 G4","Cm":"C3 G3 C4 D#4",
"Dsus":"D3 A3 D4 E4","Asus":"A3 E4 A4 D5","Gadd":"G3 D4 A4 B4","Cadd":"C3 G3 D4 E4","Emadd":"E3 B3 F#4 G4","Dadd":"D3 A3 E4 F#4","Bmadd":"B2 F#3 C#4 D4"}
def tief(n,o=1): return re.sub(r"(-?\d)$",lambda g:str(int(g[1])-o),n)
def zupf(cs,mu,l=.5,o=0): return " ".join((tief(AK[c].split()[int(i)],o) if i!="." else "-")+f":{l}" for c in cs.split() for i in mu)
def flaeche(cs,l=4,st=(1,2,3),o=0): return " ".join("+".join(tief(AK[c].split()[i],o) for i in st)+f":{l}" for c in cs.split())
def grund(cs,mu="r:4",o=1): return " ".join(mu.replace("r",tief(AK[c].split()[0],o)).replace("f",tief(AK[c].split()[1],o)) for c in cs.split())
S={}
def neu(f): S[f.__name__]=f;return f
@neu
def stube(z):      # im Haus: Klavier, Klarinette, Celli; die Hainfurt-Melodie als langsamer Walzer
    c="D A Bm G D Em G A Bm F#m G D Em G A A  G D Em Bm G D A A D A Bm G Em A D D"
    m=("F#5:2 E5:1 D5:2 A4:1 B4:2 C#5:1 D5:3 F#5:2 A5:1 G5:2 E5:1 D5:1 B4:1 D5:1 C#5:3 F#5:2 D5:1 C#5:2 A4:1 B4:1 D5:1 G5:1 F#5:3 E5:1 G5:1 B5:1 A5:2 G5:1 E5:3 -:3 ")
    pause="-:48 ";v="B4:2 D5:1 A4:3 G4:2 B4:1 F#4:3 G4:1 B4:1 D5:1 F#5:2 D5:1 E5:3 C#5:3 ";m2="F#5:2 E5:1 D5:2 A4:1 B4:2 C#5:1 D5:3 E5:1 G5:1 F#5:1 E5:2 C#5:1 D5:3 -:3"
    stueck(z,"stube",84,32,[("klavier",.95,zupf(c,"023232")),("celli",.45,flaeche(c,3,(0,1))),("bratschen",.28,flaeche(c,3,(2,))),("klarinette",.62,m+"-:24 "+m2),("geige",.42,pause+v+"-:24"),("klavier",.5,grund(c,"r:3",0))],zaehl=3,hall=.3,saal=1.5,leiser=.85)
@neu
def hainfurt_nacht(z):      # dieselbe Harmonie wie am Tag, als Schlaflied
    c="D Bm G A D Bm G A G A F#m Bm G Em A D"
    m="F#5:3 E5:1 D5:2 A4:2 B4:3 C#5:1 D5:2 -:2 F#5:3 G5:1 A5:2 F#5:2 G5:2 F#5:1 E5:1 C#5:3 -:1 B4:2 D5:2 E5:2 C#5:2 A4:3 C#5:1 D5:4 B4:2 D5:1 G5:1 F#5:2 E5:2 E5:2 C#5:2 D5:3 -:1"
    gl="-:28 A6:1 -:1 E6:1 -:1 -:28 D6:1 A6:1 F#6:2"
    stueck(z,"hainfurt_nacht",66,16,[("harfe",.8,zupf(c,"02313231")),("geigen",.32,flaeche(c,4,(2,3))),("celli",.4,flaeche(c,4,(0,),0)),("floete",.5,m),("glocken",.35,gl)],hall=.6,saal=2.8,leiser=.75)
@neu
def schneewildnis(z):      # weite, stille Winterlandschaft
    c="Em Cadd G D Em Cadd Am D C G Am Em C G D D"
    h="-:8 B3:3 D4:1 A3:4 -:8 E4:2 C4:2 D4:4 -:16 E4:2 G4:2 D4:4 F#4:3 E4:1 D4:4"
    f="B5:3 G5:1 E5:4 -:8 B5:2 D6:2 C6:3 B5:1 E5:4 -:4 G5:2 E5:2 D5:4 C5:2 E5:2 G5:3 F#5:1 E5:4 B5:2 A5:2 A5:4 -:4"
    g="E6:1 -:1 B6:1 -:1 G6:1 -:3 D6:1 -:1 B5:1 -:5 "+"-:16 "+"E6:1 -:1 G6:1 -:1 D6:1 -:3 C6:1 -:1 E6:1 -:1 B5:1 -:3 G6:1 -:1 C6:1 -:1 B5:1 -:3 F#6:1 -:1 A6:1 -:1 D6:1 -:3"
    stueck(z,"schneewildnis",69,16,[("geigen",.5,flaeche(c,4,(2,3),-1)),("bratschen",.4,flaeche(c,4,(1,2))),("celli",.5,flaeche(c,4,(0,))),("harfe",.55,zupf(c,"0.2.3.2.",.5)),("horn",.42,h),("floete",.5,f),("glocken",.4,g)],hall=.8,saal=3.6,leiser=.85)
@neu
def wuestenwind(z):      # Dünen: Oboe über Bordun, Trommeln
    c="D D Eb D D Gm Eb D Gm Cm Eb D Gm Eb D D  D D Eb D Cm Gm Eb D"
    m=("-:8 -:4 -:2 A4:1 A#4:1 | A4:1.5 G4:0.5 F#4:1 D#4:1 D4:3 F#4:1 G4:1.5 A4:0.5 A#4:1 D5:1 C5:1 A#4:1 A4:2 | A#4:1.5 C5:0.5 D5:2 D#5:1 D5:1 C5:2 A#4:1 A4:1 G4:1 A#4:1 A4:4 | G4:1 A#4:1 D5:2 D#5:1 D5:0.5 C5:0.5 A#4:2 A4:1 G4:0.5 F#4:0.5 D#4:1 F#4:1 D4:4 |")
    b="-:8 D#5:2 C5:1 A#4:1 A4:4 G4:1 C5:1 D#5:1 D5:1 D5:2 A#4:2 C5:1 A#4:1 A4:1 G4:1 F#4:2 D4:2"
    stueck(z,"wuestenwind",96,24,[("celli",.5,"D3+A3:4 "*24),("bassb",.45,grund(c,"r:4",1)),("cellopizz",.6,zupf(c,"0.12.021",.5)),("harfe",.4,zupf(c,"..3.2.3.",.5)),("oboe",.62,m+b),("bratschen",.25,flaeche(c,4,(2,3)))],
      [("conga",.7,"X..x..x.",.3),("quinto",.45,"...x..xx",-.3),("schelle",.3,"..x...x.",-.5),("trommel",.6,"X.......",0)],hall=.4,saal=2.2,leiser=.9)
if __name__=="__main__":
    z=sys.argv[1];os.makedirs(z,exist_ok=True)
    for n in sys.argv[2:] or S: S[n](z)
