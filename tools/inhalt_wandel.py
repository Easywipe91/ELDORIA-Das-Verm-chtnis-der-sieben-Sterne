# Was sich nach jedem Tempel in der Welt verändert, und Ottokars Zuhause.
# ["wenn","",x,y,Bedingung,[Objekt]] erscheint erst, wenn die Bedingung gilt. M[karte]["wandel"]=Flagge: Dann gilt das Bild <karte>__1
# (andere Kacheln aus LAGEN, Wiesenflecken und Blumen aus tools/stil2/karten.py: WELT).
_wn=[0]
def key(t): _wn[0]+=1;k="wn%d"%_wn[0];assert max(len(t[0]),len(t[1]))<=150,(len(t[0]),t[0]);L[k]=list(t);return k
def Q(cond,texts,do=()): return {"if":[cond] if isinstance(cond,str) else list(cond),"say":[key(t) for t in texts],"do":list(do)}
def npc(k,look,name,rules,show=()): N[k]={"look":look,"rules":rules,**({"show":list(show)} if show else {})};L["n_"+k]=list(name)
def say(who,*t): return ["say",who,*[key(x) for x in t]]
def S_(k,m,cmd,cond=()): SC[k]={"map":m,"cmd":[list(c) for c in cmd],"if":[cond]}
def deco(s,x,y,solid=1,fr=1): return ["deco",s,x,y,solid,fr]
SC=S
def wenn(k,f,*E):
    for e in E: M[k]["ent"].append(["wenn","",e[2],e[3],f,e])
def dk(s,x,y,solid=0,fr=1): return ["deco",s,x,y,solid,fr]
def welt(k,f,**tausch):      # Zeilen "y": (x, Zeichen)
    t=[list(r) for r in M[k]["tiles"]]
    for y,(x,z) in tausch.items():
        for i,c in enumerate(z): t[int(y[1:])][x+i]=c
    LAGEN[k]={"1":["".join(r) for r in t]};M[k]["wandel"]=f
def les(k,x,y,spr,f,*T): return ["clue",k,x,y,spr,f,[key(t) for t in T]]

# --- Aufgeräumt: Dinge, die auf Wegen, hinter Bäumen oder ineinander standen (gefunden mit tools/pruefe_sprites.py)
def korr(k,**z):      # z: Zeichen als Name, dahinter die Felder
    t=[list(r) for r in M[k]["tiles"]]
    for c,f in z.items():
        for x,y in f: t[y][x]={"frei":".","weg":":","lampe":"L"}[c]
    M[k]["tiles"]=["".join(r) for r in t]
def rueck(k,art,x,y,nx=None,ny=None):
    q=[e for e in M[k]["ent"] if e[0]==art and e[2:4]==[x,y]];assert q,(k,art,x,y)
    if nx is None: M[k]["ent"].remove(q[0])
    else: q[0][2:4]=[nx,ny]
def sicht(k,x,y):      # Truhe hinter Bäumen: die zwei Felder davor frei machen
    H=len(M[k]["tiles"]);korr(k,frei=[(x,q) for q in(y+1,y+2) if q<H-1 and M[k]["tiles"][q][x] in "Tb"])
