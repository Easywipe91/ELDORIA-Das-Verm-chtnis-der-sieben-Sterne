"""Läden von innen, begehbare Leitern mit Dachböden und berichtigte Texte. Läuft als letzter Schritt von inhalt_schlank.py."""
# --- Texte, die noch die alten Mengen nannten
L["taria1"]=["Ich sammle Muscheln. Am Ufer liegen 3 besonders schöne.","I collect shells. There are 3 especially pretty ones along the shore."]
L["nara1"]=["Mondblumen blühen nur, wo der Wald träumt. Bringst du mir 3?","Moonflowers only bloom where the forest dreams. Will you bring me 3?"]
L["talia1"]=["Zephars Sturm hat 3 goldene Federn verstreut. Hilfst du mir?","Zephar's storm scattered 3 golden feathers. Will you help me?"]
L["tip_neryx"]=["Beim Auftauchen schützt sie das Wasser. Triff sie mit Eis, wenn sie das Maul öffnet oder erschöpft ist. Später braucht es zwei Treffer.","Water shields her as she surfaces. Hit her with ice when she opens her mouth or is exhausted. Later it takes two hits."]
L["boots_leer"]=["Die Stiefel verlieren ihre Kraft. Schnell ans Ufer!","The boots are losing their power. Quick, to the shore!"]
L["id_tide_boots"]=["Du kannst über Wasser gehen. Das zehrt an deiner Magie.","You can walk on water. It drains your magic."]
L["tip_block"]=["Tipp: Schild erst im letzten Moment heben, das betäubt den Angreifer!","Tip: raise your shield at the last moment to stun the attacker!"]
L["tip_zorn"]=["Letztes Aufbäumen: Ausweichen!","A final fury: dodge!"]
L["tip_morvath"]=["Fang seinen schweren Hieb mit dem Schild ab. Später zählt nur der perfekte Block: Schild erst im letzten Moment heben.","Catch his heavy blow with your shield. Later only a perfect block will do: raise it at the last moment."]
L["tip_zephar"]=["Frisch gelandet steht er unter Strom. Warte, bis die Blitze verlöschen, dann schlag zu.","Freshly landed, he crackles with lightning. Wait until it fades, then strike."]
L["tip_veyra"]=["Nur in Schattengestalt dringst du durch den Schleier. Leuchtet er rosa, ist er zu dicht.","Only in shadow form can you pass the veil. While it glows pink it is too dense."]
for k_,de_,en_ in(("sword","Deine erste Klinge. Leicht und ehrlich.","Your first blade. Light and honest."),("iron_sword","Wucht: Jeder dritte Treffer betäubt.","Impact: every third hit stuns."),("star_sword","Funken springen auf Gegner in der Nähe über, auf nasse noch weiter.","Sparks leap to nearby foes, and even further to wet ones."),("sun_blade","Setzt Gegner in Brand. Aufgeladen schießt sie einen Lichtbogen. Stark gegen Schatten.","Sets foes ablaze. Charged, it fires an arc of light. Strong against shadows."),("star_blade","Jeder Treffer gibt Magie zurück. Besiegte Gegner heilen dich manchmal.","Every hit restores magic. Defeated foes sometimes heal you.")): L["id_"+k_]=[de_,en_]
L.update(protokoll=["Spielprotokoll zeigen","Show play log"],rec_titel=["Was bisher geschah:","The story so far:"],rec_jetzt=["Dein nächster Schritt:","Your next step:"],rec_vor=["Ein Stern fiel auf Hainfurt, und Morvath nahm Mira mit.","A star fell on Hainfurt, and Morvath took Mira away."])
# --- Begegnungen unterwegs
EN["goldslime"]={"hp":6,"speed":108,"damage":0,"ai":"gold","sight":120,"drop":"coin","chance":0,"like":"iceslime","sheet":["goldslime",3,5,6,11]}
EN["duellant"]={"hp":20,"speed":56,"damage":1,"ai":"sword","sight":500,"drop":"coin","chance":0,"human":True,"look":"kira"}
for k_,l_,de_,en_ in(("jaro","jaro","Jaro","Jaro"),("pim","pim","Pim","Pim"),("wilma","wilma","Wilma","Wilma"),("kira","kira","Kira","Kira")): N["weg_"+k_]={"look":l_,"rules":[],"show":["flag:nie"]};L["n_weg_"+k_]=[de_,en_]
L.update(weg_hilfe=["„Hilfe! Diebe!“","'Help! Thieves!'"],weg_dank=["Der Händler winkt dir zu.","The merchant waves at you."],weg_ruft=["„Mamaaa!“","'Mamaaa!'"],weg_stern=["Eine Sternschnuppe!","A shooting star!"],weg_aus=["Der Stern ist erloschen.","The star has gone out."],weg_gold=["Ein Goldschleim! Schnapp ihn dir!","A golden slime! Catch it!"],weg_fort=["Der Goldschleim ist entwischt.","The golden slime got away."],weg_los=["Duell!","Duel!"],
weg_jaro1=["Hinter dir! Nein, hinter mir! Überall!","Behind you! No, behind me! Everywhere!"],weg_jaro2=["Weg sind sie! Meine Knie zittern noch, aber die Ware ist heil.","They're gone! My knees are still shaking, but the goods are safe."],weg_jaro3=["Hier, das hätten sonst die da bekommen. Bei dir ist es besser aufgehoben.","Here, those thugs would have had it otherwise. It's in better hands with you."],weg_jaro4=["Falls du meinen Esel siehst: Er war schneller weg als ich.","If you see my donkey: he was gone faster than I was."],
weg_pim1=["Ich hab einen Käfer verfolgt, und dann war Mama weg. Bringst du mich hin?","I was following a beetle, and then Mama was gone. Will you take me to her?"],weg_pim_n=["Sie war im Norden, glaube ich.","She was to the north, I think."],weg_pim_s=["Sie war im Süden, glaube ich.","She was to the south, I think."],weg_pim_o=["Sie war im Osten, glaube ich.","She was to the east, I think."],weg_pim_w=["Sie war im Westen, glaube ich.","She was to the west, I think."],
weg_pim2=["Mama! Der Käfer war sooo groß! Und er da hat ein Schwert!","Mama! The beetle was sooo big! And he has a sword!"],weg_wilma1=["Pim? Pim! Hast du einen Jungen mit gelbem Halstuch gesehen?","Pim? Pim! Have you seen a boy with a yellow scarf?"],weg_wilma2=["Pim! Ich habe überall gesucht. Danke, dass du auf ihn aufgepasst hast.","Pim! I looked everywhere. Thank you for watching over him."],weg_wilma3=["Ab jetzt wird an der Hand gegangen. Auch bei Käfern.","From now on we hold hands. Even around beetles."],
weg_kira1=["Du trägst dein Schwert, als könntest du damit umgehen. Beweis es! Bis einer nicht mehr mag.","You carry that sword like you know how to use it. Prove it! Until one of us has had enough."],weg_kira2=["So angeschlagen? Nein. Iss was, dann kämpfen wir.","In that state? No. Eat something, then we'll fight."],weg_kira3=["Autsch. Gut, sehr gut! Das Preisgeld gehört dir. Beim nächsten Mal gewinne ich.","Ouch. Good, very good! The prize money is yours. Next time I'll win."],weg_kira4=["Genug! Ich will dich besiegen, nicht begraben. Heb den Schild später, dann erwischst du mich.","Enough! I want to beat you, not bury you. Raise your shield later, then you'll catch me."],weg_kira5=["Ich übe jetzt. An einem Baum. Der schlägt nicht zurück.","I'm training now. On a tree. It doesn't hit back."],weg_kira6=["Wir sehen uns unterwegs, Schwertträger.","See you on the road, swordbearer."])
# --- Sternenturm: Räume je Baustil, Tor in Hainfurt
VORL={};[VORL.setdefault(m_["pal"],k_) for k_,m_ in M.items() if "doors" in m_ and m_.get("pal") and not m_.get("home") and k_.endswith("_entry")]
NASS={"forest":"~","chrono":"~","water":"~","forge":"l","storm":"g","pyramid":"#","soul":"#","fort":"#"}
for p_,c_ in NASS.items():
    bl=lambda *q:[(x,y) for x0,y0,x1,y1 in q for y in range(y0,y1+1) for x in range(x0,x1+1)]
    for i_,(w_,s_) in enumerate((([(4,3),(15,3),(4,7),(15,7)],[]),([(3,3),(7,7),(12,7),(16,3)],bl((15,5,16,6)) if c_!="#" else [(16,7),(3,6)]),([(7,3),(12,3)],bl((2,4,3,6),(16,4,17,6)) if c_!="#" else [(4,5),(15,5),(7,8),(12,8)]))):
        r_="turm_%s%d"%(p_,i_+1);room(r_,None,w_+(s_ if c_=="#" else []),[],{},tiles=[(c_,s_)] if c_!="#" else (),**{**{k:v for k,v in M[VORL[p_]].items() if k in("theme","pal","music","spike","dark","beam","torch","heat","amb")},"area":"r_turm"})
        M[r_]["start"]=[10,8];[M[r_].pop(q_,None) for q_ in list(M[r_]) if q_ not in("theme","pal","music","spike","dark","beam","torch","heat","amb","area","tiles","doors","ent","start")]
