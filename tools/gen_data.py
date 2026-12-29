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
"learn_spin_scroll":["Schwertwirbel gelernt! Voll aufladen, dann Ausweichen drücken.","Learned Spin Attack! Charge fully, then press Dodge."],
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
"elira2":["Morvath bringt Mira zu den Frostgipfeln. Suche in Winterfels nach Eldrin, dem letzten Sternenmagier.","Morvath is taking Mira to the Frost Peaks. In Winterfels, look for Eldrin, the last star mage."],"elira3":["Der Weg nach Norden ist frei. Nimm warme Sachen mit!","The road north is open. Dress warmly!"],"elira4":["Zwei Siegel … ich spüre das Wasser im Westen klagen.","Two seals … I can feel the water in the west lamenting."],"elira5":["Drei Siegel leuchten wieder. Ruh dich aus, Kael.","Three seals shine again. Get some rest, Kael."],
"dog_found2":["Wuff!","Woof!"],"n_dog":["Flocke","Flocke"],"n_dog_home":["Flocke","Flocke"],"sign_village":["Hainfurt. Osten: Flüsterpfad.","Hainfurt. East: Whisper Path."],"sign_temple":["Waldtempel. Wer das Herz des Waldes weckt, sei gewarnt.","Forest Temple. Beware who wakes the heart of the forest."],
"sign_order":["Erst der Mond, dann die Sonne, dann der Stern.","First the moon, then the sun, then the star."],
"intro_dorngar":["Dorngar erwacht! Sein Auge ist seine Schwäche.","Dorngar awakens! His eye is his weakness."],"intro_mini":["Der Moosritter versperrt den Weg!","The Moss Knight bars the way!"],
"wide":["Breitbild","Widescreen"],"light":["Lichteffekte","Light effects"],"ambience":["Umgebung","Ambience"],"fullscreen":["Vollbild","Fullscreen"],"credits_font":["Titelschrift: Jersey 10 (SIL OFL 1.1)","Title font: Jersey 10 (SIL OFL 1.1)"],"house_locked":["Niemand öffnet.","Nobody answers."],"hint_controls":["Bewegen, Schwert, Ausweichen – Tasten siehe Pause > Steuerung.","Move, sword, dodge – see Pause > Controls for buttons."],
"forged":["Brom schwingt den Hammer. Fertig!","Brom swings his hammer. Done!"],"inn":["Gasthaus","Inn"],"grill":["Fischgrill","Fish Grill"],"shop":["Laden","Shop"],"smithy":["Schmiede","Smithy"],"brew":["Kräuterküche","Herb Kitchen"],"owned":["schon da","owned"],
"tab_all":["Alles","All"],"tab_gear":["Ausrüstung","Gear"],"tab_items":["Items","Items"],"tab_quest":["Schätze","Treasures"],"use":["Benutzen","Use"],"equip":["Ausrüsten","Equip"],"equipped":["Ausgerüstet","Equipped"],
"rarity_0":["Gewöhnlich","Common"],"rarity_1":["Selten","Rare"],"rarity_2":["Legendär","Legendary"],"damage":["Schaden","Damage"],"flash":["Blitzeffekte","Flashes"],"time":["Spielzeit","Play time"],"autosaved":["Automatisch gespeichert","Autosaved"],"overwrite":["Überschreiben? Nochmal bestätigen.","Overwrite? Confirm again."],"corrupt":["Beschädigt","Corrupted"],"recovered":["Backup geladen.","Backup loaded."],
"act_aim":["Zielen","Aim"],"confirm":["Wählen","Select"],"unbound":["–","–"],"heart_up":["Ein neues Herz!","A new heart!"],"key_opened":["Aufgeschlossen.","Unlocked."],"locked_gate":["Ein Mechanismus hält das Gitter.","A mechanism holds the gate."],
"chapter":["Kapitel 1: Das erste Siegel","Chapter 1: The First Seal"],"end_title":["Ende von Kapitel 1","End of Chapter 1"],"you":["Du","You"],"home_rest":["Zuhause. Kael ruht sich aus.","Home. Kael takes a rest."],"wrong":["Die Kristalle verlöschen.","The crystals fade."],
"boss_done":["Das Siegel des Lichts ist gerettet.","The seal of light is safe."],
"barrier_n":["Baumstämme versperren den Weg nach Norden.","Logs block the road north."],"barrier_w":["Der Weg nach Westen ist noch gesperrt.","The road west is still closed."],"barrier_snow":["Eine Schneewehe. Eldrin in Winterfels weiß vielleicht Rat.","A snowdrift. Maybe Eldrin in Winterfels can help."],"barrier_lake":["Der Steg ist gesperrt. Frag Seren im Dorf.","The causeway is closed. Ask Seren in the village."],
"r_frostpfad":["Frostgipfel","Frost Peaks"],"r_winterfels":["Winterfels","Winterfels"],"r_chrono":["Chronostempel","Temple of Time"],"r_aqualis":["Aqualis","Aqualis"],"r_water":["Versunkener Tempel","Sunken Temple"],
"travel":["Schnellreise","Fast travel"],"shrine_t":["Sternenschrein","Star Shrine"],"no_travel":["Noch kein anderer Schrein.","No other shrine yet."],"entrance":["Eingang","Entrance"],"defense":["Schutz","Defense"],
"buff_def":["Schutz","Guard"],"buff_atk":["Kraft","Power"],"buff_spd":["Tempo","Speed"],
"fish_wait":["Warte auf den Biss …","Wait for a bite …"],"fish_bite":["Jetzt drücken!","Press now!"],"fish_reel":["Halten = hoch","Hold = up"],"fish_lost":["Entwischt.","It got away."],
"learn_fire":["Feuerstoß: schmilzt Eis, entzündet Schalen.","Fire Burst: melts ice, lights braziers."],"learn_frost":["Eisgeschoss: friert Gegner und Wasser ein.","Ice Bolt: freezes foes and water."],
"end_2":["Ende von Kapitel 2","End of Chapter 2"],"end_3":["Ende von Kapitel 3","End of Chapter 3"],
"intro_warden":["Der Uhrwächter kreiselt los! Warte, bis ihm schwindlig wird.","The Clock Warden starts to spin! Wait until it gets dizzy."],"intro_aion":["Aion: „Die Zeit steht still. Sie gehört Morvath.“ Seine Kugeln lassen sich zurückschlagen!","Aion: 'Time stands still. It belongs to Morvath.' His orbs can be struck back!"],
"intro_crabking":["Eine Panzerkrabbe! Wenn ihre Schere feststeckt, ist sie verwundbar.","A Shellback! When its claw is stuck, it is vulnerable."],"intro_neryx":["Neryx erhebt sich! Friere sie ein, sobald sie auftaucht.","Neryx rises! Freeze her when she surfaces."],
"aion_done":["Aion: „Danke … ich war gefangen. Nimm den Chronokristall.“","Aion: 'Thank you … I was a prisoner. Take the chrono crystal.'"],"neryx_done":["Der Schatten weicht aus Neryx. Sie lässt dir die Gezeitenstiefel zurück.","The shadow leaves Neryx. She leaves you the Tide Boots."],
"n_hilda":["Hilda","Hilda"],"n_nils":["Nils","Nils"],"n_edda":["Edda","Edda"],"n_borin":["Borin","Borin"],"n_sella":["Sella","Sella"],"n_timo":["Timo","Timo"],"n_eldrin":["Eldrin","Eldrin"],"n_liora":["Liora","Liora"],"n_seren":["Seren","Seren"],"n_nym":["Nym","Nym"],"n_orlan":["Orlan","Orlan"],"n_taria":["Taria","Taria"],
"eldrin1":["Ein Junge mit dem Sternenamulett! Dein Vater trug es einst.","A boy with the star amulet! Your father once wore it."],"eldrin2":["Morvath hat den Wächter Aion verdorben. Seitdem gefriert hier die Zeit selbst.","Morvath corrupted the guardian Aion. Since then time itself is freezing here."],"eldrin3":["Ich löse die Schneewehe vor dem Chronostempel im Osten. Rette das Siegel der Zeit!","I'll clear the snowdrift at the Temple of Time in the east. Save the seal of time!"],"eldrin_wait":["Der Chronostempel liegt im Osten der Frostgipfel.","The Temple of Time lies in the east of the Frost Peaks."],
"eldrin4":["Du hast die Zeit befreit! Im Kristall sehe ich Mira. Sie lebt.","You freed time! In the crystal I see Mira. She is alive."],"eldrin5":["Doch sie wird nach Westen gebracht, über die Seen von Aqualis. Sprich dort mit Seren.","But she is being taken west, across the lakes of Aqualis. Speak to Seren there."],"eldrin6":["Dein Vater wäre stolz auf dich, Kael.","Your father would be proud of you, Kael."],
"hilda1":["Komm rein in die Wärme! Meine Suppe schützt auch im Kampf.","Come into the warmth! My soup protects you in battle too."],
"nils1":["Vorsicht vor den Eisgolems. Feuer mögen sie gar nicht.","Beware the ice golems. They hate fire."],"nils2":["Die Uhr im Dorf geht wieder!","The village clock is ticking again!"],
"borin1":["Borin mein Name. Bring Eiskristalle, dann schmiede ich dir Stahl.","Borin's the name. Bring ice crystals and I'll forge you steel."],
"edda1":["Ich erforsche das Eis. Bringst du mir 3 Eiskristalle? Eiswesen lassen sie fallen.","I study the ice. Could you bring me 3 ice crystals? Ice creatures drop them."],"edda_wait":["Noch nicht genug Kristalle.","Not enough crystals yet."],"edda_done":["Faszinierend! Dieser Ring der Verteidigung ist für dich.","Fascinating! This ring of defense is for you."],"edda_after":["Das Eis erzählt von der Sternenschmiede …","The ice speaks of the star forge …"],
"timo1":["Mein Schlitten ist auf dem gefrorenen See liegen geblieben!","My sled got left on the frozen lake!"],"timo_wait":["Der See ist im Südosten der Frostgipfel. Rutsch nicht aus!","The lake is in the south-east of the Frost Peaks. Don't slip!"],"timo_done":["Mein Schlitten! Hier, den Herzsplitter hab ich gefunden.","My sled! Here, I found this heart piece."],"timo_after":["Hui! Noch eine Runde!","Whee! One more round!"],
"sella1":["Der Wind hat mir 3 Notenblätter einer alten Melodie gestohlen.","The wind stole 3 sheets of an old melody from me."],"sella_wait":["Eines sah ich hier im Dorf, die anderen flogen in die Berge.","I saw one here in the village, the others flew into the mountains."],"sella_done":["Die Melodie ist vollständig! Nimm den Ring der Stärke.","The melody is complete! Take this ring of strength."],"sella_after":["Es ist das Lied, das deine Mutter sang.","It is the song your mother used to sing."],
"seren1":["Du trägst Sternenlicht. Ich bin Seren. Neryx schützte uns, bis der Schatten kam.","You carry starlight. I am Seren. Neryx protected us until the shadow came."],"seren2":["Ihr Tempel liegt auf der Insel. Ich öffne den Steg. Bitte töte nur den Schatten in ihr.","Her temple is on the island. I will open the causeway. Please slay only the shadow within her."],"seren_wait":["Der Steg zur Insel beginnt am Südufer.","The causeway to the island starts at the south shore."],
"seren3":["Das Wasser ist wieder klar! Doch hör zu: Ich sah Morvath ohne Helm.","The water is clear again! But listen: I saw Morvath without his helmet."],"seren4":["Es ist König Arvand. Er will seine tote Frau zurückholen, und jemand flüstert ihm zu …","It is King Arvand. He wants his dead wife back, and someone whispers to him …"],"seren5":["Mira wurde zu den Aschenlanden gebracht. Dieser Weg öffnet sich in Kapitel 4.","Mira was taken to the Ashlands. That road opens in chapter 4."],"seren6":["Möge das Wasser dich tragen.","May the water carry you."],
"liora1":["Psst. Liora, Diebin. Ich klaue nur von Leuten, die es verdienen.","Psst. Liora, thief. I only steal from those who deserve it."],"liora2":["Auf den kleinen Inseln liegen Truhen. Mit den richtigen Stiefeln kämst du hin.","There are chests on the small islands. With the right boots you could get there."],"liora3":["Schicke Stiefel! Die Inseln gehören dir. Fast alle.","Nice boots! The islands are yours. Most of them."],
"nym1":["Krabben und Quallen überall! Besiege 8 Gegner, ja?","Crabs and jellyfish everywhere! Defeat 8 enemies, will you?"],"nym_wait":["Noch nicht genug. Achtung: Leuchtende Quallen nicht schlagen!","Not enough yet. Careful: don't strike glowing jellyfish!"],"nym_done":["Endlich Ruhe! Hier, 80 Münzen.","Peace at last! Here, 80 coins."],"nym_after":["Ware gefällig?","Care for some goods?"],
"orlan1":["Angeln beruhigt. Fang 3 Fische an den Blasen im Wasser und zeig sie mir.","Fishing calms the soul. Catch 3 fish where the water bubbles and show me."],"orlan_wait":["Geduld. Erst drücken, wenn es zuckt.","Patience. Only press when it twitches."],"orlan_done":["Petri Heil! 60 Münzen, und ab jetzt brate ich dir deine Fische.","Well caught! 60 coins, and from now on I'll fry your fish."],"orlan_after":["Gebratener Fisch gibt Kraft.","Fried fish gives strength."],
"taria1":["Ich sammle Muscheln. Am Ufer liegen 4 besonders schöne.","I collect shells. There are 4 especially pretty ones along the shore."],"taria_wait":["Hast du alle vier?","Do you have all four?"],"taria_done":["Wie sie glänzen! Der Herzsplitter ist für dich.","How they shine! This heart piece is for you."],"taria_after":["Hörst du das Meer darin?","Can you hear the sea inside?"],
"sign_frost":["Norden: Winterfels. Osten: Chronostempel.","North: Winterfels. East: Temple of Time."],"sign_winter":["Winterfels. Bitte Tür zu, es zieht!","Winterfels. Shut the door, there's a draft!"],"sign_block":["Block verkeilt? Verlass den Raum, dann steht er wieder am Anfang.","Block stuck? Leave the room and it returns to its place."],"sign_block_ice":["Auf Eis rutscht der Block bis zum nächsten Hindernis. Verkeilt? Raum verlassen.","On ice the block slides to the next obstacle. Stuck? Leave the room."],"sign_clock":["Der Stern geht auf, der Mond verblasst, die Sonne bleibt.","The star rises, the moon fades, the sun remains."],"sign_fire":["Vier Flammen zugleich. Die Zeit läuft.","Four flames at once. Time is ticking."],"sign_aqua":["Aqualis. Insel: Versunkener Tempel.","Aqualis. Island: Sunken Temple."],"sign_deep":["Sonne über dem Meer, dann der Stern, zuletzt der Mond.","Sun above the sea, then the star, and last the moon."],
"q_main2":["Gefrorene Zeit","Frozen Time"],"q_main2_0":["Reise nach Norden und sprich in Winterfels mit Eldrin.","Travel north and talk to Eldrin in Winterfels."],"q_main2_1":["Besiege Aion im Chronostempel, im Osten der Frostgipfel.","Defeat Aion in the Temple of Time, east in the Frost Peaks."],"q_main2_2":["Kehre zu Eldrin zurück.","Return to Eldrin."],
"q_main3":["Klage der Tiefe","Lament of the Deep"],"q_main3_0":["Reise westlich von Hainfurt nach Aqualis und sprich mit Seren.","Travel west of Hainfurt to Aqualis and talk to Seren."],"q_main3_1":["Rette Neryx im Versunkenen Tempel auf der Insel.","Save Neryx in the Sunken Temple on the island."],"q_main3_2":["Kehre zu Seren zurück.","Return to Seren."],
"q_ice":["Eisforschung","Ice Research"],"q_ice_0":["Bring Edda 3 Eiskristalle.","Bring Edda 3 ice crystals."],"q_sled":["Timos Schlitten","Timo's Sled"],"q_sled_0":["Finde den Schlitten auf dem gefrorenen See.","Find the sled on the frozen lake."],"q_melody":["Alte Melodie","Old Melody"],"q_melody_0":["Finde 3 Notenblätter für Sella.","Find 3 sheets of music for Sella."],
"q_shells":["Muschelsuche","Shell Hunt"],"q_shells_0":["Finde 4 Muscheln am Ufer.","Find 4 shells along the shore."],"q_fish":["Petri Heil","Gone Fishing"],"q_fish_0":["Fange 3 Fische und zeig sie Orlan.","Catch 3 fish and show them to Orlan."],"q_pest":["Plage am See","Lake Pests"],"q_pest_0":["Besiege 8 Gegner und sprich mit Nym.","Defeat 8 enemies and talk to Nym."],
"b_dorngar":["Dorngar","Dorngar"],"b_mini":["Moosritter","Moss Knight"],"b_warden":["Uhrwächter","Clock Warden"],"b_aion":["Aion, Wächter der Zeit","Aion, Keeper of Time"],"b_crabking":["Panzerkrabbe","Shellback"],"b_neryx":["Neryx, die Tiefenschlange","Neryx, the Deep Serpent"],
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
"shield":["Holzschild","Wooden Shield","Halten, um von vorn zu blocken.","Hold to block from the front.","shield",1,0,0],
"lightbow":["Lichtbogen","Light Bow","Verschießt Lichtpfeile (2 Magie).","Fires light arrows (2 magic).","tool",1,0,0],
"bomb":["Bombe","Bomb","Sprengt rissige Wände.","Blows up cracked walls.","consumable",10,8,3],
"potion_s":["Kleiner Heiltrank","Small Potion","Heilt 2 Herzen.","Restores 2 hearts.","consumable",5,20,8],
"potion_l":["Großer Heiltrank","Large Potion","Heilt alles.","Restores all hearts.","consumable",3,60,25],
"mana_s":["Kleine Manaportion","Small Mana","Füllt 10 Magie.","Restores 10 magic.","consumable",5,25,10],
"slime":["Schleimessenz","Slime Essence","Wabbelig.","Wobbly.","material",99,0,4],
"iron":["Eisen","Iron","Für den Schmied.","For the smith.","material",99,30,12],
"iron_shield":["Eisenschild","Iron Shield","Blockt auch Magie.","Also blocks magic.","shield",1,0,0],
"steel_sword":["Stahlschwert","Steel Sword","Scharf und schnell.","Sharp and fast.","weapon",1,0,0],
"leather":["Ledergewand","Leather Garb","Fängt ein Fünftel der Treffer ab.","Absorbs a fifth of all damage.","armor",1,0,0],
"frostcoat":["Frostmantel","Frost Coat","Fängt ein Drittel ab, schützt vor Kälte.","Absorbs a third, protects from cold.","armor",1,0,0],
"ring_str":["Ring der Stärke","Ring of Strength","+1 Schaden.","+1 damage.","ring",1,0,0],
"ring_def":["Ring der Verteidigung","Ring of Defense","Fängt mehr Schaden ab.","Absorbs more damage.","ring",1,0,0],
"ring_spd":["Ring der Geschwindigkeit","Ring of Speed","Du läufst schneller.","You run faster.","ring",1,0,0],
"fire":["Feuerstoß","Fire Burst","Schmilzt Eis, entzündet Schalen (3 Magie).","Melts ice, lights braziers (3 magic).","spell",1,0,0],
"frost":["Eisgeschoss","Ice Bolt","Friert Gegner und Wasser ein (3 Magie).","Freezes foes and water (3 magic).","spell",1,0,0],
"chrono":["Chronokristall","Chrono Crystal","Verlangsamt alles außer dir (6 Magie).","Slows everything but you (6 magic).","spell",1,0,0],
"tide_boots":["Gezeitenstiefel","Tide Boots","Du kannst über Wasser gehen.","You can walk on water.","boots",1,0,0],
"soup":["Pilzsuppe","Mushroom Soup","2 Herzen, 60 s mehr Schutz.","2 hearts, 60 s more defense.","consumable",3,15,5],
"berries":["Beerenmix","Berry Mix","1 Herz, 45 s schneller.","1 heart, 45 s faster.","consumable",3,12,4],
"fish_fried":["Gebratener Fisch","Fried Fish","2 Herzen, 60 s mehr Kraft.","2 hearts, 60 s more power.","consumable",3,0,8],
"fish":["Fisch","Fish","Frisch aus dem Wasser.","Fresh from the water.","material",20,0,6],
"pearl":["Perle","Pearl","Wertvoll.","Precious.","material",20,0,40],
"ice_crystal":["Eiskristall","Ice Crystal","Schmilzt nie.","Never melts.","material",99,0,6],
"shell":["Muschel","Shell","Taria sucht sie.","Taria is looking for them.","quest",9,0,0],
"sled":["Schlitten","Sled","Gehört Timo.","Belongs to Timo.","quest",1,0,0],
"note":["Notenblatt","Sheet Music","Teil einer alten Melodie.","Part of an old melody.","quest",3,0,0],
"seal_time":["Siegel der Zeit","Seal of Time","Eines von sieben.","One of seven.","quest",1,0,0],
"seal_water":["Siegel des Wassers","Seal of Water","Eines von sieben.","One of seven.","quest",1,0,0],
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
STATS={"shield":{},"iron_shield":{"magic":1},"leather":{"def":0.2},"frostcoat":{"def":0.33,"warm":1},"ring_str":{"atk":1},"ring_def":{"def":0.15},"ring_spd":{"spd":0.12}}
SRC={"steel_sword":"borin","leather":"borin","frostcoat":"borin","ring_str":"sella","ring_def":"edda","ring_spd":"c_clock","fire":"c_mini","frost":"w_mini","chrono":"aion","tide_boots":"neryx","soup":"hilda","berries":"hilda","fish":"fishing","fish_fried":"orlan","pearl":"fishing, aqualis","ice_crystal":"ice enemies","shell":"aqualis","sled":"frostpfad","note":"frostpfad, winterfels","seal_time":"aion","seal_water":"neryx","sword":"rurik","shield":"rurik","iron_sword":"brom","iron_shield":"brom","lightbow":"t_mini","bomb":"torben","potion_s":"torben, greta","potion_l":"greta, torben","mana_s":"torben, drops","slime":"slime","iron":"chests, drops, torben","heart_piece":"oskar, t_order, dorngar","star_shard":"forest, t_order","key":"t_east, t_e2","big_key":"t_mini","dmap":"t_west","compass":"t_nw","spin_scroll":"t_e2","seal_light":"dorngar","amulet":"start"}
items={}
for k,v in I.items():
    L["i_"+k]=v[:2]; L["id_"+k]=v[2:4]
    items[k]={"category":v[4],"stack":v[5],"buy":v[6],"sell":v[7],"stats":STATS.get(k,{}),"rarity":2 if k in("seal_light","seal_time","seal_water","amulet","chrono","tide_boots") else 1 if k in("steel_sword","frostcoat","ring_str","ring_def","ring_spd","fire","frost","pearl","iron_sword","iron_shield","lightbow","spin_scroll","star_shard","heart_piece","potion_l","big_key") else 0,"use":{"lightbow":"bow","bomb":"bomb","potion_s":"heal:4","potion_l":"heal:99","mana_s":"mana:10","fire":"cast","frost":"cast","chrono":"cast","soup":"food:def:0.25:60:4","berries":"food:spd:0.18:45:2","fish_fried":"food:atk:1:60:4"}.get(k,""),"source":SRC.get(k,"")}