korr("hainfurt",frei=[(8,9),(23,9),(3,20),(11,15),(12,15),(28,10),(33,4),(21,4),(9,8)]);rueck("hainfurt","deco",9,18,4,18)
korr("frostpfad",frei=[(20,16),(27,24)]);korr("winterfels",frei=[(21,9)],lampe=[(22,9)]);M["winterfels"]["tiles"][9]=M["winterfels"]["tiles"][9][:21]+":"+M["winterfels"]["tiles"][9][22:]
korr("aqualis",weg=[(9,20)],frei=[(28,29)]);korr("oase",weg=[(3,13),(30,13)],frei=[(28,15)]);korr("himmel",frei=[(8,9)]);korr("silberhafen",weg=[(26,29),(22,32),(15,34),(28,34)],frei=[(12,30)])
korr("muehlbach",frei=[(37,11),(30,11),(16,10)]);korr("sahran",frei=[(34,29),(36,29),(3,14),(42,22),(44,22)]);korr("aschenstrasse",frei=[(27,18),(26,19),(12,19)]);korr("nebelpfad",frei=[(5,16),(5,17),(21,6),(11,19)]);korr("klippen",frei=[(28,18)])
rueck("nebelpfad","deco",26,18);rueck("lichterhain","deco",36,18)
for k_,x_,y_ in(("frostpfad",32,24),("sahran",35,28),("sahran",4,13),("wisperwald",12,24),("wisperwald",18,27),("moorgrund",21,26),("adlerpass",7,18),("lichterhain",21,24),("aschenlande",11,24),("schilfufer",46,17),("sahran",43,21)): sicht(k_,x_,y_)

korr("maskental",frei=[(7,18),(8,18),(6,19),(7,19),(8,19)]);korr("adlerpass",frei=[(12,34),(13,34),(14,34)]);korr("stillstand",frei=[(5,19),(6,19)]);korr("lichterhain",frei=[(5,19),(6,19)]);korr("aqualis",frei=[(38,10)]);korr("sternwarte",frei=[(16,18)])

# --- Hainwald: Der Wald atmet auf
B="boss_dorngar"
welt("forest",B)
wenn("forest","flag:"+B,dk("blumen0",22,9),dk("blumen1",15,6),dk("blumen0",31,15),dk("blumen1",29,17),dk("blumen0",36,19),dk("blumen1",8,19),dk("blumen0",15,19),dk("blumen1",39,23),dk("blumen0",27,23),dk("blumen1",38,7),dk("blumen0",11,10),
 dk("falter",21,8,0,4),dk("falter",31,13,0,4),dk("falter",38,19,0,4),dk("falter",13,18,0,4),dk("falter",36,8,0,4),dk("falter",8,14,0,4),["beast","frog",20,20],["beast","frog",11,24],
 les("wa_wald",37,10,"sprossen","!flag:nie",("Hier stand ein Dornengestrüpp. Jetzt wächst da eine Eiche. Sie ist zwei Blätter groß und sehr stolz.","There was a bramble here. Now an oak is growing. It is two leaves tall and very proud.")))
# --- Winterfels: Die Zeit läuft wieder, es taut
B="boss_aion"
welt("winterfels",B,y16=(23,"~~~~~~"),y17=(21,"~~~~~~~~~"),y18=(21,"~~~~~~~~~~"),y19=(21,"~~~~~~~~~"),y20=(22,"~~~~~~~"))
wenn("winterfels","flag:"+B,dk("krokus",7,13),dk("krokus",25,10),dk("krokus",12,11),dk("krokus",29,15),dk("krokus",18,21),dk("krokus",13,18),dk("krokus",3,9),dk("krokus",26,21),dk("wimpel",16,19),dk("seerose",23,19),["beast","duck",27,18],["beast","duck",25,19],
 les("wa_schneemann",11,13,"schneemann","!flag:nie",("Der Schneemann schwitzt. Jemand hat ihm einen Sonnenhut aus Papier aufgesetzt.","The snowman is sweating. Someone has given him a paper sun hat."),("An seinem Bauch hängt ein Schild: „Komme im Winter wieder.“","A sign hangs on his belly: 'Back in winter.'")))
# --- Aqualis: Boote, Seerosen, Händler
B="boss_neryx"
welt("aqualis",B)
wenn("aqualis","flag:"+B,dk("segelboot",15,21),dk("segelboot",28,23),dk("segelboot",33,17),dk("seerose",13,18),dk("seerose",20,23),dk("seerose",35,11),dk("seerose",30,20),dk("seerose",16,10),dk("seerose",36,17),["beast","duck",18,10],["beast","duck",31,16],["beast","duck",14,19],
 dk("marktstand",13,29,1),dk("marktstand",33,29,1),dk("wimpel",24,27),dk("blumen0",5,13),dk("blumen1",45,11),dk("blumen0",46,21),dk("blumen1",18,29),
 les("wa_steg",43,23,"netz","!flag:nie",("Ein Netz zum Trocknen. Zum ersten Mal seit Jahren war etwas darin, das man essen kann.","A net hung out to dry. For the first time in years there was something in it you could eat.")))
