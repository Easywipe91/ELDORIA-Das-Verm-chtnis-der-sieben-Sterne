"""Erzeugt data/*.json. Texte, Werte und Karten werden hier gepflegt."""
import json
L={
"title":["ELDORIA","ELDORIA"],"subtitle":["Das Vermächtnis der sieben Sterne","Legacy of the Seven Stars"],
"continue":["Fortsetzen","Continue"],"new":["Neues Spiel","New Game"],"load":["Spiel laden","Load Game"],"settings":["Einstellungen","Settings"],"credits":["Credits","Credits"],"quit":["Beenden","Quit"],"back":["Zurück","Back"],
"resume":["Weiter","Resume"],"inventory":["Inventar","Inventory"],"quests":["Questlog","Quest Log"],"map":["Karte","Map"],"save":["Speichern","Save"],"to_menu":["Zum Hauptmenü","Main Menu"],
"slot":["Platz","Slot"],"empty":["leer","empty"],"saved":["Gespeichert.","Saved."],"save_failed":["Speichern fehlgeschlagen!","Save failed!"],
"music":["Musik","Music"],"effects":["Effekte","Effects"],"language":["Sprache: Deutsch","Language: English"],"deadzone":["Totzone","Dead zone"],"vibration":["Vibration","Vibration"],"shake":["Wackeln","Screen shake"],"difficulty":["Schwierigkeit","Difficulty"],"easy":["Leicht","Easy"],"normal":["Normal","Normal"],"hard":["Schwer","Hard"],"on":["an","on"],"off":["aus","off"],
"controls":["Steuerung","Controls"],"press_new":["Taste drücken…","Press a button…"],"reset":["Standard","Defaults"],
"act_attack":["Schwert","Sword"],"act_interact":["Interagieren","Interact"],"act_dodge":["Ausweichen","Dodge"],"act_item":["Item nutzen","Use item"],"act_cycle":["Item wechseln","Next item"],"act_shield":["Schild","Shield"],"act_inventory":["Inventar","Inventory"],"act_map":["Karte","Map"],"act_pause":["Pause","Pause"],"act_left":["Links","Left"],"act_right":["Rechts","Right"],"act_up":["Hoch","Up"],"act_down":["Runter","Down"],
"active":["Aktiv","Active"],"done":["Fertig","Completed"],"no_quests":["Noch keine Quests.","No quests yet."],
"got":["Erhalten","Obtained"],"locked":["Verschlossen. Ein Schlüssel fehlt.","Locked. You need a key."],"need_boss_key":["Dafür brauchst du den Großen Schlüssel.","You need the Big Key."],"full":["Davon kannst du nicht mehr tragen.","You can't carry any more."],"no_money":["Dafür fehlt dir etwas.","You're missing something."],"no_magic":["Keine Magie.","No magic."],
"game_over":["Kael ist gefallen…","Kael has fallen…"],"retry":["Vom letzten Speicherpunkt","From last save"],
"learn_spin":["Schwertwirbel gelernt! Voll aufladen, dann Ausweichen drücken.","Learned Spin Attack! Charge fully, then press Dodge."],
"open":["Öffnen","Open"],"nothing":["Nichts ausgerüstet","Nothing equipped"],
"r_hainfurt":["Hainfurt","Hainfurt"],"r_forest":["Flüsterpfad","Whisper Path"],"r_temple":["Waldtempel","Forest Temple"],
"credits_text":["Code, Pixelgrafik und Klänge: eigens für dieses Projekt mit Claude erstellt. Engine: Godot (MIT-Lizenz).","Code, pixel art and audio: made for this project with Claude. Engine: Godot (MIT license)."],
"n_mira":["Mira","Mira"],"n_torben":["Torben","Torben"],"n_fynn":["Fynn","Fynn"],"n_greta":["Greta","Greta"],"n_brom":["Brom","Brom"],"n_oskar":["Oskar","Oskar"],"n_lina":["Lina","Lina"],"n_rurik":["Rurik","Rurik"],"n_elira":["Elira","Elira"],
"intro1":["In der Nacht fiel ein Stern über Hainfurt.","One night a star fell over Hainfurt."],
"intro2":["„Kael … das Amulett … schütze es.“ Die Stimme deines Vaters.","'Kael … the amulet … protect it.' Your father's voice."],
"intro3":["Schatten kamen. Morvath nahm Tante Mira mit sich.","Shadows came. Morvath carried off Aunt Mira."],
"rurik1":["Kael! Nimm Schwert und Schild. Im Waldtempel im Nordosten liegt ein Siegel – dorthin zog der Schatten.","Kael! Take sword and shield. The shadow headed north-east, to the seal in the Forest Temple."],
"rurik2":["Folge dem Flüsterpfad. Sternenschreine speichern deinen Weg.","Follow the Whisper Path. Star shrines save your journey."],
"rurik3":["Du hast Dorngar besiegt? Dann gibt es Hoffnung für Mira.","You beat Dorngar? Then there is hope for Mira."],
"torben1":["Handel geht weiter, Angriff hin oder her.","Trade goes on, attack or not."],"torben2":["Der Wald ist still geworden. Gut fürs Geschäft!","The forest is quiet now. Good for business!"],
"greta1":["Bring mir 3 Schleimessenzen, dann braue ich dir etwas Feines.","Bring me 3 slime essences and I'll brew you something fine."],
"greta_wait":["Noch nicht genug Essenz, Liebes.","Not enough essence yet, dear."],
"greta_done":["Wunderbar! Ein großer Heiltrank und Münzen für dich.","Wonderful! A large potion and coins for you."],
"greta_after":["Ruh dich aus. So – wieder ganz gesund.","Rest a moment. There – good as new."],
"oskar1":["Mein Hund Flocke ist in den Wald gerannt! Findest du ihn?","My dog Flocke ran into the forest! Can you find him?"],
"oskar_wait":["Flocke liebt die Wiesen ganz im Osten.","Flocke loves the meadows far to the east."],
"oskar_done":["Flocke ist zurück! Nimm diesen Herzsplitter.","Flocke is back! Take this heart piece."],"oskar_after":["Flocke weicht mir nicht mehr von der Seite.","Flocke won't leave my side now."],
"dog_found":["Wuff! (Flocke läuft nach Hause.)","Woof! (Flocke runs home.)"],
"fynn1":["Ich wette, du schaffst keine 6 Gegner.","Bet you can't beat 6 enemies."],"fynn_wait":["Noch keine sechs! Weiterkämpfen.","Not six yet! Keep going."],"fynn_done":["Wow. Na gut, Wette verloren: 40 Münzen.","Wow. Fine, you win: 40 coins."],"fynn_after":["Wenn ich groß bin, werde ich wie du.","When I grow up I'll be like you."],
"lina1":["Man sagt, im Tempel seien Wände hohl. Bomben gibt's bei Torben.","They say some temple walls are hollow. Torben sells bombs."],"lina2":["Die Sterne leuchten wieder heller.","The stars shine brighter again."],
"brom1":["Ich bin Brom. Bring Eisen und Münzen, und deine Klinge wird besser.","I'm Brom. Bring iron and coins and your blade gets better."],
"elira1":["Ich bin Elira, Hüterin des Lichts. Das erste Siegel ist gerettet, Kael.","I am Elira, keeper of light. The first seal is safe, Kael."],
"elira2":["Morvath bringt Mira zu den Frostgipfeln. Der Weg dorthin öffnet sich bald. (Ende von Kapitel 1)","Morvath is taking Mira to the Frost Peaks. That road opens soon. (End of chapter 1)"],
"dog_found2":["Wuff!","Woof!"],"n_dog":["Flocke","Flocke"],"n_dog_home":["Flocke","Flocke"],"sign_village":["Hainfurt. Osten: Flüsterpfad.","Hainfurt. East: Whisper Path."],"sign_temple":["Waldtempel. Wer das Herz des Waldes weckt, sei gewarnt.","Forest Temple. Beware who wakes the heart of the forest."],
"sign_order":["Erst der Mond, dann die Sonne, dann der Stern.","First the moon, then the sun, then the star."],
"boss_intro":["Dorngar erwacht! Sein Auge ist seine Schwäche.","Dorngar awakens! His eye is his weakness."],"mini_intro":["Der Moosritter versperrt den Weg!","The Moss Knight bars the way!"],
"light":["Lichteffekte","Light effects"],"ambience":["Umgebung","Ambience"],"fullscreen":["Vollbild","Fullscreen"],"credits_font":["Titelschrift: Jersey 10 (SIL OFL 1.1)","Title font: Jersey 10 (SIL OFL 1.1)"],"house_locked":["Niemand öffnet.","Nobody answers."],"hint_controls":["Bewegen, Schwert, Ausweichen – Tasten siehe Pause > Steuerung.","Move, sword, dodge – see Pause > Controls for buttons."],
"forged":["Brom schwingt den Hammer. Fertig!","Brom swings his hammer. Done!"],"shop":["Laden","Shop"],"smithy":["Schmiede","Smithy"],"brew":["Kräuterküche","Herb Kitchen"],"owned":["schon da","owned"],
"tab_all":["Alles","All"],"tab_gear":["Ausrüstung","Gear"],"tab_items":["Items","Items"],"tab_quest":["Schätze","Treasures"],"use":["Benutzen","Use"],"equip":["Ausrüsten","Equip"],"equipped":["Ausgerüstet","Equipped"],
"rarity_0":["Gewöhnlich","Common"],"rarity_1":["Selten","Rare"],"rarity_2":["Legendär","Legendary"],"damage":["Schaden","Damage"],"flash":["Blitzeffekte","Flashes"],"time":["Spielzeit","Play time"],"autosaved":["Automatisch gespeichert","Autosaved"],"overwrite":["Überschreiben? Nochmal bestätigen.","Overwrite? Confirm again."],"corrupt":["Beschädigt","Corrupted"],"recovered":["Backup geladen.","Backup loaded."],
"act_aim":["Zielen","Aim"],"confirm":["Wählen","Select"],"unbound":["–","–"],"heart_up":["Ein neues Herz!","A new heart!"],"key_opened":["Aufgeschlossen.","Unlocked."],"locked_gate":["Ein Mechanismus hält das Gitter.","A mechanism holds the gate."],
"chapter":["Kapitel 1: Das erste Siegel","Chapter 1: The First Seal"],"end_title":["Ende von Kapitel 1","End of Chapter 1"],"you":["Du","You"],"home_rest":["Zuhause. Kael ruht sich aus.","Home. Kael takes a rest."],"wrong":["Die Kristalle verlöschen.","The crystals fade."],
"boss_done":["Das Siegel des Lichts ist gerettet.","The seal of light is safe."],
"boss_name":["Dorngar","Dorngar"],"mini_name":["Moosritter","Moss Knight"],
"buy":["Kaufen","Buy"],"sell":["Verkaufen","Sell"],"upgrade":["Eisenschwert schmieden","Forge iron sword"],"maxed":["Schon voll verbessert.","Fully upgraded."],
"q_main":["Das erste Siegel","The First Seal"],"q_main_0":["Sprich mit Rurik in Hainfurt.","Talk to Rurik in Hainfurt."],"q_main_1":["Erreiche den Waldtempel und besiege Dorngar.","Reach the Forest Temple and defeat Dorngar."],"q_main_2":["Kehre nach Hainfurt zurück und suche Elira.","Return to Hainfurt and find Elira."],
"q_herbs":["Gretas Rezept","Greta's Recipe"],"q_herbs_0":["Sammle 3 Schleimessenzen für Greta.","Collect 3 slime essences for Greta."],
"q_dog":["Verlorener Hund","Lost Dog"],"q_dog_0":["Finde Flocke am Flüsterpfad.","Find Flocke on the Whisper Path."],"q_dog_1":["Sag Oskar Bescheid.","Tell Oskar."],
"q_wager":["Fynns Wette","Fynn's Wager"],"q_wager_0":["Besiege 6 Gegner und sprich mit Fynn.","Defeat 6 enemies and talk to Fynn."],
}
# id: de, en, desc_de, desc_en, category, stack, buy, sell
I={
"sword":["Holzschwert","Wooden Sword","Deine erste Klinge.","Your first blade.","weapon",1,0,0],
"iron_sword":["Eisenschwert","Iron Sword","Stärker und weiter.","Stronger, longer.","weapon",1,0,0],
"shield":["Holzschild","Wooden Shield","Halten, um von vorn zu blocken.","Hold to block from the front.","equipment",1,0,0],
"lightbow":["Lichtbogen","Light Bow","Verschießt Lichtpfeile (2 Magie).","Fires light arrows (2 magic).","tool",1,0,0],
"bomb":["Bombe","Bomb","Sprengt rissige Wände.","Blows up cracked walls.","consumable",10,8,3],
"potion_s":["Kleiner Heiltrank","Small Potion","Heilt 2 Herzen.","Restores 2 hearts.","consumable",5,20,8],
"potion_l":["Großer Heiltrank","Large Potion","Heilt alles.","Restores all hearts.","consumable",3,60,25],
"mana_s":["Kleine Manaportion","Small Mana","Füllt 10 Magie.","Restores 10 magic.","consumable",5,25,10],
"slime":["Schleimessenz","Slime Essence","Wabbelig.","Wobbly.","material",99,0,4],
"iron":["Eisen","Iron","Für den Schmied.","For the smith.","material",99,30,12],
"iron_shield":["Eisenschild","Iron Shield","Blockt auch Magie.","Also blocks magic.","equipment",1,0,0],
"spin_scroll":["Wirbel-Schriftrolle","Spin Scroll","Voll aufladen, dann Ausweichen: Schwertwirbel.","Charge fully, then dodge: spin attack.","quest",1,0,0],
"heart_piece":["Herzsplitter","Heart Piece","4 ergeben ein Herz.","4 make a heart.","collectible",99,0,0],
"star_shard":["Sternensplitter","Star Shard","Funkelt leise.","Glimmers softly.","collectible",99,0,0],
"seal_light":["Siegel des Lichts","Seal of Light","Eines von sieben.","One of seven.","quest",1,0,0],
"key":["Kleiner Schlüssel","Small Key","Öffnet eine Tür.","Opens one door.","quest",9,0,0],
"big_key":["Großer Schlüssel","Big Key","Öffnet die Boss-Tür.","Opens the boss door.","quest",1,0,0],
"dmap":["Dungeonkarte","Dungeon Map","Zeigt alle Räume.","Shows all rooms.","quest",1,0,0],
"compass":["Kompass","Compass","Zeigt Truhen und Boss.","Shows chests and boss.","quest",1,0,0],
"amulet":["Sternenamulett","Star Amulet","Warm wie eine Hand.","Warm as a hand.","quest",1,0,0],
}
SRC={"sword":"rurik","shield":"rurik","iron_sword":"brom","iron_shield":"brom","lightbow":"t_mini","bomb":"torben","potion_s":"torben, greta","potion_l":"greta, torben","mana_s":"torben, drops","slime":"slime","iron":"chests, drops, torben","heart_piece":"oskar, t_order, dorngar","star_shard":"forest, t_order","key":"t_east, t_e2","big_key":"t_mini","dmap":"t_west","compass":"t_nw","spin_scroll":"t_e2","seal_light":"dorngar","amulet":"start"}
items={}
for k,v in I.items():
    L["i_"+k]=v[:2]; L["id_"+k]=v[2:4]
    items[k]={"category":v[4],"stack":v[5],"buy":v[6],"sell":v[7],"rarity":2 if k in("seal_light","amulet") else 1 if k in("iron_sword","iron_shield","lightbow","spin_scroll","star_shard","heart_piece","potion_l","big_key") else 0,"use":{"lightbow":"bow","bomb":"bomb","potion_s":"heal:4","potion_l":"heal:99","mana_s":"mana:10"}.get(k,""),"source":SRC.get(k,"")}