def dump(n,d): json.dump(d,open("data/%s.json"%n,"w"),ensure_ascii=False,indent=1)
dump("lang",L); dump("items",items)
dump("weapons",{
 "sword":{"damage":2,"reach":13,"width":14,"time":0.24,"active":[0.04,0.16],"recover":0.06,"knock":110,"charge":0.7,"charge_mult":2.0,"charge_reach":6,"spin_mult":2.0},
 "iron_sword":{"damage":3,"reach":15,"width":15,"time":0.22,"active":[0.03,0.15],"recover":0.05,"knock":130,"charge":0.65,"charge_mult":2.0,"charge_reach":7,"spin_mult":2.0},
 "steel_sword":{"damage":4,"reach":16,"width":15,"time":0.2,"active":[0.03,0.14],"recover":0.04,"knock":140,"charge":0.6,"charge_mult":2.0,"charge_reach":8,"spin_mult":2.0},
 "fire":{"damage":4,"mana":3,"speed":150},"frost":{"damage":2,"mana":3,"speed":165},"chrono":{"damage":0,"mana":6,"time":4.5},
 "lightbow":{"damage":3,"mana":2,"speed":190}})
dump("enemies",{
 "slime":{"hp":4,"speed":70,"damage":1,"ai":"hop","sight":80,"drop":"slime","chance":0.7},
 "wolf":{"hp":6,"speed":46,"damage":1,"ai":"lunge","sight":90,"drop":"iron","chance":0.4},
 "bat":{"hp":2,"speed":40,"damage":1,"ai":"flutter","sight":100,"drop":"mana_s","chance":0.2,"flying":True},
 "skeleton":{"hp":8,"speed":26,"damage":2,"ai":"sword","sight":110,"drop":"iron","chance":0.4},
 "archer":{"hp":5,"speed":28,"damage":1,"ai":"archer","sight":130,"drop":"mana_s","chance":0.4},
 "guard":{"hp":8,"speed":22,"damage":2,"ai":"guard","sight":100,"drop":"iron","chance":0.6},
 "mage":{"hp":6,"speed":20,"damage":2,"ai":"mage","sight":140,"drop":"mana_s","chance":0.6},
 "mini":{"hp":24,"speed":30,"damage":2,"ai":"knight","sight":400,"mini":True},
 "iceslime":{"hp":7,"speed":76,"damage":1,"ai":"hop","sight":85,"drop":"ice_crystal","chance":0.5,"sheet":["iceslime",3,5,6,11],"cold":True,"weak":"fire","immune":"frost"},
 "snowwolf":{"hp":9,"speed":50,"damage":1,"ai":"lunge","sight":95,"drop":"ice_crystal","chance":0.35,"sheet":["snowwolf",3,7,9,12],"weak":"fire"},
 "golem":{"hp":18,"speed":18,"damage":2,"ai":"golem","sight":100,"drop":"ice_crystal","chance":1.0,"sheet":["golem",3,8,12,28],"cold":True,"weak":"fire","immune":"frost"},
 "frostmage":{"hp":9,"speed":20,"damage":2,"ai":"mage","sight":140,"drop":"mana_s","chance":0.6,"cold":True,"weak":"fire","immune":"frost"},
 "clockman":{"hp":12,"speed":24,"damage":2,"ai":"guard","sight":110,"drop":"iron","chance":0.7},
 "gear":{"hp":99,"speed":70,"damage":1,"ai":"gear","sight":400,"hazard":True,"sheet":["gear",3,7,9,16]},
 "warden":{"hp":44,"speed":30,"damage":2,"ai":"warden","sight":400,"mini":True,"sheet":["warden",4,10,15,36]},
 "crab":{"hp":10,"speed":52,"damage":1,"ai":"crab","sight":95,"drop":"iron","chance":0.4,"sheet":["crab",3,8,9,13],"weak":"fire"},
 "jelly":{"hp":8,"speed":26,"damage":1,"ai":"jelly","sight":110,"drop":"mana_s","chance":0.4,"flying":True,"sheet":["jelly",3,6,7,16]},
 "naga":{"hp":10,"speed":0,"damage":1,"ai":"naga","sight":130,"drop":"mana_s","chance":0.5,"flying":True,"sheet":["naga",3,6,0,18]},
 "raider":{"hp":12,"speed":32,"damage":2,"ai":"sword","sight":110,"drop":"iron","chance":0.4},
 "crabking":{"hp":60,"speed":34,"damage":2,"ai":"crabking","sight":400,"mini":True,"sheet":["crabking",3,16,20,28]},
 "aion":{"hp":80,"speed":0,"damage":2,"ai":"boss","sight":400},"neryx":{"hp":96,"speed":0,"damage":2,"ai":"boss","sight":400},
 "dorngar":{"hp":48,"speed":22,"damage":2,"ai":"boss","sight":400}})
