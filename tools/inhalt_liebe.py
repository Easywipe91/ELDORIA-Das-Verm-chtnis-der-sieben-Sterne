# Mehr Leben in Szenen und Gesprächen: kleine Einschübe an bestehenden Stellen, Dorfgespräche je Kapitel, Zwischenrufe unterwegs.
# Grundsatz: höchstens ein paar kurze Zeilen je Szene. Figuren reden, wie nur sie reden. Wird von inhalt_laeden.py aufgerufen.
import re as re_
def kx(de,en):
    k="l_"+__import__("hashlib").md5(de.encode()).hexdigest()[:8];L[k]=[de,en];return k
MAX_=118
def teile(t):
    de,en=t
    if max(len(de),len(en))<=MAX_: return [t]
    a,b=[re_.split(r"(?<=[.!?…“'])\s+(?=[A-ZÄÖÜ„'…])",x) for x in(de,en)]
    if len(a)!=len(b) or len(a)<2: print("BITTE TEILEN:",len(de),len(en),len(a),len(b),de);return [t]
    j=min(range(1,len(a)),key=lambda q:abs(len(" ".join(a[:q]))-len(" ".join(a[q:]))))
    return teile((" ".join(a[:j])," ".join(b[:j])))+teile((" ".join(a[j:])," ".join(b[j:])))
def sag(wer,*t): return ["say",wer,*[kx(*y) for x in t for y in teile(x)]]
def ein(sz,anker,*cmds,vor=False):
    """Fügt Befehle hinter (oder vor) der Zeile ein, die mit anker beginnt; trennt mehrzeilige Reden dafür auf."""
    c=S[sz]["cmd"]
    for i,x in enumerate(c):
        if x[0]!="say": continue
        for j,k in enumerate(x[2:]):
            if L[k][0].startswith(anker):
                n=j+(0 if vor else 1);a,b=x[2:][:n],x[2:][n:]
                c[i:i+1]=([["say",x[1],*a]] if a else [])+[list(q) for q in cmds]+([["say",x[1],*b]] if b else []);return
    raise SystemExit("Anker fehlt: %s / %s"%(sz,anker))
def neu(alt,de,en):
    """Ersetzt den Wortlaut einer vorhandenen Zeile."""
    q=[k for k,v in L.items() if v[0]==alt];assert q,alt
    for k in q: L[k]=[de,en]
W=lambda t:["wait",t]
E_=lambda w,z:["emote",w,z]

# ================= Vorspiel =================
ein("v1","Da bist du ja!",E_("kael","…"),sag("kael",("Ich träume nicht. Ich denke mit geschlossenen Augen.","I'm not dreaming. I'm thinking with my eyes closed.")))
ein("v1","Hier. Das Amulett",W(.5))
ein("v1","So. Genug davon.",["face","mira_p","s"],W(.7),["face","mira_p","kael"],vor=True)
ein("v2","Schau, der erste Stern.",E_("mira_s","♥"),vor=True)
ein("v2","Den hab ich zuerst",["face","mira_s","kael"],sag("mira_s",("Deine Mutter hat sich an dieser Stelle immer etwas gewünscht. Jedes Jahr dasselbe.","Your mother always made a wish on this spot. The same one every year.")),sag("kael",("Und was?","What was it?")),E_("mira_s","…"),sag("mira_s",("Dass du mal Zeit hast, dir selbst was zu wünschen. Na los. Augen zu.","That one day you'd have time to wish for something yourself. Go on. Close your eyes.")))
ein("v3","Du bekommst ihn nicht.",["shake",1],sag("mira_s",("Ich habe es seiner Mutter versprochen. Und ich breche keine Versprechen. Nur Teller.","I promised his mother. And I don't break promises. Only plates.")))
ein("v4","Ihr Schal ist weg.",["face","kael","s"],W(.4),sag("kael",("Zwei Tassen auf dem Tisch. Ihre ist noch halb voll.","Two cups on the table. Hers is still half full.")),W(.6),vor=True)