def dump(n,d): json.dump(d,open("data/%s.json"%n,"w"),ensure_ascii=False,indent=1)
dump("lang",L); dump("items",items)
dump("weapons",{
 "sword":{"damage":2,"reach":13,"width":14,"time":0.24,"active":[0.04,0.16],"recover":0.06,"knock":110,"charge":0.7,"charge_mult":2.0,"charge_reach":6,"spin_mult":2.0},
 "iron_sword":{"damage":3,"reach":15,"width":15,"time":0.22,"active":[0.03,0.15],"recover":0.05,"knock":130,"charge":0.65,"charge_mult":2.0,"charge_reach":7,"spin_mult":2.0},
 "lightbow":{"damage":3,"mana":2,"speed":190}})
dump("enemies",{
 "slime":{"hp":4,"speed":70,"damage":1,"ai":"hop","sight":80,"drop":"slime","chance":0.7},
 "wolf":{"hp":6,"speed":46,"damage":1,"ai":"lunge","sight":90,"drop":"iron","chance":0.4},
 "bat":{"hp":2,"speed":40,"damage":1,"ai":"flutter","sight":100,"drop":"mana_s","chance":0.2,"flying":True},
 "skeleton":{"hp":8,"speed":26,"damage":2,"ai":"sword","sight":110,"drop":"iron","chance":0.4},
 "archer":{"hp":5,"speed":28,"damage":1,"ai":"archer","sight":130,"drop":"mana_s","chance":0.4},
 "guard":{"hp":8,"speed":22,"damage":2,"ai":"guard","sight":100,"drop":"iron","chance":0.6},
 "mage":{"hp":6,"speed":20,"damage":2,"ai":"mage","sight":140,"drop":"mana_s","chance":0.6},
 "mini":{"hp":24,"speed":30,"damage":2,"ai":"knight","sight":400},
 "dorngar":{"hp":48,"speed":22,"damage":2,"ai":"boss","sight":400}})
