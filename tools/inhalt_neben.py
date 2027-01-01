# Vier Nebentempel mit eigener Idee (der Turm der Prüfung hatte schon eine). Läuft nach inhalt_tempel.py im selben Namensraum.
#   Kristallhöhle: Kael und sein Spiegelbild. Königsgrab: Statuen, die nur gehen, wenn man wegsieht.
#   Mine: Grubenbahn mit Weichen. Mondbrunnen: Es geht hinab, der Mond gibt den Schacht frei.
def ohne_chest(rid,*k): return [e for e in M[rid]["ent"] if e[0]!="chest" or e[1] in k]

# Waldtempel nach dem Sieg: jeder Weg offen
for k_,v_ in LAGEN.items():
    if k_.startswith("t_"): v_["2"]=["".join("." if "." in(a,b) else a for a,b in zip(x_,y_)) for x_,y_ in zip(M[k_]["tiles"],v_["1"])]
# ================================================================ Kristallhöhle
tx("sign_zwilling","Hier geht niemand allein. Geh du, so geht auch er. Steht ihr beide richtig, öffnet sich das Eis.","No one walks alone here. Where you go, he goes too. When both of you stand right, the ice will open.")
tx("sign_zwilling2","Er stößt an Dinge, an die du nicht stößt. Das ist sein Pech und dein Glück.","He bumps into things you don't. That's his bad luck and your good fortune.")
weg_mit("k",("k_entry","k_hall","k_prism","k_lake","k_boss"))
R_("k_hall",[2,2],"""
#########..#########
#..................#
#........##.....#..#
#........##........#
#........##........#
.........##.........
#........##........#
#........##........#
#..................#
#..................#
#########..#########""",[["zwilling","",10,0],["plate","",3,2],["plate","",16,3],["sign","sign_zwilling",7,8],["enemy","frostmage",13,6],["vault","o1_vault",5,5,"artifact",1]],{"s":["k_entry","open"],"w":["k_prism","open"],"e":["k_lake","switch"],"n":["k_boss","boss"]},start=[9,8])
R_("k_lake",[3,2],"""
####################
#........##........#
#.#......##........#
#....#...##........#
#........##........#
.........##......#.#
#........##.#......#
#........##........#
#........##........#
#........##........#
####################""",[["zwilling","",10,0],["plate","",4,3],["plate","",13,6],["sign","sign_zwilling2",7,6],["chest","o1_big",7,8,"big_key",1,"switch"],["chest","o1_flask",7,1,"mana_flask",1,"switch"],["chest","o1_shard",4,1,"star_shard",1],["npc","kid1",8,4]],{"w":["k_hall","open"]},start=[2,5])

# ================================================================ Königsgrab
tx("sign_waechter","Sie gehen nur, wenn du nicht hinsiehst. Lass sie gehen. Bis auf ihren Platz.","They only walk when you are not looking. Let them walk. All the way to their places.")
weg_mit("g",("g_entry","g_hall","g_weight","g_maze","g_boss"))
R_("g_hall",[2,2],"""
#########..#########
#..................#
#..................#
#...#..........#...#
#..................#
....................
#..................#
#...#..........#...#
#..................#
#..................#
#########..#########""",[["waechter","",10,3],["plate","",14,6],["sign","sign_waechter",7,8],["enemy","mummy",3,8],["vault","o2_vault",3,2,"artifact",1]],{"s":["g_entry","open"],"w":["g_weight","open"],"e":["g_maze","switch"],"n":["g_boss","boss"]},start=[9,8])
R_("g_weight",[1,2],"""
####################
#..................#
#..................#
#...#..........#...#
#..................#
#......#....#.......
#..................#
#...#..........#...#
#..................#
#..................#
####################""",[["waechter","",3,5],["waechter","",9,2],["plate","",13,3],["plate","",13,7],["chest","o2_blade",2,2,"broken_blade",1,"switch"],["chest","o2_big",2,8,"big_key",1,"switch"]],{"e":["g_hall","open"]},start=[17,5])
M["g_maze"]["ent"]=[e for e in M["g_maze"]["ent"] if not(e[0]=="enemy" and e[2]==7)]+[["waechter","",7,2]]

# ================================================================ Mine
tx("sign_lore","Hebel stellen, einsteigen, festhalten. Kisten auf dem Gleis? Draufhauen, bevor sie dich hauen!","Set the lever, climb in, hold on. Crates on the track? Hit them before they hit you!")
weg_mit("n",("n_entry","n_hall","n_belt","n_crack","n_boss"))
R_("n_hall",[2,2],"""
#########..#########
#gggggg#....#gggggg#
#...ggg#....#ggg...#
#...ggg#gggg#ggg...#
#...gggggggggggg...#
....gggggggggggg....
#...gggggggggggg...#
#gggggggggggggggggg#
#..................#
#..................#
#########..#########""",[["lore","lore",9,8,{"0":[[9,8],[9,5],[4,5]],"1":[[9,8],[9,6],[15,6],[15,5]],"2":[[9,8],[9,3]]},"n",[[13,6],[9,4]]],["hebel","hn",6,8,"hebel","n",[[0,""],[1,""],[2,""]],"hebel_klemmt"],["sign","sign_lore",12,8],["enemy","raider",15,9],["vault","o3_vault",3,9,"artifact",1]],{"s":["n_entry","open"],"w":["n_belt","open"],"e":["n_crack","open"],"n":["n_boss","boss"]},start=[9,9],dark="a8988c")

# ================================================================ Mondbrunnen
tx("sign_schacht","Der Brunnen hat keinen Boden. Nur einen Mond. Dreh ihn, dann lässt er dich hinab.","The well has no bottom. Only a moon. Turn it, and it will let you down.")
weg_mit("b",("b_entry","b_hall","b_phase","b_tide","b_boss"))
R_("b_hall",[2,2],"""
####################
#..................#
#.MMMMM............#
#.MgggM........#...#
#.MgggM............#
..MgggM.............
#.MMMMM............#
#..............#...#
#..................#
#..................#
#########..#########""",[["moon","",10,4],["sign","sign_schacht",8,2],["enemy","soulknight",13,4],["enemy","ghost",13,7],["vault","o4_vault",16,2,"artifact",1]],{"s":["b_entry","open"],"w":["b_phase","open"]},unten="b_tide",loch=1,start=[9,8])
R_("b_tide",[2,1],"""
#########..#########
#......M...........#
#......M...........#
#......M...........#
#......M...........#
#.....######.......#
#......N...........#
#......N...........#
#......N...........#
#......N...........#
####################""",[["moon","",2,2],["moon","",2,8],["moon","",15,5],["block","",5,3],["block","",5,7],["plate","",11,3],["plate","",11,7],["sign","sign_block",13,5],["leiter","leiter",1,5,"b_hall:8:7:s"],["enemy","wraith",15,3],["enemy","soulknight",15,7],["chest","o4_big",17,8,"big_key",1,"switch"],["chest","o4_flask",17,2,"mana_flask",1,"switch"],["chest","o4_shard",18,5,"star_shard",1]],{"n":["b_boss","boss"]},start=[3,5])
um("b_boss",[2,0],{"s":["b_tide","open"]})
