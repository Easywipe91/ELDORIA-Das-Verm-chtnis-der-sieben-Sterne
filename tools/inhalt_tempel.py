# Die acht Haupttempel, jeder mit eigener Idee. Aufgerufen von inhalt_laeden.py, ersetzt die alten Räume aus gen_data.py.
# Raum: 11 Zeilen zu 20 Zeichen. Zustände (Wasserstand usw.) siehe scripts/world/lage.gd, Kacheln dazu in data/lagen.json.
LAGEN={}
def R_(rid,cell,rows_,ent,doors,lagen=None,**kw):
    z=[r for r in rows_.strip("\n").split("\n")];assert len(z)==11 and all(len(r)==20 for r in z),(rid,[len(r) for r in z])
    alt=M.get(rid,{});bas=M[rid.split("_")[0]+"_entry"]
    m={k:v for k,v in {**bas,**alt}.items() if k not in("tiles","ent","doors","cell","start","order","fire_time","wind","dz","warp")}
    for k in("boss_music","mini_music","victory","victory_say"):
        if k not in alt: m.pop(k,None)
    m.update(tiles=z,ent=ent,doors=doors,cell=cell,**kw);M[rid]=m
    if lagen:
        LAGEN[rid]={}
        for k,q in lagen.items():
            v=[r for r in q.strip("\n").split("\n")];assert len(v)==11 and all(len(r)==20 for r in v),(rid,k,[len(r) for r in v]);LAGEN[rid][str(k)]=v
def weg_mit(pre,behalten):
    for k in[k for k in M if k.startswith(pre+"_") and k not in behalten]: del M[k]
def tx(k,de,en): L[k]=[de,en];return k
def nur(rid,**kw): M[rid].update(kw)