dump("quests",{"main":{"stages":3},"herbs":{"stages":1},"dog":{"stages":2},"wager":{"stages":1}})

# Dialogregeln: erste passende Regel gilt. if = Bedingungen, do = Folgen
N={
"rurik":{"look":"rurik","rules":[
 {"if":["quest:main=0"],"say":["rurik1","rurik2"],"do":["give:sword:1","give:shield:1","quest:main:1"]},
 {"if":["quest:main=1"],"say":["rurik2"]},{"say":["rurik3"]}]},
"torben":{"look":"torben","rules":[{"if":["flag:boss_dorngar"],"say":["torben2"],"do":["shop:torben"]},{"say":["torben1"],"do":["shop:torben"]}]},
"brom":{"look":"brom","rules":[{"say":["brom1"],"do":["shop:brom"]}]},
"greta":{"look":"greta","rules":[
 {"if":["quest:herbs=none"],"say":["greta1"],"do":["quest:herbs:0"]},
 {"if":["quest:herbs=0","has:slime:3"],"say":["greta_done"],"do":["take:slime:3","give:potion_l:1","coins:25","quest:herbs:done"]},
 {"if":["quest:herbs=0"],"say":["greta_wait"]},{"say":["greta_after"],"do":["heal","shop:greta"]}]},
"oskar":{"look":"oskar","rules":[
 {"if":["quest:dog=none"],"say":["oskar1"],"do":["quest:dog:0"]},{"if":["quest:dog=0"],"say":["oskar_wait"]},
 {"if":["quest:dog=1"],"say":["oskar_done"],"do":["give:heart_piece:1","quest:dog:done"]},{"say":["oskar_after"]}]},
"fynn":{"look":"fynn","rules":[
 {"if":["quest:wager=none"],"say":["fynn1"],"do":["mark:wager_kills","quest:wager:0"]},
 {"if":["quest:wager=0","kills:wager_kills:6"],"say":["fynn_done"],"do":["coins:40","quest:wager:done"]},
 {"if":["quest:wager=0"],"say":["fynn_wait"]},{"say":["fynn_after"]}]},
"lina":{"look":"lina","rules":[{"if":["flag:boss_dorngar"],"say":["lina2"]},{"say":["lina1"]}]},
"elira":{"look":"elira","show":["flag:boss_dorngar"],"rules":[{"if":["quest:main=2"],"say":["elira1","elira2"],"do":["quest:main:done","ending"]},{"say":["elira2"]}]},
"dog":{"look":"dog","show":["!quest:dog=1","!quest:dog=done"],"rules":[{"say":["dog_found"],"do":["quest:dog:1","hide"]}]},
"dog_home":{"look":"dog","show":["quest:dog=done"],"rules":[{"say":["dog_found2"]}]}}
dump("npcs",N)
def b(i,n,c,once=False,**need): return {"item":i,"n":n,"coins":c,"need":need,"once":once}
dump("shops",{"torben":{"title":"shop","sell":True,"rows":[b("bomb",1,8),b("potion_s",1,20),b("potion_l",1,60),b("mana_s",1,25),b("iron",1,30)]},
"brom":{"title":"smithy","sell":False,"rows":[b("iron_sword",1,50,True,iron=3),b("iron_shield",1,60,True,iron=3)]},
"greta":{"title":"brew","sell":False,"rows":[b("potion_s",1,6,slime=2),b("mana_s",1,8,slime=3)]}})
M={}
def grid(w,h,fill="."): return [[fill]*w for _ in range(h)]
def rect(g,x,y,w,h,c):
    for j in range(y,y+h):
        for i in range(x,x+w): g[j][i]=c
