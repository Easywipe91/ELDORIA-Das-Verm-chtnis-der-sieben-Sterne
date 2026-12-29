"""Fünf optionale Dungeons (0.11.0). Wird von gen_data.py mit dessen Namen ausgeführt.
Neue Objekte: cave (Eingang mit Bedingung), vault (versiegelte Truhe), lens/prism/goal (Lichtstrahl),
moon (Mondschalter) mit den Kacheln M (fest bei Vollmond) und N (fest bei Neumond), glass (Sanduhr)."""
def cave(k,look,x,y,cond,text,to): # Eingang in der Oberwelt; zurück kommt man auf dem Feld davor heraus
    m=M[k];t=m["tiles"]
    for yy in(y,y+1): t[yy]=t[yy][:x]+"."+t[yy][x+1:]
    m["ent"].append(["cave",look,x,y,cond,text,[to,9,8]])
    M[to]["doors"]["s"]=[k,"open",x,y+1]
def solo(rid,cell,walls,ent,doors,**kw): room(rid,cell,walls,ent,doors,**kw)
# ----- Höhle der Kristalle (Frostpfad) -----
DUN={"area":"r_crys","theme":"temple","pal":"crystal","music":"deep","spike":"icespike","dark":"7078b0","beam":"c0b0ff","torch":0.9,"amb":"amb_cave"}
room("k_entry",[2,3],P,[["shrine","",16,5],["enemy","iceslime",6,4],["enemy","iceslime",12,3]],{"s":["frostpfad","open"],"n":["k_hall","open"]})
room("k_hall",[2,2],P,[["enemy","golem",7,4],["enemy","frostmage",13,6],["vault","o1_vault",10,5,"artifact",1]],{"s":["k_entry","open"],"w":["k_prism","open"],"e":["k_lake","open"],"n":["k_boss","boss"]})
room("k_prism",[1,2],[(12,2),(13,2)],[["lens","r",2,2],["prism","0",9,2],["prism","0",9,8],["prism","1",16,8],["prism","0",16,4],["goal","",12,4],["sign","sign_prism",14,9],["enemy","iceslime",6,6],["chest","o1_ray",5,4,"ray",1,"switch"],["chest","o1_key",3,8,"vault_key",1,"switch"]],{"e":["k_hall","open"]})
room("k_lake",[3,2],[(14,3),(13,8)],[["block","",6,3],["plate","",13,7],["sign","sign_block_ice",3,8],["enemy","golem",16,6],["enemy","iceslime",15,2],["chest","o1_big",17,8,"big_key",1,"switch"],["chest","o1_flask",17,2,"mana_flask",1,"clear"],["chest","o1_shard",3,2,"star_shard",1]],{"w":["k_hall","open"]},tiles=[("i",[(x,y) for x in range(5,14) for y in range(2,9) if (x,y) not in((13,8),)])])
room("k_boss",[2,1],[],[["boss","vitra",10,4]],{"s":["k_hall","open"]},boss_music="boss2",victory=["give:elem_crystal:3","give:star_dust:3","coins:90","victory:elem_crystal"],victory_say=["vitra_done"])
# ----- Grabmal der Könige (Sahran) -----
DUN={"area":"r_tomb","theme":"temple","pal":"tomb","music":"tomb","spike":"sandspike","dark":"786c80","beam":"a08cb0","torch":0.7,"amb":"amb_cave"}
room("g_entry",[2,3],P,[["shrine","",16,5],["enemy","scarab",6,4],["enemy","scarab",13,3]],{"s":["sahran","open"],"n":["g_hall","open"]})
room("g_hall",[2,2],P,[["enemy","mummy",7,4],["enemy","skeleton",13,6],["enemy","mummy",13,3],["vault","o2_vault",10,5,"artifact",1]],{"s":["g_entry","open"],"w":["g_weight","open"],"e":["g_maze","open"],"n":["g_boss","boss"]})
room("g_weight",[1,2],[(10,3),(10,7),(5,5),(15,5)],[["block","",7,3],["block","",7,7],["plate","",13,3],["plate","",13,7],["sign","sign_block",16,8],["enemy","mummy",12,5],["chest","o2_blade",3,2,"broken_blade",1,"switch"],["chest","o2_big",3,8,"big_key",1,"switch"]],{"e":["g_hall","open"]})
G_=["....#....#........","....#....#.####.#.",".##.#.##.#....#.#.",".#....#..####.#.#.",".#.####.....#.#.#.",".#....#####.#.###.",".####.....#.#.....",".#..#.###.#.#####.","...##...#........."]
room("g_maze",[3,2],[(x+1,y+1) for y,r in enumerate(G_) for x,c in enumerate(r) if c=="#"],[["sign","sign_maze",3,2],["enemy","ghost",7,2],["enemy","ghost",12,6],["chest","o2_flask",18,1,"mana_flask",1],["chest","o2_key",15,1,"vault_key",1],["chest","o2_shard",9,4,"star_shard",1]],{"w":["g_hall","open"]},dark="181420")
room("g_boss",[2,1],[],[["brazier","",3,3],["brazier","",16,3],["brazier","",3,7],["brazier","",16,7],["boss","nefrun",10,4]],{"s":["g_hall","open"]},dark="3c3448",boss_music="boss2",victory=["give:gem:2","give:amu_guard:1","coins:150","victory:gem"],victory_say=["nefrun_done"])
# ----- Vergessene Mine (Aschenlande) -----
DUN={"area":"r_mine","theme":"temple","pal":"mine","music":"forge","spike":"rockspike","dark":"80746c","beam":"ffc890","torch":1.0,"amb":"amb_cave"}
room("n_entry",[2,3],P,[["shrine","",16,5],["enemy","firebat",6,4],["enemy","lavagolem",13,3]],{"s":["aschenlande","open"],"n":["n_hall","open"]})
room("n_hall",[2,2],P,[["enemy","raider",7,4],["enemy","raider",13,6],["enemy","firebat",13,3],["vault","o3_vault",10,5,"artifact",1]],{"s":["n_entry","open"],"w":["n_belt","open"],"e":["n_crack","open"],"n":["n_boss","boss"]})
room("n_belt",[1,2],[(14,3),(14,7),(5,3),(5,7)],[["block","",11,6],["plate","",11,2],["block","",8,4],["plate","",8,8],["sign","sign_belt",16,8],["enemy","firebat",9,5],["chest","o3_key",3,5,"vault_key",1,"switch"],["chest","o3_shard",2,2,"star_shard",1],["chest","o3_ore",2,8,"star_ore",3]],{"e":["n_hall","open"]},wind=[[10,1,3,9,0,34],[7,1,3,9,0,-34]])
room("n_crack",[3,2],[(6,y) for y in range(1,10) if y!=5]+[(12,y) for y in range(1,10) if y!=5]+[(x,5) for x in range(13,19)],[["sign","sign_crack",3,3],["chest","o3_bomb",3,7,"bomb",5],["enemy","lavagolem",9,3],["chest","o3_earth",9,8,"earth",1],["chest","o3_big",17,3,"big_key",1],["chest","o3_flask",17,7,"mana_flask",1]],{"w":["n_hall","open"]},crack=[(6,5)],tiles=[("P",[(12,3),(12,7)]),("#",[(12,5)])])
room("n_boss",[2,1],[],[["boss","grahl",10,4]],{"s":["n_hall","open"]},boss_music="boss2",victory=["give:star_ore:4","give:gem:1","coins:140","victory:star_ore"],victory_say=["grahl_done"])
# ----- Mondbrunnen (Mondhain) -----
DUN={"area":"r_well","theme":"temple","pal":"moon","music":"moontown","spike":"soulspike","dark":"7c88c8","beam":"d0e0ff","torch":0.8,"amb":"amb_cave"}
room("b_entry",[2,3],[],[["shrine","",10,4],["enemy","mushling",4,4],["enemy","mushling",15,4]],{"s":["mondhain","open"],"n":["b_hall","open"]},water=[(3,7),(4,7),(3,8),(4,8),(15,7),(16,7),(15,8),(16,8)])
room("b_hall",[2,2],P,[["enemy","soulknight",7,4],["enemy","ghost",13,6],["enemy","wraith",13,3],["vault","o4_vault",10,5,"artifact",1]],{"s":["b_entry","open"],"w":["b_phase","open"],"e":["b_tide","open"],"n":["b_boss","boss"]})
room("b_phase",[1,2],[],[["moon","",16,3],["moon","",12,3],["moon","",8,3],["moon","",3,5],["sign","sign_moon",17,8],["enemy","ghost",12,7],["enemy","mushling",8,7],["chest","o4_cloak",3,2,"light_cloak",1],["chest","o4_key",3,8,"vault_key",1]],{"e":["b_hall","open"]},tiles=[("M",[(x,y) for x in(6,14) for y in range(1,10)]),("N",[(10,y) for y in range(1,10)])])
room("b_tide",[3,2],[(x,5) for x in range(6,14)],[["moon","",3,2],["moon","",3,8],["block","",6,3],["block","",6,7],["plate","",12,3],["plate","",12,7],["sign","sign_block",16,5],["enemy","wraith",15,3],["enemy","soulknight",15,7],["chest","o4_big",17,8,"big_key",1,"switch"],["chest","o4_flask",17,2,"mana_flask",1,"switch"],["chest","o4_shard",18,5,"star_shard",1]],{"w":["b_hall","open"]},tiles=[("M",[(9,y) for y in(1,2,3,4)]),("N",[(9,y) for y in(6,7,8,9)])])
room("b_boss",[2,1],[],[["boss","lunara",10,4]],{"s":["b_hall","open"]},boss_music="boss2",victory=["give:ess_light:3","give:elixir:1","coins:180","victory:ess_light"],victory_say=["lunara_done"])
# ----- Turm der Prüfungen (Himmelsinseln) -----
DUN={"area":"r_tower","theme":"temple","pal":"star","music":"storm","spike":"bolt_spike","dark":"8c90b8","beam":"ffe8b0","torch":0.9,"amb":"amb_wind"}
room("y_entry",[2,5],P,[["shrine","",16,5],["sign","sign_tower",12,3],["vault","o5_vault",4,5,"artifact",1]],{"s":["himmel","open"],"n":["y_fight","open"]})
room("y_fight",[2,4],C,[["chest","o5_flask",10,5,"mana_flask",1,"clear"]],{"s":["y_entry","open"],"n":["y_riddle","open"]},waves=[["skyguard","skyguard","harpy"],["windmage","windmage","spirit","spirit"],["skyguard","harpy","harpy","windmage","skyguard"]],prize="ess_time",once=True)
room("y_riddle",[2,3],[(6,5),(13,5)],[["lens","r",2,7],["prism","1",5,7],["prism","0",5,3],["prism","1",10,3],["prism","1",10,7],["prism","0",15,7],["prism","0",15,3],["goal","",17,3],["sign","sign_prism",3,9],["chest","o5_key",2,2,"vault_key",1,"switch"]],{"s":["y_fight","open"],"n":["y_leap","switch"]})
room("y_leap",[2,2],[],[["enemy","harpy",10,6],["chest","o5_shard",2,2,"star_shard",1],["chest","o5_pot",17,2,"elixir",1]],{"s":["y_riddle","open"],"n":["y_time","open"]},tiles=[("g",[(x,y) for x in range(1,19) for y in(6,7)]+[(x,3) for x in range(1,19)]+[(x,y) for x in(5,6,13,14) for y in(1,2)])],wind=[[1,6,18,2,-20,0],[1,3,18,1,20,0]])
room("y_time",[2,1],[(5,4),(5,6),(14,4),(14,6),(9,5),(10,5)],[["glass","",10,8]],{"s":["y_leap","open"],"n":["y_boss","switch"]},race={"time":15,"points":[[16,8],[17,2],[10,3],[3,2],[3,8],[10,6]],"solve":True,"prize":"star_dust"},tiles=[("g",[(12,1),(12,2),(12,3),(7,1),(7,2),(7,3)])])
room("y_boss",[2,0],[],[["boss","astraios",10,4]],{"s":["y_time","open"]},boss_music="finale",victory=["give:star_robe:1","give:ess_time:2","coins:220","victory:star_robe"],victory_say=["astraios_done"])
cave("frostpfad","cave_ice",40,5,"flag:boss_aion","cave_k","k_entry")
cave("sahran","cave_tomb",38,7,"has:ruin_key:1","cave_g","g_entry")
cave("aschenlande","cave_mine",43,9,"has:old_seal:1","cave_n","n_entry")
cave("mondhain","cave_well",18,3,"flag:boss_veyra","cave_b","b_entry")
cave("himmel","cave_tower",36,17,"flag:boss_zephar","cave_y","y_entry")
M["sahran"]["ent"]+=[["chest","frag1",4,13,"key_frag",1],["chest","frag2",31,12,"key_frag",1]]
M["oase"]["ent"]+=[["chest","frag3",2,8,"key_frag",1]]
OPT_START={"k_boss":[10,8],"g_maze":[1,5],"g_weight":[17,5],"n_belt":[17,5],"n_crack":[2,5],"b_entry":[9,8],"b_phase":[17,5],"b_tide":[2,5],"k_prism":[17,5],"k_lake":[2,5],"y_riddle":[9,8],"y_leap":[9,9],"y_time":[8,8],"y_boss":[9,8],"n_boss":[9,8],"g_boss":[9,8],"b_boss":[9,8],"y_fight":[9,8],"y_entry":[9,8]}
for k,v in OPT_START.items(): M[k]["start"]=v
L.update({"r_crys":["Höhle der Kristalle","Crystal Cave"],"r_tomb":["Grabmal der Könige","Tomb of Kings"],"r_mine":["Vergessene Mine","Forgotten Mine"],"r_well":["Mondbrunnen","Moonwell"],"r_tower":["Turm der Prüfungen","Tower of Trials"],
"b_vitra":["Vitra, das Herz im Kristall","Vitra, Heart in Crystal"],"b_nefrun":["Nefrun, der vergessene König","Nefrun, the Forgotten King"],"b_grahl":["Grahl, der Minenschlund","Grahl, Maw of the Mine"],"b_lunara":["Lunara, das Spiegelbild","Lunara, the Reflection"],"b_astraios":["Astraios, der Prüfer","Astraios, the Examiner"],
"intro_vitra":["Ein Herz aus Kristall schlägt im Eis. Nur Licht zerspringt die Splitter, die es schützen!","A heart of crystal beats in the ice. Only light shatters the shards that guard it!"],
"intro_nefrun":["Nefrun: „Wer nannte einst meinen Namen?“ In der Finsternis ist er unberührbar. Entzünde die Schalen!","Nefrun: 'Who once spoke my name?' In darkness he cannot be touched. Light the braziers!"],
"intro_grahl":["Der Boden bebt. Reißt der Schlund sein Maul auf, wirf ihm eine Bombe hinein! Auch bebende Erde schmeckt ihm nicht.","The ground shakes. When the maw opens wide, feed it a bomb! Quaking earth upsets it too."],
"intro_lunara":["Lunara: „Welche von uns ist wahr?“ Achte darauf, wer einen Schatten wirft!","Lunara: 'Which of us is real?' Watch for the one who casts a shadow!"],
"intro_astraios":["Astraios: „Zeig, was du gelernt hast.“ Brich Feuer mit Frost, Frost mit Feuer und Schatten mit Licht!","Astraios: 'Show what you have learned.' Break fire with frost, frost with fire, and shadow with light!"],
"vitra_done":["Das Kristallherz zerfällt in tausend Farben. Tief im Eis klingt ein Kinderlied nach.","The crystal heart breaks into a thousand colors. Deep in the ice, a children's song lingers."],
"nefrun_done":["Nefrun: „Nefrun … ja. So hieß ich. Danke, dass du es laut gesagt hast.“","Nefrun: 'Nefrun … yes. That was my name. Thank you for saying it aloud.'"],
"grahl_done":["Der Schlund sinkt in den Stein zurück. Zwischen seinen Zähnen funkelt Sternenerz.","The maw sinks back into the rock. Star ore glitters between its teeth."],
"lunara_done":["Lunara: „Du hast hingesehen, statt zu raten.“ Der Brunnen leuchtet wieder klar.","Lunara: 'You looked instead of guessing.' The well shines clear again."],
"astraios_done":["Astraios: „Bestanden. Trag die Robe derer, die vor dir kamen. Und trag sie besser.“","Astraios: 'You passed. Wear the robe of those who came before you. And wear it better.'"],
"cave_k":["Eine dicke Eiswand. Dahinter glitzert etwas. Solange die Zeit hier gefroren ist, taut sie nicht.","A thick wall of ice. Something glitters behind it. It won't thaw while time is frozen here."],
"cave_g":["Ein Grabtor mit einem dreiteiligen Schloss. Die Bruchstücke des Schlüssels liegen wohl in der Wüste und in der Oase.","A tomb gate with a three-part lock. The pieces of its key must lie in the desert and the oasis."],
"cave_n":["Ein versiegelter Stollen. Hier fehlt das Siegel der Minengilde. Vielleicht weiß ein Händler mehr.","A sealed mine shaft. The miners' guild seal is missing. Perhaps a merchant knows more."],
"cave_b":["Ein alter Brunnen. Das Wasser ist trüb vor Kummer. Erst müssen die Seelen im Tempel Ruhe finden.","An old well. Its water is clouded with sorrow. The souls in the temple must find rest first."],
"cave_y":["Ein Turm ohne Tür. „Komm wieder, wenn der Sturm sich gelegt hat“, steht im Stein.","A tower without a door. 'Return when the storm has calmed' is carved in the stone."],
"sign_prism":["Licht folgt den Prismen. Dreh sie, bis der Strahl den Kristall trifft.","Light follows the prisms. Turn them until the beam reaches the crystal."],"sign_maze":["Hier unten hilft eine Laterne. Torben verkauft welche.","A lantern helps down here. Torben sells them."],"sign_belt":["Die Bänder laufen noch. Schieb die Blöcke auf die Platten.","The belts still run. Push the blocks onto the plates."],"sign_crack":["Vorsicht, brüchiger Stein! Sprengen erlaubt.","Beware, brittle rock! Blasting permitted."],"sign_moon":["Mal steht der Mond voll, mal gar nicht. Berühre den Mondstein.","Sometimes the moon is full, sometimes gone. Touch the moonstone."],"sign_tower":["Vier Prüfungen: Kampf, Rätsel, Sprung, Zeit. Und dann ich.","Four trials: battle, riddle, leap, time. And then me."],
"vault_locked":["Eine versiegelte Truhe. Der Schatzkammer-Schlüssel muss hier irgendwo sein.","A sealed chest. The vault key must be somewhere in here."],"moon_block":["Der Mondstein flackert. Etwas steht im Weg.","The moonstone flickers. Something is in the way."],"trial_time":["Die Sanduhr läuft! Berühre alle Sterne, bevor sie leer ist.","The hourglass is running! Touch every star before it runs out."],"trial_won":["Prüfung bestanden.","Trial passed."],
"torben_seal":["Das hier lag bei einer Lieferung aus den Aschenlanden. Ein Siegel der Minengilde. Nimm du es, mir bringt es nur Ärger.","This came with a delivery from the Ashlands. A seal of the miners' guild. You take it, it only brings me trouble."],
"learn_ray":["Lichtstrahl: durchdringt alles in einer Linie, weckt Kristalle.","Light ray: pierces everything in a line, wakes crystals."],"learn_earth":["Erdspalte: ein laufender Riss. Zerstört Risswände und Pflöcke.","Earth rift: a running crack. Destroys brittle walls and pegs."],"learn_light_cloak":["Lichtmantel: Ausweichen blendet Gegner in der Nähe.","Cloak of Light: dodging dazzles nearby foes."],"learn_broken_blade":["Zerbrochene Klinge: jeder Treffer gibt Magie zurück.","Broken Blade: every hit restores magic."]})
