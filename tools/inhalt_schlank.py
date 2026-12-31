"""1.3.0: Das Spiel wird aufgeräumt. Läuft als letzter Schritt in gen_data.py über alle fertigen Daten:
Items zusammenlegen, Funde ausdünnen, Läden, Nebenquests und Minispiele kürzen. SWAP dient auch zum Umtausch alter Spielstände."""
import re as _re
IT=json.load(open("data/items.json"));WP=json.load(open("data/weapons.json"))
MAT="magic_crystal"
# alt -> (neu, Faktor). Fehlt der Faktor, ist es eins zu eins. "" = weg, es gibt Münzen.
SWAP={"slime":("herb",1),"fish":("",0),"pearl":("",0),"gem":("",0),"ice_crystal":(MAT,1),"ember_ore":(MAT,1),"elem_crystal":(MAT,1),"ess_light":(MAT,1),"ess_shadow":(MAT,1),"ess_time":(MAT,1),"star_dust":(MAT,1),"shadow_dust":(MAT,1),"flint":("iron",1),"tooth":("hide",1),"old_wood":("",0),
"potion_m":("potion_s",1),"elixir":("potion_l",1),"life_elixir":("potion_l",1),"heart_fruit":("potion_s",1),"mana_l":("mana_s",1),"bomb2":("bomb",1),"smoke":("",0),"seed":("",0),"fire_powder":("",0),"frost_powder":("",0),"light_orb":("",0),"star_torch":("",0),
"tea":("soup",1),"heart_bread":("soup",1),"star_meal":("soup",1),"frost_berries":("soup",1),"berries":("soup",1),"fish_fried":("soup",1),"curry":("soup",1),"cloudcake":("soup",1),
"steel_sword":("iron_sword",1),"moon_blade":("star_sword",1),"steel_shield":("iron_shield",1),"star_shield":("mirror_shield",1),"ranger":("frostcoat",1),"skyplate":("firerobe",1),"star_armor":("firerobe",1),"shadow_armor":("firerobe",1),
"ring_def":("",0),"ring_spd":("",0),"ring_luck":("",0),"ring_mage":("",0),"ring_time":("",0),"amu_life":("",0),"amu_guard":("",0),"gust":("",0),"shadow":("",0),"nova":("",0),
"whet2":("",0),"hilt":("",0),"string":("",0),"powder":("",0),"rim":("",0),"bow":("",0),"bow2":("",0),"crossbow":("",0),"bomb_remote":("",0),
"crystal_shard":("",0),"lost_page":("",0),"rare_flower":("",0),"fossil":("",0),"lost_ring":("",0),"sled":("",0),"tools":("",0),"scroll":("",0)}
WERT={"weapon":120,"shield":100,"armor":120,"ring":120,"amulet":120,"spell":120,"upgrade":110,"tool":80,"collectible":15}      # Münzen, wenn es keinen Ersatz gibt oder der Stapel voll ist
swap={k:{"to":v[0],"coins":IT[k]["sell"] or WERT.get(IT[k]["category"],0)} for k,v in SWAP.items()}
for k in SWAP:
    del IT[k];L.pop("i_"+k,None);L.pop("id_"+k,None)
    if k not in("shadow","gust","nova"): WP.pop(k,None)