# ================================================================ Wasser: ein Tempel, zwei Wasserstände. Keine kleinen Schlüssel.
# Zustand w: 0 = geflutet, 1 = abgelassen
tx("hebel_klemmt","Der Hebel klemmt. Irgendwo im Raum hält ihn etwas fest.","The lever is stuck. Something in this room is holding it.")
tx("sign_wasser","Drei Hebel, ein Wasser. Es kommt und geht, wie du es rufst.","Three levers, one water. It comes and goes as you call it.")
tx("sign_grund","Auf dem Grund eingeritzt: erst Stern, dann Mond, dann Sonne.","Carved into the bottom: first star, then moon, then sun.")
tx("sign_tief2","Wo Wasser steht, trägt das Eis. Wo keines steht, trägt nichts.","Where water stands, ice will bear you. Where there is none, nothing will.")
tx("sign_zisterne","Drei Kristalle über dem Wasser. Wer die Reihenfolge sucht, muss tiefer schauen.","Three crystals above the water. To find their order, look deeper.")
heb=lambda x,y,cond="": ["hebel","hw",x,y,"hebel","w",[[0,cond],[1,cond]],"hebel_klemmt"]
weg_mit("w",("w_entry","w_hall","w_plate","w_shell","w_frost","w_mini","w_order","w_mid","w_bridge","w_boss"))
nur("w_entry",cell=[1,4],dz="w")
R_("w_hall",[1,3],"""
#########..#########
#~~~~~~~~~~~~~~~~~~#
#~~~~~~~~~~~~~~~~~~#
#~~~~~~~~~~~~~~~~~~#
#..................#
....................
#....#........#....#
#..................#
#..#............#..#
#..................#
#########..#########""",[["sign","sign_wasser",12,8],["enemy","crab",5,8],["enemy","crab",14,5],["enemy","jelly",9,5]],{"s":["w_entry","open"],"w":["w_plate","open"],"e":["w_shell","open"],"n":["w_mid","open"]},{1:"""
#########..#########
#..................#
#.~~............~~.#
#..................#
#..................#
....................
#....#........#....#
#..................#
#..#............#..#
#..................#
#########..#########"""},dz="w",start=[9,8])
R_("w_plate",[0,3],"""
####################
#.....~~~..........#
#.....~~~..........#
#.....~~~..........#
#.....~~~..........#
#.....~~~...........
#.....~~~..........#
#.....~~~..........#
#.....~~~..........#
#.....~~~..........#
####################""",[["block","",12,6],["block","",15,6],["plate","",12,3],["plate","",15,3],heb(17,3,"flag:solved_w_plate"),["chest","c3_map",3,5,"dmap",1],["enemy","jelly",11,8],["deco","koralle",2,3,1]],{"e":["w_hall","open"]},{1:"""
####################
#..................#
#.......~..........#
#..................#
#..................#
#...................
#..................#
#......~...........#
#..................#
#..................#
####################"""},dz="w",start=[11,5])
R_("w_shell",[2,3],"""
#########..#########
#...........~~~....#
#...........~~~....#
#...#.......~~~....#
#...........~~~....#
............~~~.....
#...........~~~....#
#...#.......~~~....#
#...........~~~....#
#...........~~~....#
####################""",[["enemy","crab",7,3],["enemy","raider",9,7],["enemy","crab",16,3],["chest","c3_compass",17,8,"compass",1]],{"w":["w_hall","open"],"n":["w_order","open"],"e":["w_frost","open"]},{1:"""
#########..#########
#..................#
#............~.....#
#...#..............#
#..................#
....................
#..................#
#...#..............#
#............~~....#
#..................#
####################"""},dz="w",start=[6,5])
R_("w_frost",[3,3],"""
#########..#########
#..................#
#..~~~~~~~.........#
#..~~~~~~~.........#
#..~~~~~~~....#....#
...~~~~~~~.........#
#..~~~~~~~.........#
#..~~~~~~~....#....#
#..~~~~~~~.........#
#..................#
####################""",[heb(16,8),["chest","c3_iron",6,5,"iron",3],["enemy","raider",12,3],["enemy","crab",13,6]],{"w":["w_shell","open"],"n":["w_mini","open"]},{1:"""
#########..#########
#..................#
#..................#
#...~~.............#
#.............#....#
...................#
#..................#
#.......~~....#....#
#..................#
#..................#
####################"""},dz="w",start=[2,9])
R_("w_mini",[3,2],"""
####################
#..................#
#.~~............~~.#
#..................#
#..................#
#..................#
#..................#
#..................#
#.~~............~~.#
#..................#
#########..#########""",[["mini","crabking",10,4],["chest","c3_frost",10,6,"frost",1,"mini"]],{"s":["w_frost","open"]},dz="w",start=[6,5])
R_("w_order",[2,2],"""
####################
#~~~~~~.~~~~~~~~~~~#
#~~~~~~~~~~~~~~~~~~#
#~~~~.~~~~.~~~~.~~~#
#~~~~~~~~~~~~~~~~~~#
#~~~~~~~~~~~~~~~~~~#
#..................#
#..................#
#..................#
#..................#
#########..#########""",[["crystal","moon",5,3],["crystal","sun",10,3],["crystal","star",15,3],["sign","sign_zisterne",13,8],["chest","c3_big",10,7,"big_key",1,"order"],["chest","c3_hp",7,1,"heart_piece",2]],{"s":["w_shell","open"]},dz="w",order=["star","moon","sun"],start=[7,7])
R_("w_mid",[1,2],"""
####################
#..................#
#..................#
#....~~~~~~~~~~....#
#....~~~~~~~~~~....#
.....~~~~~~~~~~....#
#....~~~~~~~~~~....#
#....~~~~~~~~~~....#
#..................#
#..................#
#########..#########""",[["sign","sign_grund",10,5],["chest","c3_pot",7,5,"potion_l",1],heb(17,2),["enemy","raider",3,3],["enemy","jelly",13,8],["enemy","crab",16,7]],{"s":["w_hall","open"],"w":["w_bridge","open"]},{1:"""
####################
#..................#
#..................#
#..................#
#..................#
...................#
#............~.....#
#..................#
#..................#
#..................#
#########..#########"""},dz="w",start=[9,9])
R_("w_bridge",[0,2],"""
#########..#########
#..................#
#~~~~~~~~~~~~~~~~~~#
#~~~~~~~~~~~~~~~~~~#
#~~~~~~~~~~~~~~~~~~#
#...................
#..................#
#..#............#..#
#..................#
#..................#
####################""",[["sign","sign_tief2",14,7],["enemy","jelly",6,3],["enemy","jelly",13,3]],{"e":["w_mid","open"],"n":["w_boss","boss"]},{1:"""
#########..#########
#..................#
#gggggggggggggggggg#
#gggggggggggggggggg#
#gggggggggggggggggg#
#...................
#..................#
#..#............#..#
#..................#
#..................#
####################"""},dz="w",start=[9,7])
nur("w_boss",cell=[0,1])

# ---- Helfer für Räume, deren Innenleben bleibt: neue Türen, neue Lage auf der Karte, alte Schlüsseltruhen raus
def um(rid,cell,doors,plus=(),ohne=(),**kw):
    m=M[rid];t=[list(r) for r in m["tiles"]]
    for d,ps in {"n":[(9,0),(10,0)],"s":[(9,10),(10,10)],"w":[(0,5)],"e":[(19,5)]}.items():
        for x,y in ps: t[y][x]="." if d in doors else "#"
    m["tiles"]=["".join(r) for r in t]
    m["ent"]=[e for e in m["ent"] if not(e[0]=="chest" and e[4] in("key","big_key") and e[1] not in plus) and e[1] not in ohne]+[e for e in plus if not isinstance(e,str)]
    m.update(cell=cell,doors=doors,**kw)