def rows(g): return ["".join(r) for r in g]
def border(g,w,h):
    rect(g,0,0,w,1,"T");rect(g,0,h-1,w,1,"T");rect(g,0,0,1,h,"T");rect(g,w-1,0,1,h,"T")
# Tiles: . Boden  : Weg  , hohes Gras  T Baum  R Dach  H Wand  d Haustür  ~ Wasser  # Mauer  X Risswand  O Tempeltor
g=grid(36,25); border(g,36,25)
def road(x,y,w,h): rect(g,x,y,w,h,":")
road(4,12,32,2);road(14,10,7,6);road(16,5,2,15)
HOUSES=[("house0",4,4,"home"),("house1",10,4,""),("house2",26,5,""),("house3",5,16,""),("house4",25,17,"")]
ent=[]
for n,x,y,_ in HOUSES:
    rect(g,x,y,5,3,"H"); ent.append(["house",n,x,y]); 
    y0,y1=(y+3,12) if y<12 else (y+3,y+5)
    rect(g,x+2,y0,1,y1-y0,":")
road(7,20,11,1);road(17,21,11,1);road(17,19,1,3)
rect(g,18,16,6,3,"~");rect(g,20,19,3,1,"~")
for x,y in [(2,3),(2,8),(3,10),(9,8),(16,3),(22,3),(20,7),(33,4),(32,9),(33,16),(31,20),(33,22),(2,15),(3,21),(12,17),(13,22),(23,22),(24,15),(10,22),(21,4),(22,8),(24,9)]: g[y][x]="T"
for x,y in [(11,19),(12,19),(30,8),(31,8),(31,7),(3,7),(4,8),(29,15),(30,15),(30,16),(14,18),(13,18),(8,14),(9,14),(20,9)]: g[y][x]=","
for x,y in [(4,9),(5,9),(8,9),(23,9),(28,10),(29,10),(30,10),(11,15),(12,15),(3,20)]: g[y][x]="F"
for x,y in [(3,6),(15,6),(10,18),(30,19),(31,7)]: g[y][x]="B"
for x,y in [(14,8),(21,9),(13,16),(31,11),(8,11)]: g[y][x]="L"
for x,y in [(25,10),(19,8),(25,20),(3,14)]: g[y][x]="b"
ent+=[["npc","rurik",17,10],["npc","torben",10,19],["npc","brom",13,8],["npc","greta",30,9],["npc","oskar",9,10],["npc","dog_home",10,10],["npc","fynn",21,14],["npc","lina",24,12],["npc","elira",18,14],
 ["sign","sign_village",33,11],["shrine","",15,14],["chest","c_v1",33,3,"potion_s",1]]