# --- Glutheim: Die Essen brennen wieder ruhig, auf der Asche wächst es
B="boss_ignar"
welt("glutheim",B)
wenn("glutheim","flag:"+B,dk("esse",25,22,1,4),dk("rauch",14,4,0,4),dk("rauch",7,5,0,4),dk("rauch",22,4,0,4),dk("sprossen",5,15),dk("sprossen",11,15),dk("sprossen",4,16),dk("sprossen",29,16),dk("sprossen",20,21),dk("blumen1",3,17),dk("blumen1",25,14),dk("wimpel",16,19),dk("karren",19,22,1),dk("kohle",28,22,1),
 les("wa_glut",14,19,"sprossen","!flag:nie",("Ein Holzschild im Beet: „Tomaten. Bitte nicht drauftreten. Auch nicht aus Versehen, Korb!“","A wooden sign in the bed: 'Tomatoes. Please don't step on them. Not by accident either, Korb!'")))
# --- Oase: Das Wasser ist zurück
B="boss_kharum"
welt("oase",B,y15=(6,"~~~~"),y16=(5,"~~~~~~~"),y17=(4,"~~~~~~~~~"),y18=(4,"~~~~~~~~~"),y19=(4,"~~~~~~~~~"),y20=(5,"~~~~~~"))
wenn("oase","flag:"+B,dk("seerose",6,19),dk("seerose",8,16),["beast","duck",8,18],["beast","camel",24,21],["beast","camel",19,21],dk("marktstand",27,15,1),dk("blumen1",14,18),dk("blumen0",2,18),dk("blumen1",21,18),dk("blumen0",13,22),dk("gewuerzsack",24,15,1),dk("wimpel",16,19),
 les("wa_oase",14,20,"boot","!flag:nie",("Ein Boot. In der Wüste. Samira schwört, ihr Großvater habe es genau für diesen Tag gebaut.","A boat. In the desert. Samira swears her grandfather built it for exactly this day.")))
# --- Aerion: Der Wind ist wieder freundlich
B="boss_zephar"
welt("aerion",B)
wenn("aerion","flag:"+B,dk("windrad",3,8,1,4),dk("windrad",30,14,1,4),dk("windrad",21,22,1,4),dk("windrad",25,10,1,4),dk("wimpel",16,19),dk("blumen0",8,14),dk("blumen1",26,14),dk("blumen0",20,18),dk("blumen1",4,20) if 0 else dk("blumen1",12,20),dk("falter",9,13,0,4),dk("falter",25,14,0,4),dk("falter",21,18,0,4),["beast","sheep",27,22],["beast","sheep",15,21],
 les("wa_aerion",30,20,"windrad" if 0 else "garbe","!flag:nie",("Hier liegt ein Hut. Auf dem Zettel daran steht: „Vom Wind zurück. Entschuldigung.“","There is a hat lying here. The note on it says: 'Returned by the wind. Sorry.'")))
# --- Mondhain: Die Seelen ruhen, und der Hain leuchtet
B="boss_veyra"
welt("mondhain",B)
wenn("mondhain","flag:"+B,dk("nachtblume",9,10),dk("nachtblume",25,15),dk("nachtblume",12,18),dk("nachtblume",19,19),dk("nachtblume",30,14),dk("nachtblume",5,15),dk("leuchtpilz",12,16,1),dk("leuchtpilz",32,19,1),dk("leuchtpilz",5,10,1),dk("leuchtpilz",25,8,1),dk("seerose",22,18),dk("seerose",26,19),dk("wimpel",16,19),dk("falter",11,17,0,4),dk("falter",24,15,0,4),
 les("wa_mond",20,16,"candle","!flag:nie",("Viele kleine Kerzen, jede mit einem Namen. Auf der letzten steht: „Für alle, deren Namen keiner mehr weiß.“","Many small candles, each with a name. On the last one: 'For everyone whose name no one remembers.'")))
