# Truhen mit Überraschung: kleine Geschichten, Streiche und Hinterhalte statt immer nur Münzen. Ausgeführt von world.gd (_fund).
# FU[Truhe] = {"say":[Textschlüssel], "tu":[Wirkung]}; Wirkungen: foe:<gegner>:<n>, tier:<art>:<n>, heil, fx:<art>, ton:<name>
FU={}
AR={e[1]:e for m in M.values() for e in m["ent"] if e[0]=="chest"}
def fund(k,texte,tu=(),gib=None):
    e=AR[k]
    if gib: e[4:6]=gib
    FU[k]={"say":[],"tu":list(tu)}
    for i,(de,en) in enumerate(texte):
        assert len(de)<=150 and len(en)<=150,(k,i,len(de),len(en));L["fu_%s_%d"%(k,i)]=[de,en];FU[k]["say"].append("fu_%s_%d"%(k,i))

# --- Ottokar der Schnelle war überall schon vorher da. Acht Zettel, der letzte liegt im Schattenreich
OT=("Zettel von einem gewissen Ottokar","A note from one Ottokar")
fund("c_e2",[("Ein Zettel: „Leer! Ottokar der Schnelle war zuerst hier. Zum Trost fünf Münzen. Ich bin kein Unmensch.“","A note: 'Empty! Ottokar the Swift was here first. Five coins as consolation. I'm no monster.'")],gib=["coin",5])
fund("ad1",[("„Schon wieder Zweiter! Der Ausblick war aber auch ohne Schatz die Mühe wert. – Ottokar der Schnelle“","'Second again! The view was worth the climb even without the treasure, though. – Ottokar the Swift'")],["fx:licht"],["coin",10])
fund("c3_i1",[("„Wer bis hierher schwimmt, hat Ausdauer. Ich hatte ein Boot. – Ottokar der Trockene“","'Anyone who swims this far has stamina. I had a boat. – Ottokar the Dry'"),("Darunter, kleiner: „Ich hatte ein Boot, bis ich das hier geschrieben habe.“","Below, smaller: 'I had a boat until I stopped to write this.'")],gib=["coin",15])
fund("as2",[("„Sehr heiß hier. Habe den Schatz genommen und die Handschuhe dagelassen. Dumm. – Ottokar“","'Very hot here. Took the treasure and left my gloves. Stupid. – Ottokar'"),("Von den Handschuhen ist noch ein Knopf übrig.","One button is all that's left of the gloves.")],gib=["coin",20])
fund("du2",[("„Meine Frau fragt, wann ich genug habe. Ich habe geantwortet: nach der nächsten Truhe. – O.“","'My wife asks when I'll have enough. I told her: after the next chest. – O.'")],gib=["coin",20])
fund("c6_a2",[("„Oben angekommen. Höher geht es nicht. Komisch, ich dachte, es fühlt sich nach mehr an. – Ottokar“","'Reached the top. It doesn't get any higher. Funny, I thought it would feel like more. – Ottokar'")],gib=["coin",30])
fund("c7_a2",[("„Habe heute nichts mitgenommen. In der Truhe lag ein Kinderschuh. Den nimmt man nicht. – Ottokar“","'Took nothing today. There was a child's shoe in this chest. You don't take that. – Ottokar'"),("Der Schuh liegt noch da. Kael macht den Deckel leise wieder halb zu.","The shoe is still there. Kael lowers the lid halfway again, gently.")],gib=["coin",40])
fund("c8_a2",[("„Letzter Zettel. Ich drehe um. Nicht aus Angst. Gut, auch aus Angst. Aber vor allem, weil zu Hause jemand wartet.“","'Last note. I'm turning back. Not out of fear. Fine, also out of fear. But mostly because someone is waiting at home.'"),("„Alles, was ich je aus Truhen geholt habe, liegt hier drunter. Es war nie das, was ich gesucht habe.“","'Everything I ever took from a chest lies under this page. It was never what I was looking for.'"),("„Nimm es mit. Und dann geh auch nach Hause, ja? – Ottokar der Langsame“","'Take it. And then you go home too, all right? – Ottokar the Slow'")],["fx:licht","ton:j_victory"],["coin",500])

# --- Hinterhalte: Es war nicht nur etwas in der Truhe
fund("aa2",[("Die Truhe schmatzt. Truhen schmatzen normalerweise nicht.","The chest makes a slurping sound. Chests don't usually do that.")],["foe:goldslime:2"])
fund("kl2",[("Zwischen den Münzen steckt ein Schild: „Finger weg! Die Klippenbande.“ Jemand räuspert sich.","Among the coins is a sign: 'Hands off! The Cliff Gang.' Someone clears their throat.")],["foe:pirate:2"])
fund("du1",[("Unter den Münzen war Sand. Unter dem Sand war jemand wach.","Under the coins was sand. Under the sand, someone was awake.")],["foe:scarab:3"])
fund("c8_a3",[("Der Trank ist echt. Der Schatten der Truhe war es nicht.","The potion is real. The chest's shadow was not.")],["foe:shadeling:2"])
fund("st2",[("Ein Räderwerk springt an: tick, tick, tick. Dann hört es auf. Dann steht da einer.","Clockwork springs to life: tick, tick, tick. Then it stops. Then someone is standing there.")],["foe:clockman:1"])

