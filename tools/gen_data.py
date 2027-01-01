"""Erzeugt data/*.json. Texte, Werte und Karten werden hier gepflegt."""
import json
L={
"title":["ELDORIA","ELDORIA"],"subtitle":["Das Vermächtnis der sieben Sterne","Legacy of the Seven Stars"],
"continue":["Fortsetzen","Continue"],"new":["Neues Spiel","New Game"],"load":["Spiel laden","Load Game"],"settings":["Einstellungen","Settings"],"credits":["Credits","Credits"],"quit":["Beenden","Quit"],"back":["Zurück","Back"],
"resume":["Weiter","Resume"],"inventory":["Inventar","Inventory"],"quests":["Questlog","Quest Log"],"map":["Karte","Map"],"save":["Speichern","Save"],"to_menu":["Zum Hauptmenü","Main Menu"],
"slot":["Platz","Slot"],"empty":["leer","empty"],"saved":["Gespeichert.","Saved."],"save_failed":["Speichern fehlgeschlagen!","Save failed!"],
"music":["Musik","Music"],"effects":["Effekte","Effects"],"language":["Sprache: Deutsch","Language: English"],"deadzone":["Totzone","Dead zone"],"vibration":["Vibration","Vibration"],"shake":["Wackeln","Screen shake"],"difficulty":["Schwierigkeit","Difficulty"],"easy":["Leicht","Easy"],"diff_0":["Weniger Gegner, die langsamer und nacheinander angreifen. Halber Schaden.","Fewer enemies that attack slowly, one after another. Half damage."],"diff_1":["Das Abenteuer, wie es gedacht ist.","The adventure as intended."],"diff_2":["Mehr Gegner, schnelle Angriffe und Geschosse, kurze Pausen. Anderthalbfacher Schaden.","More enemies, fast attacks and projectiles, short breaks. One and a half times the damage."],"normal":["Normal","Normal"],"hard":["Schwer","Hard"],"on":["an","on"],"off":["aus","off"],
"controls":["Steuerung","Controls"],"press_new":["Taste drücken…","Press a button…"],"reset":["Standard","Defaults"],
"act_attack":["Schwert","Sword"],"act_interact":["Interagieren","Interact"],"act_dodge":["Rolle, halten: Rennen","Roll, hold: run"],"act_item":["Item nutzen","Use item"],"act_cycle":["Item wechseln","Next item"],"act_shield":["Schild","Shield"],"act_inventory":["Inventar","Inventory"],"act_map":["Karte","Map"],"act_pause":["Pause","Pause"],"act_left":["Links","Left"],"act_right":["Rechts","Right"],"act_up":["Hoch","Up"],"act_down":["Runter","Down"],
"active":["Aktiv","Active"],"done":["Fertig","Completed"],"no_quests":["Noch keine Quests.","No quests yet."],
"got":["Erhalten","Obtained"],"locked":["Verschlossen. Ein Schlüssel fehlt.","Locked. You need a key."],"need_boss_key":["Dafür brauchst du den Großen Schlüssel.","You need the Big Key."],"full":["Davon kannst du nicht mehr tragen.","You can't carry any more."],"no_money":["Dafür fehlt dir etwas.","You're missing something."],"no_magic":["Keine Magie.","No magic."],
"game_over":["Kael ist gefallen…","Kael has fallen…"],"retry":["Vom letzten Speicherpunkt","From last save"],
"learn_spin_scroll":["Schwertwirbel gelernt! Voll aufladen, dann Ausweichen drücken.","Learned Spin Attack! Charge fully, then press Dodge."],
"open":["Öffnen","Open"],"nothing":["Nichts ausgerüstet","Nothing equipped"],
"r_hainfurt":["Hainfurt","Hainfurt"],"r_forest":["Flüsterpfad","Whisper Path"],"r_temple":["Waldtempel","Forest Temple"],
"credits_text":["Code, Pixelgrafik und Klänge: eigens für dieses Projekt mit Claude erstellt. Engine: Godot (MIT-Lizenz).","Code, pixel art and audio: made for this project with Claude. Engine: Godot (MIT license)."],
"n_mira":["Mira","Mira"],"n_torben":["Torben","Torben"],"n_fynn":["Fynn","Fynn"],"n_greta":["Greta","Greta"],"n_brom":["Brom","Brom"],"n_oskar":["Oskar","Oskar"],"n_lina":["Lina","Lina"],"n_rurik":["Rurik","Rurik"],"n_elira":["Elira","Elira"],
"intro4":["Am Morgen war ihr Haus leer. Kael nahm das Amulett und ging zu Rurik, der alten Wache.","By morning her house was empty. Kael took the amulet and went to Rurik, the old guard."],"intro1":["In der Nacht fiel ein Stern über Hainfurt.","One night a star fell over Hainfurt."],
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
"wide":["Breitbild","Widescreen"],"light":["Lichteffekte","Light effects"],"ambience":["Umgebung","Ambience"],"fullscreen":["Vollbild","Fullscreen"],"credits_font":["Titelschrift: Jersey 10 (SIL OFL 1.1)","Title font: Jersey 10 (SIL OFL 1.1)"],"house_locked":["Niemand öffnet.","Nobody answers."],"hint_controls":["Ausweichen gedrückt halten: rennen. Alle Tasten: Pause > Steuerung.","Hold dodge to run. All buttons: Pause > Controls."],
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
"intro_crabking":["Eine Panzerkrabbe! Wenn ihre Schere feststeckt, ist sie verwundbar.","A Shellback! When its claw is stuck, it is vulnerable."],"intro_neryx":["Neryx erhebt sich! Friere sie ein, wenn sie zum Angriff ansetzt.","Neryx rises! Freeze her as she prepares to attack."],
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
"seren3":["Das Wasser ist wieder klar! Doch hör zu: Ich sah Morvath ohne Helm.","The water is clear again! But listen: I saw Morvath without his helmet."],"seren4":["Es ist König Arvand. Er will seine tote Frau zurückholen, und jemand flüstert ihm zu …","It is King Arvand. He wants his dead wife back, and someone whispers to him …"],"seren6":["Möge das Wasser dich tragen.","May the water carry you."],
"liora1":["Psst. Liora, Diebin. Ich klaue nur von Leuten, die es verdienen.","Psst. Liora, thief. I only steal from those who deserve it."],"liora2":["Auf den kleinen Inseln liegen Truhen. Mit den richtigen Stiefeln kämst du hin.","There are chests on the small islands. With the right boots you could get there."],"liora3":["Schicke Stiefel! Die Inseln gehören dir. Fast alle.","Nice boots! The islands are yours. Most of them."],
"nym1":["Krabben und Quallen überall! Besiege 8 Gegner, ja?","Crabs and jellyfish everywhere! Defeat 8 enemies, will you?"],"nym_wait":["Noch nicht genug. Achtung: Leuchtende Quallen nicht schlagen!","Not enough yet. Careful: don't strike glowing jellyfish!"],"nym_done":["Endlich Ruhe! Hier, 80 Münzen.","Peace at last! Here, 80 coins."],"nym_after":["Ware gefällig?","Care for some goods?"],
"orlan1":["Angeln beruhigt. Fang 3 Fische an den Blasen im Wasser und zeig sie mir.","Fishing calms the soul. Catch 3 fish where the water bubbles and show me."],"orlan_wait":["Geduld. Erst drücken, wenn es zuckt.","Patience. Only press when it twitches."],"orlan_done":["Petri Heil! 60 Münzen, und ab jetzt brate ich dir deine Fische.","Well caught! 60 coins, and from now on I'll fry your fish."],"orlan_after":["Gebratener Fisch gibt Kraft.","Fried fish gives strength."],
"taria1":["Ich sammle Muscheln. Am Ufer liegen 4 besonders schöne.","I collect shells. There are 4 especially pretty ones along the shore."],"taria_wait":["Hast du alle vier?","Do you have all four?"],"taria_done":["Wie sie glänzen! Der Herzsplitter ist für dich.","How they shine! This heart piece is for you."],"taria_after":["Hörst du das Meer darin?","Can you hear the sea inside?"],
"sign_frost":["Norden: Winterfels. Osten: Chronostempel.","North: Winterfels. East: Temple of Time."],"sign_winter":["Winterfels. Bitte Tür zu, es zieht!","Winterfels. Shut the door, there's a draft!"],"sign_block":["Block verkeilt? Verlass den Raum, dann steht er wieder am Anfang.","Block stuck? Leave the room and it returns to its place."],"sign_block_ice":["Auf Eis rutscht der Block bis zum nächsten Hindernis. Verkeilt? Raum verlassen.","On ice the block slides to the next obstacle. Stuck? Leave the room."],"sign_clock":["Der Stern geht auf, der Mond verblasst, die Sonne bleibt.","The star rises, the moon fades, the sun remains."],"sign_fire":["Vier Flammen zugleich. Die Zeit läuft.","Four flames at once. Time is ticking."],"sign_aqua":["Aqualis. Insel: Versunkener Tempel.","Aqualis. Island: Sunken Temple."],"sign_deep":["Sonne über dem Meer, dann der Stern, zuletzt der Mond.","Sun above the sea, then the star, and last the moon."],
"q_main2":["Gefrorene Zeit","Frozen Time"],"q_main2_0":["Reise nach Norden und sprich in Winterfels mit Eldrin.","Travel north and talk to Eldrin in Winterfels."],"q_main2_1":["Besiege Aion im Chronostempel, im Osten der Frostgipfel.","Defeat Aion in the Temple of Time, east in the Frost Peaks."],"q_main2_2":["Kehre zu Eldrin zurück.","Return to Eldrin."],
"q_main3":["Klage der Tiefe","Lament of the Deep"],"q_main3_0":["Reise westlich von Hainfurt nach Aqualis und sprich mit Seren.","Travel west of Hainfurt to Aqualis and talk to Seren."],"q_main3_1":["Rette Neryx im Versunkenen Tempel auf der Insel.","Save Neryx in the Sunken Temple on the island."],"q_main3_2":["Kehre zu Seren zurück.","Return to Seren."],
"q_ice":["Eisforschung","Ice Research"],"q_ice_0":["Bring Edda 3 Eiskristalle.","Bring Edda 3 ice crystals."],"q_sled":["Timos Schlitten","Timo's Sled"],"q_sled_0":["Finde den Schlitten auf dem gefrorenen See.","Find the sled on the frozen lake."],"q_melody":["Alte Melodie","Old Melody"],"q_melody_0":["Finde 3 Notenblätter für Sella.","Find 3 sheets of music for Sella."],
"q_shells":["Muschelsuche","Shell Hunt"],"q_shells_0":["Finde 4 Muscheln am Ufer.","Find 4 shells along the shore."],"q_fish":["Petri Heil","Gone Fishing"],"q_fish_0":["Fange 3 Fische und zeig sie Orlan.","Catch 3 fish and show them to Orlan."],"q_pest":["Plage am See","Lake Pests"],"q_pest_0":["Besiege 8 Gegner und sprich mit Nym.","Defeat 8 enemies and talk to Nym."],
"seren5":["Mira wurde zu den Aschenlanden gebracht, östlich vom Flüsterpfad. Der Weg ist jetzt frei.","Mira was taken to the Ashlands, east of the Whisper Path. The way is open now."],
"barrier_e":["Heiße Asche versperrt den Weg nach Osten.","Hot ash blocks the road east."],"barrier_s":["Der Weg nach Süden ist noch gesperrt.","The road south is still closed."],"barrier_forge":["Das Tor zur Schmiede ist verriegelt. Varek in Glutheim hat den Schlüssel.","The forge gate is barred. Varek in Glutheim has the key."],"barrier_pyr":["Sandverwehungen. Rashid in der Oase weiß Rat.","Sand drifts. Rashid in the oasis can help."],"barrier_storm":["Eine Windwand. Sprich mit Aeris in Aerion.","A wall of wind. Talk to Aeris in Aerion."],
"r_wisper":["Flüsterwald","Whisperwood"],"r_mond":["Mondhain","Moongrove"],"r_soul":["Tempel verlorener Seelen","Temple of Lost Souls"],"r_silber":["Silberhafen","Silver Harbor"],"b_eater":["Seelenfresser","Soul Eater"],"b_veyra":["Veyra, Hüterin der Seelen","Veyra, Keeper of Souls"],"barrier_wood":["Dichter Nebel. Hier komme ich noch nicht weiter.","Thick fog. I can't pass here yet."],"barrier_coast":["Die Küstenstraße ist noch gesperrt.","The coast road is still closed."],"barrier_soul":["Klagende Stimmen halten mich zurück. Selene in Mondhain weiß vielleicht Rat.","Wailing voices hold me back. Maybe Selene in Moongrove can help."],"intro_eater":["Der Seelenfresser saugt alles ein! Halte Abstand, bis er erschöpft ist.","The Soul Eater inhales everything! Keep away until it is exhausted."],"intro_veyra":["Veyra: „Keiner verlässt mich mehr.“ Ihr Schleier hält jede Klinge auf. Nur ein Schatten kommt hindurch.","Veyra: 'No one leaves me again.' Her veil stops every blade. Only a shadow can pass."],"veyra_done":["Veyra: „Ich wollte sie nur behalten … Lass sie ziehen. Und nimm das letzte Siegel.“","Veyra: 'I only wanted to keep them … Let them go. And take the last seal.'"],"n_selene":["Selene","Selene"],"n_orwin":["Orwin","Orwin"],"n_nara":["Nara","Nara"],"n_vey":["Vey","Vey"],"n_elun":["Elun","Elun"],"n_doran":["Kapitän Doran","Captain Doran"],"n_maren":["Maren","Maren"],"n_yago":["Yago","Yago"],"n_enna":["Enna","Enna"],"n_kett":["Kett","Kett"],"aeris7":["Der Weg in den Flüsterwald beginnt südlich vom Flüsterpfad. Sprich in Mondhain mit Selene.","The way into the Whisperwood starts south of the Whisper Path. Talk to Selene in Moongrove."],"selene1":["Der Wald hat mir dein Kommen zugeflüstert, Kael. Ich bin Selene.","The forest whispered of your coming, Kael. I am Selene."],"selene2":["Veyra geleitete einst die Toten zu den Sternen. Seit Morvath hier war, lässt sie niemanden mehr gehen.","Veyra once guided the dead to the stars. Since Morvath was here, she lets no one go."],"selene3":["Ich beruhige die Stimmen vor ihrem Tempel. Er liegt im Nordosten des Waldes.","I will calm the voices at her temple. It lies in the north-east of the forest."],"selene_wait":["Der Tempel verlorener Seelen liegt im Nordosten.","The Temple of Lost Souls lies in the north-east."],"selene4":["Hörst du? Der Wald singt wieder. Unter den Seelen war eine, die nicht fortging: Sie wohnt in deinem Amulett.","Do you hear? The forest sings again. One soul did not leave: she lives in your amulet."],"selene5":["Es ist deine Mutter Elenya. Sie gab ihr Leben für dich. Nimm die Sternenexplosion, ihren stärksten Zauber.","It is your mother Elenya. She gave her life for you. Take the Star Nova, her strongest spell."],"selene6":["Alle sieben Siegel leuchten. Morvath wird es spüren.","All seven seals are shining. Morvath will feel it."],"nara1":["Mondblumen blühen nur, wo der Wald träumt. Bringst du mir 4?","Moonflowers bloom only where the forest dreams. Will you bring me 4?"],"nara_wait":["Sie leuchten blau, abseits der Wege.","They glow blue, away from the paths."],"nara_done":["Wie sie duften! Dieser Herzsplitter ist für dich.","What a scent! This heart piece is for you."],"nara_after":["Jetzt träume ich auch wieder.","Now I dream again, too."],"vey1":["Schattenwölfe, überall. Erlege 10 Gegner, dann zahle ich gut.","Shadow wolves everywhere. Defeat 10 enemies and I pay well."],"vey_wait":["Noch keine zehn.","Not ten yet."],"vey_done":["Saubere Arbeit. 140 Münzen.","Clean work. 140 coins."],"vey_after":["Der Wald gehört wieder den Lebenden.","The forest belongs to the living again."],"elun1":["Ich finde keine Ruhe. Mein Ring liegt noch irgendwo im Westen des Waldes.","I find no rest. My ring still lies somewhere in the west of the forest."],"elun_wait":["Er war aus Silber, mit einem blauen Stein.","It was silver, with a blue stone."],"elun_done":["Mein Ring … danke. Ich lehre dich die Schattenkugel.","My ring … thank you. I will teach you the Shadow Orb."],"elun_after":["Nun kann ich in Frieden ruhen.","Now I can rest in peace."],"orwin1":["Orwin, Schmied der Mondklinge. Bring mir Perlen und Münzen, dann erwacht sie für dich.","Orwin, smith of the Moon Blade. Bring pearls and coins, and she will wake for you."],"orwin_letter":["Ein Brief von Enna? Sie lebt! Sag ihr, ich komme zum nächsten Vollmond.","A letter from Enna? She lives! Tell her I'll come at the next full moon."],"enna1":["Du reist viel, oder? Bring diesen Brief bitte zu Orwin nach Mondhain.","You travel a lot, don't you? Please take this letter to Orwin in Moongrove."],"enna_wait":["Orwin ist Schmied in Mondhain.","Orwin is a smith in Moongrove."],"enna_done":["Zum Vollmond! Nimm diesen Herzsplitter, und alles Glück der See.","At full moon! Take this heart piece and all the luck of the sea."],"enna_after":["Noch achtmal schlafen!","Eight more sleeps!"],"doran1":["Kapitän Doran, zu Diensten. Drei Perlen fehlen mir für ein neues Segel.","Captain Doran, at your service. I'm three pearls short of a new sail."],"doran_wait":["Perlen findet man in Truhen am Wasser oder beim Angeln.","You find pearls in chests by the water or while fishing."],"doran_done":["Prächtig! 260 Münzen, wie versprochen.","Splendid! 260 coins, as promised."],"doran_after":["Wenn alles vorbei ist, segeln wir zum Horizont.","When this is over, we'll sail for the horizon."],"maren1":["Piraten am Südstrand! Besiege 8 Gegner, dann kann der Markt wieder öffnen.","Pirates on the south beach! Defeat 8 enemies so the market can reopen."],"maren_wait":["Der Südstrand ist noch nicht sicher.","The south beach isn't safe yet."],"maren_done":["Du hast den Markt gerettet! Hier, 120 Münzen.","You saved the market! Here, 120 coins."],"maren_after":["Frische Ware, frischer Wind!","Fresh goods, fresh wind!"],"yago1":["Triff 8 Scheiben in 30 Sekunden mit dem Lichtbogen. Magie geht auf mich. Bereit?","Hit 8 targets in 30 seconds with the light bow. Magic is on me. Ready?"],"archery_won":["Volltreffer! Was für ein Auge!","Bullseye! What an eye!"],"kett1":["Echtes Spiegelglas! Dieser Schild wirft Geschosse zurück.","Real mirror glass! This shield throws projectiles back."],"sign_wood":["Osten: Mondhain. Nordosten: … (Der Rest ist zerkratzt.)","East: Moongrove. North-east: … (The rest is scratched out.)"],"sign_mond":["Mondhain. Tritt leise auf.","Moongrove. Tread softly."],"sign_silber":["Silberhafen, Tor von Lumeria. Süden: Strand.","Silver Harbor, gate of Lumeria. South: beach."],"sign_soul":["Vier Seelenlichter, ehe die Klage endet.","Four soul lights before the lament ends."],"sign_veil":["Nur wer selbst zum Schatten wird, geht durch den Schleier.","Only one who becomes a shadow walks through the veil."],"q_main7":["Verlorene Seelen","Lost Souls"],"q_main7_0":["Reise südlich vom Flüsterpfad in den Flüsterwald und sprich in Mondhain mit Selene.","Travel south of the Whisper Path into the Whisperwood and talk to Selene in Moongrove."],"q_main7_1":["Erlöse Veyra im Tempel verlorener Seelen.","Free Veyra in the Temple of Lost Souls."],"q_main7_2":["Kehre zu Selene zurück.","Return to Selene."],"q_flowers":["Mondblumen","Moonflowers"],"q_flowers_0":["Finde 4 Mondblumen im Flüsterwald.","Find 4 moonflowers in the Whisperwood."],"q_hunt":["Schattenjagd","Shadow Hunt"],"q_hunt_0":["Besiege 10 Gegner und sprich mit Vey.","Defeat 10 enemies and talk to Vey."],"q_ring":["Eluns Ring","Elun's Ring"],"q_ring_0":["Finde Eluns Ring im Westen des Flüsterwalds.","Find Elun's ring in the west of the Whisperwood."],"q_letter":["Post nach Mondhain","Mail for Moongrove"],"q_letter_0":["Bring Ennas Brief zu Orwin in Mondhain.","Take Enna's letter to Orwin in Moongrove."],"q_letter_1":["Bring Enna die Antwort nach Silberhafen.","Bring Enna the answer in Silver Harbor."],"q_pirates":["Piraten!","Pirates!"],"q_pirates_0":["Besiege 8 Gegner und sprich mit Maren.","Defeat 8 enemies and talk to Maren."],"q_sail":["Ein neues Segel","A New Sail"],"q_sail_0":["Bring Kapitän Doran 3 Perlen.","Bring Captain Doran 3 pearls."],"end_7":["Ende von Kapitel 7","End of Chapter 7"],
"r_schatten":["Schattenreich","Shadow Realm"],"r_fort":["Morvaths Festung","Morvath's Fortress"],"r_herz":["Herz der Schöpfung","Heart of Creation"],"b_morvath":["Morvath","Morvath"],"b_vaelkor":["Vaelkor, der Flüsterer","Vaelkor, the Whisperer"],"barrier_fort":["Eine Wand aus Schatten. Elira steht davor.","A wall of shadow. Elira stands before it."],"intro_morvath":["Morvath: „Du trägst das Licht, das mir fehlt.“ Fang seinen schweren Hieb mit dem Schild ab!","Morvath: 'You carry the light I lack.' Catch his heavy blow with your shield!"],"intro_vaelkor":["Vaelkor: „Ein König war mein Schwert. Du wirst meine Krone.“ Wenn Sterne fallen, sammle sie alle!","Vaelkor: 'A king was my sword. You shall be my crown.' When stars fall, gather them all!"],"morvath_1":["Der Helm fällt. Arvand: „Ich wollte nur ihre Stimme noch einmal hören …“","The helmet falls. Arvand: 'I only wanted to hear her voice once more …'"],"morvath_2":["„Er hat mir zugeflüstert. Jede Nacht. Sein Name ist Vaelkor, und er wartet im Norden.“","'He whispered to me. Every night. His name is Vaelkor, and he waits to the north.'"],"vaelkor_1":["Vaelkor: „Solange jemand trauert … flüstere ich …“ Seine Stimme verweht.","Vaelkor: 'As long as someone grieves … I whisper …' His voice fades."],"vaelkor_2":["Dahinter schlägt etwas. Langsam und warm.","Something is beating behind him. Slow and warm."],"n_elira_v":["Elira","Elira"],"n_elira_h":["Elira","Elira"],"n_mira_h":["Mira","Mira"],"n_mira_z":["Mira","Mira"],"n_elenya_h":["Elenya","Elenya"],"n_elenya_z":["Elenya","Elenya"],"n_arvand_h":["Arvand","Arvand"],"n_arvand_z":["Arvand","Arvand"],"n_heart":["Herz der Schöpfung","Heart of Creation"],"selene7":["Das Schattentor am Teich ist offen. Geh, wenn du bereit bist. Der Wald wartet auf dich.","The shadow gate by the pond is open. Go when you are ready. The forest will wait for you."],"elira_v1":["Du dachtest doch nicht, dass ich dich allein gehen lasse?","You didn't think I'd let you go alone, did you?"],"elira_v2":["Dein Vater starb hier, um das Herz der Schöpfung zu schützen. Morvath will es öffnen und seine Königin zurückholen.","Your father died here protecting the Heart of Creation. Morvath wants to open it and bring back his queen."],"elira_v3":["Ich halte die Schattenwand offen. Hol Mira nach Hause, Kael.","I will hold the wall of shadow open. Bring Mira home, Kael."],"elira_v4":["Ich bin hier. Geh.","I'm here. Go."],"mira_h1":["Kael! Du bist gewachsen. Oder ist das die Rüstung? Komm her, Junge.","Kael! You've grown. Or is that the armor? Come here, boy."],"arvand_h1":["Sieben Reiche habe ich verdunkelt, für einen Tag mit ihr. Verzeih mir nicht. Mach es besser.","I darkened seven realms for one day with her. Do not forgive me. Do better."],"elenya_h1":["Mein Kleiner. All die Jahre habe ich dein Herz schlagen hören.","My little one. All these years I have heard your heart beating."],"elenya_h2":["Das Herz kann mich zurückgeben, wenn du ihm dein Licht schenkst. Aber wähle für dich, nicht für mich.","The Heart can give me back if you give it your light. But choose for yourself, not for me."],"elira_h1":["Es gibt einen anderen Weg. Zwei können tragen, was einen zerbricht.","There is another way. Two can carry what breaks one."],"heart1":["Das Herz der Schöpfung schlägt. Es fragt nicht mit Worten.","The Heart of Creation beats. It does not ask in words."],"heart2":["Das Herz zeigt dir noch einmal beide Wege.","The Heart shows you both paths once more."],"choice":["Was tust du?","What will you do?"],"end_a_t":["Das Opfer","The Sacrifice"],"end_b_t":["Das Gleichgewicht","The Balance"],"end_a_d":["Kael gibt dem Herzen sein Sternenlicht. Seine Mutter kehrt zurück.","Kael gives the Heart his starlight. His mother returns."],"end_b_d":["Kael teilt sein Licht mit Elira. Zusammen hüten sie die Siegel.","Kael shares his light with Elira. Together they guard the seals."],"not_yet":["Noch nicht","Not yet"],"not_yet_d":["Du kannst dir Zeit lassen.","You can take your time."],"seen":["gesehen","seen"],"after_end":["Die Welt bleibt offen. Das Herz zeigt dir auch das andere Ende.","The world stays open. The Heart can show you the other ending, too."],"ea1":["Kael legt das Amulett in das Herz. Das Licht, das ihn durch sieben Tempel trug, verlässt ihn.","Kael lays the amulet into the Heart. The light that carried him through seven temples leaves him."],"ea2":["Aus dem Leuchten tritt eine Frau, die er nur aus Liedern kennt. „Da bist du ja“, sagt sie.","From the glow steps a woman he knows only from songs. 'There you are,' she says."],"ea3":["Arvand bleibt im Schattenreich. Er räumt Stein für Stein, bis dort wieder etwas wächst.","Arvand stays in the shadow realm. He clears it stone by stone, until something grows there again."],"ea4":["In Hainfurt ist der Tisch zu klein geworden. Mira holt einen Stuhl. Flocke bekommt den Rest.","In Hainfurt the table has become too small. Mira fetches a chair. Flocke gets the leftovers."],"ea5":["Die Sterne leuchten jetzt ohne ihn. Kael schaut trotzdem jede Nacht hinauf.","The stars now shine without him. Kael looks up every night all the same."],"eb1":["Kael gibt das Licht nicht her, und er behält es nicht. Elira legt ihre Hand auf seine.","Kael does not give the light away, nor does he keep it. Elira lays her hand on his."],"eb2":["„Dann darf ich gehen“, sagt Elenya. Sie küsst ihn auf die Stirn und wird ein Stern unter Sternen.","'Then I may go,' says Elenya. She kisses his forehead and becomes a star among stars."],"eb3":["Arvand kehrt ohne Krone zurück. Rurik gibt ihm eine Schaufel, Mira eine Suppe.","Arvand returns without a crown. Rurik hands him a shovel, Mira a bowl of soup."],"eb4":["Sieben Siegel brauchen Hüter. Kapitän Dorans neues Segel ist schon gesetzt.","Seven seals need guardians. Captain Doran's new sail is already set."],"eb5":["„Welcher ist deine Mutter?“, fragt Elira. Kael zeigt hinauf. Er muss nicht suchen.","'Which one is your mother?' asks Elira. Kael points up. He doesn't have to search."],"cr1":["Idee und Leitung: Jan","Idea and direction: Jan"],"cr2":["Code, Pixelgrafik und Musik: mit Claude erstellt","Code, pixel art and music: made with Claude"],"cr3":["Engine: Godot (MIT-Lizenz)","Engine: Godot (MIT license)"],"thanks":["Danke fürs Spielen!","Thank you for playing!"],"mira_z1":["Die Suppe steht auf dem Herd. Helden müssen auch essen.","Soup's on the stove. Heroes need to eat, too."],"elenya_z1":["Erzähl mir noch mal von den Himmelsinseln. Von Anfang an.","Tell me about the Sky Islands again. From the beginning."],"arvand_z1":["Hier wächst etwas. Siehst du? Ganz klein.","Something is growing here. See? Very small."],"elira7":["Seit es vorbei ist, schlafe ich wieder. Du auch?","Since it ended I can sleep again. You too?"],"sign_fort":["Der Weg nach Norden gehört dem König.","The way north belongs to the king."],"sign_glut2":["Vier Feuer, und das Eis gibt die Klinge frei.","Four fires, and the ice releases the blade."],"q_main8":["Das Herz der Schöpfung","The Heart of Creation"],"q_main8_0":["Geh durch das Schattentor in Mondhain und sprich mit Elira.","Go through the shadow gate in Moongrove and talk to Elira."],"q_main8_1":["Besiege Morvath in seiner Festung.","Defeat Morvath in his fortress."],"q_main8_2":["Besiege Vaelkor hinter dem Thronsaal.","Defeat Vaelkor beyond the throne room."],"q_main8_3":["Entscheide am Herz der Schöpfung.","Decide at the Heart of Creation."],
"r_asche":["Aschenlande","Ashlands"],"r_glutheim":["Glutheim","Glutheim"],"r_forge":["Schmiede des Feuers","Forge of Fire"],"r_arena":["Arena von Glutheim","Arena of Glutheim"],"r_sahran":["Sahran","Sahran"],"r_oase":["Oase Sahran","Sahran Oasis"],"r_pyramid":["Wüstenpyramide","Desert Pyramid"],"r_himmel":["Himmelsinseln","Sky Islands"],"r_aerion":["Aerion","Aerion"],"r_storm":["Tempel des Sturms","Temple of Storms"],
"b_forger":["Schmiedegolem","Forge Golem"],"b_ignar":["Ignar, Herr der Glut","Ignar, Lord of Embers"],"b_scorpking":["Riesenskorpion","Giant Scorpion"],"b_kharum":["Kharum, der steinerne Pharao","Kharum, the Stone Pharaoh"],"b_thunderbird":["Donnervogel","Thunderbird"],"b_zephar":["Zephar, der Sturmfürst","Zephar, Lord of Storms"],
"intro_forger":["Der Schmiedegolem schürt seine Glut. Nach drei Schlägen überhitzt er!","The Forge Golem stokes its fire. After three blows it overheats!"],"intro_ignar":["Ignar: „Ich schmiede Morvaths Krone!“ Steckt sein Hammer fest, reiß ihm mit dem Greifhaken den Panzer auf.","Ignar: 'I forge Morvath's crown!' When his hammer is stuck, tear his armor open with the grappling hook."],
"intro_scorpking":["Ein Riesenskorpion! Beim dritten Stich bleibt sein Stachel stecken.","A Giant Scorpion! On the third strike its sting gets stuck."],"intro_kharum":["Kharum: „Niemand stört den Schlaf der Könige.“ Zerschlage seine Hände mit dem Erdhammer!","Kharum: 'None disturb the sleep of kings.' Shatter his hands with the earth hammer!"],
"intro_thunderbird":["Der Donnervogel stürzt quer durch den Raum. An der Wand wird er benommen.","The Thunderbird dives across the room. Hitting the wall stuns it."],"intro_zephar":["Zephar: „Der Himmel gehört dem Sturm!“ Landet er auf einem Podest, gleite hinüber und schlag zu.","Zephar: 'The sky belongs to the storm!' When he lands on a platform, glide across and strike."],
"ignar_done":["Ignar: „Die Krone … ist schon fort. Nimm meine Robe, Feuerherz.“","Ignar: 'The crown … is already gone. Take my robe, fire-heart.'"],"kharum_done":["Kharum: „Vaelkor … er flüstert aus den Schatten. Das Siegel der Erde ist dein.“","Kharum: 'Vaelkor … he whispers from the shadows. The seal of earth is yours.'"],"zephar_done":["Der Sturm legt sich. Zephar neigt den Kopf und schenkt dir seine Stiefel.","The storm calms. Zephar bows his head and gives you his boots."],
"learn_hook":["Greifhaken: zieht dich zu Pfosten und Truhen, betäubt Gegner.","Grappling hook: pulls you to posts and chests, stuns foes."],"learn_hammer":["Erdhammer: treibt Pflöcke ein, drückt Knöpfe, zerschlägt Risse.","Earth hammer: drives pegs, presses buttons, smashes cracks."],"learn_wind_cloak":["Windmantel: Ausweichen gedrückt halten, um über Abgründe zu gleiten.","Wind cloak: hold dodge to glide across chasms."],
"n_varek":["Varek","Varek"],"n_asha":["Asha","Asha"],"n_korb":["Korb","Korb"],"n_pyra":["Pyra","Pyra"],"n_rashid":["Rashid","Rashid"],"n_samira":["Samira","Samira"],"n_jafar":["Jafar","Jafar"],"n_malik":["Malik","Malik"],"n_zahra":["Zahra","Zahra"],"n_keno":["Keno","Keno"],"n_aeris":["Aeris","Aeris"],"n_cirrus":["Cirrus","Cirrus"],"n_talia":["Talia","Talia"],"n_boreas":["Boreas","Boreas"],
"varek1":["Du riechst nach Seewasser, Junge. Varek, Schmiedemeister.","You smell of lake water, boy. Varek, master smith."],"varek2":["Morvath hat unseren Ignar geblendet. Er schmiedet ihm eine Krone aus Siegelkraft.","Morvath has blinded our Ignar. He is forging him a crown of seal power."],"varek3":["Ich entriegle das Tor im Norden der Aschenlande. Deine Tante war hier, sie hat mir das für dich gegeben: Mut.","I'll unbar the gate in the north of the Ashlands. Your aunt was here. She left something for you: courage."],"varek_wait":["Das Tor liegt im Norden der Aschenlande.","The gate is in the north of the Ashlands."],
"varek4":["Die Esse brennt wieder für uns! Aber die Krone wurde nach Süden geschafft.","The forge burns for us again! But the crown was taken south."],"varek5":["Zur Pyramide von Sahran, südlich von Aqualis. Such dort Rashid.","To the pyramid of Sahran, south of Aqualis. Find Rashid there."],"varek6":["Guter Stahl, gutes Herz.","Good steel, good heart."],
"asha1":["Bring mir 3 Glutsteine. Feuerwesen tragen sie in sich.","Bring me 3 ember stones. Fire creatures carry them."],"asha_wait":["Noch nicht genug Glut.","Not enough ember yet."],"asha_done":["Heiß! Hier: ein großer Trank und 70 Münzen.","Hot! Here: a large potion and 70 coins."],"asha_after":["Die Glut singt, hörst du?","The embers sing, can you hear?"],
"korb1":["Drei Wellen, ein Sieger! Ich bringe dich in die Arena. Wer verliert, wacht am letzten Speicherpunkt auf.","Three waves, one winner! I'll take you to the arena. Lose and you wake at your last save."],"arena_won":["Die Menge jubelt! Du hast die Arena gewonnen.","The crowd cheers! You won the arena."],"wave":["Welle","Wave"],
"pyra1":["Mein Werkzeug liegt irgendwo draußen in der Asche.","My tools are somewhere out in the ash."],"pyra_wait":["Schau in den Süden der Aschenlande.","Look in the south of the Ashlands."],"pyra_done":["Mein Werkzeug! Dieser Herzsplitter ist für dich.","My tools! This heart piece is for you."],"pyra_after":["Endlich wieder schmieden!","Forging again at last!"],
"rashid1":["Fremder mit dem Stern! Rashid grüßt dich.","Stranger with the star! Rashid greets you."],"rashid2":["In der Pyramide erwachte Kharum. Männer brachten eine Krone hinein, und eine Frau.","Kharum awoke in the pyramid. Men brought a crown inside, and a woman."],"rashid3":["Ich lasse die Sandverwehung räumen. Der Eingang liegt im Süden der Wüste.","I'll have the sand drift cleared. The entrance is in the south of the desert."],"rashid_wait":["Die Pyramide liegt im Süden der Wüste.","The pyramid is in the south of the desert."],
"rashid4":["Kharum schläft wieder. Mira ließ diese Nachricht zurück: „Kael, folge dem Sturm.“","Kharum sleeps again. Mira left this message: 'Kael, follow the storm.'"],"rashid5":["In Winterfels öffnete sich ein Himmelstor, sagen die Händler. Finde Aeris in Aerion.","A sky gate opened in Winterfels, the traders say. Find Aeris in Aerion."],"rashid6":["Mögen deine Schritte leicht sein.","May your steps be light."],
"samira1":["Gewürze, Tränke, Neuigkeiten! Was darf es sein?","Spices, potions, news! What will it be?"],
"jafar1":["Zwei alte Schriftrollen liegen in der Wüste. Ich zahle gut.","Two old scrolls lie in the desert. I pay well."],"jafar_wait":["Halte an den Ruinen Ausschau.","Keep an eye out near the ruins."],"jafar_done":["Sie erzählen von Vaelkor! 120 Münzen, wie versprochen.","They speak of Vaelkor! 120 coins, as promised."],"jafar_after":["Vaelkor wollte alle sieben Kräfte vereinen …","Vaelkor wanted to unite all seven powers …"],
"malik1":["Skorpione, Würmer, Banditen. Besiege 10 davon!","Scorpions, worms, bandits. Defeat 10 of them!"],"malik_wait":["Noch nicht genug.","Not enough yet."],"malik_done":["Stark! 100 Münzen für dich.","Strong! 100 coins for you."],"malik_after":["Die Wachen schlafen wieder ruhig.","The guards sleep soundly again."],
"zahra1":["Der Wind hat 3 Gewürzbeutel in die Wüste geweht.","The wind blew 3 spice pouches into the desert."],"zahra_wait":["Folge deiner Nase!","Follow your nose!"],"zahra_done":["Mmh, dieser Duft! Der Ring des Glücks gehört dir.","Mmm, that smell! The ring of luck is yours."],"zahra_after":["Mein Curry gibt Kraft und wärmt.","My curry gives strength."],
"keno1":["Wettrennen! Lauf zu allen Sternen, bevor die Zeit abläuft. Los!","Race! Reach all the stars before time runs out. Go!"],"race_won":["Geschafft! Du hast die Strecke gemeistert.","You did it! You mastered the course."],"race_lost":["Zeit abgelaufen. Versuch es noch einmal!","Time's up. Try again!"],
"aeris1":["Ein Kind der Erde, hier oben! Ich bin Aeris.","A child of the earth, up here! I am Aeris."],"aeris2":["Zephar tobt, seit Morvath die Krone durch die Wolken trug. Sein Sturm zerreißt unsere Inseln.","Zephar has raged since Morvath carried the crown through the clouds. His storm is tearing our islands apart."],"aeris3":["Ich öffne die Windwand. Der Tempel liegt im Norden der Inseln.","I will open the wall of wind. The temple is in the north of the islands."],"aeris_wait":["Der Tempel des Sturms liegt im Norden.","The Temple of Storms is in the north."],
"aeris4":["Der Himmel atmet auf! Sieh hinab: das Schattenreich, und mittendrin Morvaths Festung.","The sky breathes again! Look down: the shadow realm, and in its midst Morvath's fortress."],"aeris5":["Nur noch das Siegel des Schattens fehlt. Es ruht im Flüsterwald, bei den verlorenen Seelen. Selene in Mondhain kennt den Weg.","Only the seal of shadow is missing. It rests in the Whisperwood, with the lost souls. Selene in Moongrove knows the way."],"aeris6":["Der Wind kennt deinen Namen, Kael.","The wind knows your name, Kael."],
"cirrus1":["Vier Sternensplitter, und ich schmiede dir das Sternenschwert.","Four star shards and I'll forge you the star sword."],
"talia1":["Zephars Sturm hat 4 goldene Federn verstreut. Hilfst du mir?","Zephar's storm scattered 4 golden feathers. Will you help me?"],"talia_wait":["Manche liegen auf kleinen Inseln. Dafür brauchst du Flügel, oder einen Mantel.","Some lie on small islands. You'd need wings for that, or a cloak."],"talia_done":["Wunderschön! Der Ring der Magie ist für dich.","Beautiful! The ring of magic is for you."],"talia_after":["Mit ihnen webe ich Wolken.","I weave clouds with them."],
"boreas1":["Die Sprungprüfung! Gleite über alle Sterne. Bereit? Los!","The leap trial! Glide across all the stars. Ready? Go!"],"boreas0":["Komm wieder, wenn du gleiten kannst.","Come back when you can glide."],
"sign_ash":["Norden: Schmiede des Feuers. Osten: Glutheim.","North: Forge of Fire. East: Glutheim."],"sign_glut":["Glutheim. Vorsicht, heiß!","Glutheim. Caution, hot!"],"sign_desert":["Süden: Pyramide. Osten: Oase.","South: pyramid. East: oasis."],"sign_sky":["Norden: Tempel des Sturms. Nicht hinunterschauen!","North: Temple of Storms. Don't look down!"],"sign_forge":["Sonne schmilzt, Mond kühlt, Stern vollendet.","Sun melts, moon cools, star completes."],"sign_dark":["Vier Lichter wecken die Könige.","Four lights wake the kings."],"sign_storm":["Der Mond ruft, der Stern antwortet, die Sonne schweigt zuletzt.","The moon calls, the star answers, the sun falls silent last."],"sign_buttons":["Drei Knöpfe, drei kräftige Schläge.","Three buttons, three mighty blows."],
"q_main4":["Die Krone aus Glut","The Crown of Embers"],"q_main4_0":["Reise östlich des Flüsterpfads in die Aschenlande und sprich in Glutheim mit Varek.","Travel east of the Whisper Path to the Ashlands and talk to Varek in Glutheim."],"q_main4_1":["Besiege Ignar in der Schmiede des Feuers.","Defeat Ignar in the Forge of Fire."],"q_main4_2":["Kehre zu Varek zurück.","Return to Varek."],
"q_main5":["Schlaf der Könige","Sleep of Kings"],"q_main5_0":["Reise südlich von Aqualis nach Sahran und sprich in der Oase mit Rashid.","Travel south of Aqualis to Sahran and talk to Rashid in the oasis."],"q_main5_1":["Besiege Kharum in der Wüstenpyramide.","Defeat Kharum in the Desert Pyramid."],"q_main5_2":["Kehre zu Rashid zurück.","Return to Rashid."],
"q_main6":["Folge dem Sturm","Follow the Storm"],"q_main6_0":["Nimm das Himmelstor in Winterfels und sprich in Aerion mit Aeris.","Take the sky gate in Winterfels and talk to Aeris in Aerion."],"q_main6_1":["Besiege Zephar im Tempel des Sturms.","Defeat Zephar in the Temple of Storms."],"q_main6_2":["Kehre zu Aeris zurück.","Return to Aeris."],
"q_ember":["Glutsteine","Ember Stones"],"q_ember_0":["Bring Asha 3 Glutsteine.","Bring Asha 3 ember stones."],"q_tools":["Verlorenes Werkzeug","Lost Tools"],"q_tools_0":["Finde Pyras Werkzeug in den Aschenlanden.","Find Pyra's tools in the Ashlands."],"q_scrolls":["Verlorene Schriftrollen","Lost Scrolls"],"q_scrolls_0":["Finde 2 Schriftrollen in der Wüste.","Find 2 scrolls in the desert."],"q_spice":["Duft der Wüste","Scent of the Desert"],"q_spice_0":["Finde 3 Gewürzbeutel.","Find 3 spice pouches."],"q_sandpest":["Wüstenplage","Desert Plague"],"q_sandpest_0":["Besiege 10 Gegner und sprich mit Malik.","Defeat 10 enemies and talk to Malik."],"q_feathers":["Goldene Federn","Golden Feathers"],"q_feathers_0":["Finde 4 goldene Federn auf den Himmelsinseln.","Find 4 golden feathers on the Sky Islands."],
"end_4":["Ende von Kapitel 4","End of Chapter 4"],"end_5":["Ende von Kapitel 5","End of Chapter 5"],"end_6":["Ende von Kapitel 6","End of Chapter 6"],"b_dorngar":["Dorngar","Dorngar"],"b_mini":["Moosritter","Moss Knight"],"b_warden":["Uhrwächter","Clock Warden"],"b_aion":["Aion, Wächter der Zeit","Aion, Keeper of Time"],"b_crabking":["Panzerkrabbe","Shellback"],"b_neryx":["Neryx, die Tiefenschlange","Neryx, the Deep Serpent"],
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
"shadow_cloak":["Schattenmantel","Shadow Cloak","3 Sekunden Schatten: durch Schleier und Geschosse gehen (4 Magie).","3 seconds of shadow: walk through veils and projectiles (4 magic).","tool",1,0,0],
"shadow":["Schattenkugel","Shadow Orb","Sucht sich ihr Ziel selbst (4 Magie).","Seeks its own target (4 magic).","spell",1,0,0],
"nova":["Sternenexplosion","Star Nova","Trifft alle Gegner ringsum (9 Magie).","Hits all foes around you (9 magic).","spell",1,0,0],
"mirror_shield":["Spiegelschild","Mirror Shield","Wirft Geschosse zurück.","Throws projectiles back.","shield",1,0,0],
"moon_blade":["Mondklinge","Moon Blade","Stark, Magie füllt sich schneller.","Strong, magic refills faster.","weapon",1,0,0],
"star_blade":["Sternenklinge","Star Blade","Geschmiedet aus dem Licht der sieben Sterne.","Forged from the light of the seven stars.","weapon",1,0,0],
"moonflower":["Mondblume","Moonflower","Nara sucht sie.","Nara is looking for them.","quest",9,0,0],
"lost_ring":["Silberring","Silver Ring","Gehört Elun.","Belongs to Elun.","quest",1,0,0],
"letter":["Ennas Brief","Enna's Letter","Für Orwin in Mondhain.","For Orwin in Moongrove.","quest",1,0,0],
"seal_shadow":["Siegel des Schattens","Seal of Shadow","Das siebte Siegel.","The seventh seal.","quest",1,0,0],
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
"hook":["Greifhaken","Grappling Hook","Zieht dich zu Pfosten und Truhen.","Pulls you to posts and chests.","tool",1,0,0],
"hammer":["Erdhammer","Earth Hammer","Pflöcke, Knöpfe, rissige Wände.","Pegs, buttons, cracked walls.","tool",1,0,0],
"gust":["Windstoß","Gust","Bläst Gegner und Geschosse weg (2 Magie).","Blows away foes and projectiles (2 magic).","spell",1,0,0],
"wind_cloak":["Windmantel","Wind Cloak","Ausweichen halten: über Abgründe gleiten.","Hold dodge: glide over chasms.","boots",1,0,0],
"storm_boots":["Sturmstiefel","Storm Boots","Du läufst schneller.","You run faster.","boots",1,0,0],
"firerobe":["Feuerrobe","Fire Robe","Fängt 40 % ab. Warm.","Absorbs 40 %. Warm.","armor",1,0,0],
"skyplate":["Himmelsrüstung","Sky Armor","Fängt die Hälfte der Treffer ab.","Absorbs half of all damage.","armor",1,0,0],
"ring_life":["Ring der Lebensenergie","Ring of Life","Heilt langsam.","Heals slowly.","ring",1,0,0],
"ring_luck":["Ring des Glücks","Ring of Luck","Gegner lassen mehr fallen.","Foes drop more.","ring",1,0,0],
"ring_mage":["Ring der Magie","Ring of Magic","Magie kehrt schneller zurück.","Magic returns faster.","ring",1,0,0],
"star_sword":["Sternenschwert","Star Sword","Geschmiedet aus Sternensplittern.","Forged from star shards.","weapon",1,0,0],
"ember_ore":["Glutstein","Ember Stone","Noch warm.","Still warm.","material",99,0,7],
"spice":["Gewürzbeutel","Spice Pouch","Gehört Zahra.","Belongs to Zahra.","quest",3,0,0],
"feather":["Goldene Feder","Golden Feather","Federleicht.","Light as itself.","quest",4,0,0],
"scroll":["Schriftrolle","Scroll","Von Vaelkor ist die Rede.","It speaks of Vaelkor.","quest",2,0,0],
"tools":["Werkzeug","Tools","Gehört Pyra.","Belongs to Pyra.","quest",1,0,0],
"curry":["Scharfes Wüstenessen","Spicy Desert Dish","3 Herzen, 60 s mehr Kraft.","3 hearts, 60 s more power.","consumable",3,25,8],
"cloudcake":["Wolkenkuchen","Cloud Cake","3 Herzen, 60 s schneller.","3 hearts, 60 s faster.","consumable",3,25,8],
"seal_fire":["Siegel des Feuers","Seal of Fire","Eines von sieben.","One of seven.","quest",1,0,0],
"seal_earth":["Siegel der Erde","Seal of Earth","Eines von sieben.","One of seven.","quest",1,0,0],
"seal_wind":["Siegel des Windes","Seal of Wind","Eines von sieben.","One of seven.","quest",1,0,0],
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
STATS={"mirror_shield":{"magic":1,"mirror":1},"moon_blade":{"mp":0.4},"star_blade":{"mp":0.4},"shield":{},"iron_shield":{"magic":1},"leather":{"def":0.2},"frostcoat":{"def":0.33,"warm":1},"ring_str":{"atk":1},"ring_def":{"def":0.15},"ring_spd":{"spd":0.12},"firerobe":{"def":0.4,"warm":1},"skyplate":{"def":0.5,"warm":1},"ring_life":{"regen":0.08},"ring_luck":{"luck":1},"ring_mage":{"mp":0.8}}
SRC={"star_blade":"m_ice","shadow_cloak":"v_mini","shadow":"elun","nova":"selene","mirror_shield":"kett","moon_blade":"orwin","moonflower":"wisperwald","lost_ring":"wisperwald","letter":"enna","seal_shadow":"veyra","hook":"f_mini","hammer":"p_mini","gust":"aeris","wind_cloak":"s_mini","storm_boots":"zephar","firerobe":"ignar","skyplate":"talia","ring_life":"arena","ring_luck":"zahra","ring_mage":"talia","star_sword":"cirrus","ember_ore":"fire enemies","spice":"sahran","feather":"himmel","scroll":"sahran","tools":"asche","curry":"samira","cloudcake":"aeris","seal_fire":"ignar","seal_earth":"kharum","seal_wind":"zephar","steel_sword":"borin","leather":"borin","frostcoat":"borin","ring_str":"sella","ring_def":"edda","ring_spd":"c_clock","fire":"c_mini","frost":"w_mini","chrono":"aion","tide_boots":"neryx","soup":"hilda","berries":"hilda","fish":"fishing","fish_fried":"orlan","pearl":"fishing, aqualis","ice_crystal":"ice enemies","shell":"aqualis","sled":"frostpfad","note":"frostpfad, winterfels","seal_time":"aion","seal_water":"neryx","sword":"rurik","shield":"rurik","iron_sword":"brom","iron_shield":"brom","lightbow":"t_mini","bomb":"torben","potion_s":"torben, greta","potion_l":"greta, torben","mana_s":"torben, drops","slime":"slime","iron":"chests, drops, torben","heart_piece":"oskar, t_order, dorngar","star_shard":"forest, t_order","key":"t_east, t_e2","big_key":"t_mini","dmap":"t_west","compass":"t_nw","spin_scroll":"t_e2","seal_light":"dorngar","amulet":"start"}
items={}
for k,v in I.items():
    L["i_"+k]=v[:2]; L["id_"+k]=v[2:4]
    items[k]={"category":v[4],"stack":v[5],"buy":v[6],"sell":v[7],"stats":STATS.get(k,{}),"rarity":2 if k in("star_sword","shadow_cloak","nova","mirror_shield","moon_blade","seal_shadow","star_blade","skyplate","wind_cloak","seal_fire","seal_earth","seal_wind","seal_light","seal_time","seal_water","amulet","chrono","tide_boots") else 1 if k in("shadow","hook","hammer","gust","storm_boots","firerobe","ring_life","ring_luck","ring_mage","steel_sword","frostcoat","ring_str","ring_def","ring_spd","fire","frost","pearl","iron_sword","iron_shield","lightbow","spin_scroll","star_shard","heart_piece","potion_l","big_key") else 0,"use":{"lightbow":"bow","bomb":"bomb","potion_s":"heal:4","potion_l":"heal:99","mana_s":"mana:10","fire":"cast","frost":"cast","chrono":"cast","soup":"food:def:0.25:60:4","berries":"food:spd:0.18:45:2","fish_fried":"food:atk:1:60:4","curry":"food:atk:2:60:6","cloudcake":"food:spd:0.2:60:6","shadow":"cast","nova":"cast","shadow_cloak":"shade","hook":"hook","hammer":"hammer","gust":"cast"}.get(k,""),"source":SRC.get(k,"")}
import sys;sys.path.insert(0,"tools")
from inhalt_items import X,SHOP,NEWSHOP,DROP2,SCATTER,SECRETS
for k,v in X.items():
    L["i_"+k]=v[:2]; L["id_"+k]=v[2:4]
    items[k]={"category":v[4],"stack":v[5],"buy":v[6],"sell":v[7],"rarity":v[8],"use":v[9],"stats":v[10],"source":v[11]}
items["amulet"]["category"]="amulet";items["amulet"]["stats"]={"mp":0.1};L["id_amulet"]=["Warm wie eine Hand. Magie kehrt etwas schneller zurück.","Warm as a hand. Magic returns a little faster."]
for k,v in SECRETS.items(): L["s_"+k]=v[2:4]
L.update({"buff_mp":["Magie","Magic"],"buff_warm":["Wärme","Warmth"],"thread":["Roter Faden","Red thread"],"thread_on":["immer","always"],"thread_key":["auf Knopfdruck","on button press"],"act_guide":["Roter Faden","Red thread"],"voices":["Stimmen beim Sprechen","Speech sounds"],"bigtext":["Große Schrift","Large text"],"smooth":["Weiche Bewegung","Smooth motion"],"fps":["Bildrate anzeigen","Show frame rate"],"stats":["Übersicht","Overview"],"secret_found":["Geheimnis entdeckt!","Secret discovered!"],"revived":["Der Kristall zerspringt. Du lebst!","The crystal shatters. You live!"],
"no_arrows":["Keine Pfeile.","No arrows."],"no_bow":["Dafür brauchst du einen Bogen.","You need a bow for that."],"rod_found":["Hier lehnt eine alte Angel. Du nimmst sie mit.","An old fishing rod leans here. You take it."],"drop":["Ablegen","Drop"],"sort":["Sortieren","Sort"],"dropped":["Abgelegt","Dropped"],"cant_drop":["Das behältst du lieber.","Better keep that."],"drop_ask":["Nochmal drücken: 1 ablegen","Press again: drop 1"],
"tab_1":["Waffen","Weapons"],"tab_2":["Ausrüstung","Equipment"],"tab_3":["Werkzeuge und Zauber","Tools and spells"],"tab_4":["Verbrauch","Consumables"],"tab_5":["Materialien","Materials"],"tab_6":["Questgegenstände","Quest items"],"tab_7":["Sammelstücke","Collectibles"],"tab_8":["Karten und Dokumente","Maps and documents"],
"sort_0":["Art","Type"],"sort_1":["Seltenheit","Rarity"],"sort_2":["Name","Name"],"quick":["Schnellwahl","Quick select"],"ngplus":["Neues Spiel +","New Game +"],"ng_ask":["Nochmal bestätigen: Geschichte neu, Ausrüstung bleibt.","Confirm again: story restarts, gear stays."],"ng_start":["Alles beginnt von vorn. Die Gegner sind stärker.","Everything begins anew. Foes are stronger."],
"st_total":["Abschluss","Completion"],"st_main":["Hauptkapitel","Main chapters"],"st_side":["Nebenquests","Side quests"],"st_boss":["Bosse","Bosses"],"st_mini":["Minibosse","Minibosses"],"st_chest":["Truhen","Chests"],"st_shard":["Sternensplitter","Star shards"],"st_items":["Gegenstände","Items"],"st_secret":["Geheimnisse","Secrets"],"st_kills":["Besiegte Gegner","Foes defeated"],"st_time":["Spielzeit","Play time"],"st_ends":["Enden","Endings"],"st_diff":["Schwierigkeit","Difficulty"],"st_shots":["Schritte in km","Kilometers walked"]})
def dump(n,d): json.dump(d,open("data/%s.json"%n,"w"),ensure_ascii=False,indent=1)
dump("lang",L); dump("items",items); dump("secrets",{k:v[:2] for k,v in SECRETS.items()})
dump("weapons",{
 "broken_blade":{"damage":3,"reach":10,"width":14,"time":0.17,"active":[0.02,0.12],"recover":0.03,"knock":90,"charge":0.5,"charge_mult":2.0,"charge_reach":5,"spin_mult":2.0},
 "sun_blade":{"damage":9,"reach":18,"width":17,"time":0.2,"active":[0.03,0.14],"recover":0.05,"knock":170,"charge":0.6,"charge_mult":2.0,"charge_reach":9,"spin_mult":2.2},
 "bow":{"damage":3,"speed":190,"cd":0.42},"bow2":{"damage":5,"speed":215,"cd":0.32},"star_bow":{"damage":8,"speed":240,"cd":0.3},"crossbow":{"damage":4,"mana":4,"speed":220},"knife":{"damage":4,"speed":210},"lorb":{"damage":3,"speed":130},
 "ray":{"damage":9,"mana":4,"speed":0},"earth":{"damage":8,"mana":4,"speed":150},
 "sword":{"damage":2,"reach":13,"width":14,"time":0.24,"active":[0.04,0.16],"recover":0.06,"knock":110,"charge":0.7,"charge_mult":2.0,"charge_reach":6,"spin_mult":2.0},
 "iron_sword":{"damage":3,"reach":15,"width":15,"time":0.22,"active":[0.03,0.15],"recover":0.05,"knock":130,"charge":0.65,"charge_mult":2.0,"charge_reach":7,"spin_mult":2.0},
 "steel_sword":{"damage":4,"reach":16,"width":15,"time":0.2,"active":[0.03,0.14],"recover":0.04,"knock":140,"charge":0.6,"charge_mult":2.0,"charge_reach":8,"spin_mult":2.0},
 "star_sword":{"damage":6,"reach":18,"width":16,"time":0.19,"active":[0.03,0.14],"recover":0.04,"knock":150,"charge":0.55,"charge_mult":2.0,"charge_reach":9,"spin_mult":2.0},
 "moon_blade":{"damage":8,"reach":18,"width":16,"time":0.18,"active":[0.03,0.13],"recover":0.04,"knock":150,"charge":0.5,"charge_mult":2.0,"charge_reach":10,"spin_mult":2.0},
 "star_blade":{"damage":11,"reach":19,"width":17,"time":0.18,"active":[0.03,0.13],"recover":0.04,"knock":160,"charge":0.5,"charge_mult":2.0,"charge_reach":11,"spin_mult":2.0},
 "shadow":{"damage":7,"mana":4,"speed":130},"nova":{"damage":16,"mana":9,"speed":0},
 "hook":{"damage":1},"hammer":{"damage":4},"gust":{"damage":1,"mana":2,"speed":190},
 "fire":{"damage":4,"mana":3,"speed":150},"frost":{"damage":2,"mana":3,"speed":165},"chrono":{"damage":0,"mana":6,"time":4.5},
 "lightbow":{"damage":3,"mana":2,"speed":190}})
EN=({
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
 "emberslime":{"hp":12,"speed":82,"damage":1,"ai":"hop","sight":90,"drop":"ember_ore","chance":0.5,"like":"iceslime","sheet":["emberslime",3,5,6,11],"weak":"frost","immune":"fire"},
 "firebat":{"hp":7,"speed":54,"damage":1,"ai":"flutter","sight":110,"drop":"ember_ore","chance":0.3,"like":"bat","sheet":["firebat",2,5,6,9],"flying":True,"weak":"frost","immune":"fire"},
 "lavagolem":{"hp":30,"speed":20,"damage":2,"ai":"golem","sight":105,"drop":"ember_ore","chance":1.0,"like":"golem","sheet":["lavagolem",3,8,12,28],"weak":"frost","immune":"fire"},
 "salamander":{"hp":14,"speed":0,"damage":1,"ai":"naga","sight":130,"drop":"ember_ore","chance":0.5,"like":"naga","sheet":["salamander",3,6,0,18],"flying":True,"shot":"ember","weak":"frost","immune":"fire"},
 "firemage":{"hp":14,"speed":20,"damage":2,"ai":"mage","sight":140,"drop":"mana_s","chance":0.6,"human":True,"shot":"ember","weak":"frost","immune":"fire"},
 "forger":{"hp":80,"speed":26,"damage":2,"ai":"forger","sight":400,"mini":True,"sheet":["forger",3,13,18,40]},
 "scorpion":{"hp":16,"speed":46,"damage":1,"ai":"scorpion","sight":115,"drop":"iron","chance":0.4,"sheet":["scorpion",3,8,10,16],"shot":"seed","weak":"hammer"},
 "scarab":{"hp":8,"speed":56,"damage":1,"ai":"lunge","sight":100,"drop":"iron","chance":0.3,"like":"crab","sheet":["scarab",3,6,6,10],"weak":"hammer"},
 "worm":{"hp":18,"speed":0,"damage":2,"ai":"worm","sight":130,"drop":"potion_s","chance":0.4,"sheet":["worm",3,7,9,24]},
 "mummy":{"hp":20,"speed":20,"damage":2,"ai":"sword","sight":105,"drop":"mana_s","chance":0.4,"human":True,"weak":"fire"},
 "bandit":{"hp":16,"speed":38,"damage":2,"ai":"sword","sight":120,"drop":"iron","chance":0.5,"human":True},
 "scorpking":{"hp":100,"speed":40,"damage":2,"ai":"scorpking","sight":400,"mini":True,"sheet":["scorpking",3,16,20,34]},
 "cloudslime":{"hp":15,"speed":88,"damage":1,"ai":"hop","sight":95,"drop":"mana_s","chance":0.4,"like":"iceslime","sheet":["cloudslime",3,5,6,11]},
 "harpy":{"hp":15,"speed":46,"damage":2,"ai":"harpy","sight":130,"drop":"mana_s","chance":0.4,"sheet":["harpy",3,8,9,18],"flying":True},
 "spirit":{"hp":16,"speed":30,"damage":1,"ai":"jelly","sight":120,"drop":"mana_s","chance":0.5,"like":"jelly","sheet":["spirit",3,7,8,20],"flying":True},
 "windmage":{"hp":16,"speed":20,"damage":2,"ai":"mage","sight":140,"drop":"mana_s","chance":0.6,"human":True,"shot":"bolt"},
 "skyguard":{"hp":24,"speed":30,"damage":2,"ai":"guard","sight":115,"drop":"iron","chance":0.7,"human":True,"guard":True},
 "thunderbird":{"hp":110,"speed":60,"damage":2,"ai":"thunderbird","sight":400,"mini":True,"flying":True,"sheet":["thunderbird",3,14,18,36]},
 "shadowwolf":{"hp":24,"speed":58,"damage":2,"ai":"lunge","sight":110,"drop":"mana_s","chance":0.3,"like":"snowwolf","sheet":["shadowwolf",3,7,9,12],"weak":"light"},
 "ghost":{"hp":18,"speed":34,"damage":2,"ai":"ghost","sight":120,"drop":"mana_s","chance":0.5,"sheet":["ghost",3,7,8,20],"flying":True,"weak":"light"},
 "mushling":{"hp":18,"speed":84,"damage":1,"ai":"hop","sight":90,"drop":"potion_s","chance":0.15,"like":"iceslime","sheet":["mushling",3,6,7,14],"weak":"fire"},
 "wraith":{"hp":20,"speed":22,"damage":2,"ai":"mage","sight":140,"drop":"mana_s","chance":0.6,"human":True,"shot":"soul","weak":"light"},
 "soulknight":{"hp":30,"speed":30,"damage":2,"ai":"guard","sight":115,"drop":"iron","chance":0.6,"human":True,"guard":True},
 "gull":{"hp":14,"speed":50,"damage":1,"ai":"harpy","sight":110,"drop":"fish","chance":0.4,"like":"harpy","sheet":["gull",3,8,9,18],"flying":True},
 "pirate":{"hp":24,"speed":38,"damage":2,"ai":"sword","sight":115,"drop":"iron","chance":0.4,"human":True},
 "shadeguard":{"hp":40,"speed":32,"damage":2,"ai":"guard","sight":120,"drop":"iron","chance":0.6,"human":True,"guard":True,"weak":"light"},
 "shademage":{"hp":28,"speed":22,"damage":2,"ai":"mage","sight":145,"drop":"mana_s","chance":0.7,"human":True,"shot":"soul","weak":"light"},
 "vitra":{"hp":110,"speed":0,"damage":2,"ai":"boss","sight":400},"nefrun":{"hp":190,"speed":0,"damage":2,"ai":"boss","sight":400},"grahl":{"hp":170,"speed":0,"damage":2,"ai":"boss","sight":400},"lunara":{"hp":230,"speed":0,"damage":2,"ai":"boss","sight":400},"astraios":{"hp":260,"speed":0,"damage":2,"ai":"boss","sight":400},
 "morvath":{"hp":360,"speed":0,"damage":2,"ai":"boss","sight":400},"vaelkor":{"hp":460,"speed":0,"damage":2,"ai":"boss","sight":400},
 "eater":{"hp":140,"speed":28,"damage":2,"ai":"eater","sight":400,"mini":True,"sheet":["eater",3,18,22,38]},
 "veyra":{"hp":210,"speed":0,"damage":2,"ai":"boss","sight":400},
 "ignar":{"hp":140,"speed":0,"damage":2,"ai":"boss","sight":400},"kharum":{"hp":170,"speed":0,"damage":2,"ai":"boss","sight":400},"zephar":{"hp":170,"speed":0,"damage":2,"ai":"boss","sight":400},
 "aion":{"hp":80,"speed":0,"damage":2,"ai":"boss","sight":400},"neryx":{"hp":96,"speed":0,"damage":2,"ai":"boss","sight":400},
 "dorngar":{"hp":48,"speed":22,"damage":2,"ai":"boss","sight":400}})
for k,v in DROP2.items():
    if v[1]: EN[k]["drop2"]=v
dump("enemies",EN)
dump("quests",{"main":{"stages":3},"main2":{"stages":3},"main3":{"stages":3},"main4":{"stages":3},"main5":{"stages":3},"main6":{"stages":3},"main7":{"stages":3},"main8":{"stages":4},"flowers":{"stages":1,"need":{"moonflower":4}},"hunt":{"stages":1},"ring":{"stages":1,"need":{"lost_ring":1}},"letter":{"stages":2},"pirates":{"stages":1},"sail":{"stages":1,"need":{"pearl":3}},"ember":{"stages":1,"need":{"ember_ore":3}},"tools":{"stages":1,"need":{"tools":1}},"scrolls":{"stages":1,"need":{"scroll":2}},"spice":{"stages":1,"need":{"spice":3}},"sandpest":{"stages":1},"feathers":{"stages":1,"need":{"feather":4}},"ice":{"stages":1,"need":{"ice_crystal":3}},"sled":{"stages":1,"need":{"sled":1}},"melody":{"stages":1,"need":{"note":3}},"shells":{"stages":1,"need":{"shell":4}},"fish":{"stages":1,"need":{"fish":3}},"pest":{"stages":1},"herbs":{"stages":1,"need":{"slime":3}},"dog":{"stages":2},"wager":{"stages":1}})

# Dialogregeln: erste passende Regel gilt. if = Bedingungen, do = Folgen
N={
"rurik":{"look":"rurik","rules":[
 {"if":["quest:main=0"],"say":["rurik1","rurik2"],"do":["give:sword:1","give:shield:1","quest:main:1"]},
 {"if":["quest:main=1"],"say":["rurik2"]},{"say":["rurik3"]}]},
"torben":{"look":"torben","rules":[{"if":["quest:main4=done","!has:old_seal:1"],"say":["torben_seal"],"do":["give:old_seal:1","shop:torben"]},{"if":["flag:boss_dorngar"],"say":["torben2"],"do":["shop:torben"]},{"say":["torben1"],"do":["shop:torben"]}]},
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
 {"if":["quest:main3=2"],"say":["seren3","seren4","seren5"],"do":["quest:main3:done","quest:main4:0","ending:end_3"]},{"if":["quest:main3=done","quest:main4=none"],"say":["seren5"],"do":["quest:main4:0"]},{"say":["seren6"]}]},