WP.pop("lorb",None)
IT["broken_blade"].update(category="quest",use="",stats={});WP.pop("broken_blade",None)
def txt(k,de,en,d=None,e=None): L["i_"+k]=[de,en];d and L.__setitem__("id_"+k,[d,e])
txt("coin","Münzen","Coins")
txt("magic_crystal","Kristall","Crystal","Summt leise. Zutat für Magie, Frost und Glut.","Hums softly. Used for magic, frost and fire.")
txt("hide","Leder","Leather","Zäh und warm.","Tough and warm.")
txt("mana_s","Manatrank","Mana Potion","Füllt 12 Magie auf.","Restores 12 magic.");IT["mana_s"]["use"]="mana:12"
txt("soup","Eintopf","Hearty Stew","3 Herzen, 90 s mehr Kraft.","3 hearts, 90 s of extra strength.");IT["soup"].update(use="food:atk:2:90:6",stack=5,buy=25,sell=8,source="samira, greta")
txt("whet1","Schärfung","Sharpening","Alle Klingen: 2 mehr Schaden.","All blades: 2 more damage.")
txt("old_coin","Alte Münze","Old Coin","Geprägt vor Arvands Zeit. Mordain gibt viel dafür.","Minted before Arvand's time. Mordain pays well for them.")
txt("broken_blade","Zerbrochene Klinge","Broken Blade","Varek in Glutheim sucht sie.","Varek in Glutheim is looking for it.")
txt("arrow","Pfeile","Arrows","Für den Sternenbogen.","For the star bow.")
txt("arrow_fire","Feuerpfeile","Fire Arrows","Entzünden und schmelzen. Für jeden Bogen.","Ignite and melt. For any bow.");txt("arrow_frost","Frostpfeile","Frost Arrows","Frieren Gegner ein. Für jeden Bogen.","Freeze foes. For any bow.")
IT["old_coin"]["stack"]=20;IT["revive"]["stack"]=3
for k,s_ in {"iron":"Gegner, Kett","steel":"Brom","star_ore":"Truhen, Mine","magic_crystal":"Gegner, Truhen","herb":"Gras, Gegner","hide":"Wölfe, Käfer","long":"Grabmal der Könige","potion_l":"Händler","amu_wise":"Talia, Himmelsinseln","focus":"Orwin"}.items(): IT[k]["source"]=s_
WP["iron_sword"]["damage"]=4;WP["star_sword"]["damage"]=7;IT["firerobe"]["stats"]["def"]=.45;WP["lightbow"]["cd"]=.32
L["id_firerobe"]=[L["id_firerobe"][0].replace("40 %","45 %"),L["id_firerobe"][1].replace("40 %","45 %")]
# --- Kisten, Funde, Belohnungen
CH={"c2_ring":("star_ore",1),"o5_pot":("potion_l",1),"ws2":("star_ore",1),"st1":(MAT,3),"as2":("coin",60),"sw1":(MAT,3),"sw2":("soup",2),"li1":(MAT,3),"hr1":("star_ore",2),"du1":("coin",60),"hs1":("star_ore",2),"hm1":("coin",150)}
for k,m in M.items():
    neu=[]
    for e in m["ent"]:
        if e[0] in("chest","vault","dig"):
            it,n=e[4],e[5]
            if e[1] in CH: e[4],e[5]=CH[e[1]]
            elif it in("pearl","gem"): e[4],e[5]="coin",(50 if it=="pearl" else 80)*n
            elif it=="life_elixir": e[4],e[5]="star_ore",2
            elif it in SWAP: raise SystemExit(("Truhe",k,e))
        if e[0]=="pick" and e[1].startswith("x_"): continue
        neu.append(e)
    m["ent"]=neu
def pk(k,key): return next(e for e in M[k]["ent"] if e[0]=="pick" and e[1]==key)
def weg(k,*keys): M[k]["ent"]=[e for e in M[k]["ent"] if not(e[0]=="pick" and e[1] in keys)]
def hin(k,key,x,y,it): M[k]["ent"].append(["pick",key,*spot(k,x,y,""),it,1])
# Herzsplitter der gestrichenen Quests und Minispiele liegen jetzt versteckt in der Welt (gleiche Gesamtzahl)
for k,alt,key in(("frostpfad","sled","hp_sled"),("aschenlande","tools","hp_tools")): e=pk(k,alt);e[1]=key;e[4]="heart_piece"
hin("silberhafen","hp_archery",26,29,"heart_piece");e=pk("himmel","feather4");e[1]="hp_glide";e[4]="heart_piece"
weg("sahran","scroll1","scroll2");weg("wisperwald","ring","flower4");weg("aqualis","shell4")
# Je Region genau eine alte Münze
for k,x,y in(("forest",10,22),("frostpfad",39,8),("aqualis",44,4),("aschenlande",44,21),("sahran",31,6),("himmel",20,10),("wisperwald",22,18),("silberhafen",7,5),("schatten",12,7)): hin(k,"coin_"+k,x,y,"old_coin")
hin("himmel","ore_himmel",15,20,"star_ore");hin("schatten","ore_schatten",19,27,"star_ore")
# Quest-Dinge erscheinen erst, wenn jemand darum gebeten hat
WANN={"moonflower":"flowers","shell":"shells","feather":"feathers","spice":"spice","note":"melody","old_map":"treasure"}
for m in M.values():
    for e in m["ent"]:
        if e[0]=="pick":
            q=WANN.get(e[4]) or {"medal":"love","m_amulet":"merchant"}.get(e[1])
            if q: e.append("quest:%s=0"%q)