# ================= Kapitel 1 =================
ein("k1_faden","Ihr Schal.",W(.6),sag("kael",("Den hat sie drei Winter lang gestrickt. Und jeden Winter wieder aufgemacht, weil er schief war.","She knitted it for three winters. And undid it every winter because it was crooked.")))
ein("k1_elira","Den hat ein Eichhörnchen.",sag("stimme",("… Welches Eichhörnchen?","… Which squirrel?")),sag("elira_f",("Das braune.","The brown one.")))
ein("k1_elira","Vorgestern.",["emote","elira_f","♥"],sag("elira_f",("Dann möchte ich dich nächste Woche sehen.","Then I'd like to see you next week.")))
ein("k1_lagerfeuer","Laut. Er sang falsch",["fx","spark",[26.2,11]],W(.5),sag("elira",("Einmal sang er so falsch, dass die Wölfe gegangen sind. Er hat das für Applaus gehalten.","Once he sang so badly that the wolves left. He took it for applause.")),E_("kael","♥"),W(.5),
 sag("kael",("Mira erzählt nie von ihm. Nur, dass ich seine Hände habe.","Mira never talks about him. Only that I have his hands.")),["walk","elira",27,11.4,30],
 sag("elira",("Zeig mal. … Ja. Er hat damit alles repariert. Und das meiste vorher kaputt gemacht.","Let me see. … Yes. He fixed everything with them. And broke most of it first.")),W(1.0),
 sag("kael",("Hast du ihn gemocht?","Did you like him?")),W(.8),
 sag("elira",("Ich habe ihm nie gesagt, dass er singen soll. Aber ich habe jedes Mal gewartet, bis er anfängt.","I never told him to sing. But every time, I waited for him to start.")),W(.8))
ein("k1_ende","Es ist wieder da.",E_("kael","♥"))
ein("k1_ende","Er hat bitte gesagt.",W(.5),vor=True)

# ================= Kapitel 2 =================
ein("k2_puh","Aber nicht mehr heute.",sag("kael",("Elira? Alles gut?","Elira? Are you all right?")),sag("elira",("Ich habe Schnee an Stellen, die ich vergessen hatte.","I have snow in places I had forgotten about.")),vor=True)
ein("k2_huette","Deine Mutter hat die ganze Nacht",E_("kael","♥"),sag("kael",("Was hat sie gesungen?","What did she sing?")),W(.5),sag("gerlind_i",("Was Leises. Du hast nur bei der zweiten Strophe geschlafen. Also hat sie die zweite Strophe gesungen. Vierzigmal.","Something quiet. You only slept during the second verse. So she sang the second verse. Forty times.")),W(.6))
ein("k2_gipfel","Arvand. König Arvand.",W(.4))
ein("k2_gipfel","Und deshalb ist meine Mutter weg.",W(1.0),vor=True)
ein("k2_gipfel","Sag ihm …",E_("kael","?"),sag("kael",("Siebzehn Jahre, und du schickst ihm eine Suppe?","Seventeen years, and you send him a soup?")),sag("elira",("Man muss ja irgendwo anfangen.","You have to start somewhere.")))
ein("k2_an","Nicht anfassen!",["emote","kael","!"])
ein("k2_glocken","Hörst du? Tick. Tack.",W(.4),sag("kael",("Weinst du?","Are you crying?")),sag("eldrin",("Unsinn. Das ist Tauwetter.","Nonsense. That is the thaw.")))
ein("k2_vision","Doch. Im Stehen.",E_("fuerst","…"))
ein("k2_vision","Und mein Junge?",W(.6),E_("fuerst","…"))
ein("k2_vision","Er hat nicht geantwortet.",sag("kael",("Sie hat keine Angst vor ihm.","She isn't afraid of him.")),sag("eldrin",("Nein. Ich glaube, er ein wenig vor ihr.","No. I believe he is, a little, of her.")))

# ================= Kapitel 3 =================
ein("k3_dieb","Sie macht das jede Woche.",E_("kael","…"),sag("kael",("Und was habt ihr gemacht?","And what did you do?")),sag("jorin",("Seitdem trage ich einen zweiten Beutel. Mit Kieseln. Den hat sie zurückgebracht und sich beschwert.","I carry a second purse now. Full of pebbles. She brought it back and complained.")))
ein("k3_liora2","Ich wollte meinen Beutel zurück.",E_("liora_s","…"),sag("liora_s",("Die meisten hätten den Beutel genommen und wären gegangen.","Most people would have taken the purse and left.")))
ein("k3_lied","Das war kein Brüllen.",W(.5),vor=True)
ein("k3_tor","Eben.",W(.5),sag("liora",("Kael? Komm wieder raus, ja? Du schuldest mir noch … irgendwas. Mir fällt was ein.","Kael? Come back out, will you? You still owe me … something. I'll think of it.")))
ein("k3_rueck","Das ist Hofprotokoll.",sag("koenigin",("Dann wird das Hofprotokoll morgen verbannt. Tanz weiter.","Then the court protocol shall be banished tomorrow. Keep dancing.")))
ein("k3_rueck","Noch ein Lied, Elenya!",sag("elenya_s",("Nur, wenn du diesmal nicht mitsingst, Aldric.","Only if you don't sing along this time, Aldric.")))
ein("k3_rueck","Das ist Morvath. Das war",W(.6),sag("kael",("Er hat gelacht. Er sah aus wie … irgendwer. Wie einer von uns.","He was laughing. He looked like … anyone. Like one of us.")),W(.6),vor=True)