"nym":{"look":"nym","rules":[{"if":["quest:pest=none"],"say":["nym1"],"do":["mark:pest_kills","quest:pest:0"]},{"if":["quest:pest=0","kills:pest_kills:8"],"say":["nym_done"],"do":["coins:80","quest:pest:done"]},
 {"if":["quest:pest=0"],"say":["nym_wait"],"do":["shop:nym"]},{"say":["nym_after"],"do":["shop:nym"]}]}}
def fetch(npc,q,item,n,rew,after=()):
    N[npc]={"look":npc,"rules":[{"if":["quest:%s=none"%q],"say":[npc+"1"],"do":["quest:%s:0"%q]},
     {"if":["quest:%s=0"%q,"has:%s:%d"%(item,n)],"say":[npc+"_done"],"do":["take:%s:%d"%(item,n),*rew,"quest:%s:done"%q]},
     {"if":["quest:%s=0"%q],"say":[npc+"_wait"]},{"say":[npc+"_after"],"do":list(after)}]}
def chief(npc,q,nxt,end):
    N[npc]={"look":npc,"rules":[{"if":["quest:%s=0"%q],"say":[npc+"1",npc+"2",npc+"3"],"do":["quest:%s:1"%q]},{"if":["quest:%s=1"%q],"say":[npc+"_wait"]},
     {"if":["quest:%s=2"%q],"say":[npc+"4",npc+"5"],"do":["quest:%s:done"%q]+(["quest:%s:0"%nxt] if nxt else [])+["ending:"+end]},{"say":[npc+"6"]}]}