# --- Andenken: stehen im Regal in Kaels Zuhause (scripts/world/andenken.gd), nicht mehr im Dorf
for k_,de,en in (
 ("an_ruf","Kael! Komm mal kurz nach Hause, ich habe etwas vorbereitet.","Kael! Come home for a moment, I've prepared something."),
 ("an_start","Ich habe ein Regal freigeräumt. Für das, was du von unterwegs mitbringst.","I cleared a shelf. For the things you bring back from your travels."),
 ("an_dorngar","Blumen aus dem Hainwald. Fynn hat sie gepflückt. Er sagt, sie haben sich diesmal nicht gewehrt.","Flowers from the forest. Fynn picked them. He says they didn't fight back this time."),
 ("an_aion","Eine Schneekugel aus Winterfels. Wenn man sie schüttelt, schneit es darin kurz nach oben.","A snow globe from Winterfels. When you shake it, it snows upwards for a moment."),
 ("an_neryx","Ein Korallenästchen aus Aqualis. Die Katze ist sicher, dass es ein Fisch ist.","A sprig of coral from Aqualis. The cat is convinced it's a fish."),
 ("an_ignar","Eine Glut aus Glutheim. Sie geht einfach nicht aus. Ich habe aufgehört, Holz nachzulegen.","An ember from Glutheim. It just won't go out. I've stopped adding wood."),
 ("an_kharum","Ein Kaktus aus der Oase. Er sah so kahl aus, da habe ich ihm eine Mütze gestrickt.","A cactus from the oasis. It looked so bare that I knitted it a cap."),
 ("an_zephar","Ein Windrad aus Aerion. Es dreht sich auch, wenn das Fenster zu ist. Ich frage lieber nicht.","A pinwheel from Aerion. It turns even when the window is shut. I'd rather not ask."),
 ("an_veyra","Ein Leuchtpilz aus Mondhain. Seitdem schlafe ich ohne Kerze.","A glowing mushroom from Mondhain. I've slept without a candle ever since."),
 ("an_alle1","Sieben Orte auf einem Brett. Und jedes Mal bist du wieder nach Hause gekommen.","Seven places on one shelf. And every time, you came back home."),
 ("an_alle2","Das ist mir das Liebste daran.","That is my favourite part of it."),
 ("an_leer","Ein leeres Regal. Hier wäre Platz für Andenken.","An empty shelf. There would be room for souvenirs here."),
 ("an_voll","Das Regal ist voll. Es leuchtet ein wenig, und dir wird warm.","The shelf is full. It glows a little, and you feel warm."),
 ("ar_dorngar","Blumen aus dem Hainwald. Sie welken nicht.","Flowers from the forest. They don't wilt."),
 ("ar_aion","Eine Schneekugel aus Winterfels. Innen ist es immer kurz vor acht.","A snow globe from Winterfels. Inside, it is always just before eight."),
 ("ar_neryx","Eine Koralle aus Aqualis. Daran kleben drei Katzenhaare.","A coral from Aqualis. Three cat hairs are stuck to it."),
 ("ar_ignar","Eine Glut aus Glutheim. Sie knistert, wenn man sie ansieht.","An ember from Glutheim. It crackles when you look at it."),
 ("ar_kharum","Ein Kaktus aus der Oase. Die Mütze steht ihm.","A cactus from the oasis. The cap suits it."),
 ("ar_zephar","Ein Windrad aus Aerion. Es riecht nach Wolken.","A pinwheel from Aerion. It smells of clouds."),
 ("ar_veyra","Ein Leuchtpilz aus Mondhain. Er wird heller, wenn jemand lacht.","A glowing mushroom from Mondhain. It grows brighter when someone laughs."),
 ("lager_0","Bei dir","With you"),("lager_1","In der Kiste","In the chest"),("lager_leer","Hier ist nichts.","Nothing here."),("lager_traegt","Das benutzt du gerade.","You are using that right now."),
 ("lager_eins","Nur 1","Just 1"),("lager_seite","Seite","Side"),("tab_7","Erledigt und gesammelt","Done and collected")): L[k_]=[de,en]