def hebel(x,y,k,steps,text,look="hebel",treffer=False): return ["hebel","h_%s_%d"%(k,x*100+y),x,y,look,k,steps,text]+([1] if treffer else [])

# ================================================================ Wald: Die Wurzeln reichen immer nur für einen Weg. Zustand t
tx("sign_bluete","Schlag die Knospe, und der Wald streckt seine Wurzeln. Sie reichen immer nur für einen Weg.","Strike the bud, and the forest stretches its roots. They only ever reach for one path.")
tx("bluete_t","Eine Knospe, so groß wie dein Kopf. Sie zuckt, wenn die Klinge sirrt.","A bud as big as your head. It twitches when your blade hums.")
tx("sign_bluete2","Drüben blüht es auch. Licht fliegt weiter als jede Klinge.","It blooms over there, too. Light flies further than any blade.")
bl=lambda x,y: hebel(x,y,"t",[[0,""],[1,""]],"bluete_t","bluete",True)
weg_mit("t",("t_entry","t_hall","t_west","t_nw","t_east","t_mid","t_e2","t_mini","t_order","t_boss"))
nur("t_entry",cell=[1,4])
G9="#gggggggggggggggggg#";GB="#gggggggg..gggggggg#"
R_("t_hall",[1,3],"""
#########..#########
#..................#
#gggggggggggggggggg#
#gggggggggggggggggg#
#..................#
....................
#...#..........#...#
#..................#
#..................#
#..................#
#########..#########""",[["enemy","slime",5,7],["enemy","slime",14,6],["enemy","slime",10,5]],{"s":["t_entry","open"],"w":["t_west","open"],"e":["t_east","open"],"n":["t_mid","open"]},{1:"""
#########..#########
#..................#
#gggggggg..gggggggg#
#gggggggg..gggggggg#
#..................#
....................
#...#..........#...#
#..................#
#..................#
#..................#
#########..#########"""},dz="t",start=[9,8])
um("t_west",[0,3],{"e":["t_hall","open"],"n":["t_nw","switch"]})
um("t_nw",[0,2],{"s":["t_west","open"]},[bl(3,3),["sign","sign_bluete",5,2]],dz="t")
R_("t_east",[2,3],"""
####################
#.........ggg......#
#.........ggg......#
#...#.....ggg..#...#
#.........ggg......#
...................#
#.........ggg......#
#...#.....ggg..#...#
#.........ggg......#
#.........ggg......#
####################""",[["enemy","slime",7,4],["enemy","bat",13,3],["enemy","wolf",15,6],["chest","c_secret",17,3,"spin_scroll",1]],{"w":["t_hall","open"]},{1:"""
####################
#.........ggg......#
#.........ggg......#
#...#.....ggg..#...#
#.........ggg......#
..........ggg......#
#.........ggg......#
#...#.....ggg..#...#
#.........ggg......#
#.........ggg......#
####################"""},dz="t",start=[5,5])
R_("t_mid",[1,2],"""
#########..#########
#..................#
#gggggggggggggggggg#
#gggggggggggggggggg#
#.............gg...#
#...................
#.............gg...#
#...#.........gg...#
#.............gg...#
#.............gg...#
#########..#########""",[bl(6,6),["enemy","skeleton",11,7],["enemy","archer",3,8]],{"s":["t_hall","open"],"n":["t_order","open"],"e":["t_e2","open"]},{1:"""
#########..#########
#..................#
#gggggggg..gggggggg#
#gggggggg..gggggggg#
#.............gg...#
#.............gg....
#.............gg...#
#...#.........gg...#
#.............gg...#
#.............gg...#
#########..#########"""},dz="t",start=[9,8])
um("t_e2",[2,2],{"w":["t_mid","open"],"n":["t_mini","switch"]},[["chest","c_e2",18,1,"coin",50]],["c_secret"])
um("t_mini",[2,1],{"s":["t_e2","open"]},["c_big"])
R_("t_order",[1,1],"""
#########..#########
#..................#
#gggggggg..gggggggg#
#gggggggg..gggggggg#
#..................#
#..................#
#..................#
#...#..........#...#
#..................#
#..................#
#########..#########""",[["crystal","moon",5,6],["crystal","sun",10,6],["crystal","star",15,6],["sign","sign_order",12,8],["sign","sign_bluete2",7,5],bl(14,1),["chest","c_hp",10,8,"heart_piece",2,"order"],["chest","c_iron",3,1,"star_shard",1],["enemy","mage",16,4]],{"s":["t_mid","open"],"n":["t_boss","boss"]},{1:"""
#########..#########
#..................#
#gggggggggggggggggg#
#gggggggggggggggggg#
#..................#
#..................#
#..................#
#...#..........#...#
#..................#
#..................#
#########..#########"""},dz="t",start=[9,9])
um("t_boss",[1,0],{"s":["t_order","open"]})

