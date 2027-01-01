"""Sucht auf allen Außenkarten nach falsch platzierten Dingen: auf dem Weg, einzelne Zaunstücke, stark verdeckt, in Wänden oder Bäumen."""
import json,os
from PIL import Image
M=json.load(open('data/maps.json'));S={}
def gr(n):
    if n not in S:
        p='assets/sprites/%s.png'%n;S[n]=Image.open(p).size if os.path.exists(p) else None
    return S[n]
BAUM=('tree','snowtree','deadtree','palm','mystic','dune','voidtree','blossom');baum=lambda n:n.rstrip('0123') in BAUM;n_=0
for k,m in M.items():
    if 'doors' in m: continue
    t=m['tiles'];H,W=len(t),len(t[0]);g=lambda x,y:t[y][x] if 0<=x<W and 0<=y<H else '#';A=[];ob=[]
    for y in range(H):
        for x in range(W):
            c=t[y][x]
            if c in "FBLbTc" and (g(x,y-1)==':' and g(x,y+1)==':' or g(x-1,y)==':' and g(x+1,y)==':'): A.append(('auf Weg',c,x,y))
            if c=='F' and not any(g(x+a,y+b)=='F' for a,b in((1,0),(-1,0),(0,1),(0,-1))): A.append(('Einzelzaun',x,y))
    def add(n,x,y,fr=1):
        s=gr(n)
        if s: ob.append((n,x*16+8-s[0]/fr/2,y*16+16-s[1],s[0]/fr,s[1],x,y))
    E=[(e[5] if e[0]=='wenn' else e) for e in m['ent']]
    for e in E:
        if e[0]=='deco' and not(len(e)>4 and e[4]==2): add(e[1],e[2],e[3],e[5] if len(e)>5 else 1)
        elif e[0]=='clue' and e[4]: add(e[4],e[2],e[3],{"campfire":4,"windrad":4,"lantern":2,"bell":2,"songstone":2,"seedlight":3,"sterntor":3}.get(e[4],1))
        elif e[0] in('sign','shrine','altar','cave','portal','chest','mirror'): add(e[1] if e[0]=='cave' else e[0],e[2],e[3],{'shrine':2,'altar':2,'portal':3,'chest':2}.get(e[0],1))
        elif e[0]=='house': s=gr(e[1]);ob.append((e[1],e[2]*16+40-s[0]/2,e[3]*16+48-s[1],s[0],s[1],e[2]+2,e[3]+2))
        elif e[0]=='npc': ob.append(('npc '+e[1],e[2]*16-3,e[3]*16-13,22,29,e[2],e[3]))
        if e[0] in('deco','clue','sign','chest','npc','shrine','altar','pick') and g(e[2],e[3]) in "THFBLb": A.append(('steht in '+g(e[2],e[3]),e[:4]))
    TR=m.get('trees') or ['tree0','tree1']
    for y in range(1,H-1):
        for x in range(1,W-1):
            c=t[y][x]
            if c in "BLFc": add({"B":"barrel","L":"lamp","F":"fence","c":"cactus"}[c],x,y)
            if c=='T': add(TR[(x*7+y*13)%len(TR)],x,y)
    for i,a in enumerate(ob):
        for b in ob[i+1:]:
            if baum(a[0]) and baum(b[0]) or a[0]==b[0]=='fence' or 'npc' in a[0] and 'npc' in b[0] or a[0]==b[0]: continue
            ix=min(a[1]+a[3],b[1]+b[3])-max(a[1],b[1]);iy=min(a[2]+a[4],b[2]+b[4])-max(a[2],b[2])
            if ix<=0 or iy<=0: continue
            h=a if a[6]<b[6] else b;v=b if h is a else a;q=ix*iy/(h[3]*h[4])
            if a[6]==b[6]: q=ix/min(a[3],b[3])
            if q>(.6 if baum(v[0]) else .42): A.append(('verdeckt %d%%:'%(q*100),h[0],h[5:],'von',v[0],v[5:]))
    n_+=len(A)
    if A: print('##',k); [print('  ',*a) for a in A]
print(n_,"Stellen")