M["haus0"]["ent"]+=[["andenken","",9,2],["lager","",14,2]]
for k_,x_,y_ in(("winterfels",10,12),("aqualis",40,9),("glutheim",21,14),("oase",21,14),("aerion",21,14),("mondhain",21,14),("silberhafen",13,12),("muehlbach",8,12)):
    assert M[k_]["tiles"][y_][x_]==".",(k_,M[k_]["tiles"][y_][x_]);M[k_]["ent"].append(["lager","",x_,y_])

# ================================================================ Ottokar, endlich zu Hause
ZE=("c_e2","ad1","c3_i1","as2","du2","c6_a2","c7_a2","c8_a2");ALLE8=["flag:chest_"+z for z in ZE]
L["r_otto"]=["Ottokars Häuschen","Ottokar's Cottage"]
big("muehlbach","house1",42,10,5,4) if 0 else None
t_=M["muehlbach"]["tiles"]
for y in(22,23,24): t_[y]=t_[y][:8]+"HHHHH"+t_[y][13:]
M["muehlbach"]["ent"]+=[["house","house2",8,22],dk("blumen1",6,23),dk("blumen0",14,25),["sign","sign_otto",12,25]]
tx("sign_otto","Hedda und Ottokar. Darunter, frisch gemalt: „Keine Truhen zu verschenken.“","Hedda and Ottokar. Below, freshly painted: 'No chests to give away.'")
DUNALT=dict(globals()).get("DUN")
M["otto"]={k:v for k,v in M["huette"].items() if k not in("ent","doors","tiles","cell")};M["otto"].update(area="r_otto",tiles=list(M["huette"]["tiles"]),doors={"s":["muehlbach","open",9.5,25]},start=[9,8],ent=[
 deco("teppich2",9.5,6,2),deco("stove",12,3,1,2),deco("bett3",3,4),deco("regal2",6,2),deco("tisch",9,5),deco("pflanze",18,2),deco("kiste",16,3),deco("kiste",17,3),deco("webstuhl",16,8),
 ["npc","hedda",11,5],["npc","ottokar",7,5],
 les("ot_kiste",15,4,"","!flag:nie",("Eine Kiste voller Zettel. „Leer! Ottokar war hier.“ Hunderte. Er hat auf Vorrat geschrieben.","A crate full of notes. 'Empty! Ottokar was here.' Hundreds of them. He wrote them in advance.")),
 les("ot_wand",4,3,"","flag:ot_fertig",("An der Wand hängen acht Zettel, glatt gestrichen und gerahmt. Hedda hat sie nach Ländern sortiert.","Eight notes hang on the wall, smoothed out and framed. Hedda has sorted them by country."))])
for e in M["muehlbach"]["ent"]:
    if e[:4]==["beast","sheep",12,24]: e[2:4]=[19,23]      # dort steht jetzt das Haus