# ================= Kapitel 4 =================
ein("k4_danke","Du darfst ihn mal halten.",W(.6),["fx","spark","mika"],sag("kael",("Er riecht nach Apfelkuchen.","It smells of apple cake.")),sag("mika",("Ich weiß. Deshalb will ich ihn ja wiederhaben.","I know. That's why I want it back.")),W(.4))
ein("k4_raus","Ich habe nur meine Füße",sag("liora",("Die waren auch sehr schnell. Kompliment an die Füße.","They were very fast, too. My compliments to the feet.")))
ein("k4_raus","Weißt du … mein Bruder",W(.6),E_("kael","?"))
ein("k4_morvath","Deine Mutter hat genauso geschaut.",W(.5),sag("kael",("Ich steh gleich wieder auf. Das hab ich auch von ihr.","I'll be back on my feet in a moment. I have that from her, too.")))
ein("k4_morvath","Mutter? … Bist du da?",["pose","kael",-1],W(.6),sag("kael",("Es ist warm. Es war immer warm. Ich dachte, das kommt von mir.","It's warm. It was always warm. I thought that was me.")))

# ================= Kapitel 5 =================
ein("k5_liora","Geliehen, bevor du gefragt hast.",sag("halima",("Er heißt Sultan. Er beißt.","His name is Sultan. He bites.")),sag("liora_s",("Das hätte ich gern vorher gewusst.","I'd have liked to know that earlier.")))
ein("k5_wahrheit","Und Morvath weiß es nicht.",W(.5),sag("kael",("All die Jahre hört er auf den, der ihm das angetan hat.","All these years he has been listening to the one who did this to him.")))
ein("k5_wahrheit","Kael, ich muss dir was sagen.",sag("kael",("Was denn?","What is it?")),E_("liora","…"),W(.8))
neu("Kael, ich muss dir was sagen. Nachher. Erst die Pyramide.","Kael, ich muss dir was sagen.","Kael, there's something I have to tell you.")
ein("k5_wahrheit","Rashid hat die Sandverwehung",sag("liora",("… Nachher. Erst die Pyramide.","… Later. The pyramid first.")),vor=True)
ein("k5_verrat","Schrei mich an.",W(.6))
ein("k5_verrat","Aber du hast gerade aufgehört",W(.8))
ein("k5_verrat","Ich hole Tamo. Allein.",["walk","liora_s",20,13.6,40],W(.5),["face","liora_s","kael"],sag("liora_s",("Der Beutel, damals. Die Münzen, die zu viel drin waren? Das waren meine letzten. Ich weiß bis heute nicht, warum.","That purse, back then. The extra coins inside? They were my last. I still don't know why.")),W(.5))

# ================= Kapitel 6 =================
ein("k6_an","Dein Vater ist auch mal",sag("kael",("Und? Hat er gesungen?","And? Did he sing?")),sag("wanda",("Zwischendurch.","In between.")),W(.4))
ein("k6_vater","Wenn du das hier siehst",E_("kael","…"))
ein("k6_vater","Kael. Du bist jetzt so groß",W(.6),sag("vater",("Du hast heute Nacht zum ersten Mal gelacht. Über einen Löffel. Ich habe eine Stunde lang denselben Löffel fallen lassen.","You laughed for the first time tonight. At a spoon. I kept dropping that same spoon for an hour.")),W(.8))
ein("k6_vater","Vater, ich …",W(.8))
ein("k6_ende","Kael! Du bist ja ganz dünn",sag("fuerst",("Sie redet von nichts anderem.","She talks of nothing else.")))
ein("k6_ende","Er hat gezögert, Kael!",vor=True,*[["face","mira_s","kael"]])

# ================= Kapitel 7 =================
ein("k7_mutter","Ich habe dich überall gesucht.",["walk","kael",33,14.6,26])
ein("k7_mutter","Ich weiß. Ich war dabei.",E_("kael","♥"),sag("kael",("Auch bei den Schafen?","Even with the sheep?")),sag("elenya",("Vor allem bei den Schafen.","Especially with the sheep.")))
ein("k7_mutter","Bleibst du?",W(1.0))
ein("k7_mutter","Ich habe Licht gesehen",W(.6),sag("kael",("Sie sagt, ich soll keine Angst haben.","She says I shouldn't be afraid.")),sag("elira_f",("Und? Hast du?","And? Are you?")),sag("kael",("Ja. Aber jetzt sind wir zu zweit.","Yes. But now there are two of us.")),W(.5))