chief("varek","main4","main5","end_4");chief("rashid","main5","main6","end_5");chief("aeris","main6","main7","end_6")
N["varek"]["rules"][1]["do"]=["shop:varek"];N["varek"]["rules"][3]["do"]=["shop:varek"]
N["aeris"]["rules"].insert(3,{"if":["quest:main7=0"],"say":["aeris7"],"do":["shop:aeris"]})
for q in(1,4): N["aeris"]["rules"][q]["do"]=["shop:aeris"]
N["korb"]={"look":"korb","rules":[{"say":["korb1"],"do":["goto:arena:9:7"]}]}
N["samira"]={"look":"samira","rules":[{"say":["samira1"],"do":["heal","shop:samira"]}]}
N["keno"]={"look":"keno","rules":[{"say":["keno1"],"do":["race"]}]}
N["boreas"]={"look":"boreas","rules":[{"if":["has:wind_cloak:1"],"say":["boreas1"],"do":["race"]},{"say":["boreas0"]}]}
N["cirrus"]={"look":"cirrus","rules":[{"say":["cirrus1"],"do":["shop:cirrus"]}]}
N["malik"]={"look":"malik","rules":[{"if":["quest:sandpest=none"],"say":["malik1"],"do":["mark:sand_kills","quest:sandpest:0"]},{"if":["quest:sandpest=0","kills:sand_kills:10"],"say":["malik_done"],"do":["coins:100","quest:sandpest:done"]},{"if":["quest:sandpest=0"],"say":["malik_wait"]},{"say":["malik_after"]}]}
fetch("asha","ember","ember_ore",3,["give:potion_l:1","coins:70"])
fetch("pyra","tools","tools",1,["give:heart_piece:1"])
fetch("jafar","scrolls","scroll",2,["coins:120"],["shop:jafar"])
fetch("zahra","spice","spice",3,["give:ring_luck:1","coins:30"])
fetch("talia","feathers","feather",4,["give:ring_mage:1","coins:50"],["shop:talia"])
fetch("edda","ice","ice_crystal",3,["give:ring_def:1","coins:30"])
fetch("timo","sled","sled",1,["give:heart_piece:1"])
fetch("sella","melody","note",3,["give:ring_str:1","coins:40"])
fetch("taria","shells","shell",4,["give:heart_piece:1"])
fetch("orlan","fish","fish",3,["coins:60"],["shop:orlan"])
def hunt(npc,q,mark,n,coins,after=()):
    N[npc]={"look":npc,"rules":[{"if":["quest:%s=none"%q],"say":[npc+"1"],"do":["mark:"+mark,"quest:%s:0"%q]},{"if":["quest:%s=0"%q,"kills:%s:%d"%(mark,n)],"say":[npc+"_done"],"do":["coins:%d"%coins,"quest:%s:done"%q]},{"if":["quest:%s=0"%q],"say":[npc+"_wait"]},{"say":[npc+"_after"],"do":list(after)}]}