M["silberhafen"].pop("archery");M["aerion"].pop("race");M["silberhafen"]["hunt"]["prize"]="star_ore";M["y_time"]["race"]["prize"]=MAT
for m in M.values():
    for f in("race","waves","hunt"):
        if isinstance(m.get(f),dict) and m[f].get("prize") in SWAP: m[f]["prize"]="star_ore"
    if m.get("prize") in SWAP: m["prize"]="star_ore"
VIC={"k_boss":["give:magic_crystal:5","coins:90","victory:magic_crystal"],"g_boss":["give:long:1","coins:250","victory:long"],"n_boss":["give:star_ore:4","coins:220","victory:star_ore"],"b_boss":["give:star_ore:2","give:potion_l:1","coins:180","victory:star_ore"],"y_boss":["give:star_robe:1","coins:300","victory:star_robe"]}
for k,v in VIC.items(): M[k]["victory"]=v
# --- Gegnerbeute
for e in EN.values():
    d=e.get("drop")
    if d in SWAP: e["drop"]=SWAP[d][0] or "herb"
    d2=e.get("drop2")
    if d2 and d2[0]=="old_coin": e.pop("drop2")
    elif d2 and d2[0] in SWAP:
        t=SWAP[d2[0]][0]
        if t and t!=e.get("drop"): e["drop2"]=[t,d2[1]]
        else: e.pop("drop2")
# --- Nebenquests
RAUS=("hunt","ring","pirates","sail","ember","tools","scrolls","sandpest","ice","sled","fish","pest","herbs","wager")
for q in RAUS:
    QU.pop(q)
    for k in [k for k in L if k=="q_"+q or k.startswith("q_%s_"%q)]: L.pop(k)
for q,it in(("flowers","moonflower"),("shells","shell"),("feathers","feather")):
    if "need" in QU[q]: QU[q]["need"]={it:3}
LAEDEN=("torben","brom","greta","borin","varek","samira","cirrus","orwin","kett","mordain")
def regel(n,r):
    c=[]
    for x in r.get("if",[]) or []:
        z=_re.match(r"(!?)quest:(\w+)=(\w+)$",x)
        if z and z[2] in RAUS:
            if (z[3]=="done")==bool(z[1]): return None      # gestrichene Quests gelten als erledigt
            continue
        c.append(_re.sub(r"has:(moonflower|shell|feather):4",r"has:\1:3",x))
    do=[]
    for a in r.get("do",[]) or []:
        p=a.split(":")
        if p[0]=="shop" and p[1] not in LAEDEN: continue
        if a in("archery",) or n=="boreas" and a=="race": continue
        if p[0]=="take" and p[1] in("moonflower","shell","feather"): a="take:%s:3"%p[1]
        elif p[0]=="give" and p[1] in SWAP:
            t=SWAP[p[1]][0];a="give:%s:%s"%(t,p[2]) if t else "coins:%d"%(120 if p[1]=="gem" else swap[p[1]]["coins"])
        do.append(a)
    q=dict(r)
    if "if" in r or c: q["if"]=c
    if "do" in r or do: q["do"]=do
    return q
for n,v in N.items(): v["rules"]=[q for q in (regel(n,r) for r in v["rules"]) if q]
def tausche(n,alt,neu):
    for r in N[n]["rules"]: r["do"]=[neu if a.startswith(alt) else a for a in r.get("do",[]) or []]
tausche("zahra","coins:120","give:revive:1")
for r in N["talia"]["rules"]:
    if any(a.startswith("take:feather") for a in r.get("do",[])): r["do"]=["take:feather:3","give:amu_wise:1","coins:50","quest:feathers:done"]
for r in N["varek"]["rules"]:
    if "has:star_ore:3" in r.get("if",[]): r["if"]=["quest:smith=1","has:star_ore:3","has:magic_crystal:2"];r["do"]=["take:star_ore:3","take:magic_crystal:2","give:sun_blade:1","quest:smith:done"]
for r in N["selene"]["rules"]: r["do"]=["give:star_ore:2" if a.startswith("coins:") and "quest:main7:done" in r["do"] else a for a in r.get("do",[]) or []]
for r in N["malik"]["rules"]:
    if "quest:curse:done" in(r.get("do")or[]): r["do"]=["coins:280","quest:curse:done"]