M["hainfurt"]["ent"].append(["clue","turm_tor",20,4,"sterntor","quest:main8=done",[]])
SG=dict(kraft=("Segen der Kraft","Blessing of Might","20 % mehr Schaden","20% more damage"),tempo=("Segen der Eile","Blessing of Haste","8 % schneller laufen","Move 8% faster"),zorn=("Segen des Zorns","Blessing of Wrath","Hiebe laden 35 % schneller auf","Charge strikes 35% faster"),schild=("Segen des Schilds","Blessing of the Shield","Mehr Zeit für den perfekten Block","More time for a perfect block"),
magie=("Segen der Quelle","Blessing of the Spring","Magie füllt sich im Kampf","Magic refills during fights"),blut=("Segen des Herzens","Blessing of the Heart","Besiegte Gegner heilen dich manchmal","Defeated foes sometimes heal you"),muenz=("Segen des Goldes","Blessing of Gold","Doppelt so viele Münzen","Twice as many coins"),dorn=("Segen der Dornen","Blessing of Thorns","Wer dich trifft, wird zurückgestoßen","Whoever hits you is struck back"),
frost=("Segen des Winters","Blessing of Winter","Hiebe frieren Gegner manchmal ein","Strikes sometimes freeze foes"),funken=("Segen des Sturms","Blessing of the Storm","Hiebe schlagen Funken auf Nachbarn","Strikes send sparks to nearby foes"),panzer=("Segen der Sterne","Blessing of the Stars","15 % weniger Schaden","Take 15% less damage"),trank=("Sternentau","Star Dew","Heilt dich sofort ganz","Heals you fully at once"))
for k_,q_ in SG.items(): L["sg_"+k_]=[q_[0],q_[1]];L["sd_"+k_]=[q_[2],q_[3]]
L.update(r_turm=["Sternenturm","Tower of Stars"],turm_etage=["Stockwerk","Floor"],turm_waehle=["Wähle einen Segen","Choose a blessing"],turm_tor1=["Der Sternenturm. Jedes Stockwerk ist anders, und keiner weiß, wo er endet.","The Tower of Stars. Every floor is different, and nobody knows where it ends."],turm_start=["Turm betreten","Enter the tower"],turm_weiter=["Weiterkämpfen","Keep fighting"],turm_gehen=["Turm verlassen","Leave the tower"],
turm_regel=["Alle 3 Stockwerke ein Segen, alle 5 ein Wächter, alle 10 ein Boss. Wer fällt, verliert nur den Lauf.","A blessing every 3 floors, a guardian every 5, a boss every 10. If you fall, you only lose the run."],turm_aussteigen=["Der Lauf endet hier. Münzen und Funde bleiben dir.","The run ends here. You keep your coins and finds."],
turm_nie=["Noch niemand aus Hainfurt war oben.","Nobody from Hainfurt has climbed it yet."],turm_best=["Dein Bestwert","Your best"],turm_ende=["Sanftes Licht setzt dich vor dem Tor ab.","Gentle light sets you down in front of the gate."],turm_geschafft=["Stockwerke:","Floors:"],turm_zeit=["Zeit:","Time:"],turm_gegner=["Gegner:","Foes:"],turm_rekord=["Neuer Rekord!","New record!"],
rg_wind=["Sturmwind","Gale"],rg_dornen=["Der Boden lebt","Living floor"],rg_eile=["Schnell! Doppelte Münzen:","Hurry! Double coins:"],rg_gier=["Mehr Gegner, doppelte Münzen","More foes, double coins"],rg_meute=["Ein Elitegegner führt sie an","An elite leads them"],turm_da=["Im Norden von Hainfurt leuchtet ein Tor aus Sternenlicht.","A gate of starlight glows in the north of Hainfurt."])
# --- Händler stehen in ihrem Laden hinter der Theke. Haus -> [Händler, x, y, Einrichtung, Platz des Zettels, Boden]
LADEN={"h_hain_0":["brom",11,4,[deco("esse",4,3,1,4),deco("loeschfass",7,3),deco("kohle",2,5),deco("amboss",6,6),deco("theke_schmied",11,5),deco("waffenstand",14,2),deco("ruestung",17,3),deco("schleifstein",16,7),deco("kiste",3,8)],(17,8),"stein"],
"h_hain_1":["greta",8,4,[deco("kessel",3,4,1,4),deco("kraeuter",8,1,2),deco("theke_kraut",8,5),deco("regal2",12,2),deco("stove",16,3,1,2),deco("tisch",15,6),deco("topf",3,8),deco("pflanze",18,8),deco("pflanze",2,6)],(15,8),""],
"h_hain_2":["torben",8,4,[deco("theke_laden",8,5),deco("regal2",4,2),deco("regal2",7,2),deco("regal2",10,2),deco("auslage",3,7),deco("saecke",18,3),deco("stuhl",13,6),deco("kiste",17,8),deco("kiste",18,8),deco("barrel",18,7),deco("leiter",0,0)],(12,8),""],
"h_wint_4":["borin",11,4,[deco("esse",4,3,1,4),deco("loeschfass",7,3),deco("kohle",2,5),deco("amboss",5,6),deco("theke_schmied",11,5),deco("waffenstand",14,2),deco("ruestung",17,3),deco("ruestung",18,6),deco("schleifstein",3,8),deco("leiter",0,0)],(15,8),"stein"],
"h_glut_13":["varek",10,4,[deco("esse",3,3,1,4),deco("esse",17,3,1,4),deco("loeschfass",6,3),deco("theke_schmied",10,5),deco("waffenstand",9,2),deco("amboss",4,6),deco("amboss",16,6),deco("kohle",2,8),deco("schleifstein",17,8),deco("leiter",0,0)],(6,8),"stein"],
"h_oase_17":["samira",9,4,[deco("theke_gewuerz",9,5),deco("regal2",6,2),deco("regal2",12,2),deco("kraeuter",3,1,2),deco("gewuerzsack",3,4),deco("gewuerzsack",3,8),deco("auslage",16,7),deco("topf",18,3),deco("pflanze",14,4),deco("leiter",0,0)],(6,7),""],
"h_aeri_22":["cirrus",9,4,[deco("sternesse",3,3,1,4),deco("theke_stern",9,5),deco("regal",8,2),deco("fernrohr",16,4),deco("amboss",4,6),deco("loeschfass",6,3),deco("kristalle",17,8),deco("kohle",3,8),deco("leiter",0,0)],(14,7),"stein"],
"h_mond_28":["orwin",8,4,[deco("kessel2",3,4,1,4),deco("kraeuter",8,1,2),deco("theke_magie",8,5),deco("regal2",12,2),deco("regal",15,2),deco("kristalle",18,3),deco("kristalle",3,8),deco("candle",12,5),deco("tisch",16,6)],(14,8),""],
"h_silb_32":["kett",9,4,[deco("theke_hafen",9,5),deco("waffenstand",7,2),deco("regal2",11,2),deco("netz",3,3),deco("anker",18,4),deco("schatzkiste",13,3),deco("barrel",2,7),deco("barrel",3,8),deco("kiste",16,8),deco("kiste",17,8),deco("kiste",17,7),deco("leiter",0,0)],(6,8),""]}
AUSSEN={v[0]:next(k for k,q in M.items() if rid in[x[0] for x in q.get("inside",{}).values()]) for rid,v in LADEN.items()}
for rid,(wer,x,y,ents,zettel,boden) in LADEN.items():
    for m_ in M.values(): m_["ent"]=[e for e in m_["ent"] if e[:2]!=["npc",wer]]
    m=M[rid];alt=[e for e in m["ent"] if e[0] in("npc","beast","clue") or e[1].startswith("teppich") and boden!="stein"]
    for e in alt:
        if e[0]=="clue": e[2],e[3]=zettel
        if e[1].startswith("teppich"): e[2],e[3]=9.5,7.4
    m["ent"]=[e for e in alt if e[1].startswith("teppich")]+ents+[["npc",wer,x,y]]+[e for e in alt if not e[1].startswith("teppich")]
    if boden: m["boden"]=boden
    N[wer].pop("walk",None)