M["hainfurt"]={"area":"r_hainfurt","theme":"village","tiles":rows(g),"exits":{"e":["forest",1,13]},"start":[6,8],"ent":ent}
# Wald: alles Bäume, Lichtungen werden freigeschnitten
g=grid(46,30,"T")
def oval(cx,cy,rx,ry,c="."):
    for j in range(1,29):
        for i in range(1,45):
            if ((i-cx)/rx)**2+((j-cy)/ry)**2<=1: g[j][i]=c
for o in [(6,13,6,4.2),(15,7,5.5,4),(14,21,7,4.5),(27,13,6,5),(37,22,6,4.5),(37,7,6.5,5),(5,24,3,3),(26,24,4,3)]: oval(*o)
for x,y,w,h in [(0,12,8,3),(9,9,4,4),(18,7,7,3),(20,8,3,5),(31,8,4,3),(9,15,3,4),(20,21,6,2),(28,22,5,2),(29,17,3,5),(6,20,2,4)]: rect(g,x,y,w,h,".")
rect(g,41,24,3,3,".");rect(g,20,3,2,4,".");rect(g,19,2,4,2,".")
for x,y,w,h in [(0,12,9,2),(8,9,2,5),(9,8,12,2),(20,8,2,5),(21,11,8,2),(28,8,2,5),(29,8,9,2),(36,4,2,5)]: rect(g,x,y,w,h,":")
oval(14,22,3.4,1.9,"~")
for x,y in [(12,6),(13,6),(13,5),(17,5),(16,11),(25,16),(26,16),(27,16),(24,15),(35,24),(36,24),(37,24),(38,20),(39,20),(4,23),(5,23),(25,24),(26,25),(41,8),(41,7),(33,6),(9,20),(10,19),(18,19),(19,20)]:
    if g[y][x]==".": g[y][x]=","
