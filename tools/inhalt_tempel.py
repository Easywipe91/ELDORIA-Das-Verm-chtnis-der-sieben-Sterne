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