N["boreas"]["rules"]=N["boreas"]["rules"][-1:]
T(fynn_after=["Wenn ich groß bin, werde ich wie du.","When I grow up, I'll be like you."],greta_after=["Ruh dich aus. So, wieder ganz gesund. Bring mir Kräuter, dann braue ich dir was.","Rest a little. There, healthy again. Bring me herbs and I'll brew you something."],
 vey_after=["Schattenwölfe, überall. Bleib nachts auf dem Weg.","Shadow wolves everywhere. Keep to the path at night."],malik_after=["Skorpione, Würmer, Banditen. Geh nie ohne Wasser los.","Scorpions, worms, bandits. Never set out without water."],elun_after=["Ich gehe hier jeden Abend spazieren. Seit zweihundert Jahren.","I take a walk here every evening. Have done for two hundred years."],
 pyra_after=["Der Ofen zieht schlecht, seit Ignar tobt.","The furnace draws badly since Ignar started raging."],timo_after=["Ich warte auf Neuschnee. Dann geht's los!","I'm waiting for fresh snow. Then off I go!"],nym_after=["Leuchtende Quallen nicht schlagen, ja? Die schlagen zurück.","Don't hit the glowing jellyfish, okay? They hit back."],
 maren_after=["Fang des Tages: ein Stiefel. Schon wieder.","Catch of the day: a boot. Again."],orwin1=["Orwin. Ich binde Mondlicht in Stein. Kristalle brauche ich dafür, und Geduld.","Orwin. I bind moonlight into stone. It takes crystals, and patience."],borin1=["Borin mein Name. Bring Kristalle und Leder, dann friert dir nichts mehr ab.","Borin's the name. Bring crystals and leather, and nothing will freeze off."],
 hilda1=["Komm rein in die Wärme! So, wieder ganz gesund.","Come in where it's warm! There, healthy again."],orlan_after=["Angeln beruhigt. Und bei Regen beißen sie besser.","Fishing calms you. And they bite better in the rain."],zahra_after=["Mein Curry weckt Tote auf. Fast.","My curry wakes the dead. Almost."],talia_after=["Mit ihnen webe ich Wolken.","I weave clouds with them."],
 yago1=["Früher standen hier Zielscheiben. Dann kam die Flut. Im Sand liegt bestimmt noch etwas.","There used to be targets here. Then came the flood. There's surely something left in the sand."],boreas0=["Drüben auf der kleinen Insel glitzert etwas. Ohne Mantel kommst du da nicht hin.","Something glitters on the little island over there. You won't reach it without a cloak."],cirrus1=["Sternensplitter singen, wenn man sie schmiedet. Bring mir vier, und ich zeige es dir.","Star shards sing when you forge them. Bring me four and I'll show you."],
 varek_s4=["Ich brauche 3 Sternenerz und 2 Kristalle.","I need 3 star ore and 2 crystals."],varek_sw=["Sternenerz dreimal, Kristall zweimal. Der Ofen ist heiß.","Star ore three times, crystal twice. The furnace is hot."],q_smith_1=["Bring Varek 3 Sternenerz und 2 Kristalle.","Bring Varek 3 star ore and 2 crystals."],
 q_flowers_0=["Finde 3 Mondblumen im Flüsterwald.","Find 3 moonflowers in the Whisperwood."],q_shells_0=["Finde 3 Muscheln am Ufer.","Find 3 shells along the shore."],q_feathers_0=["Finde 3 goldene Federn auf den Himmelsinseln.","Find 3 golden feathers on the Sky Islands."],
 mordain1=["Ich nehme keine Münzen. Außer sehr alte. In jeder Gegend liegt eine.","I don't take coins. Except very old ones. There's one in every region."],fish_sold=["Fisch gefangen: +%d Münzen","Fish caught: +%d coins"])
for k in L:      # Zahlen und Belohnungen in den Sätzen der gekürzten Quests
    if k.split("_")[0] in("nara","taria","talia","zahra"):
        for i in(0,1): L[k][i]=L[k][i].replace(" 4 "," 3 ").replace("mir 4?","mir 3?").replace("me 4?","me 3?").replace("alle vier","alle drei").replace("all four","all three").replace("Der Ring der Magie ist für dich.","Dieses Amulett der Weisheit ist für dich.").replace("The Ring of Magic is yours.","This Amulet of Wisdom is yours.").replace("Der Ring des Glücks gehört dir.","Der Wiederbelebungskristall gehört dir.").replace("The Ring of Luck is yours.","This Revival Crystal is yours.")
