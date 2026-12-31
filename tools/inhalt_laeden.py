"""Läden von innen, begehbare Leitern mit Dachböden und berichtigte Texte. Läuft als letzter Schritt von inhalt_schlank.py."""
# --- Texte, die noch die alten Mengen nannten
L["taria1"]=["Ich sammle Muscheln. Am Ufer liegen 3 besonders schöne.","I collect shells. There are 3 especially pretty ones along the shore."]
L["nara1"]=["Mondblumen blühen nur, wo der Wald träumt. Bringst du mir 3?","Moonflowers only bloom where the forest dreams. Will you bring me 3?"]
L["talia1"]=["Zephars Sturm hat 3 goldene Federn verstreut. Hilfst du mir?","Zephar's storm scattered 3 golden feathers. Will you help me?"]
# --- Händler stehen in ihrem Laden hinter der Theke. Haus -> [Händler, x, y, Einrichtung, Platz des Zettels, Boden]
LADEN={"h_hain_0":["brom",11,4,[deco("esse",4,3,1,4),deco("loeschfass",7,3),deco("kohle",2,5),deco("amboss",6,6),deco("theke_schmied",11,5),deco("waffenstand",14,2),deco("ruestung",17,3),deco("schleifstein",16,7),deco("kiste",3,8)],(17,8),"stein"],
"h_hain_1":["greta",8,4,[deco("kessel",3,4,1,4),deco("kraeuter",8,1,2),deco("theke_kraut",8,5),deco("regal2",12,2),deco("stove",16,3,1,2),deco("tisch",15,6),deco("topf",3,8),deco("pflanze",18,8),deco("saecke",17,8) if 0 else deco("pflanze",2,6)],(12,8),""]}
SPUR={"h_hain_1":("tisch",(15,6),(16,3))}
for rid,(wer,x,y,ents,zettel,boden) in LADEN.items():
    for m_ in M.values(): m_["ent"]=[e for e in m_["ent"] if e[:2]!=["npc",wer]]
    m=M[rid];alt=[e for e in m["ent"] if e[0] in("npc","beast","clue") or e[1].startswith("teppich") and boden!="stein"]
    for e in alt:
        if e[0]=="clue": e[2],e[3]=zettel
        if e[1].startswith("teppich"): e[2],e[3]=9.5,7.4
    m["ent"]=[e for e in alt if e[1].startswith("teppich")]+ents+[["npc",wer,x,y]]+[e for e in alt if not e[1].startswith("teppich")]
    if boden: m["boden"]=boden
    N[wer].pop("walk",None)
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
L.update(look_esse=["Die Glut summt. Hier wird aus Eisen etwas Besseres.","The embers hum. This is where iron becomes something better."],look_kohle=["Kohle. Danach sind die Hände schwarz und das Gesicht auch.","Coal. Afterwards your hands are black, and so is your face."],look_waffenstand=["Alles frisch geschliffen. Die Preisschilder auch.","All freshly sharpened. The price tags, too."],look_ruestung=["Die Rüstung steht so gerade, dass man fast grüßen möchte.","The armour stands so straight you almost want to salute."],look_schleifstein=["Der Schleifstein dreht sich noch ein wenig.","The grindstone is still turning a little."],look_loeschfass=["Das Wasser zischt, wenn ein Funke hineinfällt.","The water hisses whenever a spark falls in."],look_kessel=["Es blubbert grün. Rühren auf eigene Gefahr.","It bubbles green. Stir at your own risk."])
L["look_leiter"]=["Eine Leiter nach oben.","A ladder leading up."];L["dach"]=["Dachboden","Attic"]
for i,rid in enumerate(sorted(DACH)):
    m=M[rid];alt=[e for e in m["ent"] if e[:2]==["deco","leiter"]];assert alt,rid;m["ent"]=[e for e in m["ent"] if e not in alt]
    breit={"regal":1.3,"regal2":1.3,"stove":1.2,"clue":.2,"bett":1,"bett2":1,"bett3":1,"waffenstand":1.6}
    frei=[x for x in(15,17,9,8,12,2,18,5,11,10,4,14,16) if all(e[3]>4 or abs(e[2]-x)>.75+breit.get(e[1] if e[0]=="deco" else e[0],.5) for e in m["ent"] if e[0]!="deco" or not e[1].startswith("teppich"))]
    assert frei,(rid,m["ent"]);x=frei[0];d="dach_"+rid;m["ent"].append(["leiter","leiter",x,2,"%s:%d:%d:s"%(d,5,5)])
    room(d,None,[],[["leiter","luke",5,4,"%s:%d:%d:s"%(rid,x,3)],deco("teppich2" if i%2 else "teppich",10.5,6,2),deco(["kiste","saecke","barrel"][i%3] if i%3<2 else "kiste",15,3),deco("kiste",16,3),deco(["regal","regal2","webstuhl"][i%3],[12,11,12][i%3],2),deco("saecke",3 if i%2 else 17,8),deco(["bett3","topf","stuhl"][i%3],17,6),
      ["clue",d+"_t",9 if i%2 else 13,5,"note_p","!flag:nie",["t_"+d],["coins:%d"%(12+i%4*4)]]],{},**{**{k:m[k] for k in("theme","pal","home","music","dark","amb")},"area":"dach","dach":True})
    L["t_"+d]=list(DACH[rid]);M[d]["start"]=[5,5];M[d].pop("cell",None)
    for k in("pal","home"): M[d].setdefault(k,m.get(k))