dump("quests",{"main":{"stages":3},"main2":{"stages":3},"main3":{"stages":3},"ice":{"stages":1,"need":{"ice_crystal":3}},"sled":{"stages":1,"need":{"sled":1}},"melody":{"stages":1,"need":{"note":3}},"shells":{"stages":1,"need":{"shell":4}},"fish":{"stages":1,"need":{"fish":3}},"pest":{"stages":1},"herbs":{"stages":1,"need":{"slime":3}},"dog":{"stages":2},"wager":{"stages":1}})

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
"elira":{"look":"elira","show":["flag:boss_dorngar"],"rules":[{"if":["quest:main=2"],"say":["elira1","elira2"],"do":["quest:main:done","quest:main2:0","ending:end_title"]},
 {"if":["quest:main2=none"],"say":["elira2"],"do":["quest:main2:0"]},{"if":["quest:main3=done"],"say":["elira5"]},{"if":["quest:main2=done"],"say":["elira4"]},{"say":["elira3"]}]},
"dog":{"look":"dog","show":["!quest:dog=1","!quest:dog=done"],"rules":[{"say":["dog_found"],"do":["quest:dog:1","hide:dog"]}]},
"dog_home":{"look":"dog","show":["quest:dog=done"],"rules":[{"say":["dog_found2"]}]},
"eldrin":{"look":"eldrin","rules":[{"if":["quest:main2=0"],"say":["eldrin1","eldrin2","eldrin3"],"do":["quest:main2:1"]},{"if":["quest:main2=1"],"say":["eldrin_wait"]},
 {"if":["quest:main2=2"],"say":["eldrin4","eldrin5"],"do":["quest:main2:done","quest:main3:0","ending:end_2"]},{"say":["eldrin6"]}]},