N["oskar"]["rules"].insert(-1,{"if":["comp:dog"],"say":["oskar_dog"],"do":["comp:dog"]})
T(oskar_dog=["Na, Flocke? Genug Abenteuer für heute? Komm, es gibt Suppe.","Well, Flocke? Enough adventure for today? Come, there's soup."],
 pet_cat=["Die Katze schnurrt und läuft dir nach.","The cat purrs and follows you."],pet_hen=["Das Huhn plustert sich auf. Es mag dich.","The hen fluffs up. It likes you."],pet_duck=["Die Ente schnattert zufrieden.","The duck quacks happily."],
 pet_sheep=["Weich wie eine Wolke.","Soft as a cloud."],pet_goat=["Die Ziege knabbert an deinem Ärmel.","The goat nibbles on your sleeve."],pet_frog=["Glitschig. Aber irgendwie nett.","Slippery. But kind of nice."],
 pet_camel=["Das Kamel seufzt tief und schließt die Augen.","The camel sighs deeply and closes its eyes."],pet_dog=["Flocke wedelt mit dem ganzen Hund.","Flocke wags her entire body."])
def geben(d):      # Belohnungen in Hinweisen und Szenen
    if isinstance(d,dict): return {k:geben(v) for k,v in d.items()}
    if isinstance(d,list): return [geben(v) for v in d]
    if isinstance(d,str) and d.startswith("give:") and d.split(":")[1] in SWAP:
        _,i,c=d.split(":");t=SWAP[i][0];return "give:%s:%s"%(t,c) if t else "coins:%d"%(max(20,swap[i]["coins"])*int(c))
    return d
for k in M: M[k]=geben(M[k])
SC=geben(SC)
# --- Läden: zehn statt achtzehn, jeder mit eigenem Schwerpunkt
def lad(n,*rows): SH[n]["rows"]=[{"item":i,"n":c,"coins":p,"once":bool(o),"need":need,"if":cond} for i,c,p,o,need,cond in rows]
for n in list(SH):
    if n not in LAEDEN: del SH[n]
lad("torben",("potion_s",1,20,0,{},""),("mana_s",1,25,0,{},""),("bomb",1,8,0,{},""),("knife",5,15,0,{},""),("lantern",1,45,1,{},""),("potion_l",1,60,0,{},"flag:boss_dorngar"))
lad("brom",("iron_sword",1,50,1,{"iron":3},""),("iron_shield",1,60,1,{"iron":3},""),("whet1",1,90,1,{"steel":2,"hide":2},""),("bombbag",1,60,1,{"hide":3},""),("quiver",1,50,1,{"hide":3},""),("steel",1,8,0,{"iron":2},""))
lad("greta",("potion_s",1,6,0,{"herb":2},""),("potion_l",1,20,0,{"herb":5},""),("mana_s",1,8,0,{MAT:1},""),("soup",1,10,0,{"herb":2},""))
lad("borin",("leather",1,60,1,{},""),("frostcoat",1,110,1,{MAT:3,"hide":2},""),("frost_boots",1,90,1,{MAT:3,"hide":2},""),("arrow_frost",5,20,0,{MAT:1},""),("potion_l",1,60,0,{},""))
lad("varek",("arrow_fire",5,20,0,{MAT:1},""),("bomb",1,8,0,{},""),("steel",1,60,0,{},""),("potion_l",1,60,0,{},""))
lad("samira",("soup",1,25,0,{},""),("potion_l",1,60,0,{},""),("mana_s",1,25,0,{},""))
lad("cirrus",("star_sword",1,150,1,{"star_shard":4,"steel":2},""),("star_bow",1,200,1,{"star_ore":2,MAT:3},""),("arrow",10,12,0,{},""),("mana_s",1,25,0,{},""))
lad("orwin",("focus",1,160,1,{MAT:5},""),("arrow_frost",5,20,0,{MAT:1},""),("mana_s",1,25,0,{},""))
lad("kett",("mirror_shield",1,240,1,{},""),("knife",5,15,0,{},""),("arrow",10,12,0,{},""),("iron",1,28,0,{},""),("potion_l",1,60,0,{},""))
lad("mordain",("ring_treasure",1,0,1,{"old_coin":1},""),("amu_soul",1,0,1,{"old_coin":2},""),("mana_flask",1,0,0,{"old_coin":5},""),("revive",1,0,0,{"old_coin":1},""))
# --- 2.0.1: sanfterer Anfang, Kapitel 1 mit weniger und leichteren Gegnern
for k,hp in dict(slime=3,igel=4,kaefer=6,wolf=5,skeleton=6,keiler=10,sporling=5,kroete=6,guard=6,nest=8,irrlicht=7,archer=4).items(): EN[k]["hp"]=hp
EN["slime"]["chance"]=.9;EN["mini"]["hp"]=20;EN["dorngar"]["hp"]=64
def lichten(k,behalten):      # von jeder Art nur so viele, die ersten bleiben
    z={};o=[]
    for e in M[k]["ent"]:
        if e[0]=="enemy":
            z[e[1]]=z.get(e[1],0)+1
            if z[e[1]]>behalten.get(e[1],0): continue
        o.append(e)
    M[k]["ent"]=o
