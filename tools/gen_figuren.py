"""Alle Figuren (22x28), kompakter, mehr Farbstufen, farbige Konturen."""
from pix import *
S=__import__("os").environ.get("ZIEL","assets/sprites/")
D=["......2..22.......","....22332332.2....","..2.23443333222...","..22344333333322..","..23443333333332..",".1234333233323321.",".12332c32cc3c2321.",".1231cccccccc1321.","..12bcweccewcb21..","..a1bcweccewcb1a..","..abbccccccccbba..","...aabccccccbaa...",
"....rRqqRRRRRr....","..667rRRRRRRr665..",".66777666rr666655.",".5667776666665655.",".cc56677666665 bb.".replace(" ","5"),".bb.lLLLggLLLl.ab.","...566776666655...","...556665566655..."]
U=D[:5]+[".1234433333333321.",".1233333333333321.",".1233323333233321.",".1223323323322321.","..12232232232221..","..a112212212211a..","....1121121121....","....rRqRRRRRRr....","..667rRRrRRRr665..",".66777rRRr6666655.",".56677rRqr6665655.",".cc566rRRr66655bb.",".bb.lLLrRrLLLl.ab.","...566776r66655...","...556665566655..."]
R=[".....2..222.......","...2.22333322.....","....22344333322...","..2223443333332...","...2344333333332..","..12343333323332..",".1223333332c2c32..","..12333232cccc2...",".122332abccwec....","..1232babccwecc...","...112aabcccccc...","....11.aabcccb....",
"...rrRRqRRRRr.....",".rRRRrrRRRRr66....","rRRr.5667766666...",".rr..56566776665..",".....565ccb6665...",".....lLLbbaLLgl...","....56677766665...","....55666566655..."]
LF=[["....pppP..Pppp....","....jkkK..kkkK....","...jkkkK..kkkkK..."],["....pppP..Pppp....","....jkkK..kkkK....","...jkkkK.........."],["....pppP..Pppp....","....jkkK..kkkK....","..........kkkkK..."]]
LS=[["......pppPpP......","......kkkKkK......","......jkkkKkK....."],[".....pppP.PpP.....","....kkkK...kkkK...","....kkK....jkkkK.."],["......PpppP.......","......KkkkK.......",".......jkkkK......"]]
def P(hair,cloth,scarf,skin=("a85c48","dc9468","fcc898"),pants=("40385c","645c88"),boot=("4c2c24","804c30","b87848"),eye="201830",belt=("4c2c20","885430")):
    h=lambda x:hexc(x)
    p={str(i+1):h(v) for i,v in enumerate(hair)};p.update({str(i+5):h(v) for i,v in enumerate(cloth)})
    p.update(r=h(scarf[0]),R=h(scarf[1]),q=h(scarf[2]),a=h(skin[0]),b=h(skin[1]),c=h(skin[2]),P=h(pants[0]),p=h(pants[1]),K=h(boot[0]),k=h(boot[1]),j=h(boot[2]),e=h(eye),w=h("fffaf0"),L=h(belt[1]),l=h(belt[0]),g=h("ffdc60"))
    p.update(M=h("ff4848"),n=h("14101f"));return p
# --- Kael: eigenes Blatt, 32x32 je Bild, Arme und Beine mit Gelenken.
# Spalten: 0 Stand, 1-8 Lauf, 9-13 Hieb (Winkel von hinten nach vorn), 14 Schild, 15 Hochhalten, 16 Treffer, 17-20 Rolle, 21 Atmen, 22 Blinzeln
KN=31;SW0,SW1=-1.9,1.45      # Hiebwinkel, gleich in player.gd
import os
# Körperbau: h = Beinlänge zusätzlich, kopf = weggelassene Spalten/Zeilen (vorn, Seite), rumpf = weggelassene Spalten, arm = Abstand der Arme von der Mitte
BAU={"alt":dict(h=2,kv=(),ks=(),kz=(),rv=(4,13),rs=(7,10),arm=5.5,bein=2.5,bw=4),
"A":dict(h=4,kv=(3,14),ks=(4,5),kz=(3,),rv=(4,6,11,13),rs=(6,8,10),arm=5,bein=2,bw=3),
"B":dict(h=6,kv=(3,5,12,14),ks=(3,5,6,8),kz=(3,6),rv=(3,5,6,11,12,14),rs=(5,7,9,11),arm=4.5,bein=1.5,bw=3),
"C":dict(h=8,kv=(2,4,5,12,13,15),ks=(3,4,6,7,9),kz=(2,4,6),rv=(3,5,6,11,12,14),rs=(5,7,9,11),arm=4.5,bein=1.5,bw=3)}[os.environ.get("BAU","A")]      # Jans Wahl: A
HOCH=BAU["h"]                  # Rumpf und Kopf sitzen höher: längere Beine
def limb(c,x0,y0,x1,y1,r,hand,back=False):
    """Schmaler Ärmel mit Hand: r = drei Stofftöne, hand = drei Hauttöne."""
    y0-=HOCH;y1-=HOCH
    n=max(2,int(np.hypot(x1-x0,y1-y0)*2))
    for i in range(n+1):
        t=i/n;x,y=int(round(x0+(x1-x0)*t)),int(round(y0+(y1-y0)*t));q=r
        rect(c,x-1,y-1,2,3,q[0] if back else q[1]);
        if not back: rect(c,x-1,y-1,1,2,q[2])
    x,y=int(round(x1)),int(round(y1));rect(c,x-1,y-1,2,3,hand[0] if back else hand[1]);
    if not back: rect(c,x-1,y-1,2,2,hand[2])
def sleg(c,hx,hy,th,kb,p,dark,gy=30):
    """Bein von der Seite: Oberschenkel, Knie, Stiefel."""
    k=.62 if dark else 1;f=lambda q:(np.array(q)*[k,k,k,1]).astype(np.uint8)
    hy+=2-HOCH;q=(HOCH-2)*.5
    kx,ky=hx+(3+q)*np.sin(th),hy+(2.6+q)*np.cos(th);fx,fy=kx+(3+q)*np.sin(th-kb),ky+(3+q)*np.cos(th-kb);fy=min(fy,gy-1)
    for a0,b0,a1,b1 in((hx,hy,kx,ky),(kx,ky,fx,fy)):
        for i in range(13):
            t=i/12;x,y=int(round(a0+(a1-a0)*t)),int(round(b0+(b1-b0)*t));rect(c,x-1,y-1,3,2,f(p["p"]));rect(c,x-1,y-1,1,2,f(p["P"]))
    x,y=int(round(fx)),int(round(fy));lift=kb>1.0
    rect(c,x-1,y-2,3,3,f(p["k"]));rect(c,x-1,y-2,1,3,f(p["j"]))
    if lift: rect(c,x-2,y-1,2,3,f(p["K"]))
    else: rect(c,x-1,y,4,2,f(p["k"]));rect(c,x-1,y+1,4,1,f(p["K"]));rect(c,x+1,y,1,1,f(p["j"]))