# ================= Kapitel 8 =================
ein("k8_spiegel","Weh tut es sowieso.",["emote","skael","…"])
ein("k8_feuer","Du hast lange gebraucht.",sag("tamo_s",("Sie sagt, du bist der, der nicht geschrien hat.","She says you're the one who didn't shout.")),E_("liora_s","!"),sag("liora_s",("Tamo! Iss.","Tamo! Eat.")))
ein("k8_feuer","Elira und ich haben geredet.",sag("elira_f",("Sie war versalzen. Ich habe siebzehn Jahre gewartet, ihm das zu sagen.","It was too salty. I waited seventeen years to tell him that.")))
ein("k8_feuer","Doch. Genau das ist der Unterschied",W(.8),sag("kael",("Singt jemand was?","Will someone sing something?")),W(.7),sag("eldrin",("Nur wenn es falsch sein darf.","Only if it may be off-key.")),W(.4))

# ================= Dorfgespräche: einmal je Kapitel, danach das Übliche =================
_nr=[0]
def dorf(npc,*z):
    """z: (Kapitel, DE, EN) oder (Kapitel, [(DE,EN),…]); Kapitel = Zahl der abgeschlossenen Hauptkapitel"""
    r=N[npc]["rules"];letzte=r[-1].get("do",[]) if r else [];do0=[d for q in r if not re_.search("quest|has:"," ".join(q.get("if",[]))) for d in q.get("do",[]) if d.startswith("shop:")][:1]
    i=len(r)
    while i>0:
        q=r[i-1];b=" ".join(q.get("do",[]))+" ";c=" ".join(q.get("if",[]))
        if re_.search(r"(quest|give|flag|scene|guest|coins|take|hide|goto|end|choice|hunt|race):?",b.replace("comp:","")) or re_.search(r"=(0|1|2|3|none)|!flag|has:",c): break
        i-=1
    fl=[]; regeln=[]
    for z_ in sorted(z,key=lambda q:q[0]):
        _nr[0]+=1;f="lb%d"%_nr[0];kap=z_[0];t=z_[1] if isinstance(z_[1],list) else [(z_[1],z_[2])];fl.append("flag:"+f)
        regeln.insert(0,{"if":["quest:main%s=done"%("" if kap==1 else kap),"!flag:"+f],"say":[kx(*y) for q in t for y in teile(q)],"do":list(fl)+do0})
    r[i:i]=regeln

dorf("rurik",(2,"Seit du weg bist, übe ich wieder. Die Strohmänner beschweren sich nicht. Nur mein Rücken.","I've been training again since you left. The straw men don't complain. Only my back does."),
 (4,"Ich habe Miras Dach geflickt. Sie soll nicht denken, wir hätten geschlafen.","I patched Mira's roof. I don't want her thinking we've been asleep."),
 (6,"Weißt du, was das Schwerste am Wachestehen ist? Dass man jemanden gehen lässt, der besser geeignet ist.","Do you know the hardest part of standing guard? Letting someone go who is better suited."),
 (8,"Ich gebe dir den Schild nicht zurück, und du gibst ihn mir nicht zurück. So bleibt er in der Familie.","I won't take the shield back, and you won't hand it back. That way it stays in the family."))
dorf("torben",(2,"Aus Winterfels kam eine Bestellung. Sie ist zweihundert Tage alt und trotzdem pünktlich. Sagen sie.","An order came in from Winterfels. It's two hundred days old and still on time. So they say."),
 (5,"Ich habe jetzt Sand im Sortiment. Echten aus Sahran. Klebt überall, verkauft sich nirgends.","I stock sand now. Genuine, from Sahran. Sticks everywhere, sells nowhere."),
 (8,"Sternenwaffeln! Diesmal zahlst du. Ach was. Nimm zwei.","Star waffles! This time you pay. Oh, never mind. Take two."))
dorf("brom",(2,"Du hältst die Klinge anders als früher. Ruhiger. Das kann man nicht schmieden.","You hold the blade differently now. Calmer. You can't forge that."),
 (4,"Varek! Du hast Varek getroffen? Der hat mir das Schmieden beigebracht. Und das Fluchen.","Varek! You met Varek? He taught me smithing. And swearing."),
 (6,"Dein Vater wollte wissen, wie man Sterne schmiedet. Ich glaube, er hat es doch noch rausgefunden. Schau dich an.","Your father wanted to know how to forge stars. I think he found out after all. Look at you."))
dorf("greta",(1,"Fynn hat gefragt, ob es ein Kraut gegen Warten gibt. Ich habe ihm Kamille gegeben.","Fynn asked if there's a herb against waiting. I gave him camomile."),
 (4,"Du riechst nach Rauch und nach Abenteuer. Gegen den Rauch habe ich etwas.","You smell of smoke and adventure. I've got something for the smoke."),
 (7,"Drei Laternen hängen noch. Ich hole sie erst rein, wenn alle da sind, für die sie brennen.","Three lanterns are still up. I won't take them in until everyone they burn for is here."))