chief("selene","main7","main8","end_7");N["selene"]["rules"][2]["do"].insert(0,"give:nova:1")
hunt("vey","hunt","hunt_kills",10,140);hunt("maren","pirates","pirate_kills",8,120,["shop:maren"])
fetch("nara","flowers","moonflower",4,["give:heart_piece:1"],["shop:nara"])
fetch("elun","ring","lost_ring",1,["give:shadow:1"])
fetch("doran","sail","pearl",3,["coins:260"])
N["orwin"]={"look":"orwin","rules":[{"if":["quest:letter=0","has:letter:1"],"say":["orwin_letter"],"do":["take:letter:1","quest:letter:1"]},{"say":["orwin1"],"do":["shop:orwin"]}]}
N["enna"]={"look":"enna","rules":[{"if":["quest:letter=none"],"say":["enna1"],"do":["give:letter:1","quest:letter:0"]},{"if":["quest:letter=0"],"say":["enna_wait"]},{"if":["quest:letter=1"],"say":["enna_done"],"do":["give:heart_piece:1","quest:letter:done"]},{"say":["enna_after"]}]}
N["yago"]={"look":"yago","rules":[{"say":["yago1"],"do":["archery"]}]}
N["kett"]={"look":"kett","rules":[{"say":["kett1"],"do":["shop:kett"]}]}
N["selene"]["rules"].insert(3,{"if":["quest:main8=0"],"say":["selene7"]})
N["elira"]["show"]+=["!quest:main8=%d"%i for i in range(4)];N["elira"]["rules"].insert(0,{"if":["quest:main8=done"],"say":["elira7"]})
N["elira_v"]={"look":"elira","show":["!quest:main8=2","!quest:main8=3","!quest:main8=done"],"rules":[{"if":["quest:main8=0"],"say":["elira_v1","elira_v2","elira_v3"],"do":["quest:main8:1"]},{"say":["elira_v4"]}]}
for k,say in(("mira",["mira_h1"]),("arvand",["arvand_h1"]),("elenya",["elenya_h1","elenya_h2"]),("elira",["elira_h1"])): N[k+"_h"]={"look":k,"show":["quest:main8=3"],"rules":[{"say":say}]}
N["mira_z"]={"look":"mira","show":["quest:main8=done"],"rules":[{"say":["mira_z1"],"do":["heal"]}]}
N["elenya_z"]={"look":"elenya","show":["flag:end_a"],"rules":[{"say":["elenya_z1"]}]}
N["arvand_z"]={"look":"arvand","show":["quest:main8=done"],"rules":[{"say":["arvand_z1"]}]}
N["heart"]={"look":"elenya","rules":[{"if":["quest:main8=done"],"say":["heart2"],"do":["choice"]},{"say":["heart1"],"do":["choice"]}]}
dump("npcs",N)
def b(i,n,c,once=False,**need): return {"item":i,"n":n,"coins":c,"need":need,"once":once}
SH=({"varek":{"title":"smithy","sell":True,"rows":[b("bomb",1,8),b("potion_l",1,60),b("mana_s",1,25),b("iron",1,28)]},
"samira":{"title":"shop","sell":True,"rows":[b("curry",1,25),b("potion_l",1,60),b("mana_s",1,25),b("bomb",1,8)]},
"aeris":{"title":"shop","sell":True,"rows":[b("cloudcake",1,25),b("potion_l",1,60),b("mana_s",1,25),b("gust",1,120,True)]},
"cirrus":{"title":"smithy","sell":False,"rows":[b("star_sword",1,150,True,star_shard=4)]},
"talia":{"title":"smithy","sell":False,"rows":[b("skyplate",1,220,True,iron=6)]},
"orwin":{"title":"smithy","sell":False,"rows":[b("moon_blade",1,180,True,pearl=2,iron=6)]},
"maren":{"title":"shop","sell":True,"rows":[b("curry",1,25),b("potion_l",1,60),b("mana_s",1,25),b("bomb",1,8)]},
"kett":{"title":"shop","sell":True,"rows":[b("mirror_shield",1,240,True),b("mana_s",1,25),b("iron",1,28)]},
"hilda":{"title":"inn","sell":True,"rows":[b("soup",1,15),b("berries",1,12),b("potion_s",1,20),b("potion_l",1,60)]},
"borin":{"title":"smithy","sell":False,"rows":[b("leather",1,60,True),b("steel_sword",1,90,True,iron=4,ice_crystal=2),b("frostcoat",1,110,True,ice_crystal=5)]},
"nym":{"title":"shop","sell":True,"rows":[b("bomb",1,8),b("mana_s",1,25),b("potion_l",1,60),b("iron",1,30)]},
"orlan":{"title":"grill","sell":False,"rows":[b("fish_fried",1,3,fish=1)]},
"torben":{"title":"shop","sell":True,"rows":[b("bomb",1,8),b("potion_s",1,20),b("potion_l",1,60),b("mana_s",1,25),b("iron",1,30)]},
"brom":{"title":"smithy","sell":False,"rows":[b("iron_sword",1,50,True,iron=3),b("iron_shield",1,60,True,iron=3)]},
"greta":{"title":"brew","sell":False,"rows":[b("potion_s",1,6,slime=2),b("mana_s",1,8,slime=3)]}})
def row(w): return {"item":w[0],"n":w[1],"coins":w[2],"need":w[4],"once":bool(w[3]),"if":w[5]}
for q in SHOP: SH[q[0]]["rows"].append(row(q[1:]))
for k,(t,s,r) in NEWSHOP.items(): SH[k]={"title":t,"sell":s,"rows":[row(w) for w in r]}
for k in SH:
    for r in SH[k]["rows"]: r["need"]={a:b for a,b in r["need"].items()}