# Ziele führen jetzt in den Laden
for v in ST.values():
    for x in v:
        w=str(x.get("do","")).split(":")
        if w[0]=="talk" and w[1] in AUSSEN and x["map"]==AUSSEN[w[1]]: x["map"]=next(r for r,l in LADEN.items() if l[0]==w[1])
dump("steps",ST);dump("enemies",EN)
# --- Nachtruhe: Wer ein Zuhause hat, ist nachts dort. Aus Hainfurt sitzen abends alle bei Greta, die Kinder aus Winterfels bei Hilda.
HEIM={"fynn":("h_hain_1",4,7),"oskar":("h_hain_1",18,5),"lina":("h_hain_1",13,7),"nils":("h_wint_3",14,6),"sella":("h_wint_3",13,4),"hilda":("h_wint_3",7,4),"edda":("h_wint_6",11,7),"timo":("h_wint_7",11,7),
"taria":("h_aqua_8",12,6),"nym":("h_aqua_10",10,4),"orlan":("h_aqua_11",12,6),"asha":("h_glut_12",12,6),"pyra":("h_glut_15",11,7),"jafar":("h_oase_18",12,7),"malik":("h_oase_18",7,7),"zahra":("h_oase_20",12,7),
"talia":("h_aeri_24",12,6),"boreas":("h_aeri_25",12,6),"vey":("h_mond_27",12,6),"nara":("h_mond_29",12,7),"elun":("h_mond_30",12,6),"enna":("h_silb_34",12,7),"maren":("h_silb_35",12,7),"yago":("h_silb_36",12,6)}
for k_,(rid,x,y) in HEIM.items():
    assert any(e[:2]==["npc",k_] for m_ in M.values() for e in m_["ent"]) and N[k_],k_
    assert M[rid]["tiles"][y][x]=="." and not any(e[0]!="beast" and not(e[0]=="deco" and e[4]==2) and abs(e[2]-x)<1 and e[3]==y for e in M[rid]["ent"]),(k_,rid,[e[:4] for e in M[rid]["ent"]])
    N[k_]["heim"]=[rid,x,y]