LK=[]
def kael(name,p,d=None,u=None,sd=None):
    out=[];CL=[p["5"],p["6"],p["7"]];HD_=[p["a"],p["b"],p["c"]]
    for ri,(T,ov) in enumerate(((D,d),(U,u),(R,sd))):
        rows=list(T)
        for y,r in (ov or {}).items(): rows[y]="".join(c if o=="_" else o for o,c in zip(r,rows[y]))
        if ri==2: rows[16]=rows[16].replace("ccb","666");rows[17]=rows[17].replace("bba","LLL")
        full=asc(rows,p,18);head=full[:12].copy();tors=full[12:20].copy()
        if ri<2: # Arme aus der Vorlage lösen
            tors[2:7,0:3]=0;tors[2:7,15:18]=0;tors[1:3,0:1]=0;tors[1:3,17:18]=0
        # langes Haar über den Schultern liegt vor den Armen
        lock=None
        if ri<2 and ov:
            lock=np.zeros_like(tors)
            for y,q in ov.items():
                if y>=12:
                    for x,ch in enumerate(q):
                        if ch in "1234" and (x<5 or x>12 or ri==1): lock[y-12,x]=p[ch]
            if not lock[...,3].any(): lock=None
        scarf=None
        if ri==2: scarf=np.zeros_like(tors);m=np.zeros((8,18),bool);m[0:4,0:5]=True;scarf[m]=tors[m];tors[m]=0
        # schlanker Rumpf: zwei Spalten weniger, Mitte bleibt
        def schmal(a,weg): b=np.delete(a,weg,1);k=len(weg);return np.concatenate([new(k//2,a.shape[0]),b,new(k-k//2,a.shape[0])],1)
        tors=schmal(tors,BAU["rv"] if ri<2 else BAU["rs"])
        head=schmal(head,BAU["kv"] if ri<2 else BAU["ks"]);kz=len(BAU["kz"]);head=np.concatenate([new(18,kz),np.delete(head,BAU["kz"],0)],0)
        if lock is not None: lock=schmal(lock,BAU["kv"] or (8,9))
        def body(c,bx=0,by=0,hx=0,hy=0,tail=0,blink=False,hd=None):
            by-=HOCH
            h=(hd if hd is not None else head).copy()
            if scarf is not None:
                for y in range(4):
                    for x in range(5):
                        if scarf[y,x,3]: yy=20+by+y+int(round(np.sin(tail+(4-x)*.9)*(4-x)*.42));c[yy,7+bx+x-0]=scarf[y,x]
            paste(c,tors,7+bx,20+by)
            if blink and ri!=1:
                for y in range(12):
                    for x in range(18):
                        if tuple(h[y,x][:3]) in(tuple(p["e"][:3]),tuple(p["w"][:3])): h[y,x]=p["c"] if y<9 else p["a"]
            paste(c,h,7+bx+hx,8+by+hy)
            if lock is not None: LK.append((lock,7+bx,20+by))
        def legs_f(c,l,r,sp=0,bx=0): # vorn/hinten: Fuß heben (l, r) und spreizen
            for x0,lift,sg in((16-BAU["bein"]-1.5,l,-1),(16+BAU["bein"]-BAU["bw"]+2.5,r,1)):      # gerade unter der Hüfte, Spitzen nach vorn
                x=int(x0+sg*sp+bx);h=int(round(lift));w=BAU["bw"];y0=27-HOCH;L=28-y0-h+1
                rect(c,x,y0,w,L,p["p"]);rect(c,x+(w-1 if sg>0 else 0),y0,1,L,p["P"])
                y=28-h;rect(c,x,y,w,3,p["k"]);rect(c,x,y,1,2,p["j"]);rect(c,x,y+2,w,1,p["K"])
                if h==0 and ri==0: rect(c,x+1,y+1,2,1,p["j"])
        def arms_f(c,l,r,bx=0,by=0,only=None,lage=None):
            """l, r = Schwung -1..1 (vor). Zum Betrachter hin wird der Arm länger und liegt vor dem Körper (lage 1),
            von ihm weg wird er kürzer, dunkler und verschwindet dahinter (lage -1). Kein Arm kreuzt die Brust."""
            for x0,sw,sg in((int(16.5-BAU["arm"]),l,-1),(int(16.5+BAU["arm"]),r,1)):
                if only and sg!=only: continue
                nah=sw if ri==0 else -sw;weg=nah<-.3
                if lage and (lage<0)!=weg: continue
                if weg: limb(c,x0-sg*.6+bx,21.4+by,x0+sg*.2+bx,26.2+nah*2.6+by,CL,HD_,True)
                else: limb(c,x0+bx,21.4+by,x0+sg*(.7-max(0,nah)*1.2)+bx,26.2+max(0,nah)*.9+by,CL,HD_)
        fr=[]
        for f in range(KN):
            c=new(32,32);LK.clear()
            if f in(0,21,22): # Stand, Atmen, Blinzeln
                b=int(f==21)
                if ri<2: legs_f(c,0,0);arms_f(c,0,0,0,b);body(c,0,b,0,0,blink=f==22)
                else: sleg(c,15.4,25,-.1,0,p,True);sleg(c,16.6,25,.08,0,p,False);body(c,0,b,tail=b*.8,blink=f==22);limb(c,16,22+b,15.8,26.4+b,CL,HD_)
            elif f<9:
                ph=(f-1)/8*2*np.pi
                if ri<2:
                    a=np.sin(ph);by=-int(abs(np.cos(ph))>.6);bx=0
                    legs_f(c,max(0,a)*3,max(0,-a)*3,0,0)
                    arms_f(c,-a,a,bx,by,lage=-1);body(c,bx,by);arms_f(c,-a,a,bx,by,lage=1)
                else:
                    by=[0,0,-1,-1,0,0,-1,-1][f-1]
                    leg=lambda q:(.72*np.cos(q)+.08,.15+1.35*max(0,-np.sin(q)) if np.sin(q)<0 else .1)
                    arm=lambda q:(16+3.8*np.cos(q),25.8+by-1.3*abs(np.cos(q)))
                    limb(c,17,22+by,*arm(ph),CL,HD_,True)
                    th,kb=leg(ph+np.pi);sleg(c,16,25+by*.5,th,kb,p,True)
                    th,kb=leg(ph);sleg(c,16,25+by*.5,th,kb,p,False)
                    body(c,0,by,1,0,tail=ph*1);limb(c,16,22+by,*arm(ph+np.pi),CL,HD_)
            elif f<14: # Hieb
                k=(f-9)/4;a={0:np.pi/2,1:-np.pi/2,2:0}[ri]+SW0+(SW1-SW0)*k
                lx=int(round(np.interp(k,[0,.5,1],[-1,1,1])));hx,hy=16+np.cos(a)*8.4,22+np.sin(a)*6.6
                if ri<2:
                    dy=(0,1,1,1,0)[f-9]*(1 if ri==0 else -1);tw=int(round(np.interp(k,[0,1],[1,-1])))
                    legs_f(c,0,0,1,0);far=np.sin(a)<-.15 # Arm hinter dem Körper
                    if far: limb(c,20 if np.cos(a)>0 else 12,21+dy,hx,hy,CL,HD_)
                    if ri==1: arms_f(c,0,0,tw,dy,-1)
                    body(c,tw,dy,0,0)
                    if ri==0: arms_f(c,0,0,tw,dy,1 if np.cos(a)<0 else -1)
                    if not far: limb(c,20 if np.cos(a)>0 else 12,22+dy,hx,hy,CL,HD_)
                else:
                    sleg(c,15,25.4,-.6,.1,p,True);sleg(c,17,25.4,.6,.3,p,False)
                    if np.sin(a)<-.6: limb(c,16,21,hx,hy,CL,HD_)
                    body(c,lx,0,1 if k>.2 else 0,0,tail=2-k*2.4)
                    if not np.sin(a)<-.6: limb(c,16+lx,22,hx,hy,CL,HD_)
            elif f==14: # Schild vorn: breiter Stand, Arme vor dem Körper
                if ri==0: legs_f(c,0,0,1);body(c,0,1);limb(c,11,22,14,24,CL,HD_);limb(c,22,22,19,24,CL,HD_)
                elif ri==1: legs_f(c,0,0,1);limb(c,11,22,12,20,CL,HD_);limb(c,22,22,21,20,CL,HD_);body(c,0,1)
                else: sleg(c,15,25.4,-.5,.1,p,True);sleg(c,17,25.4,.5,.3,p,False);body(c,1,1);limb(c,16,23,22,23,CL,HD_)
            elif f==15:
                if ri<2: legs_f(c,0,0)
                else: sleg(c,15.4,25,-.1,0,p,True);sleg(c,16.6,25,.08,0,p,False)
                limb(c,11,22,8,13,CL,HD_);limb(c,22,22,25,13,CL,HD_);body(c)
            elif f==16:
                if ri<2: legs_f(c,2,0,1);body(c,0,-1,0,1);limb(c,11,21,7,18,CL,HD_);limb(c,22,21,26,18,CL,HD_)
                else: sleg(c,15,25,-.4,.8,p,True);sleg(c,17,25,.7,0,p,False);limb(c,16,21,22,18,CL,HD_);body(c,-2,-1,-1,0,tail=3)
            elif f>22: # Gehen mit erhobenem Schild oder beim Schieben: Beine laufen, Arme bleiben vorn
                ph=(f-23)/8*2*np.pi;a=np.sin(ph);dy=1-int(abs(np.cos(ph))>.6)
                if ri==0: legs_f(c,max(0,a)*3,max(0,-a)*3,1);body(c,0,dy);limb(c,11,21+dy,14,23+dy,CL,HD_);limb(c,22,21+dy,19,23+dy,CL,HD_)
                elif ri==1: legs_f(c,max(0,a)*3,max(0,-a)*3,1);limb(c,11,21+dy,12,19+dy,CL,HD_);limb(c,22,21+dy,21,19+dy,CL,HD_);body(c,0,dy)
                else:
                    dy=[1,1,0,0,1,1,0,0][f-23];leg=lambda q:(.62*np.cos(q)+.08,.15+1.2*max(0,-np.sin(q)) if np.sin(q)<0 else .1)
                    th,kb=leg(ph+np.pi);sleg(c,16,25.2+dy*.4,th,kb,p,True);th,kb=leg(ph);sleg(c,16,25.2+dy*.4,th,kb,p,False)
                    body(c,1,dy,tail=ph);limb(c,16,22+dy,22,22+dy,CL,HD_)
            else: # Rolle: zusammengekauert, dreht sich
                q=(f-17);b=new(18,18);pr=(full if ri==2 else asc([(D,U,U,D)[q][y] for y in range(20)],p,18))
                b[1:13]=pr[:12]
                cy,cx=np.mgrid[0:18,0:18];ring=((cx-8.5)/8)**2+((cy-10)/7.2)**2<=1
                for y in range(11,18):
                    for x in range(18):
                        if ring[y,x] and b[y,x,3]==0: b[y,x]=CL[2 if x<6 else 1 if x<12 else 0] if y<15 else p["k"]
                if ri==2: b=np.rot90(b,-q)
                elif q in(1,3): b=b[::-1]
                paste(c,b,7,13)
            for q in LK: paste(c,*q)
            fr.append(outline(c))
        out.append(np.concatenate(fr,1))
    save(np.concatenate(out,0),S+name+".png")
KH=("1c1c40","343868","5460a0","98acdc");KS=("801c34","d03444","ff7c68")
CLOTH={"":("1c3c74","2c68ac","5ca4dc"),"leather":("4c2814","885028","c48c50"),"frostcoat":("3c6c98","78b4d8","c0ecfc"),"firerobe":("701c10","c0401c","f88c38"),"skyplate":("50587c","98a4c4","e8f0ff"),"ranger":("1c4028","347848","78b868"),"star_armor":("283070","5468c8","b0c8ff"),"shadow_armor":("1c1430","3c2c5c","74589c"),"star_robe":("b8b4d8","e8e8fc","ffffff")}
# 7/8 = Zierfarbe der Rüstung: Schulterstücke, Fellkragen, Goldsaum
def trim(p,a,b): q=dict(p);q["7"]=p["7"];q["y"]=hexc(a);q["z"]=hexc(b);return q
AR={"":((None,None,None),None),
"leather":(({13:"_yyz__________zyy_",14:"yzzy__________yzzy",18:"___y_y_y__y_y_y___"},{13:"_yyz__________zyy_",14:"yzzy__________yzzy"},{14:"_______zzy________",15:"_______yyy________"}),("34180c","a87040")),
"frostcoat":(({12:"___yzzzzzzzzzzy___",13:"__yz__________zy__",19:"___zyzyzzyzyzz____"},{12:"___yzzzzzzzzzzy___",19:"___zyzyzzyzyzz____"},{12:"___zzzzzzzzzz_____",19:"____zyzyzzyzy_____"}),("c8d8e8","ffffff")),
"firerobe":(({14:"_y______zz______y_",18:"___y___zyyz___y___",19:"___zyzyzyyzyzyz___"},{19:"___zyzyzyzyzyzy___"},{18:"____y___zy___y____",19:"____zyzyzyzyzyz___"}),("e8a830","fff090")),
"skyplate":(({13:"_zzy__________yzz_",14:"zyyz__yzzzzy__zyyz",15:"______zyyyyz______",16:"_______zyyz_______"},{13:"_zzy__________yzz_",14:"zyyz__yzzzzy__zyyz",15:"______zyyyyz______"},{14:"_____yzzy_zyy_____",15:"______zyyy________"}),("a87c28","ffe070")),
"ranger":(({13:"_yyz__________zyy_",18:"___y_y_y__y_y_y___",19:"____y_y_yy_y_y____"},{13:"_yyz__________zyy_",19:"____y_y_yy_y_y____"},{14:"_______zzy________",19:"_____y_y_y_y______"}),("5c3418","d8b060")),
"star_armor":(({13:"_zzy__________yzz_",14:"zyyz____zz____zyyz",15:"_______zyyz_______",16:"________zz________",19:"___y_y_y__y_y_y___"},{13:"_zzy__________yzz_",14:"zyyz____zz____zyyz",15:"_______zyyz_______"},{14:"_____yzzy_zz______",19:"_____y_y_y_y______"}),("d09828","fff0a0")),
"shadow_armor":(({13:"_zy____________yz_",14:"zyy____________yyz",16:"_______zzzz_______",19:"___z__z__z__z_z___"},{13:"_zy____________yz_",14:"zyy____________yyz",19:"___z__z__z__z_z___"},{14:"_____yyz__________",16:"________zz________"}),("802858","ff70c0")),
"star_robe":(({12:"___zyzyzzyzyzz____",14:"_y______zz______y_",16:"_______zyyz_______",19:"___zyzyzyyzyzyz___"},{12:"___zyzyzzyzyzz____",15:"________zz________",19:"___zyzyzyzyzyzy___"},{14:"_________z________",19:"____zyzyzyzyzyz___"}),("4868d0","ffd860"))}
CAPE=({},{12:"_____zyyyyyyz_____",13:"____zyyyyyyyyz____",14:"____zyyyyyyyyz____",15:"___zyyyyyyyyyyz___",16:"___zyyyyyyyyyyz___",17:"___zyyyyyyyyyyz___",18:"__zyyyyyyyyyyyyz__",19:"__zyyzyyyyyyzyyz__"},{13:"_zyyy_____________",14:"zyyyy_____________",15:"zyyyyy____________",16:"zyyyyy____________",17:"zyyyyy____________",18:"zyyyyyy___________",19:"zyzyyzy___________"})
def merge(a,b):
    a=dict(a or {})
    for y,r in (b or {}).items(): a[y]="".join(q if q!="_" else o for o,q in zip(a.get(y,"_"*18),r))
    return a
for an,(ov,tr) in AR.items():
    for tide in(0,1):
        for cape in(0,1):
            p=P(KH,CLOTH[an],KS,boot=("185860","2c9ca0","90ecdc") if tide else ("4c2c24","804c30","b87848"))
            if tr: p["y"],p["z"]=hexc(tr[0]),hexc(tr[1])
            o=[dict(v or {}) for v in ov]
            if cape:
                c1,c2=hexc("50b098"),hexc("b0f0d8")
                # Umhang nutzt eigene Zeichen, damit er die Zierfarbe nicht überschreibt
                p["Y"],p["Z"]=c1,c2;cp=[{y:r.replace("y","Y").replace("z","Z") for y,r in q.items()} for q in CAPE]
                o=[merge(q,c) for q,c in zip(o,cp)]
            kael("kael"+("_"+an if an else "")+("_tide" if tide else "")+("_cape" if cape else ""),p,*o)
# getragener Schild: vorn am Arm, hinten auf dem Rücken, seitlich am Arm
W=[]
for r,e in((("5c3418","946034","cc9c60"),"e0c890"),(("505c74","8494ac","d0dce8"),"f0c850"),(("6878b8","a8c8f0","ffffff"),"e8b0f8"),(("3c5878","7098c0","d0e8fc"),"f4f8ff"),(("283070","5468c8","b0c8ff"),"ffe070")):
    r=ramp(*r);e=hexc(e);fr=[]
    def kite(c,x,y,w,h,back=False): # Drachenschild
        for j in range(h):
            q=w/2 if j<h*.5 else max(1,w/2*(1-((j-h*.5)/(h*.52))**1.6))
            x0,x1=int(round(x+w/2-q)),int(round(x+w/2+q))
            for i in range(x0,x1): c[y+j,i]=r[2 if i<x0+2 and j<h*.6 else 0 if i>=x1-1 or j>h*.8 else 1]
        rect(c,x+1,y+1,w-2,1,e)
        for j in range(1,h-2): c[y+j,x+w//2]=e
        if w>6: rect(c,x+2,y+int(h*.42),w-4,1,e)
    for k in range(6):
        c=new(32,32)
        if k==0: kite(c,16,11,8,11)       # Rücken, von vorn: lugt über die Schulter
        if k==1: kite(c,11,14,10,11)       # Rücken, von hinten: ganz zu sehen
        if k==2: kite(c,9,14,5,11)         # Rücken, von der Seite
        if k==3: kite(c,10,16,12,12)        # erhoben, nach vorn
        if k==4: kite(c,11,9,11,12)        # erhoben, nach hinten
        if k==5: kite(c,20,14,6,13)        # erhoben, zur Seite
        fr.append(outline(c))
    W.append(np.concatenate(fr,1))
save(np.concatenate(W,0),S+"worn.png")
def fig(name,p,d=None,u=None,s=None): kael(name,p,d,u,s)
BD={9:"___b__________b___",10:"__233cc22cc332____"[:18],11:"___2333443332_____",12:"____23344332______",13:"_____233332_______",14:"_______22_________"}
BS={9:"________3cc_______",10:"_______23322______",11:"_______234432_____",12:"_______23432______",13:"________232_______"}
fig("rurik",P(("605c70","9490a4","c8c8d4","f8f8fc"),("384454","607488","98b0bc"),("2c5434","50904c","90c470")),BD,None,BS)
fig("brom",P(("140f1c","302838","504458","807088"),("5c2820","984430","d07850"),("3c3c4c","70748c","a8b0c4"),skin=("7c4030","b4704c","e0a070")),BD,None,BS)
LD={8:"122_____________21",9:"1232__________2321",10:"1232__________2321",11:"12332________23321",12:"12332________23321",13:"12332________23321",14:"_1232________2321_",15:"__12__________21__"}
LU={10:"_1223322332233221_",11:"_1233323332333321_",12:"_1233333333333321_",13:"_1223332333233221_",14:"__12333233323321__",15:"___122332332221___",16:"____1122122211____"}
LS_={8:"1223322___________",9:"12333322__________",10:"12333322__________",11:"12333222__________",12:"1233322___________",13:"1233322___________",14:"_12332____________",15:"__122_____________"}
fig("lina",P(("701828","b03038","e8584c","ffac80"),("8c3c6c","cc6498","f8a4c4"),("c8ac78","f4e0b0","fffcec"),eye="3c2048"),LD,LU,LS_)
fig("oskar",P(("3c3024","685438","a08858","d8c890"),("345058","5c8c94","98c8c8"),("886028","c89848","f4d080")))
fig("fynn",P(("883410","d06420","f89840","ffd488"),("2c5030","488c48","88c868"),("a87820","e4b848","fff090"),pants=("5c4030","8c6844")))
fig("archer",P(("20381f","3c6034","689050","a4c478"),("4c3420","805c38","b08c58"),("20381f","3c6034","689050"),skin=("181020","181020","181020"),eye="ffd040"),{8:"..12nneenneenn21..",9:"..12nneenneenn21.."})
HD={0:".......RR.........",1:"......RRRq........",2:"....33RRq3333.....",3:"..23344R33333322..",4:"..23443333333332..",5:".1234433333333321.",6:".1222222222222221.",7:".1nnnnnnnnnnnnnn1.",8:".12nnMMnnnnMMnn21.",9:"..12nnnn33nnnn21..",10:"..12333n33n33321..",11:"...122333333221..."}
HU={0:".......RR.........",1:"......RRRq........",2:"....33RRq3333.....",3:"..2334RR33333322..",4:"..2344RR33333332..",5:".12344RR33333321.",6:".12333RR33333321.",7:".12333333333332 1.".replace(" ","2"),8:".1222222222222221.",9:"..12333333333321..",10:"..12333333333321..",11:"...122222222221..."}
HU={k:(v+"."*18)[:18] for k,v in HU.items()}
HS={0:"....RRR...........",1:"...RRRqq3.........",2:"...R22344333322...",3:"..2.2344333333 2..".replace(" ","3"),4:"...2344333333332..",5:"..12343333333332..",6:"..12222222222222..",7:"..12333nnnnnnnn1..",8:"..1233nnnnMMnn1...",9:"..12333nnnnn31....",10:"...12333n33n31....",11:"....12223332 1....".replace(" ","2")}
fig("guard",P(("303448","585f7c","8c98b4","dce8f4"),("40344c","6c5878","a08cac"),("701c30","b83444","f07060"),skin=("404860","707c98","a8b4cc"),pants=("383c50","606880"),boot=("303448","585f7c","98a4bc")),HD,HU,HS)
SD={5:".1234444333333321.",6:".1233333333333321.",7:".12nnn3333nnn3321.",8:".12nMn3333nMn3321.",9:"..1nnn3nn3nnn321..",10:"...12333333321....",11:"....1n3n3n3n1.....",12:"......1331........",13:"..33.333333333.33.",14:".33.13n3333n31.33.",15:".3...13n33n31...3.",16:".33..1333331...33.",17:".22...11331....22.",18:".....1333331......",19:".....1.133.1......"}
for y in range(5): SD[y]=["....22222222......","...2334433332.....","..233443333332....".replace("....","..",1)+"","..23443333333332..",".1234433333333321."][y].ljust(18,".")[:18]
SS=dict(SD);SS.update({7:".1233333333nnn31..",8:".1233333333nMn31..",9:"..123333333nnn1...",10:"...1223333333n1...",11:"......12n3n3n1....",13:"......333333......",14:".....13n33n33.....",15:".....133nn33333...",16:"......1333331.....",17:".......1331.......",18:"......133331......",19:"......1.33.1......"})
SU=dict(SD);SU.update({7:".1233333333333321.",8:".1233333333333321.",9:"..12233333333221..",11:".....12222221....."})
fig("skeleton",P(skin=("8c7c70","bcb09c","ece4cc"),hair=("8c7c70","bcb09c","ece4cc","ffffff"),cloth=("8c7c70","bcb09c","ece4cc"),scarf=("8c7c70","bcb09c","ece4cc"),pants=("8c7c70","d8ccb4"),boot=("8c7c70","d8ccb4","fffcec")),SD,SU,SS)
AP={14:"____ggwwwwww_____".ljust(18,"_"),15:"_____wwwwwwww_____",16:"_____wwwwwwww_____",18:"____wwwwwwwwww____",19:"____wwwwwwwwww____"}
AP[14]="______wwwwww______"
fig("torben",P(("54280c","8c5020","c07c38","f0b468"),("70440c","b07c24","e4b84c"),("4c2468","804ca4","b484d4")),AP)
fig("greta",P(("746c88","a89cb8","d8d0e0","ffffff"),("50285c","885498","c088cc"),("285c54","4c9484","90d0b8"),eye="302040"),LD,LU,LS_)
fig("elira",P(("a87c30","dcb450","f8e08c","fffce0"),("8c94c0","c8d0ec","ffffff"),("3c64a8","6ca4e8","b8e0ff"),pants=("8c94c0","c8d0ec"),boot=("80602c","c09848","f0d890"),eye="2858a0"),LD,LU,LS_)
MD={5:".1234444433333321.",6:".1233nnnnnnnn3321.",7:".123nnnnnnnnnn321.",8:".123nnMMnnMMnn321.",9:"..12nnMMnnMMnn21..",10:"..123nnnnnnnn321..",11:"...122222222221..."}
MU={y:".1233333333333321." for y in(5,6,7,8)};MU.update({9:"..12333333333321..",10:"..12222333322221..",11:"...112222222211..."})
MS={6:".12333333nnnnn3...",7:"..1233333nnnnnn...",8:"..123333nnnnMMn...",9:"..123333nnnnMMn...",10:"...12333nnnnnn....",11:"....112222222....."}
def mage(n,h,c,s,e):
    p=P(h,c,s,skin=("4c4070","786ca0","a8a0c8"),pants=(c[0],c[1]),boot=(c[0],c[1],c[2]));p["M"]=hexc(e);fig(n,p,MD,MU,MS)
mage("mage",("28104c","5028a0","8450d8","c49cff"),("28104c","5830a4","9464dc"),("987020","e0b840","fff098"),"60f8ff")
# --- Kapitel 2 und 3
fig("hilda",P(("7c6040","b89868","e4cc98","fff4d0"),("5c2c30","984848","d47c70"),("a8a0b0","d8d4e0","ffffff")),AP|{8:"122_____________21",9:"1232__________2321",10:"_232__________232_"},LU,LS_)
fig("nils",P(("40281c","74482c","a87048","dca878"),("2c4458","4c7494","88b0cc"),("883028","c05040","f08c70")))
fig("edda",P(("585470","8c88a8","c4c0d8","f4f0ff"),("38305c","5c5090","948cc8"),("506880","84a0b8","c0d8e8")),LD,LU,LS_)
fig("borin",P(("5c2410","984018","d07030","f8b068"),("34343c","585864","8c8c9c"),("5c3c24","8c6038","c09868"),skin=("8c4c38","c4845c","ecb488")),BD,None,BS)
fig("sella",P(("241c2c","443850","74647c","b0a0b4"),("2c5c60","4c9494","8cd0c4"),("d0c8d8","f0ecf8","ffffff")),LD,LU,LS_)
fig("timo",P(("8c5c1c","d09c34","f8d060","fff4b0"),("7c2c2c","b84c40","f08868"),("2c4c74","4c7cb0","8cbce4")))
fig("eldrin",P(("9490a8","c8c4d8","ecebf6","ffffff"),("28285c","444494","8484d4"),("806020","c8a040","f4dc80"),pants=("28285c","444494"),boot=("28285c","444494","8484d4")),BD,None,BS)
fig("liora",P(("1c1428","382c4c","64547c","a090b8"),("3c1c3c","70386c","ac68a0"),("20242c","40485c","707c90"),pants=("20202c","383c50"),eye="308858"),LD,LU,LS_)
fig("seren",P(("185058","2c8c90","5cc4bc","b4f0dc"),("b0a890","e0d8bc","fffcec"),("204c80","3c80b8","80c0e4"),skin=("7c4c3c","b87c58","e0ac80")),LD,LU,LS_)
fig("nym",P(("14384c","20687c","409cac","90dce0"),("5c4c28","90783c","c8b064"),("903850","d06478","f8a8a8"),skin=("7c4c3c","b87c58","e0ac80")))
fig("orlan",P(("606468","94a0a4","ccd4d4","f8fcfc"),("284460","40709c","7ca8cc"),("9c7828","d8b44c","f8e490"),skin=("7c4c3c","b87c58","e0ac80")),BD,None,BS)
fig("taria",P(("6c2c14","a85024","e08444","ffc88c"),("28685c","40a088","84dcb8"),("e0c8a0","fcf0d0","ffffff")),LD,LU,LS_)
fig("raider",P(("182838","2c4860","4c7894","88b4c8"),("48505c","7c8894","b8c4cc"),("582838","8c4050","c87880"),eye="c03030"),{9:"..rRRRRRRRRRRRRr..",10:"..rRRRRRRRRRRRRr..",11:"...rRRRRRRRRRRr..."},None,{8:"_______RRRRRR_____",9:"______RRRRRRR_____",10:"_____rRRRRRRR_____"})
mage("frostmage",("285878","4c94b8","84ccdc","e0ffff"),("345c80","5c94b8","a0d8e8"),("a0b8d0","d8ecf8","ffffff"),"fff080")
fig("clockman",P(("5c3c14","9c6c20","d8a838","fff0a0"),("503414","88601c","c89834"),("28586c","409cb0","90e4e8"),skin=("5c3c14","9c6c20","d8a838"),pants=("5c4018","8c6824"),boot=("503414","88601c","c89834"))|{"M":hexc("60f0ff")},HD,HU,HS)
# --- Kapitel 4 bis 6
DARK=("6c3c30","a86848","dc9c70")
fig("varek",P(("2c1810","543020","885038","c08858"),("5c2418","984028","d47848"),("38343c","64606c","9c98a8"),skin=DARK),BD,None,BS)
fig("asha",P(("3c1010","7c1c18","c43c24","ff8c50"),("38303c","64586c","9c90a8"),("a85c18","e09830","ffd878"),skin=DARK),LD,LU,LS_)
fig("korb",P(("141014","2c2830","4c4854","78747f"),("70441c","a87030","dca858"),("602018","a03828","e07050"),skin=DARK))
fig("pyra",P(("a84c10","e88c20","ffc850","fff4a8"),("781c30","b83848","f07878"),("38343c","64606c","9c98a8"),skin=("a85c48","dc9468","fcc898")),LD,LU,LS_)
SK=("7c4c30","b87c50","e8b080")
fig("rashid",P(("d0c4a8","f0e8d0","fffcf0","ffffff"),("3c4c80","5c74b0","94acdc"),("a87c28","e0b840","fff090"),skin=SK),BD,None,BS)
fig("samira",P(("20141c","3c2834","644858","947888"),("7c2c60","b84c8c","e88cc0"),("a87c28","e0b840","fff090"),skin=SK),LD,LU,LS_)
fig("jafar",P(("5c1c1c","942c28","d05040","f89070"),("204c44","348070","68bca0"),("d0c4a8","f0e8d0","ffffff"),skin=SK),BD,None,BS)
fig("malik",P(("18141c","302834","50465a","807888"),("885c20","c08c38","f0c870"),("802828","c04838","f08868"),skin=SK))
fig("zahra",P(("382010","6c4020","a87040","d8a878"),("28608c","4090c0","88c8e8"),("e8dcc0","fcf4e0","ffffff"),skin=SK),LD,LU,LS_)
fig("keno",P(("2c1c14","54382c","886050","b89080"),("a84c28","dc7840","ffb880"),("24645c","3c9c8c","80d8c0"),skin=SK))
fig("aeris",P(("7c9cc0","b0d0e8","dcf0fc","ffffff"),("4c78a8","80b0d8","c0e0f8"),("b89038","f0d060","fff8b0"),eye="3878b0"),LD,LU,LS_)
fig("cirrus",P(("a0a8b8","d0d8e4","f0f4fc","ffffff"),("505c94","7c8cc8","b8c4f0"),("d8dcf0","f4f8ff","ffffff"),eye="3878b0"),BD,None,BS)
fig("talia",P(("5c4888","8c70bc","c0a4e4","ecdcff"),("a8a4c8","d8d4f0","ffffff"),("3c8c88","68c4b8","b0f4e4"),eye="6040a0"),LD,LU,LS_)
fig("boreas",P(("485870","7088a8","a8c0d8","dcecf8"),("2c4468","486c9c","80a8d0"),("906828","c8a040","f4d880"),eye="3878b0"))
fig("mummy",P(("8c8060","bcb088","e4dcb8","fffcec"),("8c8060","bcb088","e4dcb8"),("8c8060","bcb088","e4dcb8"),skin=("4c4430","786c4c","a09470"),pants=("8c8060","bcb088"),boot=("8c8060","bcb088","e4dcb8"),eye="ff6030"))
fig("bandit",P(("7c5020","b08038","dcb060","f8e0a0"),("6c3420","a05838","d08c60"),("7c2030","b83c48","e87878"),skin=SK),{9:"..rRRRRRRRRRRRRr..",10:"..rRRRRRRRRRRRRr..",11:"...rRRRRRRRRRRr..."},None,{8:"_______RRRRRR_____",9:"______RRRRRRR_____",10:"_____rRRRRRRR_____"})
mage("firemage",("5c1410","a42c18","e8602c","ffb060"),("5c1410","a42c18","e8602c"),("a87c28","f0c040","fff4a0"),"ffff80")
mage("windmage",("2c5c58","489490","84d0c4","d0fff4"),("2c5c58","489490","84d0c4"),("c0c8e0","ecf0ff","ffffff"),"ffffff")
fig("skyguard",P(("787038","c0b050","f0e490","ffffe0"),("48587c","7088b8","a8c4e8"),("3c7c78","60b8ac","a8f0dc"),skin=("787038","c0b050","f0e490"),pants=("48587c","7088b8"),boot=("787038","c0b050","f0e490"))|{"M":hexc("70f0ff")},HD,HU,HS)
# --- Kapitel 7 und Finale
fig("selene",P(("6c6c9c","a4a8d4","dce0f8","ffffff"),("2c2c5c","4c4c94","8488d0"),("8c94c0","ccd4f0","ffffff"),eye="6048b0"),LD,LU,LS_)
fig("orwin",P(("4c5840","84946c","bccca0","f0f8dc"),("38402c","5c6c44","8ca468"),("5c3c24","8c6440","c09c6c")),BD,None,BS)
fig("nara",P(("2c4c30","4c8050","80bc78","c4f0b0"),("5c3c64","94609c","cc98d0"),("a87c38","e0bc60","fff0a8"),eye="285838"),LD,LU,LS_)
fig("vey",P(("241c34","403054","6c5488","a48cc0"),("2c2438","4c4060","7c6c94"),("3c5c40","60905c","98cc88"),eye="b04860"))
fig("elun",P(("8c7050","c0a07c","ecd4b0","fff8e8"),("385064","5c8098","94bcd0"),("8c3c30","c86450","f8a088")),AP,None,None)
fig("doran",P(("3c3c44","64646c","9c9ca8","d8d8e0"),("1c2c50","30508c","6088c4"),("a88828","ecc848","fff4a0"),skin=("8c5038","c4845c","ecb488")),BD,None,BS)
fig("maren",P(("6c3820","a86038","e09860","ffd0a0"),("28586c","4490a4","88d0d8"),("d8d0c0","f8f4e8","ffffff")),LD|AP,LU,LS_)
fig("yago",P(("181414","342c28","5c5048","908070"),("6c2434","a84058","e48090"),("c0a038","f0d868","fffcc0"),skin=("6c3c30","a86848","dc9c70")))
fig("enna",P(("8c6418","d0a030","f8dc68","fffcc0"),("684488","9c6cc0","d0a4ec"),("e0e0f0","ffffff","ffffff")),LD,LU,LS_)
fig("kett",P(("5c2818","984828","d47c48","f8b880"),("2c4c2c","4c7c48","84b878"),("6c4c28","a47c48","d8b078")))
fig("mira",P(("40241c","6c4030","a06c50","d8a888"),("7c3438","b85c58","ec9c90"),("e0d4c0","f8f0e0","ffffff")),LD|AP,LU,LS_)
fig("elenya",P(("343868","5460a0","98acdc","d8e4ff"),("a0a8d0","d4dcf4","ffffff"),("b89038","f0d060","fff8b0"),eye="3858a0"),LD,LU,LS_)
fig("arvand",P(("585460","8c8894","c4c0cc","f4f4f8"),("4c1c34","843050","c0607c"),("a87c28","e8c048","fff4a0")),BD,None,BS)
fig("pirate",P(("1c1820","38323c","605864","908894"),("7c2828","b84840","ec8878"),("2c2c34","4c4c58","80808c"),skin=("8c5038","c4845c","ecb488"),eye="c03030"),{4:"..rRRRRRRRRRRRRr..",5:".rRqqRRRRRRRRRRr..",6:".rRRRRRRRRRRRRRRr."},{4:"..rRRRRRRRRRRRRr..",5:".rRqqRRRRRRRRRRRr.",6:".rRRRRRRRRRRRRRRr."},{4:"...rRRRRRRRRRRRr..",5:"..rRqRRRRRRRRRRr..",6:".rrRRRRRRRRRRRRr.."})
mage("wraith",("38285c","6448a0","9474d0","c4a8f4"),("38285c","6448a0","9474d0"),("4c4c60","84849c","c0c0d4"),"ff70c0")
fig("soulknight",P(("343058","605c90","a09ccc","e0dcff"),("40346c","6c5ca0","a090d4"),("5c2048","983c78","d880b8"),skin=("2c2840","54507c","8c88b4"),pants=("343058","605c90"),boot=("343058","605c90","a09ccc"))|{"M":hexc("ff80d0")},HD,HU,HS)
fig("shadeguard",P(("3c2030","703c54","a86480","e8a4b8"),("3c2438","643c58","90587c"),("701020","b82840","f86070"),skin=("3c2030","703c54","a86480"),pants=("3c2030","643c58"),boot=("3c2030","703c54","a86480"))|{"M":hexc("ffb030")},HD,HU,HS)
mage("shademage",("240810","581020","982838","e06060"),("240810","581020","982838"),("a87c28","e8c048","fff4a0"),"ffe060")
# --- 1.0.0
fig("mordain",P(("4c2c50","7c4c80","b080b0","e0b8dc"),("2c4c3c","4c7c5c","80b890"),("a87c28","e8c048","fff4a0"),skin=("8c5038","c4845c","ecb488")),BD,None,BS)
fig("alma",P(("8898b8","b4c4dc","dce8f4","ffffff"),("6078a0","90a8cc","c4d8f0"),("8898b8","c4d4ec","f4faff"),skin=("7088b0","a8c0dc","dcecfc"),pants=("6078a0","90a8cc"),boot=("5068a0","7890b8","a8c0dc"),eye="4058a0"),LD,LU,LS_)
fig("pip",P(("84400c","c87020","f8a848","ffdc98"),("205c5c","389090","78ccc0"),("98283c","d85058","ffa090")))
fig("lumi",P(("b08c40","e8c868","fff0a0","fffcdc"),("6c3868","b060a0","f0a0d8"),("3c6ca0","70a8dc","c0e4fc"),eye="3868a8"),LD,LU,LS_)
fig("magus",P(("a0a0c0","d4d4ec","f4f4ff","ffffff"),("d0c8f0","ece8ff","ffffff"),("a87c28","f0c848","fff4a0"),eye="5060c0"),BD,None,BS)
fig("maga",P(("303878","5868b8","98a8f0","dce4ff"),("d0c8f0","ece8ff","ffffff"),("a87c28","f0c848","fff4a0"),eye="5060c0"),LD,LU,LS_)
# --- 1.1.0
fig("fuerst",P(("1c1424","3c2c48","64506c","a890b0"),("240c18","4c1830","842c48"),("500c1c","901c30","d84050"),skin=("28202c","4c4054","7c6c84"),pants=("240c18","3c1828"),boot=("1c1424","3c2c48","64506c"),eye="ff4048")|{"M":hexc("ff4048")},HD,HU,HS)
fig("koenigin",P(("7c3c14","b86428","e89848","ffd494"),("7c2c50","b8507c","f090b4"),("a87c28","e8c048","fff4a0"),eye="386048"),LD,LU,LS_)
fig("vater",P(("20284c","384884","5c78c0","9cb8ec"),("5c4c34","907850","c8b080"),("a02c30","dc5048","ff9880"),eye="2858a0"))
fig("hanne",P(("8c5418","c88c30","f0c860","fff0b0"),("48683c","78a05c","b4d48c"),("e0d8c8","fcf8ec","ffffff")),LD|AP,LU,LS_)
fig("veit",P(("4c3424","7c583c","b08860","dcbc94"),("70542c","a48448","d8bc78"),("8c2c2c","c84c40","f08c70")),BD,None,BS)
fig("gerlind",P(("5c2014","983824","d0603c","f8a070"),("2c4c50","4c7c80","88bcbc"),("e0d8d0","f8f4f0","ffffff")),LD,LU,LS_)
fig("jorin",P(("303840","505c68","7c8c98","b0c0c8"),("6c5c38","a08c58","d4c088"),("2c5880","4c88b8","8cc0e0"),skin=("7c4c3c","b87c58","e0ac80")),BD,None,BS)
fig("rosa",P(("1c1820","3c3040","645464","988898"),("6c3428","a05840","d49070"),("b0a088","dcd0b8","f8f4e8"),skin=("8c5038","c4845c","ecb488")),LD|AP,LU,LS_)
fig("mika",P(("1c1820","3c3040","645464","988898"),("345c74","5890ac","98cce0"),("a01c28","e03840","ff8080"),skin=("8c5038","c4845c","ecb488")))
fig("halima",P(("a83c20","dc6c34","f8a858","ffe0a0"),("3c2c64","644c9c","a088d4"),("a87c28","e8c048","fff4a0"),skin=("70442c","a87048","dca878")),LD,LU,LS_)
fig("wanda",P(("6c1c2c","b03444","e8606c","ffb0a8"),("2c4054","4c6c88","88acc4"),("c0a038","f0d868","fffcc0")),LD,LU,LS_)
fig("ilse",P(("a090b8","ccc0e0","f0e8fc","ffffff"),("4c3870","7c60a8","b89ce0"),("e09030","ffc860","fff0b0")),LD|AP,LU,LS_)
# Leute unterwegs (Begegnungen)
fig("jaro",P(("4c3420","7c5830","ac8450","d8b478"),("5c3c1c","946430","cc9c54"),("a83020","d85838","f89868")),LD|AP,LU,LS_)
fig("pim",P(("7c3410","b85c1c","e89040","ffc878"),("2c6c4c","48a070","90d8a0"),("d8a020","f8d048","fff098")),LD,LU,LS_)
fig("ottokar",P(("5c5860","949098","ccc8cc","f4f0ec"),("6c4420","a8743c","e0b070"),("1c6c5c","38a890","90e0c8"),eye="3c5878"),BD,None,BS)
fig("hedda",P(("8c3018","c85428","f08c48","ffc890"),("3c4c80","6880bc","a8bce8"),("d8a830","f4d060","fff4b0"),eye="2c6848"),LD|AP,LU,LS_)
fig("tamo",P(("1c1428","382c4c","64547c","a090b8"),("8c3c1c","cc6c30","f8a860"),("20242c","40485c","707c90"),eye="308858"),LD,LU,LS_)
fig("wilma",P(("6c2c10","a4501c","d88040","f8b878"),("34588c","5488c0","98c4ec"),("a87830","dcac50","f8dc90")),LD|AP,LU,LS_)
fig("kira",P(("5c1420","a02430","e05048","ff9c80"),("28304c","445078","7c8cb8"),("1c7c84","38b0b0","90e8dc")),LD,LU,LS_)
fig("trude",P(("a8a4b0","d4d0d8","f4f0f4","ffffff"),("7c4c60","a87c90","d8b0c0"),("5c7850","8cac78","c4dcac")),LD|AP,LU,LS_)
fig("alma2",P(("a8b0c0","d4d8e4","f4f8ff","ffffff"),("3c4870","6474a8","a0b0dc"),("70442c","a87450","dcac80")),LD,LU,LS_)
# Eigene Gesichter für Leute, die bisher wie jemand anderes aussahen
fig("ida",P(("4c2c1c","7c4c2c","b07c48","dcb080"),("2c5870","5090b0","94ccdc"),("a83040","e05c5c","ffa898")),LD,LU,LS_)
fig("lasse",P(("a87830","dcb050","fce088","fffcd0"),("5c2c2c","984c40","d88868"),("2c5048","50887c","90c8b4")))
fig("berta",P(("1c1c28","3c3c50","646480","9c9cb8"),("3c4c28","6c8444","a8bc74"),("c0a888","e8d4b4","fff8e8")),LD|AP,LU,LS_)
fig("ulf",P(("20181c","40302c","6c5448","a08874"),("2c4c70","4878a4","88b4d4"),("7c2c28","b84c3c","ec8c68")),BD,None,BS)
fig("fiete",P(("a8a8b4","d4d4dc","f4f4f8","ffffff"),("6c2428","a83c3c","e07060"),("24344c","405c80","7498bc"),skin=("7c4c3c","b87c58","e0ac80")),BD,None,BS)
fig("friedl",P(("88848c","b8b4b8","e0dcdc","fcf8f8"),("5c4438","8c6c54","c0a080"),("4c5c2c","7c9044","b4c878")),BD,None,BS)
fig("finn",P(("2c1814","54301f","845434","b88860"),("7c5418","b88830","ecc460"),("284878","4478b4","84b4e4")))
SCH=P(("08060f","120e20","1c1630","342858"),("08060f","120e20","241c40"),("08060f","1c1630","342858"),skin=("120e20","1c1630","241c40"),pants=("08060f","120e20"),boot=("08060f","120e20","1c1630"),eye="c070ff",belt=("08060f","120e20"));SCH["M"]=hexc("c070ff")
fig("schatten",SCH);SK2=P(("180c30","301c5c","5434a0","a078f0"),("180c30","2c1c54","503890"),("500c38","a01c60","f048a0"),skin=("30244c","4c3c74","7c68a8"),pants=("120e20","241c40"),boot=("120e20","241c40","3c2c60"),eye="ff50a0");fig("schattenkael",SK2)
NM=("fuerst","koenigin","vater","hanne","veit","gerlind","jorin","wanda","schatten","schattenkael")
C=new(32*12,32*10);rect(C,0,0,32*12,320,(92,150,88,255))
for i,n in enumerate(NM):
    a=np.array(Image.open(S+n+".png"))
    for j,(r_,c_) in enumerate(((0,0),(0,3),(0,7),(1,0),(1,3),(2,0),(2,2),(2,5),(0,11),(2,11),(0,15),(2,16))): paste(C,a[r_*32:r_*32+32,c_*32:c_*32+32],j*32,i*32)
Image.fromarray(C).resize((384*4,320*4),0).save("/tmp/fig.png")