# ================================================================ Chrono: eine große Uhr, vier Stunden, vier Türen. Zustand c: 0 VI, 1 III, 2 IX, 3 XII
tx("sign_uhr","Vier Stunden, vier Türen. Die IX ist festgefroren. Der XII fehlt das Pendel.","Four hours, four doors. The IX is frozen fast. The XII is missing its pendulum.")
tx("uhr_klemmt","Der Zeiger ruckt und fällt zurück.","The hand jerks and falls back.")
tx("tor_uhr","Verschlossen. Über der Tür ist eine Stunde eingemeißelt.","Locked. An hour is carved above the door.")
tx("c_pendel_t","Ein Pendel aus Gold. Es schwingt, obwohl niemand es anstößt.","A pendulum of gold. It swings though no one has touched it.")
weg_mit("c",("c_entry","c_hall","c_gear","c_mini","c_ice","c_fire","c_clock","c_mid","c_shell","c_boss"))
nur("c_entry",cell=[1,4])
R_("c_hall",[1,3],"""
#########..#########
#..................#
#.#..............#.#
#..................#
#..................#
....................
#..................#
#..................#
#.#..............#.#
#..................#
#########..#########""",[["uhr","",10,5],hebel(15,7,"c",[[0,""],[1,""],[2,"has:fire:1"],[3,"flag:c_pendel"]],"uhr_klemmt"),["sign","sign_uhr",13,8],["enemy","clockman",5,3],["enemy","gear",14,2]],{"s":["c_entry","open"],"e":["c_gear","wenn:dz:c:1"],"w":["c_ice","wenn:dz:c:2"],"n":["c_mid","wenn:dz:c:3"]},dz="c",tortext={"e":"tor_uhr","w":"tor_uhr","n":"tor_uhr"},start=[9,8])
um("c_gear",[2,3],{"w":["c_hall","open"],"n":["c_mini","open"]})
um("c_mini",[2,2],{"s":["c_gear","open"]})
um("c_ice",[0,3],{"e":["c_hall","open"],"n":["c_fire","switch"]})
um("c_fire",[0,2],{"s":["c_ice","open"],"n":["c_clock","open"]},["c2_big"])
um("c_clock",[0,1],{"s":["c_fire","open"]},[["clue","c_pendel",16,2,"pendel","flag:solved_c_clock",["c_pendel_t"],[]]])
um("c_mid",[1,2],{"s":["c_hall","open"],"n":["c_shell","open"]});M["c_mid"]["tiles"]=[r.replace("I",".") for r in M["c_mid"]["tiles"]];M["c_mid"]["ent"]+=[["enemy","clockman",10,3],["enemy","kobold",6,7]]
um("c_shell",[1,1],{"s":["c_mid","open"],"n":["c_boss","boss"]})
nur("c_boss",cell=[1,0])