# --- Leitern: stehen an der Rückwand und führen auf einen kleinen Dachboden
DACH={"huette":("Schneeschuhe für Riesen. Oder ein sehr ehrgeiziger Mensch.","Snowshoes for giants. Or one very ambitious person."),
"h_hain_2":("Torbens Reserve: elf Kisten „Notfall-Käse“.","Torben's reserve: eleven crates of 'emergency cheese'."),
"h_wint_4":("Borins erste Schwerter. Eines ist ein Löffel.","Borin's first swords. One of them is a spoon."),
"h_aqua_9":("Alte Notenblätter. Die Mäuse haben die hohen Töne gefressen.","Old sheet music. The mice ate the high notes."),
"h_aqua_10":("Hier wohnen die Krabben, die nicht zurückgenommen wurden.","This is where the crabs live that couldn't be returned."),
"h_aqua_11":("Orlans Trophäen: ein Stiefel, ein Stiefel, ein Hut.","Orlan's trophies: a boot, a boot, a hat."),
"h_glut_13":("Ein Kinderbett aus Schmiedeeisen. „Ignar“ steht am Kopfende.","A child's bed of wrought iron. The headboard reads 'Ignar'."),
"h_oase_17":("Der Pfeffervorrat. Du niest siebenmal.","The pepper supply. You sneeze seven times."),
"h_oase_21":("Kenos Startlinie. Mit Kreide gezogen, direkt vor dem Fenster.","Keno's starting line. Drawn in chalk, right in front of the window."),
"h_aeri_22":("Wolken in Einmachgläsern, nach Jahrgang sortiert.","Clouds in jam jars, sorted by vintage."),
"h_mond_31":("Eine dritte Tasse. Sie ist winzig und noch in Papier gewickelt.","A third cup. It is tiny and still wrapped in paper."),
"h_silb_32":("Das wahre Lager. Hier steht alles, was Kett „nie gesehen“ hat.","The real store. Here is everything Kett has 'never seen'."),
"h_silb_35":("Marens Geheimzutat steht hier fässerweise. Es ist Salz.","Maren's secret ingredient is kept here by the barrel. It's salt.")}
L.update(look_sternesse=["Blaues Feuer. Es ist kalt, bis man hineinfasst.","Blue fire. It is cold until you touch it."],look_auslage=["Alles frisch. Die Äpfel sind sogar poliert.","All fresh. The apples are even polished."],look_gewuerzsack=["Orange, Gelb, Rot. Die Nase kribbelt schon.","Orange, yellow, red. Your nose is already tingling."],look_kristalle=["Die Kristalle summen leise, jeder einen anderen Ton.","The crystals hum softly, each on its own note."],look_anker=["Der Anker ist schwerer, als er aussieht. Und er sieht schwer aus.","The anchor is heavier than it looks. And it looks heavy."],look_schatzkiste=["Auf einem Zettel steht: „Nur Ansichtsstück.“","A note says: 'Display item only.'"],look_esse=["Die Glut summt. Hier wird aus Eisen etwas Besseres.","The embers hum. This is where iron becomes something better."],look_kohle=["Kohle. Danach sind die Hände schwarz und das Gesicht auch.","Coal. Afterwards your hands are black, and so is your face."],look_waffenstand=["Alles frisch geschliffen. Die Preisschilder auch.","All freshly sharpened. The price tags, too."],look_ruestung=["Die Rüstung steht so gerade, dass man fast grüßen möchte.","The armour stands so straight you almost want to salute."],look_schleifstein=["Der Schleifstein dreht sich noch ein wenig.","The grindstone is still turning a little."],look_loeschfass=["Das Wasser zischt, wenn ein Funke hineinfällt.","The water hisses whenever a spark falls in."],look_kessel=["Es blubbert grün. Rühren auf eigene Gefahr.","It bubbles green. Stir at your own risk."])
L["look_leiter"]=["Eine Leiter nach oben.","A ladder leading up."];L["dach"]=["Dachboden","Attic"]
for i,rid in enumerate(sorted(DACH)):
    m=M[rid];alt=[e for e in m["ent"] if e[:2]==["deco","leiter"]];assert alt,rid;m["ent"]=[e for e in m["ent"] if e not in alt]
    breit={"regal":1.3,"regal2":1.3,"stove":1.2,"clue":.2,"bett":1,"bett2":1,"bett3":1,"waffenstand":1.6,"esse":1.9,"sternesse":1.9,"kessel2":1.2,"netz":1.2,"fernrohr":1.5,"kristalle":1.1,"anker":1,"kraeuter":1.9}
    frei=[x for x in(15,17,9,8,12,2,18,5,11,10,4,14,16) if all(e[3]>4 or abs(e[2]-x)>.75+breit.get(e[1] if e[0]=="deco" else e[0],.5) for e in m["ent"] if e[0]!="deco" or not e[1].startswith("teppich"))]
    assert frei,(rid,m["ent"]);x=frei[0];d="dach_"+rid;m["ent"].append(["leiter","leiter",x,2,"%s:%d:%d:s"%(d,5,5)])
    room(d,None,[],[["leiter","luke",5,4,"%s:%d:%d:s"%(rid,x,3)],deco("teppich2" if i%2 else "teppich",10.5,6,2),deco(["kiste","saecke","barrel"][i%3] if i%3<2 else "kiste",15,3),deco("kiste",16,3),deco(["regal","regal2","webstuhl"][i%3],[12,11,12][i%3],2),deco("saecke",3 if i%2 else 17,8),deco(["bett3","topf","stuhl"][i%3],17,6),
      ["clue",d+"_t",9 if i%2 else 13,5,"note_p","!flag:nie",["t_"+d],["coins:%d"%(12+i%4*4)]]],{},**{**{k:m[k] for k in("theme","pal","home","music","dark","amb")},"area":"dach","dach":True})
    L["t_"+d]=list(DACH[rid]);M[d]["start"]=[5,5];M[d].pop("cell",None)
    for k in("pal","home"): M[d].setdefault(k,m.get(k))
exec(open("tools/inhalt_tempel.py").read());exec(open("tools/inhalt_neben.py").read());dump("lagen",LAGEN)
exec(open("tools/inhalt_liebe.py").read(),{**globals(),"S":SC})
exec(open("tools/inhalt_funde.py").read(),dict(globals()))
exec(open("tools/inhalt_wandel.py").read(),{**globals(),"S":SC})
exec(open("tools/inhalt_update.py").read())