for x,y in [(4,10),(12,9),(31,14),(33,10),(23,15),(40,10),(40,23),(18,23),(4,15)]:
    if g[y][x]==".": g[y][x]="b"
g[6][20]="X";g[6][21]="X"
rect(g,33,0,8,3,"#");g[2][36]="O";g[2][37]="O"
M["forest"]={"area":"r_forest","theme":"forest","tiles":rows(g),"exits":{"w":["hainfurt",34,12]},"warp":{"36,2":["t_entry",9,8],"37,2":["t_entry",10,8]},"start":[2,13],"ent":[
 ["enemy","slime",10,12],["enemy","slime",15,6],["enemy","slime",13,18],["enemy","slime",10,22],["enemy","bat",17,9],["enemy","wolf",26,14],["enemy","wolf",38,23],["enemy","slime",25,11],["enemy","slime",27,24],["enemy","archer",29,16],["enemy","guard",35,8],["enemy","bat",40,6],
 ["npc","dog",42,25],["chest","c_f1",5,25,"iron",2],["chest","c_f2",21,2,"star_shard",1],["sign","sign_temple",35,5],["shrine","",33,8]]}
def room(rid,cell,walls,ent,doors,water=(),crack=()):
    g=grid(20,11,"."); rect(g,0,0,20,1,"#");rect(g,0,10,20,1,"#");rect(g,0,0,1,11,"#");rect(g,19,0,1,11,"#")
    for x,y in walls: g[y][x]="#"
    for x,y in water: g[y][x]="~"
    for x,y in crack: g[y][x]="X"
    for d in doors:
        for x,y in {"n":[(9,0),(10,0)],"s":[(9,10),(10,10)],"w":[(0,5)],"e":[(19,5)]}[d]: g[y][x]="."
    M[rid]={"area":"r_temple","theme":"temple","cell":cell,"tiles":rows(g),"doors":doors,"ent":ent}