lichten("forest",dict(slime=3,igel=1,wasp=1,wolf=1,keiler=0,archer=1,guard=1,sporling=1,kaefer=1))
lichten("moorgrund",dict(kroete=2,irrlicht=1,sporling=2,igel=0));lichten("muehlbach",dict(igel=1,kaefer=1,nest=1,slime=1,wasp=0))
# --- 2.1.0: niemand steht an zwei Orten zugleich
for i,l in dict(still1="ida",still2="lasse",still3="berta",still4="ulf",fiete="fiete",alt_f="friedl",pip="finn").items(): N[i]["look"]=l
N["gerlind"]["show"]=["!flag:lawine|quest:main2=0&!flag:sc_k2_huette"]      # geht mit in die Hütte und bleibt dort
N["gerlind_i"]["rules"]=[{"if":["quest:main2=0","!flag:sc_k2_huette"],"say":["z141"],"do":[]},{"if":[],"say":["z140","z141"],"do":[]}]
M["schmiede"]["ent"]=[e_ for e_ in M["schmiede"]["ent"] if e_[1] not in("magus","maga")]      # Altair und Lyra wohnen in Hainfurt und Winterfels
# Musik je Ort (tools/musik.py): eigene Stücke für Häuser, Wildnis und Nebendungeons, Nachtfassungen für Dörfer
for k_,m_ in M.items():
    for v_,n_ in {"h_hain":"haus_hain","haus0":"haus_hain","h_wint":"haus_wint","huette":"haus_wint","h_aqua":"haus_aqua","h_glut":"haus_glut","h_oase":"haus_oase","h_aeri":"haus_aeri","h_mond":"haus_mond","h_silb":"haus_silb"}.items():
        if k_.startswith(v_): m_["music"]=n_
    if k_ in("adlerpass","aschenstrasse","duenenmeer","wolkensteg","nebelpfad","schilfufer","klippen","maskental","obsidian","stillstand","lichterhain","sternwarte"): m_["music"]=k_
    if k_=="warte_i": m_["music"]="sternwarte"
    if k_[:2] in("k_","g_","y_","n_","b_"): m_["music"]={"k":"kristall","g":"grabmal","y":"pruefung","n":"mine","b":"mondbrunnen"}[k_[0]]
    if k_.startswith(("dachs_","schmuggler_")): m_["music"]="hoehle"
    if k_ in("haus","spiegel") or k_.startswith("riss_"): m_["music"]="riss"