# ================================================================ Schmiede: Den großen Schlüssel gießt du selbst: Erz, Guss, Löschbecken, Amboss
tx("f_leer","Eine Gussform für einen großen Schlüssel. Sie ist leer. Dafür bräuchte man Gluterz.","A mould for a big key. It is empty. You'd need ember ore for that.")
tx("f_erz_t","Gluterz, noch warm aus dem Berg. Damit ließe sich etwas gießen.","Ember ore, still warm from the mountain. Something could be cast from this.")
tx("f_guss_t","Das Erz schmilzt und füllt die Form. Sie glüht. Das Tor zum Löschbecken springt auf!","The ore melts and fills the mould. It glows. The gate to the quenching basin springs open!")
tx("f_guss2","Der Rohling glüht noch. Er muss ins Löschbecken.","The blank is still glowing. It needs the quenching basin.")
tx("f_kalt_t","Es zischt, bis man nichts mehr sieht. Der Rohling ist hart. Jetzt fehlt nur noch der Amboss.","It hisses until you can't see a thing. The blank has hardened. Now only the anvil is missing.")
tx("f_schl_t","Drei Schläge. Beim dritten klingt es richtig. Dein Schlüssel!","Three blows. The third one rings true. Your key!")
tx("tor_guss","Darüber steht: Erst gießen, dann löschen.","Above it: first cast, then quench.")
tx("sign_guss","Erz, Glut, Wasser, Amboss. In dieser Reihenfolge, Lehrling!","Ore, fire, water, anvil. In that order, apprentice!")
tx("sign_becken","Zwei Ventile. Erst wenn beide gedrückt sind, füllt sich das Becken.","Two valves. The basin only fills when both are pressed.")
weg_mit("f",("f_entry","f_hall","f_belt","f_mini","f_gap","f_cool","f_order","f_lock","f_boss"))
nur("f_entry",cell=[0,4])
um("f_hall",[0,3],{"s":["f_entry","open"],"e":["f_belt","open"],"n":["f_cool","wenn:flag:f_guss"]},[["clue","f_form",13,3,"gussform","!flag:f_erz&!flag:f_guss",["f_leer"]],["clue","f_guss",13,3,"gussform","flag:f_erz",["f_guss_t"],[]],["sign","sign_guss",7,8]],tortext={"n":"tor_guss"})
um("f_belt",[1,3],{"w":["f_hall","open"],"e":["f_mini","open"]})
um("f_mini",[2,3],{"w":["f_belt","open"],"n":["f_gap","open"]})
um("f_gap",[2,2],{"s":["f_mini","open"]},[["clue","f_erz",17,7,"kohle","!flag:nie",["f_erz_t"],[]]])
R_("f_cool",[0,2],"""
#########..#########
#..................#
#..................#
#..................#
#..................#
#...................
#..................#
#..................#
#..#............#..#
#..................#
#########..#########""",[["block","",6,6],["block","",13,6],["plate","",6,3],["plate","",13,3],["sign","sign_becken",16,7],["clue","f_kalt",10,3,"loeschfass","flag:solved_f_cool&flag:f_guss",["f_kalt_t"],[]],["enemy","glutkroete",3,3],["enemy","aschekraehe",15,2],["chest","c4_compass",17,2,"compass",1]],{"s":["f_hall","open"],"e":["f_order","wenn:flag:f_kalt"],"n":["f_lock","open"]},wind=[[4,1,1,9,0,30],[15,1,1,9,0,30]],tortext={"e":"tor_guss"},start=[9,8])
um("f_order",[1,2],{"w":["f_cool","open"]},[["clue","f_schluessel",7,8,"amboss","flag:solved_f_order&flag:f_kalt",["f_schl_t"],["give:big_key:1"]]]);M["f_order"]["tiles"]=["####################","#llllllllllllllllll#","#llllllllllllllllll#","#llll.llll.llll.lll#","#llllllllllllllllll#","....lllllllllllllll#","#..................#","#..................#","#..................#","#..................#","####################"]
um("f_lock",[0,1],{"s":["f_cool","open"],"n":["f_boss","boss"]})
um("f_boss",[0,0],{"s":["f_lock","open"]})

# ================================================================ Pyramide: Hinunter statt hinauf. Durch welches Loch du fällst, entscheidet, wo du landest
tx("sign_fall","Im Westen fällt, wer den Plan sucht. Im Osten, wer den Hammer sucht. In der Mitte, wer beides hat.","Fall in the west to seek the map. In the east to seek the hammer. In the middle once you have both.")
tx("sign_strahl","Ra schaut nur einmal am Tag herein. Dreh die Spiegel, bis sein Blick den Stein trifft.","Ra looks in but once a day. Turn the mirrors until his gaze meets the stone.")
weg_mit("p",("p_entry","p_hall","p_sand","p_mini","p_pegs","p_dark","p_snake","p_wall","p_boss"))
um("p_entry",[1,0],{"s":["sahran","open",24,24],"e":["p_hall","open"]})
R_("p_hall",[2,0],"""
####################
#..................#
#..................#
#...#..........#...#
#..................#
...................#
#..................#
#..gg....gg....gg..#
#..gg....gg....gg..#
#..................#
####################""",[["sign","sign_fall",10,4],["enemy","scarab",7,3],["enemy","mummy",13,5],["enemy","scarab",13,2]],{"w":["p_entry","open"]},unten="p_sand",loch=1,start=[4,5])
R_("p_sand",[2,1],"""
####################
#......#.....#.....#
#......#.....#.....#
#......#.....#.....#
#......#.....#.....#
#......P.gg..P......
#......#.gg..#.....#
#......#.....#.....#
#......#.....#.....#
#......#.....#.....#
####################""",[["leiter","leiter",2,2,"p_hall:2:4:s"],["leiter","leiter",17,2,"p_hall:17:4:s"],["chest","c5_map",4,4,"dmap",1],["enemy","echse",5,3],["enemy","worm",11,8],["enemy","scorpion",16,4]],{"e":["p_mini","open"]},unten="p_pegs",loch=1,start=[3,7])
um("p_mini",[3,1],{"w":["p_sand","open"]})
R_("p_pegs",[2,2],"""
####################
#..................#
#..................#
#..................#
#..................#
......#......#......
#..................#
#..................#
#..................#
#..................#
####################""",[["lens","d",3,1],["prism","0",3,7],["prism","0",8,7],["prism","1",8,3],["prism","1",5,3],["prism","1",15,3],["prism","1",15,8],["goal","",11,8],["sign","sign_strahl",12,2],["leiter","leiter",18,2,"p_sand:17:3:s"],["enemy","mummy",5,5],["enemy","kaktusling",12,6]],{"e":["p_dark","switch"],"w":["p_snake","open"]},start=[10,6])
um("p_dark",[3,2],{"w":["p_pegs","open"]},[["chest","c5_big",9,2,"big_key",1,"switch"]])
um("p_snake",[1,2],{"e":["p_pegs","open"],"w":["p_wall","open"]})
R_("p_wall",[0,2],"""
#########..#########
#..................#
#..................#
#########PP#########
#..................#
#...................
#..................#
#...#..........#...#
#..................#
#..................#
####################""",[["enemy","mummy",6,7],["enemy","scorpion",13,8],["leiter","leiter",1,4,"p_entry:13:7:s"],["chest","c5_pot",3,1,"potion_l",1]],{"e":["p_snake","open"],"n":["p_boss","boss"]},start=[10,7])
um("p_boss",[0,1],{"s":["p_wall","open"]})