# --- Bewohner
fund("c_f1",[("Ein Frosch sitzt auf dem Eisen und schaut dich an, als hättest du nicht angeklopft.","A frog sits on the iron and looks at you as if you should have knocked.")],["tier:frog:1"])
fund("sf2",[("Drei Frösche. Keine Erklärung. Ein paar Münzen kleben noch an ihnen.","Three frogs. No explanation. A few coins are still stuck to them.")],["tier:frog:3"],["coin",20])
fund("li2",[("Glühwürmchen! Sie haben hier überwintert. Eins setzt sich kurz auf deine Nase.","Fireflies! They spent the winter in here. One lands on your nose for a moment.")],["fx:licht","heil"])
fund("ob1",[("Ein Huhn. In Obsidian. In einer verschlossenen Truhe. Es wirkt zufrieden.","A hen. In Obsidian. In a locked chest. It seems content.")],["tier:hen:1"])

# --- Andenken
fund("c_v1",[("Im Deckel eingeritzt: M + K, darunter zwei Strichmännchen. Mira hat deinen Kopf viel zu groß gemalt.","Scratched into the lid: M + K, with two stick figures below. Mira drew your head far too big.")])
fund("c2_f2",[("Eine Wollmütze, fertig gestrickt bis auf die Spitze. Daneben liegen noch die Nadeln.","A woollen cap, finished but for the tip. The needles still lie beside it.")])
fund("sf1",[("Ein Spielzeugboot mit dem Namen „Seren“ am Heck. Jemand hat hier sehr lange auf Wasser gewartet.","A toy boat with the name 'Seren' on its stern. Someone waited here a very long time for water.")],gib=["coin",30])
fund("aa1",[("Eine Tischdecke, vier Teller, alles trocken eingepackt. Sie wollten wiederkommen.","A tablecloth, four plates, all packed away dry. They meant to come back.")],gib=["coin",40])
fund("c5_a1",[("In der Truhe liegt eine kleinere Truhe.","Inside the chest is a smaller chest."),("In der kleineren Truhe liegt eine noch kleinere Truhe.","Inside the smaller chest is an even smaller chest."),("Und darin: vier Brocken Eisen, sehr eng gepackt.","And inside that: four lumps of iron, packed very tightly.")])
fund("ma1",[("Eine Maske, innen beschriftet: „Nur zum Lachen aufsetzen.“ Sie lächelt tatsächlich ein bisschen mit.","A mask, with writing inside: 'Wear only for laughing.' It really does smile along a little.")],gib=["coin",40])
fund("ws1",[("Ein Brief an den Wind: „Bring mir meinen Hut zurück.“ Darunter eine andere Schrift: „Nein.“","A letter to the wind: 'Bring me back my hat.' Below, in another hand: 'No.'")],gib=["coin",40])
fund("sw2",[("Zwei Portionen Suppe, noch warm. Der Zettel sagt: „Für den, der wieder nicht schlafen kann.“","Two portions of soup, still warm. The note says: 'For whoever can't sleep again.'")],["heil"])
fund("c7_s2",[("Ein Seil, ein Kompass ohne Nadel und ein Bild vom Meer. Gemalt von jemandem, der es noch nie gesehen hat.","A rope, a compass with no needle and a picture of the sea. Painted by someone who had never seen it.")],gib=["coin",50])
fund("kl1",[("Flaschenpost, nie abgeschickt: „Wenn du das liest, habe ich mich doch nicht getraut.“","A message in a bottle, never sent: 'If you are reading this, I didn't dare after all.'")],gib=["coin",50])
fund("mb1",[("Eisen und ein Milchzahn in einem Tuch. Offenbar hatte jemand zwei Schätze.","Iron, and a milk tooth wrapped in cloth. Someone clearly had two treasures.")])

# --- Tempel: wer sie gebaut hat
fund("c_iron",[("Auf dem Boden der Truhe: „Hier saß ich oft mit Moosbart. Er redet wenig. Ich auch. Es war schön.“","On the bottom of the chest: 'I often sat here with Mossbeard. He says little. So do I. It was lovely.'")])
fund("c2_pot",[("Auf dem Fläschchen klebt ein Zettel: „Trink langsam. Zeit ist das Einzige, wovon wir hier genug haben.“","A label on the bottle: 'Drink slowly. Time is the one thing we have plenty of here.'")])
fund("c3_pot",[("Der Korken steckt verkehrt herum. Innen steht: „Lehrling, das übst du bitte noch mal.“","The cork is in upside down. Written on the inside: 'Apprentice, please practise this again.'")])
fund("c4_shard",[("Neben dem Splitter: ein verbogener Löffel, sorgsam poliert. Das erste Werkstück von irgendwem.","Beside the shard: a bent spoon, carefully polished. Somebody's very first piece of work.")])
fund("c5_shard",[("An der Innenseite haben Arbeiter Striche gezählt. Beim letzten steht: „Morgen heim.“","Workers kept a tally on the inside. Next to the last stroke: 'Home tomorrow.'")])
fund("c6_pot",[("„Für alle, die es bis hier geschafft haben. Und für alle, die gleich wieder unten sind.“","'For everyone who made it this far. And for everyone who is about to be back at the bottom.'")])
fund("c7_shard",[("Der Splitter liegt auf einem Schal. Auf der anderen Seite des Spiegels hält ihn jemand fest.","The shard rests on a scarf. On the other side of the mirror, someone is holding on to it.")])
fund("c8_pot",[("Im Deckel, mit dem Messer: „Arvand war hier.“ Die Schrift ist von früher. Die Hand hat noch nicht gezittert.","Carved in the lid: 'Arvand was here.' The writing is from before. The hand was still steady.")])
dump("funde",FU)
print("Truhen mit Überraschung:",len(FU))