M["muehlbach"].setdefault("inside",{})["10,24"]=["otto","!flag:nie"]
def zahl(n): return ["flags:zettel_:%d"%n]
npc("hedda","hedda",["Hedda","Hedda"],[
 Q(["!flag:hd_1","!"+ALLE8[7]],[("Komm rein, es zieht. Du hast nicht zufällig meinen Mann gesehen? Groß, Schnurrbart, unglaublich stolz auf nichts?","Come in, there's a draught. You haven't seen my husband, have you? Tall, moustache, incredibly proud of nothing?"),("Er sucht Schätze. Ich bekomme Zettel. Da steht immer: nach der nächsten Truhe.","He hunts treasure. I get notes. They always say: after the next chest.")],["flag:hd_1"]),
 Q(["!"+ALLE8[7]],[("Falls du einen Zettel von ihm findest: Lass ihn liegen oder bring ihn mit. Hauptsache, er schreibt noch.","If you find a note of his, leave it or bring it along. As long as he's still writing.")]),
 Q(["flag:ot_fertig"],[("Er hat gestern eine Truhe gesehen und ist weitergegangen. Ich habe so getan, als hätte ich nichts gemerkt.","Yesterday he saw a chest and walked past it. I pretended not to notice."),("Setz dich. Es gibt Suppe. Die ist kein Schatz, aber sie ist warm.","Sit down. There's soup. It's no treasure, but it's warm.")],["heal"]),
 Q([],[("Er ist seit ein paar Tagen zurück. Er sagt, er hätte sich verlaufen. Siebzehn Jahre lang.","He's been back for a few days. He says he got lost. For seventeen years.")])])
npc("ottokar","ottokar",["Ottokar","Ottokar"],[
 Q(["flag:ot_fertig"],[("Ich schreibe übrigens wieder. Diesmal steht drauf, was wir einkaufen müssen.","I'm writing again, by the way. This time it's the shopping."),("Der Kompass zeigt hierher, egal wie man ihn dreht. Ich dachte immer, er sei kaputt.","The compass points here, whichever way you turn it. I always thought it was broken.")]),
 Q(list(ALLE8),[("Moment. Dieses Gesicht. Du hast meine Zettel gelesen. Alle acht?","Wait. That face. You read my notes. All eight?"),("Dann weißt du ja, wie dumm ich war. Siebzehn Jahre war ich überall der Erste. Nur hier war ich der Letzte.","Then you know what a fool I was. Seventeen years I was first everywhere. Only here was I last.")],["scene:ot_ende"]),
 Q([],[("Ottokar, angenehm. Der Langsame. Sag mal, hast du unterwegs Zettel gefunden? Ein paar müssten noch in Truhen liegen.","Ottokar, pleased to meet you. The Slow. Say, did you find any notes on your way? A few should still be lying in chests."),("Acht waren es. Die guten jedenfalls. Hedda hätte sie gern. Frag nicht, wie ich das finde.","There were eight. The good ones, anyway. Hedda would like to have them. Don't ask how I feel about that.")])],show=[ALLE8[7]])
S_("ot_ende","otto",[["walk","kael",9,7],["face","ottokar","kael"],["wait",.4],say("hedda",("Du hast sie alle gelesen? Auch den mit dem Boot?","You read them all? Even the one about the boat?")),["face","hedda","ottokar"],say("ottokar",("Den mit dem Boot können wir weglassen.","We can skip the one about the boat.")),["emote","hedda","♥"],["wait",.5],
 say("hedda",("Er hat in jede Truhe der Welt geschaut. Weißt du, was er gesagt hat, als er hier zur Tür hereinkam?","He looked into every chest in the world. Do you know what he said when he came through that door?")),["face","ottokar","hedda"],say("ottokar",("Ich habe gesagt: Gefunden.","I said: Found it.")),["wait",.8],["emote","kael","♥"],["face","ottokar","kael"],
 say("ottokar",("Hier. Das ist das Einzige, was ich nie verkauft habe. Ich wusste nur nie, wem es gehört. Jetzt schon.","Here. It's the only thing I never sold. I just never knew whose it was. Now I do.")),["act","give:heart_piece:2","flag:ot_fertig"]],"flag:nie")
dump("scenes",SC)
dump("maps",M);dump("npcs",N);dump("lang",L);dump("lagen",LAGEN)