# ================================================================ Sturm: Der Wind ist der Schlüssel. Gegen ihn kommt niemand an, mit ihm überall hin. Zustand s: weht nach 0 Osten, 1 Süden, 2 Westen, 3 Norden
tx("sign_fahne","Dreh die Fahne, und der Himmel dreht sich mit. Gegen den Sturm geht keiner. Mit ihm jeder.","Turn the vane, and the sky turns with it. No one walks against the storm. Everyone walks with it.")
tx("sign_absturz","Wer fällt, fällt ein Stockwerk. Mehr nicht. Wir sind ja keine Unmenschen.","Fall, and you fall one floor. No more. We are not monsters.")
fa=lambda x,y: hebel(x,y,"s",[[0,""],[1,""],[2,""],[3,""]],"sign_fahne","fahne")
weg_mit("s",("s_entry","s_hall","s_nest","s_mini","s_wind","s_leap","s_crys","s_mid","s_bridge","s_boss"))
nur("s_entry",cell=[1,4])
R_("s_hall",[1,3],"""
#########..#########
#gggggg##..##gggggg#
#gggggg##..##gggggg#
#gggggg##..##gggggg#
#####..........#####
....................
#####..........#####
#ggg#..........#ggg#
#ggg#..........#ggg#
#ggg#..........#ggg#
#########..#########""",[fa(12,7),["sign","sign_fahne",7,7],["enemy","harpy",8,5]],{"s":["s_entry","open"],"w":["s_wind","open"],"e":["s_nest","open"],"n":["s_mid","open"]},dz="s",winde={str(z):[[0,5,5,1,(-112 if z==2 else 112),0],[15,5,5,1,(112 if z==0 else -112),0],[9,0,2,4,0,(-112 if z==3 else 112)]] for z in range(4)},start=[9,8])
um("s_nest",[2,3],{"w":["s_hall","open"],"n":["s_mini","open"]},[fa(3,8)],dz="s")
um("s_mini",[2,2],{"s":["s_nest","open"]})
um("s_wind",[0,3],{"e":["s_hall","open"],"n":["s_leap","switch"]},[fa(17,3)],dz="s",wind=[],winde={"0":[[8,1,4,9,38,0]],"1":[[8,1,4,9,0,38]],"2":[[8,1,4,9,-38,0]],"3":[[8,1,4,9,0,-38]]})
R_("s_leap",[0,2],"""
#########..#########
#..................#
#..................#
#gggggggggggggggggg#
#gggggggggggggggggg#
#gggggggggggggggggg#
#gggggggggggggggggg#
#..................#
#..................#
#..................#
#########..#########""",[fa(4,8),fa(15,2),["enemy","harpy",13,8],["sign","sign_absturz",14,8]],{"s":["s_wind","open"],"n":["s_crys","open"]},dz="s",unten="s_wind",winde={"0":[[1,3,18,4,30,0]],"1":[[1,3,18,4,0,46]],"2":[[1,3,18,4,-30,0]],"3":[[1,3,18,4,0,-46]]},start=[9,8])
um("s_crys",[0,1],{"s":["s_leap","open"]},[["chest","c6_big",15,8,"big_key",1,"order"]])
R_("s_mid",[1,2],"""
#########..#########
#..................#
#gggggggggggggggggg#
#gggggggggggggggggg#
#ggggg........ggggg#
#ggggg........ggggg#
#gggggggggggggggggg#
#gggggggggggggggggg#
#..................#
#..................#
#########..#########""",[fa(3,8),fa(16,1),["enemy","windmage",12,4]],{"s":["s_hall","open"],"n":["s_bridge","open"]},dz="s",unten="s_hall",winde={"0":[[1,2,18,6,34,0]],"1":[[1,2,18,6,0,40]],"2":[[1,2,18,6,-34,0]],"3":[[1,2,18,6,0,-40]]},start=[9,8])
um("s_bridge",[1,1],{"s":["s_mid","open"],"n":["s_boss","boss"]},[fa(4,8)],dz="s",unten="s_mid",wind=[],winde={"0":[[1,3,18,4,30,0]],"1":[[1,3,18,4,0,34]],"2":[[1,3,18,4,-30,0]],"3":[[1,3,18,4,0,-34]]})
um("s_boss",[1,0],{"s":["s_bridge","open"]})