dorf("fynn",(1,"Ich hab drei Murmeln auf dich gewettet! Jetzt hab ich sechs. Komm bitte immer wieder, das lohnt sich.","I bet three marbles on you! Now I've got six. Please always come back, it pays."),
 (2,"Rurik bringt mir Fechten bei. Er sagt, mein Stock hat mehr Mut als Verstand. Das ist gut, oder?","Rurik is teaching me to fence. He says my stick has more courage than sense. That's good, right?"),
 (4,"Ich hab eine Liste gemacht: Fragen für Mira, wenn sie wieder da ist. Es sind einunddreißig. Neun sind über Kuchen.","I made a list: questions for Mira when she's back. There are thirty-one. Nine are about cake."),
 (6,"Ich seh jeden Abend den ersten Stern. Ich sag's keinem. Der gehört dir, bis du wieder mitwetten kannst.","I see the first star every evening. I don't tell anyone. It's yours until you can bet with me again."),
 (8,"Ich hab gesagt, wenn du gewinnst, überleg ich mir was. Also: Du bekommst mein bestes Versteck. Es ist hinter dem Brunnen. Alle kennen es.","I said I'd think of something if you win. So: you get my best hiding place. It's behind the well. Everybody knows it."))
dorf("oskar",(3,"Flocke bellt jeden Abend nach Osten, wenn du weg bist. Einmal. Dann legt er sich hin.","Every evening you're gone, Flocke barks towards the east. Once. Then he lies down."),
 (8,"Die Festwurst fürs nächste Jahr ist bestellt. Vierzehn Meter. Sieben für das Dorf.","Next year's festival sausage is ordered. Fourteen metres. Seven for the village."))
dorf("lina",(3,"Ich singe jetzt beim Wäscheaufhängen. Meine Mutter hat das auch getan. Ich merke es immer erst bei der dritten Socke.","I sing while hanging the washing now. My mother did that, too. I only ever notice at the third sock."),
 (7,"Ich habe geträumt, alle Laternen gehen gleichzeitig an. Und keiner hat gefragt, für wen.","I dreamed all the lanterns lit up at once. And nobody asked who for."))
dorf("trude",(1,"Der Junge ist wieder da? Welcher? Ach, der. Der hat mir mal den Zaun gestrichen. Den falschen Zaun.","The boy is back? Which one? Oh, him. He once painted my fence. The wrong fence."),
 (3,"Morvath, Morvath. Zu meiner Zeit hatten Schurken noch Manieren. Und Hüte.","Morvath, Morvath. In my day villains had manners. And hats."),
 (5,"Ich habe den Löffel gefunden! Den achten. Er war in der Suppe.","I found the spoon! The eighth one. It was in the soup."),
 (7,"Setz dich kurz. Nein, nicht reden. Einfach sitzen. Das vergessen Helden immer.","Sit down a moment. No, don't talk. Just sit. Heroes always forget that part."))
dorf("elira",(4,"Ich habe Miras Blumen gegossen. Eine ist hin. Sag es ihr nicht, ich ziehe eine neue.","I've been watering Mira's flowers. One is gone. Don't tell her, I'm growing a new one."),
 (5,"Du bist stiller geworden. Liora? … Sie kommt wieder. Wer so leise geht, will gerufen werden.","You've grown quieter. Liora? … She'll be back. Someone who leaves that quietly wants to be called."))
# Unterwegs und in den anderen Orten
dorf("hanne",(3,"Der erste Sack Mehl seit Wochen! Ich habe daraus ein Brot gebacken und es angestarrt.","The first sack of flour in weeks! I baked a loaf from it and just stared at it."),
 (6,"Man sagt, du bist geflogen? Ich werde schon auf der Leiter seekrank.","They say you flew? I get seasick on a ladder."),
 (8,"Mira war hier und hat Mehl gekauft. Drei Sack. Ich glaube, es gibt Kuchen.","Mira was here to buy flour. Three sacks. I think there'll be cake."))
dorf("veit",(2,"Kael frisst nicht mehr aus der Hand. Also, das Schaf. Er hält sich für etwas Besseres.","Kael won't eat from my hand any more. The sheep, I mean. He thinks he's something special."),
 (5,"Kael ist wieder ausgebüxt. Kam von selbst zurück, mit einem Hut. Ich frage nicht.","Kael ran off again. Came back on his own, wearing a hat. I don't ask."),
 (8,"Es gibt Nachwuchs! Kael ist Vater. Also … das Schaf. Und Kael war eine Sie. Lange Geschichte.","We've got lambs! Kael is a father. That is … the sheep. And Kael turned out to be a she. Long story."))
dorf("gerlind",(4,"Der Berg hat geniest, heute früh. Kleine Lawine. Ich hab Gesundheit gesagt.","The mountain sneezed this morning. A small avalanche. I said bless you."),
 (7,"Weißt du, was ich mich gefragt habe? Ob sie die dritte Strophe auch noch gelernt hat.","You know what I've been wondering? Whether she ever learned the third verse, too."),
 (8,"Eine Frau war hier, mit rotem Garn. Hat nach der Tür gefragt, in der sie damals standen. Ich hab sie ihr gezeigt.","A woman came by with red yarn. Asked for the door they stood in back then. I showed it to her."))