for k_,n_ in dict(hainfurt="village",winterfels="snowtown",aqualis="lake",glutheim="glut",oase="oasis",aerion="aerion",mondhain="moontown",silberhafen="harbor",muehlbach="wiese").items(): M[k_]["music_n"]=n_+"_n"
# Rast statt sofortiger Heilung (scripts/world/rast.gd)
def _r(k,de,en): L[k]=[de,en]
for i,(n,ein,fertig,fit) in {"hilda":("hilda1",("Du bist ja ganz durchgefroren! Komm rein in die Wärme.","You're frozen through! Come in where it's warm."),("So, wieder ganz gesund. Und die Schüssel ist leer, sehr gut.","There, healthy again. And the bowl is empty, very good."),("Rote Wangen, warme Hände. Dir fehlt nichts. Wenn doch, steht die Suppe auf dem Herd.","Rosy cheeks, warm hands. Nothing wrong with you. If there ever is, the soup's on the stove.")),
"greta":("greta_after",("Du siehst mitgenommen aus. Setz dich, ich hab Kräutersuppe auf dem Herd.","You look worn out. Sit down, I've got herb soup on the stove."),("So, wieder ganz gesund. Bring mir Kräuter, dann braue ich dir was.","There, healthy again. Bring me herbs and I'll brew you something."),("Gesund wie ein Pferd. Bring mir Kräuter, dann braue ich dir was.","Healthy as a horse. Bring me herbs and I'll brew you something.")),
"samira":("samira1",("Bei der Sonne, du kannst ja kaum stehen! Erst isst du, dann reden wir übers Geschäft.","By the sun, you can barely stand! First you eat, then we talk business."),("Linsen, Kümmel, ein Hauch Feuer. Das weckt Tote auf. Frag Kharum.","Lentils, cumin, a touch of fire. It wakes the dead. Ask Kharum."),None),
"mira_z":("mira_z1",("Die Suppe steht auf dem Herd. Helden müssen auch essen.","Soup's on the stove. Heroes need to eat, too."),("Genau wie früher. Nur die Stiefel sind größer.","Just like the old days. Only the boots are bigger."),("Satt und gesund? Dann darfst du abtrocknen.","Fed and healthy? Then you can dry the dishes."))}.items():
    _r("rast_"+i,*fertig);_r("rast_ein_"+i,*ein);R=N[i]["rules"]
    for r in R:
        if "heal" in r.get("do",[]): r["do"]=[a for a in r["do"] if a!="heal"]
    letzte=R.pop();fitr={"if":["fit"],"say":["rast_fit_"+i] if fit else letzte["say"],"do":letzte["do"]}
    if fit: _r("rast_fit_"+i,*fit)
    if i in("hilda",): # auch nach ihrer Geschichte gibt es Suppe, wenn man sie braucht
        for r in [q for q in R if q["say"] in(["hilda_l7"],["hilda_l8"])]: r["if"]=r["if"]+["fit"]
    if i=="greta": [r.__setitem__("if",r["if"]+["fit"]) for r in R if r.get("if")==["rain"]]
    R+=[fitr,{"say":["rast_ein_"+i],"do":["rast:"+i]}]
_r("rast_morgen","Guten Morgen! Du hast geschlafen wie ein Stein.","Good morning! You slept like a log.")
L["home_rest"]=["Zuhause. Kael legt sich hin und schläft sich aus.","Home. Kael lies down and sleeps it off."]
for e_ in M["haus0"]["ent"]:
    if e_[0]=="clue" and e_[1]=="h0_bett": e_[-1]=["rast:"]
exec(open("tools/inhalt_laeden.py").read())
_o={}      # gleiches Aussehen auf zwei Karten ohne Bedingung ist ein Fehler
for k_,m_ in M.items():
    for e_ in m_["ent"]:
        if e_[0]=="npc" and not N[e_[1]].get("show"): _o.setdefault(N[e_[1]]["look"],set()).add(k_)
_o={l:v for l,v in _o.items() if len(v)>1};assert not _o,_o
# --- Prüfen: nirgends darf noch ein gestrichenes Item vorkommen
alles={"Karten":M,"Leute":N,"Läden":SH,"Gegner":EN,"Szenen":SC,"Ziele":ST}
for w,d in alles.items():
    z=json.dumps(d)
    for k in SWAP:
        for mu in('"give:%s:','"take:%s:','has:%s:','"%s": ','"item": "%s"','"victory:%s"','"prize": "%s"','"drop": "%s"'):
            if mu%k in z and not(mu=='"%s": ' and(w=="Gegner" or k=="shadow")): raise SystemExit("gestrichen, aber noch da: %s %s"%(w,mu%k))
json.dump(swap,open("data/swap.json","w"),ensure_ascii=False,indent=1)
dump("scenes",SC);dump("items",IT);dump("weapons",WP);dump("enemies",EN);dump("npcs",N);dump("shops",SH);dump("quests",QU)
lose=[e for m in M.values() for e in m["ent"] if e[0]=="pick"]
print("Schlank: %d Items, %d Läden, %d Nebenquests, %d Funde, davon %d immer sichtbar"%(len(IT),len(SH),len([q for q in QU if not q.startswith("main")]),len(lose),len([e for e in lose if len(e)<7])))