# ================================================================ Seelen: Jeder Raum steht zweimal da, bei den Lebenden und bei den Toten. Zustand v: 0 lebend, 1 tot
tx("spiegel_t","Dein Spiegelbild winkt. Du hast nicht gewinkt.","Your reflection waves. You did not.")
tx("sign_welten","Ein Licht von hier, eines von drüben. Dann öffnet sich der Weg.","One light from this side, one from the other. Then the way will open.")
tx("tor_welten","Zwei Flammen sind in die Tür geritzt. Eine steht auf dem Kopf.","Two flames are carved into the door. One of them is upside down.")
tx("sign_drueben","Was hier Mauer ist, ist drüben vielleicht nur Erinnerung.","What is a wall here may be no more than a memory over there.")
sp=lambda x,y: hebel(x,y,"v",[[0,""],[1,""]],"spiegel_t","seelenspiegel")
weg_mit("v",("v_entry","v_hall","v_lights","v_choir","v_mini","v_mid","v_veil","v_push","v_bridge","v_boss"))
nur("v_entry",cell=[1,4])
R_("v_hall",[1,3],"""
#########..#########
#..............#...#
#..............#...#
#..............#...#
#..............#...#
...............#....
#..............#...#
#..............#...#
#..............#...#
#..............#...#
#########..#########""",[sp(10,3),["sign","sign_welten",7,3],["enemy","mushling",12,7,"dz:v:0"],["enemy","ghost",6,7,"dz:v:1"],["enemy","ghost",13,4,"dz:v:1"]],{"s":["v_entry","open"],"w":["v_lights","open"],"e":["v_choir","open"],"n":["v_mid","wenn:flag:solved_v_lights&flag:v_chor"]},{1:"""
#########..#########
#...#..............#
#...#..............#
#...#..............#
#...#..............#
....#...............
#...#..............#
#...#..............#
#...#..............#
#...#..............#
#########..#########"""},dz="v",tortext={"n":"tor_welten"},start=[9,8])
um("v_lights",[0,3],{"e":["v_hall","open"]})
um("v_choir",[2,3],{"w":["v_hall","open"],"n":["v_mini","open"]},clear_flag="v_chor")
um("v_mini",[2,2],{"s":["v_choir","open"]})
R_("v_mid",[1,2],"""
#########..#########
#..................#
####################
#..................#
#..................#
...................#
#..................#
#..................#
#..................#
#..................#
#########..#########""",[sp(13,6),sp(2,7),["sign","sign_drueben",6,7],["enemy","mushling",7,4,"dz:v:0"],["enemy","wraith",7,5,"dz:v:1"],["enemy","ghost",14,8,"dz:v:1"]],{"s":["v_hall","open"],"w":["v_veil","open"],"n":["v_bridge","open"]},{1:"""
#########..#########
#...#..............#
#...#..............#
#...#..............#
#...#..............#
....#..............#
#...#..............#
#...#..............#
#...#..............#
#...#..............#
#########..#########"""},dz="v",start=[9,8])
um("v_veil",[0,2],{"e":["v_mid","open"],"n":["v_push","open"]})
R_("v_push",[0,1],"""
####################
#..................#
#..................#
#..................#
###v###.####.###v###
#..................#
#####..............#
#...#..............#
#...#..............#
#...#..............#
#########..#########""",[["block","",7,2],["block","",12,2],["plate","",7,7],["plate","",12,7],sp(16,8),["enemy","mushling",14,6,"dz:v:0"],["enemy","ghost",13,6,"dz:v:1"],["chest","c7_big",2,8,"big_key",1,"switch"],["chest","c7_shard",10,1,"star_shard",1]],{"s":["v_veil","open"]},{1:"""
####################
#..................#
#..................#
#..................#
###v###v####v###v###
#..................#
#..................#
#...#..............#
#..................#
#...#..............#
#########..#########"""},dz="v",start=[9,8])
um("v_bridge",[1,1],{"s":["v_mid","open"],"n":["v_boss","boss"]})
nur("v_boss",cell=[1,0])