dorf("eldrin",(3,"Elira hat geschrieben. Drei Wörter. Ich habe vier Tage für die Antwort gebraucht. Es wurden zwei.","Elira wrote to me. Three words. It took me four days to reply. I managed two."),
 (5,"Aldric schuldet mir noch eine Schachpartie. Er hätte in fünf Zügen verloren. Ich habe das Brett nie abgeräumt.","Aldric still owes me a game of chess. He'd have lost in five moves. I never cleared the board."),
 (8,"Ich habe das Brett abgeräumt. Und neu aufgestellt. Hast du Zeit?","I cleared the board. And set it up again. Have you got a moment?"))
dorf("borin",(4,"Aschenlande, ja? Und ich verkaufe dir Pelze. Sag nichts. Sag einfach nichts.","The Ashlands, eh? And here I am selling you furs. Say nothing. Just say nothing."),
 (8,"Mein erstes Schwert hängt jetzt über dem Kamin. Ja, das, das ein Löffel ist.","My first sword hangs above the fireplace now. Yes, the one that's a spoon."))
dorf("timo",(4,"Neuschnee! Endlich! … Meine Mutter hat den Schlitten verliehen. An einen Eisgolem.","Fresh snow! Finally! … My mother lent out the sledge. To an ice golem."))
dorf("edda",(5,"Im Sommer erzähle ich vom Winter und im Winter vom Sommer. Hier heißt das: Ich erzähle vom Sommer.","In summer I tell of winter, and in winter of summer. Around here that means: I tell of summer."))
dorf("seren",(4,"Neryx hat heute Morgen einem Fischer den Hut zurückgebracht. Er war seit neun Jahren weg. Der Hut.","This morning Neryx brought a fisherman's hat back. It had been gone nine years. The hat."),
 (6,"Wenn du hinuntersiehst von da oben: Wir winken abends. Alle. Falls du dich gewundert hast.","When you look down from up there: we wave in the evenings. All of us. In case you wondered."),
 (8,"Sie singt nicht mehr, um gehört zu werden. Sie singt, weil sie gute Laune hat. Hörst du den Unterschied?","She no longer sings to be heard. She sings because she's in a good mood. Can you hear the difference?"))
dorf("taria",(4,"In der großen Muschel rauscht jetzt kein Meer mehr. Da wohnt einer drin. Er heißt Herbert.","The big shell doesn't sound like the sea any more. Somebody lives in it. His name is Herbert."),
 (8,"Herbert hat jetzt eine größere Muschel. Er hat mir die alte dagelassen. Sie rauscht wieder!","Herbert has moved to a bigger shell. He left me the old one. It sounds like the sea again!"))
dorf("orlan",(5,"Drei Tage nichts gefangen. Bester Urlaub seit Jahren.","Caught nothing for three days. Best holiday in years."))
dorf("nym",(6,"Ich habe eine Qualle Kael genannt. Sie leuchtet blau und schwimmt immer gegen die Wand.","I named a jellyfish Kael. It glows blue and keeps swimming into the wall."))
dorf("jorin",(5,"Neulich lag ein Beutel in meinem Boot. Mit allem drin, was sie mir je geklaut hat. Sogar die Kiesel.","The other day there was a purse in my boat. With everything she ever stole from me. Even the pebbles."))
dorf("rosa",(5,"Mein Mann schnarcht wieder neben mir. Ich habe noch nie so schlecht und so gern wach gelegen.","My husband is snoring next to me again. I've never slept so badly and been so glad of it."))
dorf("mika",(6,"Ich hab den Schal gewaschen. Jetzt riecht er nicht mehr nach Kuchen. Meinst du, sie macht das wieder?","I washed the scarf. Now it doesn't smell of cake any more. Do you think she can fix that?"),
 (8,"Sie war hier! Sie hat den Schal angeschaut und gesagt, der fehlt ja noch ein Stück. Und dann hat sie weitergestrickt. An MEINEM!","She was here! She looked at the scarf and said there's a bit missing. And then she went on knitting. Mine!"))
dorf("varek",(5,"Ignar war hier. Stand in der Tür wie damals mit zwölf. Ich habe ihm den Besen gegeben. Er hat gelächelt.","Ignar came by. Stood in the doorway like he did at twelve. I handed him the broom. He smiled."),
 (8,"Die Krone haben wir eingeschmolzen. Reicht für sieben Glocken oder sehr viele Löffel.","We melted down the crown. Enough for seven bells or a great many spoons."))