P=[(4,3),(15,3),(4,7),(15,7)]
C=[(2,2),(17,2),(2,8),(17,8)]
room("t_entry",[2,4],P,[["shrine","",16,5],["enemy","bat",6,4]],{"n":["t_hall","open"],"s":["forest","open"]})
room("t_hall",[2,3],P,[["enemy","slime",7,5],["enemy","slime",14,6],["enemy","slime",10,3]],{"s":["t_entry","open"],"w":["t_west","open"],"e":["t_east","open"],"n":["t_mid","key"]})
room("t_west",[1,3],[(6,4),(6,5),(6,6),(13,4),(13,6)],[["block","",9,6],["plate","",9,3],["chest","c_map",4,9,"dmap",1]],{"e":["t_hall","open"],"n":["t_nw","switch"]})
room("t_east",[3,3],P,[["enemy","slime",9,4],["enemy","bat",13,3],["enemy","wolf",14,6],["chest","c_k1",17,6,"key",1,"clear"]],{"w":["t_hall","open"]},water=[(9,8),(10,8),(11,8),(12,8)])
room("t_nw",[1,2],[(5,5),(14,5),(9,7),(10,7)],[["block","",7,6],["block","",12,6],["plate","",7,3],["plate","",12,3],["chest","c_compass",10,2,"compass",1,"switch"],["enemy","bat",16,8]],{"s":["t_west","open"]})
room("t_mid",[2,2],P,[["enemy","skeleton",6,4],["enemy","archer",15,8]],{"s":["t_hall","open"],"n":["t_mini","open"],"e":["t_e2","open"]})
room("t_e2",[3,2],[(8,3),(8,4),(13,7),(13,8),(16,1),(16,2),(16,3),(18,3)],[["block","",10,6],["plate","",10,3],["chest","c_k2",13,5,"key",1,"switch"],["chest","c_secret",18,1,"spin_scroll",1],["enemy","guard",5,7]],{"w":["t_mid","open"]},crack=[(17,3)])
room("t_mini",[2,1],C,[["mini","mini",10,4],["chest","c_bow",7,6,"lightbow",1,"mini"],["chest","c_big",13,6,"big_key",1,"mini"]],{"s":["t_mid","open"],"w":["t_order","key"],"n":["t_boss","boss"]})
room("t_order",[1,1],[(4,7),(15,7)],[["crystal","moon",6,3],["crystal","sun",10,3],["crystal","star",14,3],["sign","sign_order",10,8],["chest","c_hp",10,5,"heart_piece",2,"order"],["chest","c_iron",3,2,"star_shard",1],["enemy","mage",15,4]],{"e":["t_mini","open"]})
room("t_boss",[2,0],C,[["boss","dorngar",10,3]],{"s":["t_mini","open"]})
M["t_entry"]["doors"]["s"]=["forest","open",36,3]
for k in M: M[k].setdefault("start",[10,4])
dump("maps",M)
# Texte zuletzt: alle Schlüssel vorhanden
dump("lang",L)
# --- Prüfung: jedes Objekt ist von der Karte aus erreichbar
SOL="THFBL~#Xb"
for k,m in M.items():
    t=m["tiles"];W,H=len(t[0]),len(t);seen={tuple(m["start"])};st=list(seen)
    sol={(e[2],e[3]) for e in m["ent"] if e[0] in("sign","chest","npc","shrine","crystal")}
    while st:
        x,y=st.pop()
        for d in((1,0),(-1,0),(0,1),(0,-1)):
            p=(x+d[0],y+d[1])
            if 0<=p[0]<W and 0<=p[1]<H and p not in seen and p not in sol and t[p[1]][p[0]] not in SOL.replace("X",""): seen.add(p);st.append(p)
    assert tuple(m["start"]) not in sol and t[m["start"][1]][m["start"][0]] not in SOL,k
    for e in m["ent"]:
        if e[0]=="house": continue
        x,y=e[2],e[3];assert t[y][x] not in SOL,(k,e,t[y][x])
        assert any((x+a,y+b) in seen for a,b in((0,1),(1,0),(-1,0),(0,-1))),(k,e)
print("Karten ok:",len(M))