"hilda":{"look":"hilda","rules":[{"say":["hilda1"],"do":["heal","shop:hilda"]}]},
"nils":{"look":"nils","rules":[{"if":["flag:boss_aion"],"say":["nils2"]},{"say":["nils1"]}]},
"borin":{"look":"borin","rules":[{"say":["borin1"],"do":["shop:borin"]}]},
"liora":{"look":"liora","rules":[{"if":["has:tide_boots:1"],"say":["liora3"]},{"say":["liora1","liora2"]}]},
"seren":{"look":"seren","rules":[{"if":["quest:main3=0"],"say":["seren1","seren2"],"do":["quest:main3:1"]},{"if":["quest:main3=1"],"say":["seren_wait"]},
 {"if":["quest:main3=2"],"say":["seren3","seren4","seren5"],"do":["quest:main3:done","ending:end_3"]},{"say":["seren6"]}]},
"nym":{"look":"nym","rules":[{"if":["quest:pest=none"],"say":["nym1"],"do":["mark:pest_kills","quest:pest:0"]},{"if":["quest:pest=0","kills:pest_kills:8"],"say":["nym_done"],"do":["coins:80","quest:pest:done"]},
 {"if":["quest:pest=0"],"say":["nym_wait"],"do":["shop:nym"]},{"say":["nym_after"],"do":["shop:nym"]}]}}