dump("shops",SH)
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
ent+=[["npc","rurik",17,10],["npc","torben",10,19],["npc","brom",13,8],["npc","greta",30,9],["npc","oskar",9,10],["npc","dog_home",10,10],["npc","fynn",21,14],["npc","lina",24,12],["npc","elira",18,14],["npc","mira_z",8,8],["npc","elenya_z",5,8],
 ["barrier","!quest:main2=none",16,1,"barrier_n"],["barrier","!quest:main2=none",17,1,"barrier_n"],["barrier","!quest:main3=none",1,12,"barrier_w"],["barrier","!quest:main3=none",1,13,"barrier_w"],["sign","sign_village",33,11],["fish","",20,16],["shrine","",15,14],["chest","c_v1",33,3,"potion_s",1]]
M["hainfurt"]={"area":"r_hainfurt","theme":"village","tiles":rows(g),"exits":{"e":["forest",1,13],"n":["frostpfad",22,27],"w":["aqualis",47,14]},"wpos":[88,78],"music":"village","start":[6,8],"ent":ent}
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
oval(14,22,3.4,1.9,"~");rect(g,42,20,4,2,".");rect(g,39,20,7,2,":")
for x,y in [(12,6),(13,6),(13,5),(17,5),(16,11),(25,16),(26,16),(27,16),(24,15),(35,24),(36,24),(37,24),(38,20),(39,20),(4,23),(5,23),(25,24),(26,25),(41,8),(41,7),(33,6),(9,20),(10,19),(18,19),(19,20)]:
    if g[y][x]==".": g[y][x]=","
for x,y in [(4,10),(12,9),(31,14),(33,10),(23,15),(40,10),(40,23),(18,23),(4,15)]:
    if g[y][x]==".": g[y][x]="b"