dorf("asha",(5,"Früher hat die Glut geschrien. Jetzt summt sie. Ein bisschen wie Varek, wenn er denkt, keiner hört zu.","The embers used to scream. Now they hum. A bit like Varek when he thinks no one's listening."))
dorf("pyra",(5,"Der Ofen zieht! Ich habe vor Freude Brot gemacht. Es ist verbrannt. Macht nichts, das ist hier Tradition.","The oven draws again! I was so happy I baked bread. It burned. Never mind, that's tradition here."))
dorf("rashid",(6,"Ich lasse mir den Bart jetzt länger stehen. Vielleicht kann ich dann auch die Wandbilder lesen.","I'm growing the beard longer. Perhaps then I'll be able to read the murals, too."),
 (8,"Wir haben ein fünftes Bild gemalt. Ein Junge, ein Stern, sehr viele Umwege. Der Künstler hat dein Haar übertrieben.","We painted a fifth mural. A boy, a star, a great many detours. The artist exaggerated your hair."))
dorf("zahra",(6,"Heute hat jemand Nachschlag verlangt! Er weinte dabei, aber er wollte Nachschlag.","Today someone asked for seconds! He was crying, but he asked for seconds."))
dorf("jafar",(6,"Ich habe mein Leben lang vor Vaelkor gewarnt. Jetzt glauben mir alle. Es ist schrecklich langweilig, recht zu haben.","I've warned of Vaelkor all my life. Now everyone believes me. Being right is dreadfully dull."))
dorf("halima",(6,"Sultan hat sich in deine Diebin verguckt. Er sieht seitdem nach Westen und seufzt. Er ist ein Kamel, es klingt furchtbar.","Sultan has taken a fancy to your thief. He looks west and sighs. He's a camel, it sounds awful."))
dorf("aeris",(7,"Aldrics Fernrohr steht noch so, wie er es verlassen hat. Es zeigt nicht in den Himmel. Es zeigt auf Hainfurt.","Aldric's telescope still stands the way he left it. It isn't pointed at the sky. It's pointed at Hainfurt."),
 (8,"Der Wind hat heute deinen Namen gesagt. Und gleich danach: Essen ist fertig. Ich glaube, er kam aus deinem Dorf.","The wind spoke your name today. And right after that: dinner's ready. I believe it came from your village."))
dorf("cirrus",(7,"Ich habe versucht, eine Wolke zu schmieden. Der Hammer ist noch irgendwo da drin.","I tried to forge a cloud. The hammer is still in there somewhere."))
dorf("talia",(8,"Meine neueste Wolke sieht aus wie ein Schaf. Oder umgekehrt. Es ist weggelaufen.","My latest cloud looks like a sheep. Or the other way round. It ran away."))
dorf("boreas",(7,"Ich zähle Inseln. Gestern waren es zwölf. Heute dreizehn. Eine schummelt.","I count islands. Yesterday there were twelve. Today thirteen. One of them is cheating."))
dorf("wanda",(7,"Ich habe eine Landung geübt. Auf einem Kissen. Mit einem Modell. Es lief … Hoppla.","I practised a landing. On a cushion. With a model. It went … whoops."))
dorf("selene",(8,"Heute Nacht hat kein einziger Baum geflüstert. Sie haben geschlafen. Alle. Zum ersten Mal.","Tonight not one tree whispered. They slept. All of them. For the first time."))
dorf("vey",(8,"Ein Schattenwolf lag heute vor meiner Tür. Ganz normal. Mit Bauch nach oben. Ich habe ihn gekrault. Sag's keinem.","A shadow wolf lay at my door today. Quite normal. Belly up. I scratched it. Don't tell anyone."))
dorf("elun",(8,"Heute bin ich mal andersherum gegangen. Nach zweihundert Jahren. Da steht ja eine Bank!","Today I walked the other way round. After two hundred years. There's a bench!"))
dorf("maren",(8,"Fang des Tages: ein Fisch! In einem Stiefel.","Catch of the day: a fish! Inside a boot."))
dorf("nils",(5,"Lumi und Pip haben jetzt eine Höhle gebaut. Im Wohnzimmer. Aus meinem Mantel.","Lumi and Pip have built a cave now. In the living room. Out of my coat."))
N["tamo"]={"look":"tamo","rules":[{"if":["!flag:lb_tamo"],"say":[kx("Ich bin Tamo. Ich bin sechs. Liora sagt, ich darf nichts klauen. Nur gucken.","I'm Tamo. I'm six. Liora says I'm not allowed to steal. Only to look."),kx("Gucken ist fast genauso gut.","Looking is almost as good.")],"do":["flag:lb_tamo"]},{"say":[kx("Wettrennen bis zum Steg? Ich zähle bis drei. Zwei. Los!","Race you to the jetty? I'll count to three. Two. Go!")]}],"show":["flag:sc_k8_feuer","!quest:main8=1"]}
L["n_tamo"]=L["n_tamo_s"]=["Tamo","Tamo"];L["n_elenya_s"]=list(L["n_elenya"])
N["tamo_s"]={"look":"tamo","rules":[],"show":["flag:nie"]};N["elenya_s"]={"look":"elenya","rules":[],"show":["flag:nie"]}
_l=[e for e in M["aqualis"]["ent"] if e[:2]==["npc","liora"]][0];M["aqualis"]["ent"].append(["npc","tamo",_l[2]+1,_l[3]])
dorf("fiete",(8,"Bin heute rausgefahren. Einfach so. Mir war kein bisschen schlecht. Bin gleich wieder umgekehrt, das war mir unheimlich.","Went out to sea today. Just because. Wasn't sick at all. Turned straight back, it gave me the creeps."))