# ================================================================ Festung: Hier gibt es keine Schlüssel. Hier gibt es Freunde
tx("tor_freunde","Zwei Riegel, beide auf der anderen Seite. Allein ist da nichts zu machen.","Two bolts, both on the other side. There's nothing to be done alone.")
tx("tor_freunde2","Hinter dem Tor scharrt etwas. Oder jemand.","Something scrapes behind the gate. Or someone.")
def fr(k,look,erst,dann,show=()):
    N["fr_"+k]={"look":look,"rules":[{"if":["!flag:fr_"+k],"say":[tx("fr_%s_%d"%(k,i),*t) for i,t in enumerate(erst)],"do":["flag:fr_"+k]},{"say":[tx("fr_%s_x"%k,*dann)]}],"show":["quest:main8=1"]+list(show)};L["n_fr_"+k]=list(L.get("n_"+look,["Tamo","Tamo"]))
fr("liora","liora",[("Psst. Hier oben war ein Fenster offen. Also, jetzt ist es offen.","Psst. There was an open window up here. Well, it's open now."),("Das Tor in der Halle hat zwei Riegel. Meinen hab ich schon. Den anderen macht Wanda. Mit Schwung.","The gate in the hall has two bolts. I've done mine. Wanda is doing the other. With gusto.")],("Geh schon. Ich passe auf, dass keiner auf uns aufpasst.","Go on. I'll make sure nobody is watching us."))
fr("wanda","wanda",[("Hoppla! Falsche Etage. Oder genau die richtige?","Whoops! Wrong floor. Or exactly the right one?"),("Den Riegel hab ich mit dem Anker aufgezogen. Den Rest der Wand leider auch. Fällt hier keinem auf.","I pulled the bolt open with the anchor. And the rest of the wall, sadly. Nobody will notice around here.")],("Falls du runtermusst: Ich parke direkt vor dem Fenster. Ungefähr.","If you need to get down: I'm parked right outside the window. Roughly."))
fr("eldrin","eldrin",[("Dieses Schloss hat Aldric gebaut. Man erkennt es daran, dass es klemmt.","Aldric built this lock. You can tell because it sticks."),("Ich habe ihm hundertmal gesagt: Öl, Aldric. So. Offen. Er hätte jetzt gelacht.","I told him a hundred times: oil, Aldric. There. Open. He would be laughing now.")],("Oben wartet Arvand. Ich habe ihm das Schachspielen beigebracht. Bring ihn mir zurück, wenn es geht.","Arvand is waiting up there. I taught him chess. Bring him back to me, if you can."),["flag:solved_m_ice"])
fr("tamo","tamo",[("Ich bin durchs Gitter gekrochen! Ich bin der Einzige, der durchpasst!","I crawled through the bars! I'm the only one who fits!"),("Der Riegel war ganz unten. Als hätten sie ihn extra für mich gebaut. Sag Liora nichts, ja?","The bolt was right at the bottom. As if they'd built it just for me. Don't tell Liora, okay?")],("Ich versteck mich jetzt wieder. Such mich nicht! … Doch, später.","I'm going to hide again now. Don't look for me! … Well, later."),["flag:m_leer"])
weg_mit("m",("m_entry","m_hall","m_lava","m_sky","m_mid","m_ice","m_elite","m_veil","m_throne","m_core"))
nur("m_entry",cell=[1,5])
um("m_hall",[1,4],{"s":["m_entry","open"],"w":["m_lava","open"],"e":["m_sky","open"],"n":["m_mid","wenn:flag:fr_liora&flag:fr_wanda"]},tortext={"n":"tor_freunde"})
um("m_lava",[0,4],{"e":["m_hall","open"]},[["npc","fr_liora",2,4]])
um("m_sky",[2,4],{"w":["m_hall","open"]},[["npc","fr_wanda",17,4]])
um("m_mid",[1,3],{"s":["m_hall","open"],"e":["m_elite","open"],"w":["m_ice","open"],"n":["m_veil","wenn:flag:fr_eldrin&flag:fr_tamo"]},tortext={"n":"tor_freunde2"})
um("m_ice",[0,3],{"e":["m_mid","open"]},[["npc","fr_eldrin",9,2]])
um("m_elite",[2,3],{"w":["m_mid","open"]},[["npc","fr_tamo",10,3]],clear_flag="m_leer")
um("m_veil",[1,2],{"s":["m_mid","open"],"n":["m_throne","open"]})
nur("m_throne",cell=[1,1]);nur("m_core",cell=[1,0])