def fetch(npc,q,item,n,rew,after=()):
    N[npc]={"look":npc,"rules":[{"if":["quest:%s=none"%q],"say":[npc+"1"],"do":["quest:%s:0"%q]},
     {"if":["quest:%s=0"%q,"has:%s:%d"%(item,n)],"say":[npc+"_done"],"do":["take:%s:%d"%(item,n),*rew,"quest:%s:done"%q]},
     {"if":["quest:%s=0"%q],"say":[npc+"_wait"]},{"say":[npc+"_after"],"do":list(after)}]}
fetch("edda","ice","ice_crystal",3,["give:ring_def:1","coins:30"])
fetch("timo","sled","sled",1,["give:heart_piece:1"])
fetch("sella","melody","note",3,["give:ring_str:1","coins:40"])
fetch("taria","shells","shell",4,["give:heart_piece:1"])
fetch("orlan","fish","fish",3,["coins:60"],["shop:orlan"])
dump("npcs",N)
def b(i,n,c,once=False,**need): return {"item":i,"n":n,"coins":c,"need":need,"once":once}
dump("shops",{"hilda":{"title":"inn","sell":True,"rows":[b("soup",1,15),b("berries",1,12),b("potion_s",1,20),b("potion_l",1,60)]},
"borin":{"title":"smithy","sell":False,"rows":[b("leather",1,60,True),b("steel_sword",1,90,True,iron=4,ice_crystal=2),b("frostcoat",1,110,True,ice_crystal=5)]},
"nym":{"title":"shop","sell":True,"rows":[b("bomb",1,8),b("mana_s",1,25),b("potion_l",1,60),b("iron",1,30)]},
"orlan":{"title":"grill","sell":False,"rows":[b("fish_fried",1,3,fish=1)]},
"torben":{"title":"shop","sell":True,"rows":[b("bomb",1,8),b("potion_s",1,20),b("potion_l",1,60),b("mana_s",1,25),b("iron",1,30)]},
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
road(0,12,36,2);road(14,10,7,6);road(16,0,2,20)
HOUSES=[("house0",4,4,"home"),("house1",10,4,""),("house2",26,5,""),("house3",5,16,""),("house4",25,17,"")]
ent=[]
for n,x,y,_ in HOUSES:
    rect(g,x,y,5,3,"H"); ent.append(["house",n,x,y]); 
    y0,y1=(y+3,12) if y<12 else (y+3,y+5)
    rect(g,x+2,y0,1,y1-y0,":")
road(7,20,11,1);road(17,21,11,1);road(17,19,1,3)
rect(g,18,16,6,3,"~");rect(g,20,19,3,1,"~")
for x,y in [(2,3),(2,8),(3,10),(9,8),(14,3),(22,3),(20,7),(33,4),(32,9),(33,16),(31,20),(33,22),(2,15),(3,21),(12,17),(13,22),(23,22),(24,15),(10,22),(21,4),(22,8),(24,9)]: g[y][x]="T"
for x,y in [(11,19),(12,19),(30,8),(31,8),(31,7),(3,7),(4,8),(29,15),(30,15),(30,16),(14,18),(13,18),(8,14),(9,14),(20,9)]: g[y][x]=","
for x,y in [(4,9),(5,9),(8,9),(23,9),(28,10),(29,10),(30,10),(11,15),(12,15),(3,20)]: g[y][x]="F"
for x,y in [(3,6),(15,6),(10,18),(30,19),(31,7)]: g[y][x]="B"
for x,y in [(14,8),(21,9),(13,16),(31,11),(8,11)]: g[y][x]="L"
for x,y in [(25,10),(19,8),(25,20),(3,14)]: g[y][x]="b"
ent+=[["npc","rurik",17,10],["npc","torben",10,19],["npc","brom",13,8],["npc","greta",30,9],["npc","oskar",9,10],["npc","dog_home",10,10],["npc","fynn",21,14],["npc","lina",24,12],["npc","elira",18,14],
 ["barrier","!quest:main2=none",16,1,"barrier_n"],["barrier","!quest:main2=none",17,1,"barrier_n"],["barrier","!quest:main3=none",1,12,"barrier_w"],["barrier","!quest:main3=none",1,13,"barrier_w"],["sign","sign_village",33,11],["fish","",20,16],["shrine","",15,14],["chest","c_v1",33,3,"potion_s",1]]
M["hainfurt"]={"area":"r_hainfurt","theme":"village","tiles":rows(g),"exits":{"e":["forest",1,13],"n":["frostpfad",22,27],"w":["aqualis",47,14]},"wpos":[116,92],"music":"village","start":[6,8],"ent":ent}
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
M["forest"]={"area":"r_forest","theme":"forest","tiles":rows(g),"exits":{"w":["hainfurt",34,12]},"wpos":[186,88],"music":"forest","trees":["tree0","tree1","tree2","tree3"],"warp":{"36,2":["t_entry",9,8],"37,2":["t_entry",10,8]},"start":[2,13],"ent":[
 ["enemy","slime",10,12],["enemy","slime",15,6],["enemy","slime",13,18],["enemy","slime",10,22],["enemy","bat",17,9],["enemy","wolf",26,14],["enemy","wolf",38,23],["enemy","slime",25,11],["enemy","slime",27,24],["enemy","archer",29,16],["enemy","guard",35,8],["enemy","bat",40,6],
 ["npc","dog",42,25],["chest","c_f1",5,25,"iron",2],["chest","c_f2",21,2,"star_shard",1],["sign","sign_temple",35,5],["shrine","",33,8]]}
DUN={"area":"r_temple","theme":"temple","pal":"forest","music":"temple"}
def room(rid,cell,walls,ent,doors,water=(),crack=(),tiles=(),**kw):
    g=grid(20,11,"."); rect(g,0,0,20,1,"#");rect(g,0,10,20,1,"#");rect(g,0,0,1,11,"#");rect(g,19,0,1,11,"#")
    for x,y in walls: g[y][x]="#"
    for x,y in water: g[y][x]="~"
    for x,y in crack: g[y][x]="X"
    for ch,pts in tiles:
        for x,y in pts: g[y][x]=ch
    for d in doors:
        for x,y in {"n":[(9,0),(10,0)],"s":[(9,10),(10,10)],"w":[(0,5)],"e":[(19,5)]}[d]: g[y][x]="."
    M[rid]={**DUN,"cell":cell,"tiles":rows(g),"doors":doors,"ent":ent,**kw}
P=[(4,3),(15,3),(4,7),(15,7)]
C=[(2,2),(17,2),(2,8),(17,8)]
room("t_entry",[2,4],P,[["shrine","",16,5],["enemy","bat",6,4]],{"n":["t_hall","open"],"s":["forest","open"]})
room("t_hall",[2,3],P,[["enemy","slime",7,5],["enemy","slime",14,6],["enemy","slime",10,3]],{"s":["t_entry","open"],"w":["t_west","open"],"e":["t_east","open"],"n":["t_mid","key"]})
room("t_west",[1,3],[(6,4),(6,5),(6,6),(13,4),(13,6)],[["sign","sign_block",16,3],["block","",9,6],["plate","",9,3],["chest","c_map",4,9,"dmap",1]],{"e":["t_hall","open"],"n":["t_nw","switch"]})
room("t_east",[3,3],P,[["enemy","slime",9,4],["enemy","bat",13,3],["enemy","wolf",14,6],["chest","c_k1",17,6,"key",1,"clear"]],{"w":["t_hall","open"]},water=[(9,8),(10,8),(11,8),(12,8)])
room("t_nw",[1,2],[(5,5),(14,5),(9,7),(10,7)],[["block","",7,6],["block","",12,6],["plate","",7,3],["plate","",12,3],["chest","c_compass",10,2,"compass",1,"switch"],["enemy","bat",16,8]],{"s":["t_west","open"]})
room("t_mid",[2,2],P,[["enemy","skeleton",6,4],["enemy","archer",15,8]],{"s":["t_hall","open"],"n":["t_mini","open"],"e":["t_e2","open"]})
room("t_e2",[3,2],[(8,3),(8,4),(13,7),(13,8),(16,1),(16,2),(16,3),(18,3)],[["block","",10,6],["plate","",10,3],["chest","c_k2",13,5,"key",1,"switch"],["chest","c_secret",18,1,"spin_scroll",1],["enemy","guard",5,7]],{"w":["t_mid","open"]},crack=[(17,3)])
room("t_mini",[2,1],C,[["mini","mini",10,4],["chest","c_bow",7,6,"lightbow",1,"mini"],["chest","c_big",13,6,"big_key",1,"mini"]],{"s":["t_mid","open"],"w":["t_order","key"],"n":["t_boss","boss"]})
room("t_order",[1,1],[(4,7),(15,7)],[["crystal","moon",6,3],["crystal","sun",10,3],["crystal","star",14,3],["sign","sign_order",10,8],["chest","c_hp",10,5,"heart_piece",2,"order"],["chest","c_iron",3,2,"star_shard",1],["enemy","mage",15,4]],{"e":["t_mini","open"]})
room("t_boss",[2,0],C,[["boss","dorngar",10,3]],{"s":["t_mini","open"]},victory=["give:seal_light:1","give:heart_piece:1","coins:50","quest:main:2","victory:seal_light"],victory_say=["boss_done"])
M["t_entry"]["doors"]["s"]=["forest","open",36,3]
# ===== Kapitel 2: Frostgipfel =====
g=grid(46,30,"T")
for o in [(22,24,6,3.6),(12,18,6,4),(10,7,6,4.6),(24,14,6,4),(36,20,7,5.2),(37,7,6.5,5)]: oval(*o)
for x,y,w,h in [(22,26,2,4),(14,20,6,3),(10,10,3,6),(14,8,9,3),(21,9,3,4),(28,16,4,3),(28,8,5,3),(10,0,2,4)]: rect(g,x,y,w,h,".")
for x,y,w,h in [(22,20,2,10),(12,18,2,3),(12,20,11,2),(11,8,2,12),(10,0,2,9),(11,9,12,2),(22,9,2,6),(23,13,8,2),(29,8,2,6),(29,8,9,2),(36,3,2,6)]: rect(g,x,y,w,h,":")
oval(37,21,5,3.2,"i");rect(g,30,23,4,3,".");g[24][29]="I";g[24][28]="."
for x,y in [(29,23),(29,25),(30,22),(31,22),(32,22),(33,22)]: g[y][x]="T"
for x,y in [(18,25),(27,24),(9,16),(16,17),(6,7),(14,5),(27,12),(20,16),(32,18),(41,9),(33,5),(42,6),(8,20)]:
    if g[y][x]==".": g[y][x]="B" if (x+y)%3==0 else "b"
rect(g,33,0,8,3,"#");g[2][36]="O";g[2][37]="O"
SNOW={"theme":"snow","amb":"amb_wind","trees":["snowtree0","snowtree0","snowtree1"],"music":"mountain"}
M["frostpfad"]={"area":"r_frostpfad",**SNOW,"tiles":rows(g),"wpos":[60,34],"exits":{"s":["hainfurt",16,2],"n":["winterfels",16,21]},"warp":{"36,2":["c_entry",9,8],"37,2":["c_entry",10,8]},"start":[23,26],"ent":[
 ["enemy","iceslime",12,17],["enemy","iceslime",18,21],["enemy","snowwolf",25,13],["enemy","snowwolf",9,6],["enemy","iceslime",33,19],["enemy","golem",39,8],["enemy","frostmage",35,6],["enemy","snowwolf",41,20],
 ["barrier","!quest:main2=0",36,4,"barrier_snow","drift"],["barrier","!quest:main2=0",37,4,"barrier_snow","drift"],["barrier","!quest:main2=0",35,4,"barrier_snow","drift"],["barrier","!quest:main2=0",38,4,"barrier_snow","drift"],
 ["sign","sign_frost",20,12],["shrine","",26,22],["pick","sled",38,21,"sled",1],["pick","note1",7,10,"note",1],["pick","note2",27,15,"note",1],["chest","c2_f1",32,24,"star_shard",1],["chest","c2_f2",15,16,"iron",3]]}
for x in (33,34,39,40):
    for y in (3,4):
        if g[y][x]==".": g[y][x]="T"
M["frostpfad"]["tiles"]=rows(g)
g=grid(34,24);border(g,34,24)
road(16,8,2,16);road(5,13,24,2);road(13,11,8,6)
ent=[]
for n,x,y in [("snow0",4,7),("snow1",10,5),("snow3",19,5),("snow4",26,7),("snow2",5,17)]:
    rect(g,x,y,5,3,"H");ent.append(["house",n,x,y]);y0,y1=(y+3,13) if y<13 else (y+3,y+4);rect(g,x+2,y0,1,y1-y0,":")
road(7,20,10,1);oval(25,18,5,2.6,"i");oval(26,18,1.6,1.1,"~")
for x,y in [(2,4),(8,3),(16,3),(25,3),(31,5),(31,12),(2,12),(12,18),(13,21),(20,21),(31,21),(3,21),(20,18),(24,9)]: g[y][x]="T"
for x,y in [(9,10),(15,10),(24,11),(11,18)]: g[y][x]="B"
for x,y in [(14,9),(21,9),(12,15),(30,12),(22,16),(4,12)]: g[y][x]="L"
for x,y in [(3,11),(4,11),(29,11),(30,11)]: g[y][x]="F"
ent+=[["npc","eldrin",18,10],["npc","hilda",8,11],["npc","borin",13,9],["npc","nils",22,12],["npc","edda",27,11],["npc","sella",10,15],["npc","timo",20,15],["sign","sign_winter",15,20],["shrine","",14,15],["fish","",25,18],["pick","note3",31,8,"note",1],["chest","c2_v1",30,17,"mana_s",1]]
M["winterfels"]={"area":"r_winterfels",**SNOW,"music":"snowtown","tiles":rows(g),"wpos":[160,40],"exits":{"s":["frostpfad",10,2]},"start":[16,21],"ent":ent}
DUN={"area":"r_chrono","theme":"temple","pal":"chrono","music":"chrono","spike":"icespike","dark":"8494b4","beam":"a0e8ff"}
room("c_entry",[2,4],P,[["shrine","",16,5],["enemy","iceslime",6,4]],{"n":["c_hall","open"],"s":["frostpfad","open",36,3]})
room("c_hall",[2,3],P,[["enemy","iceslime",7,5],["enemy","clockman",13,4],["enemy","iceslime",12,7]],{"s":["c_entry","open"],"w":["c_ice","open"],"e":["c_gear","open"],"n":["c_mid","key"]})
room("c_ice",[1,3],[(14,7),(13,2),(4,4)],[["sign","sign_block_ice",17,8],["block","",6,7],["plate","",13,3],["chest","c2_map",17,2,"dmap",1],["chest","c2_k1",9,4,"key",1,"switch"]],{"e":["c_hall","open"]},tiles=[("i",[(x,y) for x in range(3,17) for y in range(2,9) if (x,y) not in((14,7),(13,2),(4,4))])])
room("c_gear",[3,3],[(6,3),(6,7),(13,3),(13,7)],[["enemy","gear",8,3],["enemy","gear",11,7],["enemy","clockman",15,5],["enemy","frostmage",10,5],["chest","c2_compass",17,8,"compass",1],["chest","c2_k2",17,2,"key",1,"clear"]],{"w":["c_hall","open"]})
room("c_mid",[2,2],P,[["enemy","snowwolf",7,4],["enemy","iceslime",13,7]],{"s":["c_hall","open"],"e":["c_mini","open"],"w":["c_fire","open"],"n":["c_shell","key"]},tiles=[("I",[(1,5)])])
room("c_mini",[3,2],C,[["mini","warden",10,4],["chest","c2_fire",10,6,"fire",1,"mini"]],{"w":["c_mid","open"]})
room("c_fire",[1,2],[(8,3),(11,3),(8,7),(11,7)],[["brazier","",4,3],["brazier","",15,3],["brazier","",4,7],["brazier","",15,7],["sign","sign_fire",13,5],["chest","c2_big",10,5,"big_key",1,"switch"]],{"e":["c_mid","open"],"n":["c_clock","open"]},fire_time=12)
room("c_clock",[1,1],[(4,7),(15,7)],[["crystal","moon",6,3],["crystal","sun",10,3],["crystal","star",14,3],["sign","sign_clock",12,8],["chest","c2_hp",10,5,"heart_piece",2,"order"],["chest","c2_ring",3,2,"ring_spd",1],["enemy","clockman",15,5]],{"s":["c_fire","open"]},order=["star","moon","sun"])
room("c_shell",[2,1],[(x,4) for x in range(1,19) if x not in(9,10)],[["enemy","golem",6,7],["enemy","frostmage",14,7],["chest","c2_pot",3,2,"potion_l",1]],{"s":["c_mid","open"],"n":["c_boss","boss"]},tiles=[("I",[(9,4),(10,4)])])
room("c_boss",[2,0],C,[["boss","aion",10,4]],{"s":["c_shell","open"]},boss_music="boss2",victory=["give:seal_time:1","give:chrono:1","give:heart_piece:1","coins:60","quest:main2:2","victory:chrono"],victory_say=["aion_done"])
# ===== Kapitel 3: Aqualis =====
g=grid(50,32);border(g,50,32);oval(24,16,14,9.5,"~");oval(24,15,5.5,3.6,".")
road(43,14,7,2);road(41,8,2,18);road(8,26,35,2);road(8,6,2,21);road(8,6,34,2);road(24,18,2,9);road(24,14,2,5)
for x,y,rx,ry in [(14.4,15,2.2,1.6),(32,11,1.7,1.6),(32,20,1.7,1.6)]: oval(x,y,rx,ry,".")
ent=[]
for n,x,y in [("house2",12,2),("house3",20,2),("house4",29,2),("house1",3,20)]: rect(g,x,y,5,3,"H");ent.append(["house",n,x,y]);rect(g,x+2,y+3,1,1,":")
rect(g,5,23,4,1,":")
rect(g,21,12,8,2,"#");g[13][24]="O";g[13][25]="O"
for x,y in [(2,3),(9,3),(18,3),(26,3),(36,3),(45,3),(46,9),(45,20),(46,27),(36,29),(28,29),(17,29),(4,29),(3,14),(4,9),(39,29),(47,22),(3,17),(44,11),(38,10),(11,29)]: g[y][x]="T"
for x,y in [(38,3),(39,3),(44,18),(45,18),(5,11),(5,12),(12,29),(13,29),(33,29),(6,17),(44,24)]: g[y][x]=","
for x,y in [(10,5),(27,5),(37,4),(43,17),(10,17),(23,28)]: g[y][x]="L"
for x,y in [(18,5),(35,5),(9,20)]: g[y][x]="B"
ent+=[["npc","seren",25,5],["npc","taria",17,5],["npc","nym",34,5],["npc","orlan",10,23],["npc","liora",27,28],["sign","sign_aqua",43,12],["shrine","",38,8],["fish","",11,20],["fish","",31,24],
 ["barrier","!quest:main3=0",24,25,"barrier_lake"],["barrier","!quest:main3=0",25,25,"barrier_lake"],
 ["pick","shell1",6,14,"shell",1],["pick","shell2",15,25,"shell",1],["pick","shell3",40,20,"shell",1],["pick","shell4",44,28,"shell",1],
 ["chest","c3_i1",14,15,"pearl",1],["chest","c3_i2",32,11,"star_shard",1],["chest","c3_i3",32,20,"star_shard",1],["chest","c3_f1",46,5,"mana_s",2],
 ["enemy","crab",12,24],["enemy","crab",36,27],["enemy","crab",6,9],["enemy","raider",42,22],["enemy","raider",20,27],["enemy","naga",19,20],["enemy","naga",31,16],["enemy","jelly",28,21],["enemy","jelly",17,11],["enemy","slime",45,24]]
M["aqualis"]={"area":"r_aqualis","theme":"lake","music":"lake","amb":"amb_out","trees":["tree0","tree1","tree2"],"tiles":rows(g),"wpos":[18,96],"exits":{"e":["hainfurt",2,12]},"warp":{"24,13":["w_entry",9,8],"25,13":["w_entry",10,8]},"start":[46,14],"boots":True,"ent":ent}
DUN={"area":"r_water","theme":"temple","pal":"water","music":"deep","spike":"geyser","dark":"7898a8","beam":"90ffe8","amb":"amb_cave"}
room("w_entry",[2,4],P,[["shrine","",16,5],["enemy","crab",6,4]],{"n":["w_hall","open"],"s":["aqualis","open",24,15]},water=[(2,8),(3,8),(2,7)])
room("w_hall",[2,3],[(5,2),(14,2),(5,8),(14,8)],[["enemy","crab",4,5],["enemy","jelly",9,5],["enemy","naga",10,5]],{"s":["w_entry","open"],"w":["w_plate","open"],"e":["w_shell","open"],"n":["w_mid","key"]},water=[(x,y) for x in range(8,12) for y in(4,5,6)])
room("w_plate",[1,3],[(5,5),(14,5)],[["block","",7,6],["block","",12,6],["plate","",7,3],["plate","",12,3],["chest","c3_map",3,8,"dmap",1],["chest","c3_k1",10,8,"key",1,"switch"],["enemy","jelly",10,3]],{"e":["w_hall","open"]},water=[(x,y) for x in(9,10) for y in(4,5,6)])
room("w_shell",[3,3],P,[["enemy","crab",9,4],["enemy","crab",13,7],["enemy","raider",14,4],["chest","c3_compass",17,8,"compass",1],["chest","c3_k2",17,2,"key",1,"clear"]],{"w":["w_hall","open"]},water=[(2,2),(3,2),(2,3),(9,8),(10,8),(11,8)])
room("w_mid",[2,2],P,[["enemy","raider",7,4],["enemy","jelly",13,6]],{"s":["w_hall","open"],"e":["w_mini","open"],"w":["w_frost","open"],"n":["w_bridge","key"]})
room("w_mini",[3,2],[],[["mini","crabking",10,4],["chest","c3_frost",10,6,"frost",1,"mini"]],{"w":["w_mid","open"]},water=[(2,2),(3,2),(2,8),(3,8),(16,2),(17,2),(16,8),(17,8)])
room("w_frost",[1,2],[(4,3),(4,7)],[["enemy","naga",13,7],["enemy","crab",7,7],["chest","c3_big",4,5,"big_key",1]],{"e":["w_mid","open"],"n":["w_order","open"]},water=[(x,y) for x in(12,13,14) for y in range(1,10)])
room("w_order",[1,1],[],[["crystal","moon",5,3],["crystal","sun",10,3],["crystal","star",15,3],["sign","sign_deep",12,8],["chest","c3_hp",10,7,"heart_piece",2,"order"],["chest","c3_iron",3,8,"iron",3]],{"s":["w_frost","open"]},water=[(x,y) for x in range(1,19) for y in range(1,6) if (x,y) not in((5,3),(10,3),(15,3))],order=["sun","star","moon"])
room("w_bridge",[2,1],[(3,2),(16,2),(3,8),(16,8)],[["enemy","naga",5,5],["enemy","naga",14,5],["enemy","jelly",10,3],["chest","c3_pot",17,2,"potion_l",1]],{"s":["w_mid","open"],"n":["w_boss","boss"]},water=[(x,y) for x in range(1,19) for y in(4,5,6)])
room("w_boss",[2,0],[],[["boss","neryx",10,2]],{"s":["w_bridge","open"]},water=[(x,y) for x in(3,4,5,14,15,16) for y in(2,3,4,7,8)]+[(x,y) for x in(8,9,10,11) for y in(4,5)],boss_music="boss2",victory=["give:seal_water:1","give:tide_boots:1","give:heart_piece:1","coins:80","quest:main3:2","victory:tide_boots"],victory_say=["neryx_done"])
for k in M: M[k].setdefault("start",[9,6] if k in("c_shell",) else [7,7] if k=="w_order" else [6,6] if k in("w_hall","w_boss") else [9,3] if k=="w_plate" else [10,7] if k in("w_bridge","c_ice") else [6,5] if k=="w_mini" or k=="c_fire" else [10,4])
dump("maps",M)
# Texte zuletzt: alle Schlüssel vorhanden
dump("lang",L)
# --- Prüfung: jedes Objekt ist von der Karte aus erreichbar
SOL="THFBL~#XbI"
for k,m in M.items():
    t=m["tiles"];W,H=len(t[0]),len(t);seen={tuple(m["start"])};st=list(seen)
    sol={(e[2],e[3]) for e in m["ent"] if e[0] in("sign","chest","npc","shrine","crystal","brazier")}
    while st:
        x,y=st.pop()
        for d in((1,0),(-1,0),(0,1),(0,-1)):
            p=(x+d[0],y+d[1])
            if 0<=p[0]<W and 0<=p[1]<H and p not in seen and p not in sol and t[p[1]][p[0]] not in SOL.replace("X","").replace("I","").replace("~","" if k[:2]=="w_" or m.get("boots") else "~"): seen.add(p);st.append(p)
    assert tuple(m["start"]) not in sol and t[m["start"][1]][m["start"][0]] not in SOL,k
    for e in m["ent"]:
        if e[0]=="house": continue
        if e[0] in("fish","boss") or e[1] in("naga","jelly"): continue
        x,y=e[2],e[3];assert t[y][x] not in SOL,(k,e,t[y][x])
        assert any((x+a,y+b) in seen for a,b in((0,1),(1,0),(-1,0),(0,-1))),(k,e)
print("Karten ok:",len(M))