g[6][20]="X";g[6][21]="X"
rect(g,26,25,2,5,":");rect(g,33,0,8,3,"#");g[2][36]="O";g[2][37]="O"
M["forest"]={"area":"r_forest","theme":"forest","tiles":rows(g),"exits":{"w":["hainfurt",34,12],"e":["aschenlande",1,14],"s":["wisperwald",22,2]},"wpos":[134,75],"music":"forest","trees":["tree0","tree1","tree2","tree3"],"warp":{"36,2":["t_entry",9,8],"37,2":["t_entry",10,8]},"start":[2,13],"ent":[
 ["enemy","slime",10,12],["enemy","slime",15,6],["enemy","slime",13,18],["enemy","slime",10,22],["enemy","bat",17,9],["enemy","wolf",26,14],["enemy","wolf",38,23],["enemy","slime",25,11],["enemy","slime",27,24],["enemy","archer",29,16],["enemy","guard",35,8],["enemy","bat",40,6],
 ["barrier","!quest:main4=none",44,20,"barrier_e"],["barrier","!quest:main4=none",44,21,"barrier_e"],["barrier","!quest:main7=none",26,27,"barrier_wood"],["barrier","!quest:main7=none",27,27,"barrier_wood"],["npc","dog",42,25],["chest","c_f1",5,25,"iron",2],["chest","c_f2",21,2,"star_shard",1],["sign","sign_temple",35,5],["shrine","",33,8]]}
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
M["frostpfad"]={"area":"r_frostpfad",**SNOW,"tiles":rows(g),"wpos":[84,33],"exits":{"s":["hainfurt",16,2],"n":["winterfels",16,21]},"warp":{"36,2":["c_entry",9,8],"37,2":["c_entry",10,8]},"start":[23,26],"ent":[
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
ent+=[["npc","eldrin",18,10],["npc","hilda",8,11],["npc","borin",13,9],["npc","nils",22,12],["npc","edda",27,11],["npc","sella",10,15],["npc","timo",20,15],["portal","up",3,15,"!quest:main6=none"],["sign","sign_winter",15,20],["shrine","",14,15],["fish","",25,18],["pick","note3",31,8,"note",1],["chest","c2_v1",30,17,"mana_s",1]]
M["winterfels"]={"area":"r_winterfels",**SNOW,"music":"snowtown","tiles":rows(g),"wpos":[141,37],"exits":{"s":["frostpfad",10,2]},"portals":{"up":["aerion",16,20]},"start":[16,21],"ent":ent}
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
rect(g,5,23,4,1,":");rect(g,24,28,2,4,":")
rect(g,21,12,8,2,"#");g[13][24]="O";g[13][25]="O"
for x,y in [(2,3),(9,3),(18,3),(26,3),(36,3),(45,3),(46,9),(45,20),(46,27),(36,29),(28,29),(17,29),(4,29),(3,14),(4,9),(39,29),(47,22),(3,17),(44,11),(38,10),(11,29)]: g[y][x]="T"
for x,y in [(38,3),(39,3),(44,18),(45,18),(5,11),(5,12),(12,29),(13,29),(33,29),(6,17),(44,24)]: g[y][x]=","
for x,y in [(10,5),(27,5),(37,4),(43,17),(10,17),(23,28)]: g[y][x]="L"
for x,y in [(18,5),(35,5),(9,20)]: g[y][x]="B"
ent+=[["npc","seren",25,5],["npc","taria",17,5],["npc","nym",34,5],["npc","orlan",10,23],["npc","liora",27,28],["sign","sign_aqua",43,12],["shrine","",38,8],["fish","",11,20],["fish","",31,24],
 ["barrier","!quest:main3=0",24,25,"barrier_lake"],["barrier","!quest:main3=0",25,25,"barrier_lake"],
 ["barrier","!quest:main5=none",24,30,"barrier_s"],["barrier","!quest:main5=none",25,30,"barrier_s"],["pick","shell1",6,14,"shell",1],["pick","shell2",15,25,"shell",1],["pick","shell3",40,20,"shell",1],["pick","shell4",44,28,"shell",1],
 ["chest","c3_i1",14,15,"pearl",1],["chest","c3_i2",32,11,"star_shard",1],["chest","c3_i3",32,20,"star_shard",1],["chest","c3_f1",46,5,"mana_s",2],
 ["enemy","crab",12,24],["enemy","crab",36,27],["enemy","crab",6,9],["enemy","raider",42,22],["enemy","raider",20,27],["enemy","naga",19,20],["enemy","naga",31,16],["enemy","jelly",28,21],["enemy","jelly",17,11],["enemy","slime",45,24]]
M["aqualis"]={"area":"r_aqualis","theme":"lake","music":"lake","amb":"amb_out","trees":["tree0","tree1","tree2"],"tiles":rows(g),"wpos":[26,73],"exits":{"e":["hainfurt",2,12],"s":["sahran",24,2]},"warp":{"24,13":["w_entry",9,8],"25,13":["w_entry",10,8]},"start":[46,14],"boots":True,"ent":ent}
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
# ===== Kapitel 4: Aschenlande =====
def carve(w,h,ovals,rects,roads):
    global g
    g=grid(w,h,"T")
    for cx,cy,rx,ry in ovals:
        for j in range(1,h-1):
            for i in range(1,w-1):
                if ((i-cx)/rx)**2+((j-cy)/ry)**2<=1: g[j][i]="."
    for x,y,a,b in rects: rect(g,x,y,a,b,".")
    for x,y,a,b in roads: rect(g,x,y,a,b,":")
def blob_(cx,cy,rx,ry,c):
    for j in range(1,len(g)-1):
        for i in range(1,len(g[0])-1):
            if ((i-cx)/rx)**2+((j-cy)/ry)**2<=1 and g[j][i] in ".T": g[j][i]=c
def temple_front(x,y,wall="#"):
    rect(g,x-3,0,8,y+1,wall);g[y][x]="O";g[y][x+1]="O"
def bar(q,xs,y,t,sp): return [["barrier","!quest:%s=0"%q,x,y,t,sp] for x in xs]
carve(48,30,[(6,14,5,4),(17,10,7,5),(16,22,8,5),(30,15,8,5.5),(28,6,7,4),(39,22,7,5),(41,12,5,4)],[(0,13,6,3),(10,12,4,3),(14,14,4,5),(22,11,4,4),(27,8,4,6),(33,17,5,4),(38,14,4,6),(43,11,5,3)],[(0,14,12,2),(11,10,2,6),(11,10,14,2),(24,10,2,5),(24,14,14,2),(28,4,2,11),(36,12,2,4),(36,12,12,2)])
blob_(17,6.5,3.4,1.6,"l");blob_(20,23,3.6,1.8,"l");blob_(34,20,2.6,1.6,"l");blob_(42,25,2.6,1.4,"l");blob_(33,11,1.8,1.2,"l")
temple_front(28,2)
for x,y in [(8,17),(13,8),(22,8),(12,20),(27,18),(44,20),(31,4),(24,5)]:
    if g[y][x]==".": g[y][x]="B" if x%3==0 else "b"
ASH={"theme":"ash","amb":"amb_wind","trees":["deadtree0","deadtree1"],"heat":True}
M["aschenlande"]={"area":"r_asche",**ASH,"music":"ash","tiles":rows(g),"wpos":[192,77],"exits":{"w":["forest",44,20],"e":["glutheim",1,12]},"warp":{"28,2":["f_entry",9,8],"29,2":["f_entry",10,8]},"start":[3,14],"ent":[
 *bar("main4",(27,28,29,30),4,"barrier_forge","barrier"),["sign","sign_ash",26,12],["shrine","",34,16],["pick","tools",11,24,"tools",1],["chest","c4_a1",42,20,"star_shard",1],["chest","c4_a2",22,6,"iron",3],
 ["enemy","emberslime",17,12],["enemy","emberslime",13,21],["enemy","firebat",20,9],["enemy","firebat",30,17],["enemy","lavagolem",38,20],["enemy","firemage",27,7],["enemy","emberslime",40,14],["enemy","salamander",20,23]]}
for x in (25,26,31,32):
    for y in (3,4):
        if g[y][x]!="#": g[y][x]="T"
M["aschenlande"]["tiles"]=rows(g)
def village(hs,roads,deco,theme_ent,exits,name,**kw):
    global g
    g=grid(34,24);border(g,34,24);en=[]
    for x,y,w,h in roads: rect(g,x,y,w,h,":")
    for n,x,y,yr in hs: rect(g,x,y,5,3,"H");en.append(["house",n,x,y]);rect(g,x+2,y+3,1,max(1,yr-y-3),":")
    for ch,pts in deco:
        for x,y in pts: g[y][x]=ch
    M[name]={"tiles":rows(g),"exits":exits,"ent":en+theme_ent,**kw}
village([("ash0",5,5,12),("ash1",12,4,12),("ash3",20,4,12),("ash4",26,6,12),("ash2",6,17,20)],[(0,12,30,2),(14,10,7,7),(16,14,2,6),(8,20,10,1)],[("l",[(x,y) for x in range(22,28) for y in range(17,20)]),("T",[(2,3),(10,3),(25,3),(31,4),(2,20),(13,21),(21,21),(30,21),(31,10)]),("L",[(11,11),(19,9),(13,16),(25,15)]),("B",[(10,8),(18,8),(4,10),(29,15)]),("F",[(22,15),(23,15)])],
 [["npc","varek",17,9],["npc","asha",9,10],["npc","korb",23,11],["npc","pyra",12,18],["sign","sign_glut",3,11],["shrine","",15,15],["chest","c4_v1",31,17,"mana_s",2]],{"w":["aschenlande",46,12]},"glutheim",area="r_glutheim",**ASH,music="glut",wpos=[251,80],start=[2,12])
DUN={"area":"r_forge","theme":"temple","pal":"forge","music":"forge","spike":"flame_spike","dark":"a08478","beam":"ffb070","heat":True}
room("f_entry",[2,4],P,[["shrine","",16,5],["enemy","emberslime",6,4]],{"n":["f_hall","open"],"s":["aschenlande","open",28,3]},tiles=[("l",[(2,8),(3,8),(16,8),(17,8)])])
room("f_hall",[2,3],P,[["enemy","firebat",7,5],["enemy","emberslime",13,4],["enemy","firemage",12,7]],{"s":["f_entry","open"],"w":["f_belt","open"],"e":["f_cool","open"],"n":["f_mid","key"]})
room("f_belt",[1,3],[(6,4),(13,6)],[["enemy","gear",9,3],["enemy","gear",12,7],["enemy","emberslime",5,7],["chest","c4_map",2,8,"dmap",1],["chest","c4_k1",2,2,"key",1]],{"e":["f_hall","open"]},tiles=[("l",[(8,5),(9,5),(10,5),(11,5)])],wind=[[3,1,14,3,46,0],[3,7,14,3,46,0]])
room("f_cool",[3,3],P,[["enemy","lavagolem",10,4],["enemy","firebat",14,7],["enemy","emberslime",7,7],["chest","c4_compass",17,8,"compass",1],["chest","c4_k2",17,2,"key",1,"clear"]],{"w":["f_hall","open"]})
room("f_mid",[2,2],P,[["enemy","emberslime",7,4],["enemy","firemage",13,7]],{"s":["f_hall","open"],"e":["f_mini","open"],"w":["f_gap","open"],"n":["f_lock","key"]})
room("f_mini",[3,2],[],[["mini","forger",11,4],["chest","c4_hook",10,6,"hook",1,"mini"]],{"w":["f_mid","open"]},tiles=[("l",[(1,1),(2,1),(1,9),(2,9),(17,1),(18,1),(17,9),(18,9)])])
room("f_gap",[1,2],[],[["enemy","firebat",7,4],["chest","c4_big",3,7,"big_key",1]],{"e":["f_mid","open"],"n":["f_order","open"]},tiles=[("l",[(x,y) for x in(12,13,14,15) for y in range(1,10)]),("o",[(10,5),(17,3)])])
room("f_order",[1,1],[],[["crystal","moon",5,3],["crystal","sun",10,3],["crystal","star",15,3],["sign","sign_forge",12,8],["chest","c4_hp",10,7,"heart_piece",2,"order"],["chest","c4_shard",3,8,"star_shard",1]],{"s":["f_gap","open"]},tiles=[("l",[(x,y) for x in range(1,19) for y in range(1,6) if (x,y) not in((5,3),(10,3),(15,3))])],order=["sun","moon","star"])
room("f_lock",[2,1],[],[["enemy","lavagolem",5,2],["enemy","salamander",10,5],["chest","c4_pot",17,2,"potion_l",1]],{"s":["f_mid","open"],"n":["f_boss","boss"]},tiles=[("l",[(x,y) for x in range(1,19) for y in(4,5,6)]),("o",[(8,3),(12,7)])])
room("f_boss",[2,0],[],[["boss","ignar",10,2]],{"s":["f_lock","open"]},tiles=[("l",[(1,1),(2,1),(1,2),(17,1),(18,1),(18,2),(1,9),(2,9),(1,8),(17,9),(18,9),(18,8)])],boss_music="boss2",victory=["give:seal_fire:1","give:firerobe:1","give:heart_piece:1","coins:100","quest:main4:2","victory:firerobe"],victory_say=["ignar_done"])
DUN={"area":"r_arena","theme":"temple","pal":"forge","music":"boss","spike":"flame_spike","dark":"b09888","beam":"ffd090"}
room("arena",None,C,[],{"s":["glutheim","open",22,12]},waves=[["emberslime","emberslime","firebat","firebat"],["raider","raider","clockman"],["lavagolem","firemage","firebat","firebat"]],prize="ring_life")
del M["arena"]["cell"]
# ===== Kapitel 5: Sahran =====
carve(48,32,[(24,6,8,5),(12,11,9,6),(36,12,9,6),(22,18,11,5),(10,23,7,5),(37,24,8,5),(24,26,7,4)],[(22,0,5,4),(17,8,6,4),(28,8,6,4),(8,15,5,5),(40,14,8,4),(30,20,6,4),(16,21,4,4),(0,22,5,3)],[(0,23,8,1),(24,0,2,16),(24,14,24,2),(24,14,2,12),(12,12,14,2)])
blob_(12,9,3,1.8,"s");blob_(33,11,3,1.8,"s");blob_(19,20,3.4,1.6,"s");blob_(39,26,3,1.6,"s")
rect(g,20,26,10,5,"#");g[26][24]="O";g[26][25]="O"
for x,y in [(18,5),(30,5),(7,9),(16,14),(41,10),(33,16),(7,22),(13,25),(41,22),(33,26),(18,17),(28,18),(43,12)]:
    if g[y][x]==".": g[y][x]="c"
for x,y in [(8,13),(38,9),(12,22)]:
    if g[y][x]==".": g[y][x]="B"
DES={"theme":"desert","amb":"amb_wind","trees":["dune0","dune1"],"heat":True}
M["sahran"]={"area":"r_sahran",**DES,"music":"desert","tiles":rows(g),"wpos":[62,117],"exits":{"n":["aqualis",24,28],"e":["oase",1,12],"w":["silberhafen",34,14]},"warp":{"24,26":["p_entry",9,8],"25,26":["p_entry",10,8]},"start":[24,3],"race":{"time":34,"points":[[36,12],[25,8],[12,12],[10,22],[24,20],[40,15]],"prize":"heart_piece"},"ent":[
 *[["barrier","!quest:main7=none",1,y,"barrier_coast"] for y in(22,23,24)],*bar("main5",(23,24,25,26),24,"barrier_pyr","sanddrift"),["sign","sign_desert",22,14],["shrine","",22,12],["npc","keno",38,16],["pick","scroll1",5,11,"scroll",1],["pick","scroll2",42,25,"scroll",1],["pick","spice1",17,4,"spice",1],["pick","spice2",36,7,"spice",1],["pick","spice3",8,26,"spice",1],["chest","c5_a1",30,16,"iron",4],["chest","c5_a2",35,28,"star_shard",1],
 ["enemy","scorpion",12,13],["enemy","scorpion",35,14],["enemy","worm",20,18],["enemy","worm",38,23],["enemy","bandit",28,7],["enemy","scarab",9,22],["enemy","scarab",13,23],["enemy","bandit",34,22]]}
for x in (21,22,27,28):
    for y in (24,25):
        if g[y][x]!="#": g[y][x]="T"
M["sahran"]["tiles"]=rows(g)
village([("sand0",5,5,12),("sand1",12,4,12),("sand3",20,4,12),("sand4",26,6,12),("sand2",25,17,20)],[(0,12,30,2),(14,10,7,7),(16,14,2,6),(17,20,11,1)],[("~",[(x,y) for x in range(5,11) for y in range(17,20)]+[(6,20),(7,20),(8,20),(9,16),(8,16)]),("T",[(2,3),(10,3),(25,3),(31,4),(2,21),(13,21),(31,21),(31,10),(3,16),(3,13),(4,20),(11,20)]),("L",[(11,11),(19,9),(13,16),(22,15)]),("B",[(10,8),(18,8),(4,10),(23,19)]),("c",[(28,15),(20,22),(30,13)])],
 [["npc","rashid",17,9],["npc","samira",9,10],["npc","jafar",23,10],["npc","malik",28,12],["npc","zahra",12,15],["shrine","",15,15],["fish","",8,17],["chest","c5_v1",31,17,"mana_s",2]],{"w":["sahran",46,14]},"oase",area="r_oase",theme="desert",amb="amb_out",trees=["palm0","palm1"],music="oasis",wpos=[121,121],start=[2,12])
DUN={"area":"r_pyramid","theme":"temple","pal":"pyramid","music":"tomb","spike":"sandspike","dark":"948c80","beam":"b8a070","torch":0.75}
room("p_entry",[2,4],P,[["shrine","",16,5],["enemy","scarab",6,4]],{"n":["p_hall","open"],"s":["sahran","open",24,24]})
room("p_hall",[2,3],P,[["enemy","mummy",7,5],["enemy","scarab",13,4],["enemy","scarab",12,7]],{"s":["p_entry","open"],"w":["p_sand","open"],"e":["p_snake","open"],"n":["p_mid","key"]})
room("p_sand",[1,3],[(5,5),(14,5)],[["sign","sign_block",17,8],["block","",7,6],["block","",12,6],["plate","",7,3],["plate","",12,3],["enemy","worm",10,5],["chest","c5_map",2,2,"dmap",1],["chest","c5_k1",10,2,"key",1,"switch"]],{"e":["p_hall","open"]},tiles=[("s",[(x,y) for x in(8,9,10,11) for y in range(3,9)])])
room("p_snake",[3,3],P,[["enemy","scorpion",9,4],["enemy","mummy",13,7],["enemy","scorpion",14,4],["chest","c5_compass",17,8,"compass",1],["chest","c5_k2",17,2,"key",1,"clear"]],{"w":["p_hall","open"]})
room("p_mid",[2,2],P,[["enemy","mummy",7,4],["enemy","scarab",13,7]],{"s":["p_hall","open"],"e":["p_mini","open"],"w":["p_pegs","open"],"n":["p_wall","key"]},tiles=[("P",[(1,5)])])
room("p_mini",[3,2],C,[["mini","scorpking",11,4],["chest","c5_hammer",10,6,"hammer",1,"mini"]],{"w":["p_mid","open"]})
room("p_pegs",[1,2],[(8,2),(8,8)],[["button","",4,3],["button","",4,7],["button","",13,2],["sign","sign_buttons",16,3],["enemy","mummy",12,7],["chest","c5_big",10,5,"big_key",1,"switch"]],{"e":["p_mid","open"],"n":["p_dark","open"]},tiles=[("P",[(8,3),(8,4),(8,5),(8,6),(8,7),(8,1),(8,9)])])
room("p_dark",[1,1],[(6,4),(13,4),(6,6),(13,6)],[["brazier","",3,2],["brazier","",16,2],["brazier","",3,8],["brazier","",16,8],["sign","sign_dark",12,8],["enemy","mummy",9,4],["chest","c5_hp",10,5,"heart_piece",2,"switch"],["chest","c5_shard",18,5,"star_shard",1]],{"s":["p_pegs","open"]},dark="3c3428",fire_time=14)
room("p_wall",[2,1],[(x,5) for x in range(1,19) if x not in(9,10)],[["enemy","mummy",6,8],["enemy","scorpion",14,2],["chest","c5_pot",3,2,"potion_l",1]],{"s":["p_mid","open"],"n":["p_boss","boss"]},tiles=[("P",[(9,5),(10,5)])])
room("p_boss",[2,0],[],[["boss","kharum",10,2]],{"s":["p_wall","open"]},boss_music="boss2",victory=["give:seal_earth:1","give:heart_piece:1","coins:120","quest:main5:2","victory:seal_earth"],victory_say=["kharum_done"])
# ===== Kapitel 6: Himmelsinseln =====
g=grid(48,30,"g")
def isl(cx,cy,rx,ry):
    for j in range(1,29):
        for i in range(1,47):
            if ((i-cx)/rx)**2+((j-cy)/ry)**2<=1: g[j][i]="."
for o in [(24,25,7,3.6),(12,20,5.5,3.6),(9,11,5,4),(20,12,4.6,3.4),(36,20,6,4),(40,10,5,4),(29,11,3.4,2.6),(29,3.4,6,3)]: isl(*o)
for x,y,w,h in [(23,26,2,4),(15,22,4,2),(9,14,2,4),(13,11,4,2),(29,22,3,2),(38,13,2,4),(32,10,4,2),(28,5,2,5)]: rect(g,x,y,w,h,":")
for x,y,w,h in [(22,24,4,2),(23,24,2,6)]: rect(g,x,y,w,h,":")
for o in [(3.5,4,1.9,1.6),(18,5,1.8,1.6),(45,24,1.6,1.8),(20,18,1.6,1.4)]: isl(*o)
rect(g,3,7,2,2,".")
for x,y in [(8,9),(12,9),(39,8),(43,11),(22,10),(33,22),(40,21),(9,21),(27,27)]:
    if g[y][x]==".": g[y][x]="T"
for x,y in [(14,18),(7,13),(38,18),(41,13),(19,14)]:
    if g[y][x]==".": g[y][x]=","
rect(g,25,0,8,2,"#");g[1][28]="O";g[1][29]="O"
SKY={"theme":"sky","amb":"amb_wind","trees":["tree0","blossom"]}
M["himmel"]={"area":"r_himmel",**SKY,"music":"sky","tiles":rows(g),"wpos":[242,33],"exits":{"s":["aerion",16,2]},"warp":{"28,1":["s_entry",9,8],"29,1":["s_entry",10,8]},"start":[23,26],"boots":True,"ent":[
 *bar("main6",(28,29),7,"barrier_storm","drift"),["sign","sign_sky",21,25],["shrine","",27,24],["pick","feather1",10,21,"feather",1],["pick","feather2",41,9,"feather",1],["pick","feather3",18,5,"feather",1],["pick","feather4",20,18,"feather",1],["chest","c6_a1",3,4,"star_shard",1],["chest","c6_a2",45,24,"pearl",2],["chest","c6_a3",36,22,"iron",4],
 ["enemy","cloudslime",13,20],["enemy","cloudslime",36,19],["enemy","harpy",10,11],["enemy","harpy",40,11],["enemy","spirit",20,12],["enemy","skyguard",30,11],["enemy","windmage",37,21]]}
village([("house1",5,5,12),("house2",12,4,12),("house4",20,4,12),("house1",26,6,12),("house2",24,17,20)],[(3,12,27,2),(14,10,7,7),(16,0,2,21),(17,20,10,1)],[("g",[(x,y) for x in range(4,10) for y in range(16,21)]),("T",[(10,3),(25,3),(31,4),(13,21),(31,21),(31,10),(12,18)]),("L",[(11,11),(19,9),(13,16),(22,15)]),("B",[(10,8),(4,10),(29,15)]),(",",[(27,14),(28,14),(21,21),(22,21)])],
 [["npc","aeris",18,8],["npc","cirrus",9,10],["npc","talia",23,10],["npc","boreas",11,15],["shrine","",15,15],["portal","down",16,19,"!quest:main6=none"],["chest","c6_v1",31,17,"mana_s",2]],{"n":["himmel",23,27]},"aerion",area="r_aerion",**SKY,music="aerion",wpos=[199,34],portals={"down":["winterfels",3,16]},start=[16,21],race={"time":26,"points":[[6,14],[2,18],[7,21],[11,18],[24,14],[16,4]],"prize":"heart_piece"})
for y in range(24): 
    t=list(M["aerion"]["tiles"][y])
    for x in (0,33): t[x]="g"
    if y==23 or (y==0): t=["g"]*34
    if y==0: t[16]=t[17]=":"
    M["aerion"]["tiles"][y]="".join(t)
DUN={"area":"r_storm","theme":"temple","pal":"storm","music":"storm","spike":"bolt_spike","dark":"8490b4","beam":"7890b0","torch":0.7,"amb":"amb_wind"}
room("s_entry",[2,4],P,[["shrine","",16,5],["enemy","cloudslime",6,4]],{"n":["s_hall","open"],"s":["himmel","open",28,2]})
room("s_hall",[2,3],P,[["enemy","spirit",7,5],["enemy","skyguard",13,5],["enemy","cloudslime",10,3]],{"s":["s_entry","open"],"w":["s_wind","open"],"e":["s_nest","open"],"n":["s_mid","key"]})
room("s_wind",[1,3],[(4,4),(15,4)],[["sign","sign_block",17,8],["block","",7,7],["block","",12,7],["plate","",7,3],["plate","",12,3],["enemy","spirit",10,2],["chest","c6_map",2,2,"dmap",1],["chest","c6_k1",10,8,"key",1,"switch"]],{"e":["s_hall","open"]},wind=[[8,1,4,9,0,38]])
room("s_nest",[3,3],P,[["enemy","harpy",9,4],["enemy","harpy",14,7],["enemy","windmage",13,4],["chest","c6_compass",17,8,"compass",1],["chest","c6_k2",17,2,"key",1,"clear"]],{"w":["s_hall","open"]})
room("s_mid",[2,2],P,[["enemy","skyguard",7,4],["enemy","spirit",13,7]],{"s":["s_hall","open"],"e":["s_mini","open"],"w":["s_leap","open"],"n":["s_bridge","key"]})
room("s_mini",[3,2],[],[["mini","thunderbird",11,4],["chest","c6_cloak",10,6,"wind_cloak",1,"mini"]],{"w":["s_mid","open"]})
room("s_leap",[1,2],[],[["enemy","harpy",5,5],["chest","c6_big",3,8,"big_key",1]],{"e":["s_mid","open"],"n":["s_crys","open"]},tiles=[("g",[(x,y) for x in(14,15,16) for y in range(1,10)]+[(x,y) for x in(6,7) for y in range(1,10)])])
room("s_crys",[1,1],[],[["crystal","moon",5,3],["crystal","sun",10,3],["crystal","star",15,3],["sign","sign_storm",12,8],["chest","c6_hp",10,7,"heart_piece",2,"order"],["chest","c6_shard",3,8,"star_shard",1]],{"s":["s_leap","open"]},tiles=[("g",[(x,y) for x in range(1,19) for y in range(1,6) if (x,y) not in((5,3),(10,3),(15,3))])],order=["moon","star","sun"])
room("s_bridge",[2,1],[],[["enemy","harpy",5,5],["enemy","windmage",14,8],["chest","c6_pot",17,2,"potion_l",1]],{"s":["s_mid","open"],"n":["s_boss","boss"]},tiles=[("g",[(x,y) for x in range(1,19) for y in(3,6) ]+[(x,y) for x in range(1,19) for y in(4,5) if x<7 or x>12])],wind=[[1,3,18,4,-22,0]])
room("s_boss",[2,0],[],[["boss","zephar",10,5]],{"s":["s_bridge","open"]},tiles=[("g",[(x,y) for x in range(1,19) for y in range(1,10) if not(7<=x<=12 and 3<=y<=9) and not(x in(2,3,4,15,16,17) and y in(2,3,7,8))])],boss_music="boss2",victory=["give:seal_wind:1","give:storm_boots:1","give:heart_piece:1","coins:150","quest:main6:2","victory:storm_boots"],victory_say=["zephar_done"])
# ===== Kapitel 7: Flüsterwald, Mondhain, Silberhafen =====
MYS={"theme":"mystic","amb":"amb_out","trees":["mystic0","mystic1","mystic0"],"lamp":"shroom","boots":True}
carve(46,30,[(22,5,6,4),(10,9,7,5),(8,21,6,5),(22,16,7,5),(36,10,7,5),(37,22,7,5),(22,25,6,3.5)],[(22,0,2,3),(15,8,6,3),(8,13,4,5),(13,20,4,3),(21,19,3,4),(28,14,5,4),(35,14,4,5),(42,20,4,4),(35,3,4,3)],[(22,0,2,17),(10,9,12,2),(9,10,2,11),(24,15,13,2),(36,5,2,17),(37,21,9,2)])
blob_(7,22,3,1.7,"~");blob_(41,25,2.4,1.4,"~");temple_front(36,2)
for x in(33,34,39,40):
    for y in(3,4):
        if g[y][x]!="#": g[y][x]="T"
for x,y in [(20,4),(25,7),(7,7),(13,12),(18,14),(26,19),(33,9),(40,12),(33,20),(42,18),(19,26),(5,18)]:
    if g[y][x]==".": g[y][x]="L"
for x,y in [(26,4),(27,5),(6,10),(5,10),(17,17),(26,14),(40,8),(41,9),(34,24),(35,25),(24,26),(20,24),(11,19),(12,23)]:
    if g[y][x]==".": g[y][x]=","
M["wisperwald"]={"area":"r_wisper",**MYS,"music":"whisper","tiles":rows(g),"wpos":[163,113],"exits":{"n":["forest",26,27],"e":["mondhain",1,12]},"warp":{"36,2":["v_entry",9,8],"37,2":["v_entry",10,8]},"start":[22,3],"ent":[
 *bar("main7",(35,36,37,38),5,"barrier_soul","veil"),["sign","sign_wood",25,3],["shrine","",33,13],["fish","",7,22],["pick","flower1",5,7,"moonflower",1],["pick","flower2",25,26,"moonflower",1],["pick","flower3",42,10,"moonflower",1],["pick","flower4",33,24,"moonflower",1],["pick","ring",4,19,"lost_ring",1],["chest","c7_a1",12,24,"star_shard",1],["chest","c7_a2",18,27,"pearl",2],["chest","c7_a3",39,18,"iron",4],
 ["enemy","shadowwolf",12,7],["enemy","shadowwolf",37,24],["enemy","mushling",20,17],["enemy","mushling",24,24],["enemy","ghost",8,18],["enemy","ghost",35,8],["enemy","wraith",25,17],["enemy","mushling",40,20]]}
village([("mond0",5,5,12),("mond1",12,4,12),("mond3",20,4,12),("mond4",26,6,12),("mond2",6,17,20)],[(0,12,30,2),(14,10,7,7),(16,14,2,6),(8,20,10,1)],[("~",[(x,y) for x in range(22,28) for y in range(17,20)]+[(24,20),(25,20)]),("T",[(2,3),(10,3),(25,3),(31,4),(2,20),(13,21),(21,21),(30,21),(31,10),(3,16),(30,16)]),("L",[(11,11),(19,9),(13,16),(21,16),(28,16),(4,9),(29,11)]),(",",[(22,15),(23,15),(10,8),(18,8),(29,18),(29,19)])],
 [["npc","selene",17,9],["npc","orwin",13,8],["npc","nara",23,10],["npc","vey",4,14],["npc","elun",28,14],["sign","sign_mond",3,11],["portal","shadow",27,14,"!quest:main8=none"],["shrine","",15,15],["fish","",24,18],["chest","c7_v1",31,17,"mana_s",2]],{"w":["wisperwald",44,21]},"mondhain",area="r_mond",**MYS,music="moontown",portals={"shadow":["schatten",17,23]},wpos=[218,115],start=[2,12])
g=grid(36,40);border(g,36,40);en=[]
for x,y,w,h in [(6,14,30,2),(17,14,2,22),(6,24,22,2),(8,14,2,12)]: rect(g,x,y,w,h,":")
for n,x,y,yr in [("coast0",10,5,14),("coast1",17,4,14),("coast3",24,5,14),("coast4",11,17,24),("coast2",22,17,24)]: rect(g,x,y,5,3,"H");en.append(["house",n,x,y]);rect(g,x+2,y+3,1,yr-y-3,":")
rect(g,7,31,28,5,":");rect(g,13,29,20,3,":");rect(g,0,0,5,40,"~");rect(g,5,2,1,37,"~");rect(g,0,36,36,4,"~");rect(g,6,33,6,4,"~");rect(g,2,24,6,2,":");rect(g,2,14,5,2,":")
for x,y in [(16,3),(23,3),(30,4),(33,8),(33,19),(30,20),(8,8),(33,30),(12,30),(28,34),(22,32),(15,34),(31,12)]: g[y][x]="T"
for x,y in [(15,12),(22,12),(29,13),(10,22),(20,22),(16,27)]: g[y][x]="L"
for x,y in [(7,17),(7,18),(8,12),(30,9),(28,17),(20,16),(26,29),(13,28)]: g[y][x]="B"
for x,y in [(31,17),(32,17),(9,6),(8,5),(24,30),(25,30),(30,32)]: g[y][x]=","
M["silberhafen"]={"area":"r_silber","theme":"coast","amb":"amb_out","trees":["palm0","palm1","tree0"],"music":"harbor","boots":True,"tiles":rows(g),"wpos":[19,113],"exits":{"e":["sahran",1,23]},"start":[34,14],"archery":{"time":30,"need":8,"prize":"heart_piece","points":[[22,27],[25,27],[28,27],[24,29],[27,30],[30,28],[21,30],[30,30]]},"ent":en+[
 ["ship","",3,21],["npc","doran",7,15],["npc","maren",20,13],["npc","enna",28,12],["npc","kett",12,13],["npc","yago",20,26],["sign","sign_silber",32,13],["shrine","",16,12],["fish","",5,11],["fish","",5,26],["chest","c7_s1",32,6,"star_shard",1],["chest","c7_s2",32,33,"pearl",2],["chest","c7_s3",7,31,"pearl",1],
 ["enemy","gull",24,33],["enemy","gull",13,32],["enemy","pirate",19,33],["enemy","pirate",29,32],["enemy","crab",25,34],["enemy","pirate",11,28],["enemy","pirate",26,31],["enemy","pirate",15,31],["enemy","crab",31,34]]}
DUN={"area":"r_soul","theme":"temple","pal":"soul","music":"souls","spike":"soulspike","dark":"786ca8","beam":"b090ff","torch":0.95,"amb":"amb_cave"}
room("v_entry",[2,4],P,[["shrine","",16,5],["enemy","mushling",6,4]],{"n":["v_hall","open"],"s":["wisperwald","open",36,3]})
room("v_hall",[2,3],P,[["enemy","ghost",7,5],["enemy","soulknight",13,5],["enemy","mushling",10,3]],{"s":["v_entry","open"],"w":["v_lights","open"],"e":["v_choir","open"],"n":["v_mid","key"]})
room("v_lights",[1,3],[(6,3),(13,3),(6,7),(13,7),(9,5)],[["brazier","",3,2],["brazier","",16,2],["brazier","",3,8],["brazier","",16,8],["sign","sign_soul",16,4],["enemy","ghost",11,4],["chest","c7_map",9,2,"dmap",1],["chest","c7_k1",10,8,"key",1,"switch"]],{"e":["v_hall","open"]},dark="302848",fire_time=13)
room("v_choir",[3,3],P,[["enemy","wraith",9,3],["enemy","wraith",14,7],["enemy","ghost",13,4],["enemy","soulknight",10,6],["chest","c7_compass",17,8,"compass",1],["chest","c7_k2",17,2,"key",1,"clear"]],{"w":["v_hall","open"]})
room("v_mid",[2,2],P,[["enemy","soulknight",7,4],["enemy","ghost",13,7]],{"s":["v_hall","open"],"e":["v_mini","open"],"w":["v_veil","open"],"n":["v_bridge","key"]})
room("v_mini",[3,2],[],[["mini","eater",11,4],["chest","c7_cloak",10,6,"shadow_cloak",1,"mini"]],{"w":["v_mid","open"]})
room("v_veil",[1,2],[(9,5)],[["sign","sign_veil",17,3],["enemy","wraith",6,4],["chest","c7_hp",3,8,"heart_piece",2]],{"e":["v_mid","open"],"n":["v_push","open"]},tiles=[("v",[(13,y) for y in range(1,10)]+[(12,y) for y in range(1,10)])])
room("v_push",[1,1],[(x,4) for x in range(1,19) if x not in(3,16,7,12)],[["block","",7,4],["block","",12,4],["plate","",7,7],["plate","",12,7],["sign","sign_block",17,8],["enemy","ghost",9,8],["chest","c7_big",3,8,"big_key",1,"switch"],["chest","c7_shard",10,2,"star_shard",1]],{"s":["v_veil","open"]},tiles=[("v",[(3,4),(16,4)])])
room("v_bridge",[2,1],[],[["enemy","ghost",5,8],["enemy","wraith",14,2],["chest","c7_pot",17,2,"potion_l",1]],{"s":["v_mid","open"],"n":["v_boss","boss"]},tiles=[("v",[(x,5) for x in range(1,19)]),("g",[(x,y) for x in range(1,19) for y in(4,6) if x not in(5,14)])])
room("v_boss",[2,0],[],[["boss","veyra",10,4]],{"s":["v_bridge","open"]},boss_music="boss2",victory=["give:seal_shadow:1","give:heart_piece:1","coins:180","quest:main7:2","victory:seal_shadow"],victory_say=["veyra_done"])
# ===== Finale: Schattenreich und Festung =====
g=grid(36,30,"g")
for cx,cy,rx,ry in [(17.5,25,7,3.6),(8,19,5,3.6),(27,19,5,3.6),(17.5,14,6,4),(17.5,6,7,3.6),(5,9,3,2.6),(31,9,3,2.6)]:
    for j in range(1,29):
        for i in range(1,35):
            if ((i-cx)/rx)**2+((j-cy)/ry)**2<=1: g[j][i]="."
for x,y,w,h in [(17,8,2,17),(10,21,4,2),(22,21,4,2),(9,15,4,2),(22,15,4,2)]: rect(g,x,y,w,h,":")
rect(g,4,13,3,1,".");rect(g,30,13,3,1,".")
rect(g,14,0,8,3,"#");g[2][17]="O";g[2][18]="O";rect(g,17,3,2,6,":")
for x,y in [(13,24),(23,26),(5,18),(30,18),(13,13),(22,12),(12,6),(23,6),(8,17),(27,21)]:
    if g[y][x]==".": g[y][x]="T"
for x,y in [(15,23),(20,23),(15,10),(20,16)]:
    if g[y][x]==".": g[y][x]="L"
M["schatten"]={"area":"r_schatten","theme":"void","amb":"amb_wind","trees":["voidtree0","deadtree1"],"boots":True,"music":"void","tiles":rows(g),"wpos":[258,113],"exits":{},"portals":{"home":["mondhain",27,16]},"warp":{"17,2":["m_entry",9,8],"18,2":["m_entry",10,8]},"start":[17,24],"ent":[
 *[["barrier","!quest:main8=0",x,4,"barrier_fort","veil"] for x in(13,14,15,16,17,18,19,20,21,22)],["npc","elira_v",19,6],["npc","arvand_z",20,8],["sign","sign_fort",15,7],["portal","home",17,26,"!quest:main8=none"],["shrine","",15,14],["chest","c8_a1",5,9,"star_shard",1],["chest","c8_a2",31,9,"pearl",2],["chest","c8_a3",28,18,"potion_l",1],
 ["enemy","shadowwolf",8,20],["enemy","wraith",26,18],["enemy","shadeguard",19,12],["enemy","ghost",16,16],["enemy","shademage",9,18]]}
DUN={"area":"r_fort","theme":"temple","pal":"fort","music":"fortress","spike":"soulspike","dark":"98808c","beam":"d08080","torch":1.1,"amb":"amb_cave"}
room("m_entry",[2,5],P,[["shrine","",16,5],["enemy","shadeguard",6,4]],{"n":["m_hall","open"],"s":["schatten","open",17,3]})
room("m_hall",[2,4],P,[["enemy","shadeguard",7,5],["enemy","shademage",13,3],["enemy","wraith",12,7]],{"s":["m_entry","open"],"w":["m_lava","open"],"e":["m_sky","open"],"n":["m_mid","key"]})
room("m_lava",[1,4],[(5,y) for y in range(1,10) if y!=5],[["enemy","lavagolem",9,8],["chest","c8_map",2,8,"dmap",1],["chest","c8_k1",2,4,"key",1]],{"e":["m_hall","open"]},tiles=[("l",[(x,y) for x in(12,13,14,15) for y in range(1,10)]),("o",[(10,5),(17,3)]),("P",[(5,5)])])
room("m_sky",[3,4],[],[["enemy","harpy",9,3],["enemy","windmage",9,7],["chest","c8_k2",17,3,"key",1],["chest","c8_compass",17,7,"compass",1]],{"w":["m_hall","open"]},tiles=[("g",[(x,y) for x in(4,5) for y in range(1,10)]+[(x,y) for x in(12,13,14) for y in range(1,10)])],wind=[[12,1,3,9,-14,0]])
room("m_mid",[2,3],P,[["enemy","shadeguard",7,4],["enemy","shademage",13,7]],{"s":["m_hall","open"],"e":["m_elite","open"],"w":["m_ice","open"],"n":["m_veil","key"]})
room("m_ice",[1,3],[(13,y) for y in range(1,10) if y!=5]+[(7,4),(7,6)],[["brazier","",3,2],["brazier","",11,2],["brazier","",3,8],["brazier","",11,8],["sign","sign_glut2",16,3],["enemy","golem",9,5],["chest","c8_blade",5,5,"star_blade",1,"switch"]],{"e":["m_mid","open"]},tiles=[("I",[(13,5)])],dark="504460",fire_time=13)
room("m_elite",[3,3],C,[["enemy","soulknight",8,3],["enemy","shadeguard",13,3],["enemy","shademage",16,6],["enemy","wraith",10,8],["enemy","shadeguard",6,7],["chest","c8_big",10,5,"big_key",1,"clear"]],{"w":["m_mid","open"]})
room("m_veil",[2,2],[],[["enemy","ghost",5,8],["enemy","ghost",15,8],["enemy","shademage",10,3],["chest","c8_pot",17,2,"potion_l",1],["chest","c8_hp",2,2,"heart_piece",2]],{"s":["m_mid","open"],"n":["m_throne","boss"]},tiles=[("v",[(x,5) for x in range(1,19)]),("l",[(x,y) for x in range(1,19) for y in(4,6) if x not in(5,14)])])
room("m_throne",[2,1],[],[["boss","morvath",10,4]],{"s":["m_veil","open"],"n":["m_core","open"]},boss_music="fortress",victory=["give:heart_piece:1","coins:200","quest:main8:2","victory:heart_piece"],victory_say=["morvath_1","morvath_2"])
room("m_core",[2,0],[],[["boss","vaelkor",10,4]],{"s":["m_throne","open"],"n":["herz","open"]},boss_music="finale",victory=["quest:main8:3","victory:amulet","goto:herz:9:8"],victory_say=["vaelkor_1","vaelkor_2"])
DUN={"area":"r_herz","theme":"temple","pal":"storm","music":"ending","spike":"soulspike","dark":"c8b8d8","beam":"ffd0f0","torch":0.8,"amb":"amb_cave"}
room("herz",None,C,[["core","",10,4],["npc","mira_h",5,6],["npc","arvand_h",3,4],["npc","elenya_h",13,5],["npc","elira_h",15,7]],{"s":["m_core","open"]})
del M["herz"]["cell"]
exec(open("tools/inhalt_dungeons.py").read())
for k in M: M[k].setdefault("start",[9,7] if k in("c_shell","p_wall","f_lock","s_bridge","v_bridge","m_veil","herz") else [7,7] if k=="w_order" else [6,6] if k in("w_hall","w_boss") else [9,3] if k=="w_plate" else [10,7] if k in("w_bridge","c_ice") else [6,8] if k in("f_order","s_crys","v_push") else [6,5] if k in("m_lava","v_veil","v_lights","v_mini","w_mini","c_fire","f_mini","f_belt","p_sand","p_pegs","p_dark","s_mini","s_wind") else [10,4])
# Sammelstücke auf freie, erreichbare Felder verteilen (fester Zufall, damit Spielstände passen)
import random
def reach(k):
    m=M[k];t=m["tiles"];W,H=len(t[0]),len(t);bl={(e[2],e[3]) for e in m["ent"] if e[0] not in("enemy","house","ship")}
    for e in m["ent"]:
        if e[0]=="barrier": bl.add((e[2],e[3]))
    s={tuple(m["start"])};st=list(s)
    while st:
        x,y=st.pop()
        for a,c in((1,0),(-1,0),(0,1),(0,-1)):
            p=(x+a,y+c)
            if 0<p[0]<W-1 and 0<p[1]<H-1 and p not in s and p not in bl and t[p[1]][p[0]] in ".:,i": s.add(p);st.append(p)
    return s,bl
def frei(k,p): # nichts Hohes direkt davor, das den Gegenstand verdeckt
    t=M[k]["tiles"];H=len(t)
    if any(p[1]+c<H and t[p[1]+c][p[0]+a] in "TB" for c in(1,2) for a in(-1,0,1)): return False
    return not any(e[0]=="house" and e[2]-1<=p[0]<=e[2]+5 and e[3]-3<=p[1]<e[3]+3 for e in M[k]["ent"])
QU=json.load(open("data/quests.json"));ALT=[]
exec(open("tools/inhalt_quests.py").read())
dump("quests",QU);dump("npcs",N);dump("shops",SH)
for k,l in SCATTER.items():
    R=random.Random("eldoria"+k);s,bl=reach(k);t=M[k]["tiles"]
    f=sorted(p for p in s if t[p[1]][p[0]]=="." and all((p[0]+a,p[1]+c) not in bl for a in(-1,0,1) for c in(-1,0,1)) and all(t[p[1]+c][p[0]+a]!=":" for a in(-1,0,1) for c in(-1,0,1)) and 1<p[0]<len(t[0])-2 and 2<p[1]<len(t)-2 and frei(k,p))
    used=[]
    for it,n in l:
        for i in range(n):
            q=[p for p in f if all(abs(p[0]-u[0])+abs(p[1]-u[1])>5 for u in used)] or f
            p=R.choice(q);used.append(p);M[k]["ent"].append(["pick","x_%s_%s%d"%(k,it,i),p[0],p[1],it,1])
exec(open("tools/inhalt_reise.py").read())
exec(open("tools/inhalt_umsehen.py").read());L.update(LOOK)
exec(open("tools/inhalt_schlank.py").read())
dump("maps",M)
# Texte zuletzt: alle Schlüssel vorhanden
dump("lang",L)
# --- Prüfung: jedes Objekt ist von der Karte aus erreichbar
ERR=[]
SOL="THFBL~#XbIlgPoc"
SKIP=("deco","beast","sentry","stroh","raft","zwilling","wenn")
for k,m in M.items():
    t=m["tiles"]
    for v_ in LAGEN.get(k,{}).values(): t=["".join(b if a in "~gl#" and b not in "~gl#" else a for a,b in zip(x_,y_)) for x_,y_ in zip(t,v_)]      # in irgendeinem Zustand begehbar
    W,H=len(t[0]),len(t);seen={tuple(m["start"])};st=list(seen)
    sol={(e[2],e[3]) for e in m["ent"] if e[0] in("sign","chest","npc","shrine","crystal","brazier","core","vault","cave","lens","prism","goal","moon","glass","altar","dig","mirror","hebel")}
    while st:
        x,y=st.pop()
        for d in((1,0),(-1,0),(0,1),(0,-1)):
            p=(x+d[0],y+d[1])
            if 0<=p[0]<W and 0<=p[1]<H and p not in seen and p not in sol and t[p[1]][p[0]] not in SOL.replace("X","").replace("I","").translate({ord(c):None for c in "lgPo"+("~" if k[:2]=="w_" or m.get("boots") else "")}): seen.add(p);st.append(p)
    assert tuple(m["start"]) not in sol and t[m["start"][1]][m["start"][0]] not in SOL,k
    for e in m["ent"]:
        if e[0] in("house","ship") or e[0] in SKIP: continue
        if e[0] in("fish","boss") or e[1] in("naga","jelly","salamander","harpy","spirit","firebat","wasp","puffer","irrlicht","gewitter","aschekraehe","funke","wolkenschaf","splitterling"): continue
        if e[0]=="plate" and any(q[0]=="zwilling" for q in m["ent"]): continue
        x,y=e[2],e[3]
        if t[y][x] in SOL: ERR.append((k,e[:4],t[y][x]))
        elif not any((x+a,y+b) in seen for a,b in((0,1),(1,0),(-1,0),(0,-1))): ERR.append((k,e[:4],"unerreichbar"))
for k,m in M.items():
    t=LAGEN.get(k,{}).get("1",m["tiles"])
    for e in m["ent"]:
        if e[0]!="wenn": continue
        q=e[5];c=t[q[3]][q[2]];wasser=q[1] in("segelboot","seerose","duck")
        if (c!="~") if wasser and q[1]!="duck" else c in "THFBLb~#g" and q[1] not in("rauch","duck","falter"): ERR.append((k,q[:4],"steht auf "+c))
for e in ERR: print("FEHLER",e)
assert not ERR
print("Karten ok:",len(M))