# ================= Zwischenrufe unterwegs =================
def ruf(k,karte,wer,de,en,cond,area=None):
    S[k]={"map":karte,"bark":[wer,kx(de,en)],"if":list(cond)}
    if area: S[k]["area"]=list(area)
ruf("b_l1","forest","elira","Siehst du die Kerbe da? Dein Vater wollte uns den Rückweg markieren. Er hat denselben Baum siebenmal markiert.","See that notch? Your father wanted to mark our way back. He marked the same tree seven times.",["guest:elira","flag:sc_b_moor2"])
ruf("b_l2","adlerpass","elira","Ich mag Schnee. Er macht aus jedem Ort einen, an dem noch nichts passiert ist.","I like snow. It turns every place into one where nothing has happened yet.",["guest:elira"])
ruf("b_l3","frostpfad","eldrin","Ich bin diesen Weg zuletzt vor siebzehn Jahren gegangen. Er war kürzer. Oder ich.","I last walked this path seventeen years ago. It was shorter. Or I was.",["guest:eldrin"])
ruf("b_l4","aqualis","liora","Lauf unauffällig. Der Fischhändler kennt mich. Der Bäcker auch. Eigentlich alle.","Walk casually. The fishmonger knows me. So does the baker. Everyone does, actually.",["guest:liora","flag:sc_b_f2"])
ruf("b_l5","aschenlande","liora","Wenn wir hier sterben, will ich, dass du weißt: Das war deine Idee.","If we die here, I want you to know: this was your idea.",["guest:liora","quest:main4=0"])
ruf("b_l6","oase","liora","Schatten! Wasser! Und niemand, der mich sucht. Noch.","Shade! Water! And no one looking for me. Yet.",["guest:liora","quest:main5=0"])
ruf("b_l7","maskental","liora","Ist dir aufgefallen, dass du mich nie fragst, wo ich nachts hingehe?","Have you noticed that you never ask me where I go at night?",["guest:liora","flag:bild1","flag:bild2"])
ruf("b_l8","hainfurt","kael","Es riecht nach Broms Esse und nach nassem Hund. Zu Hause.","It smells of Brom's forge and wet dog. Home.",["quest:main=done","quest:main2=1"])
ruf("b_l9","hainfurt","kael","Drei Laternen brennen noch. Die am Brunnen flackert, wie immer.","Three lanterns are still burning. The one by the well flickers, as always.",["quest:main4=done","quest:main5=0"])
ruf("b_l10","adlerpass","kael","Hier haben sie mich getragen. Mitten durch den Schnee.","This is where they carried me. Right through the snow.",["flag:sc_k2_huette","quest:main2=done"])
ruf("b_l11","aerion","kael","Man sieht den Flüsterpfad von hier. Er ist so schmal wie ein Faden.","You can see the Whisper Path from here. It's as thin as a thread.",["quest:main6=0","flag:k6_aeris"])
ruf("b_l12","lichterhain","elira","Fünf Laternen. Ich habe für Aldric nie eine angezündet. Ich dachte, dann stimmt es.","Five lanterns. I never lit one for Aldric. I thought that would make it true.",["guest:elira"])
ruf("b_l13","schatten","kael","Selbst hier wächst Moos. Moosbart würde das gefallen.","Even here moss grows. Mossbeard would like that.",["quest:main8=1"])
ruf("b_l14","muehlbach","kael","Hallo, Kael. … Das Schaf hat mich angesehen, als wäre ich der Falsche.","Hello, Kael. … That sheep looked at me as if I were the wrong one.",["quest:main=done"])
ruf("b_l15","schilfufer","kael","Ich halte meinen Beutel fest. Aus Gewohnheit. Und ein bisschen aus Heimweh.","I'm holding on to my purse. Out of habit. And a little out of homesickness.",["quest:main5=done"])
ruf("b_l16","winterfels","kael","Die Flocken fallen. Ich könnte stundenlang zusehen, wie sie einfach fallen.","The flakes are falling. I could watch them for hours, just falling.",["quest:main2=done"])
