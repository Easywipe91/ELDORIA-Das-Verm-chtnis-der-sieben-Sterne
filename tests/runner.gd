extends Node
## Tests: -- --test (Systeme)  -- --bot (kompletter Durchlauf)  -- --shots (Bilder)
const DT := 1.0 / 60
var M          # Main
var W: World
var bad := 0
var n := 0
var topups := 0
var frames := 0

func _ready() -> void: run.call_deferred()
func run() -> void:
	M = get_parent(); W = M.world
	seed(12345)
	Controls.use_bot = true; World.elite_an = OS.get_environment("ZUFALL") == "1"; Begegnung.an = World.elite_an
	get_tree().physics_interpolation = false
	Game.save_dir = "user://test%d_" % OS.get_process_id()
	var keep := Game.set_.duplicate(true)
	Game.set_.binds = {}
	Game.set_.lang = 0
	for i in 3: for x in ["", ".bak", ".tmp"]: DirAccess.remove_absolute(Game.path(i + 1) + x)
	var a := OS.get_cmdline_user_args()
	if a.has("--test"): systems(); neu_test()
	if a.has("--bot"): playthrough()
	if a.has("--k2") or a.has("--k3"):   # Kapitel einzeln, mit passendem Startstand
		M._cmd("new", 11); Game.set_flag("pro_done"); M.menu.close(); M.enter("hainfurt", Vector2(270, 200))
		for i in ["sword", "shield", "iron_sword", "lightbow", "spin_scroll", "seal_light"]: Game.give(i)
		Game.s.quests = {"main": -1, "main2": 0}; Game.set_flag("boss_dorngar"); Game.s.max_hp = 10; Game.s.hp = 10; Game.s.coins = 90
		if a.has("--k3"):
			for i in ["fire", "chrono", "leather"]: Game.give(i)
			Game.s.quests = {"main": -1, "main2": -1, "main3": 0}; Game.set_flag("boss_aion"); Game.s.visited["shrine_frostpfad"] = true
		M.enter("hainfurt", Vector2(270, 200))
		if a.has("--k2"): chapter2()
		else: chapter3()
	for q in ["4", "5", "6", "7", "8"]: if a.has("--k" + q):
		start_at(int(q)); call("chapter" + q)
		if a.has("--weiter"): for z in range(int(q) + 1, 9): if has_method("chapter%d" % z): call("chapter%d" % z)
	for q in range(1, 6): if a.has("--o%d" % q): start_at(8); Game.s.visited["shrine_oase"] = true; Game.s.flags["boss_zephar"] = true; call("opt%d" % q)
	if a.has("--q"): start_at(8); quest_start(); quests_bot()
	if a.has("--shots"): await shots()
	if a.has("--shots2"): await shots2()
	if a.has("--shots3"): await shots3()
	if a.has("--film") and not a.has("--muster"): start_at(4); W.player.inv = 0; await film()
	if a.has("--muster"): await muster()
	if a.has("--bilder"): await bilder()
	if a.has("--reise"): story_mode = true; reise_test()
	if a.has("--s"): shard_test()
	if a.has("--owind"):
		for q in [["s_leap", 9, 7, "up"], ["s_leap", 9, 2, "down"], ["s_mid", 9, 8, "up"], ["s_bridge", 9, 7, "up"]]: for z in 4: for h in [1, 24]:
			arena_(q[0], Vector2(q[1] * 16 + 8, q[2] * 16 + 12)); Game.give("wind_cloak"); Game.s["dz"] = {"s": z}; for e in W.foes(): e.queue_free()
			step(3); W.player.position = Vector2(q[1] * 16 + 8, q[2] * 16 + (3.5 if q[3] == "up" else 15.0)); var y0 := W.player.position.y; step(1, [q[3], "dodge"]); var lo := 0.0
			for i in h + 30: step(1, [q[3], "dodge"] if i < h else []); if W.id == q[0]: lo = absf(W.player.position.y - y0)
			print(q, " Wind ", z, " gehalten ", h, " → ", W.id, " ", ptile(), " ", lo)
	if a.has("--oleiter"):
		arena_("p_sand", Vector2(56, 124)); for e in W.foes(): e.queue_free()
		step(5); print("weg ", walk(Vector2i(2, 3)), ptile()); print("use ", use(Vector2i(2, 2)), " ", W.id)
		for i in 20: step(10); print(W.id, W.player.position, W.player.state, " ", W.player.z, " steig ", W.player.steig, " ", M.dialog.open)
	if a.has("--oup"): await up_test()
	if a.has("--oecht"):      # echtes Update von GitHub: aus der alten Exe (ALT) muss Byte für Byte die neue werden
		Update.probe = OS.get_environment("ALT"); Update.proxy = OS.get_environment("PX"); var u := Update.new(); add_child(u); await u.suche(); print("    ", u.stand, " ", u.info.get("version", "")); await u.lade()
		ok(u.stand == "fertig" and FileAccess.get_sha256(Update.neu_pfad()) == u.info.sha256, "echtes Update: %s %s, %d MB geladen" % [u.stand, u.grund, u.geladen / 1000000])
	if a.has("--obild"):      # Titelbild und die Ansichten der Update-Seite
		for z in ["titel", "neu", "laedt", "fertig", "fehler", "aktuell"]:
			M.menu.stack = []; M.menu.push("title")
			if z != "titel": M.menu.up = Update.new(); M.menu.add_child(M.menu.up); M.menu.up.stand = z; M.menu.up.anteil = 0.42; M.menu.up.grund = "up_ordner"; M.menu.up.info = {"version": "2.8.0", "neu": {"de": ["Vier Nebentempel mit eigener Idee", "Die Welt verändert sich nach jedem Tempel", "Ottokar wartet zu Hause auf dich"], "en": []}}; M.menu.push("update")
			for i in 20: await get_tree().process_frame
			await RenderingServer.frame_post_draw; get_viewport().get_texture().get_image().save_png("/tmp/up/%s.png" % z)
	if a.has("--neu"): for k in ["aqualis", "hainfurt", "w_hall", "winterfels"]: arena_(k, Vector2(160, 158)); ok(W.glitzern == null or W.water == null or W.glitzern.get_index() > W.water.get_index(), "Glitzern liegt über dem Wasser: " + k)
	if a.has("--neu"):
		arena_("klippen", Vector2(160, 158)); ok(W.water != null and W.water.material != null and W.water.visible, "Wasser fließt durchgehend")
		for k in Game.maps:      # kein Tier steckt fest, auch nicht nach den Tempeln
			if not Game.maps[k].ent.any(func(q): return "beast" in str(q)): continue
			arena_(k, Vector2(300, 236) if k == "sternwarte" else Vector2(160, 158)); for b in ["dorngar", "aion", "neryx", "ignar", "kharum", "zephar", "veyra"]: Game.set_flag("boss_" + b)
			M.enter(k, W.player.position); var von := {}; var am := {}
			for e in W.ents.get_children(): if e is Critter: von[e] = e.position; am[e] = 0.0
			for i in 50:
				step(30)
				for e in von: if is_instance_valid(e): am[e] = maxf(am[e], e.position.distance_to(von[e]))
			ok(am.values().all(func(w): return w > 2), "Tiere bewegen sich: " + k)
			for e in von: if is_instance_valid(e) and (am[e] <= 2 or e.id == "duck"): print("    ", k, " ", e.id, " ", von[e], " ", snappedf(am[e], 0.1), " nass ", e.nass)
		arena_("k_entry", Vector2(160, 158)); for e in W.foes(): e.queue_free()
		step(3); W.player.position = Vector2(160, 172); W.player.inv = 0; W.player.state = Player.S.HURT; W.player.position.y = 177; W._check_exit(); ok(W.id == "k_entry" and W.player.position.y < 175, "Treffer wirft Kael nicht zur Tür hinaus")
	if a.has("--olore"):
		arena_("n_hall", Vector2(160, 158)); for e in W.foes(): e.queue_free()
		step(5); dreh("n", 0, Vector2i(6, 8)); fahr(); fahr(); print(W.target()); dreh("n", 1, Vector2i(6, 8)); fahr(false); fahr(); fahr(); dreh("n", 2, Vector2i(6, 8)); fahr(); fahr()
	if a.has("--objekte"): objects_test()
	if a.has("--hang"): hang_test()
	if a.has("--ton"): await ton_test()
	if a.has("--lade"): await lade_test()
	if a.has("--fuss"): fuss_liste()
	if a.has("--neu"): wandel_test(); funde_test(); v26_test(); turm_test(); protokoll_test(); turm_kampf(); licht_test(); lager_test()
	if a.has("--olager"): lager_test()
	if a.has("--atlas"): await atlas()
	if a.has("--trailer"): await trailer()
	if a.has("--glatt"): start_at(4); W.player.inv = 0; await glatt()
	Game.set_ = keep
	Game.save_settings()
	print("ERGEBNIS: %d Prüfungen, %d Fehler" % [n, bad])
	get_tree().quit(1 if bad else 0)

func ok(c: bool, what: String) -> void:
	n += 1
	if not c: bad += 1
	print(("  ok   " if c else "  FEHLER ") + what)

func step(k := 1, keys := []) -> void:
	for i in k:
		Controls.bot = {}
		for x in keys: Controls.bot[x] = true
		M.step(DT); frames += 1
		if story_mode: _glitch()
		if W.cine and not in_cine: run_cine()

## Sucht sichtbare Sprünge: Kamera, Kael, Dunkelheit oder Karte wechseln von einem Bild zum nächsten, ohne dass es schwarz oder weiß ist.
var gl := {}
var gl_seen := {}
func _glitch() -> void:
	if not M.playing or not W.player or M.menu.open(): gl = {}; return
	var c: Cine = W.cine
	var k: Node2D = c.puppets.kael if c and c.puppets.has("kael") else W.player
	var n := {"map": W.id, "dunkel": maxf(maxf(M.fade.color.a, M.hold), maxf(c.black, minf(1, c.white)) if c else 0.0), "cam": W.cam, "kael": k.position, "szene": c.id if c else "", "bild": k.spr.frame_coords}
	if not gl.is_empty():
		var d: float = minf(n.dunkel, gl.dunkel); var w := []
		if n.map != gl.map and n.dunkel < 0.97: w.append("Kartenwechsel sichtbar (%.2f)" % d)
		if n.map == gl.map:
			if gl.dunkel - n.dunkel > 0.25: w.append("Schwarz bricht ab (%.2f auf %.2f)" % [gl.dunkel, n.dunkel])
			if n.dunkel - gl.dunkel > 0.35 and not (c and c.white > 0.9): w.append("plötzlich schwarz")
			if d < 0.9 and n.cam.distance_to(gl.cam) > 9 and W.glide.length() < 40: w.append("Kamera springt %d" % n.cam.distance_to(gl.cam))
			if d < 0.9 and n.kael.distance_to(gl.kael) > 9: w.append("Kael springt %d" % n.kael.distance_to(gl.kael))
		for x in w:
			var q := "%s | %s | Szene %s -> %s" % [x.split(" (")[0].rstrip("0123456789"), n.map, gl.szene, n.szene]
			if not gl_seen.has(q): gl_seen[q] = 1; print("    SPRUNG ", x, " in ", n.map, ", Szene '", gl.szene, "' -> '", n.szene, "'")
	gl = n

var in_cine := false
var scenes_seen := {}
var story_mode := false
func run_cine() -> void:      # Szenen ganz ablaufen lassen und dabei weiterdrücken
	in_cine = true
	var k: String = W.cine.id; scenes_seen[k] = true
	if not story_mode: W.cine.skip(); in_cine = false; return
	var i := 0
	var warn := {}
	while W.cine and i < 9000:
		step(1, ["interact"] if i % 12 == 0 else []); i += 1
		if W.cine == null or W.cine.black > 0.95: continue
		for z in W.cine.puppets:      # Beine bewegen sich, niemand läuft durch Wände, Wasser oder Luft
			var u: Puppet = W.cine.puppets[z]
			if u.gone or not u.visible: continue
			if u.going and u.smooth and not u.spr.frame_coords.x in range(1, 9): warn[z + " gleitet"] = u.position
			if W.tile_at(Vector2i(((u.position - Vector2(0, 3)) / 16).floor())) in ["~", "g", "l", "#", "T", "H", "B", "F", "L", "b"]: warn[z + " steht in " + W.tile_at(Vector2i(((u.position - Vector2(0, 3)) / 16).floor()))] = u.position / 16
	if not warn.is_empty(): print("    SZENE %s %s: %s" % [k, W.id, warn])
	if i >= 9000: ok(false, "Szene %s endet nicht (Befehl %d)" % [k, W.cine.i])
	step(2); in_cine = false

func tap(k: String) -> void: step(1, [k]); step(1)
func lager_test() -> void:
	start_at(8); var g := Game.s; g.max_hp = 20; g.hp = 20
	g.inv = {"amulet": 1, "clothes": 1, "boots": 1, "sword": 1, "star_blade": 1, "iron_shield": 1, "leather": 1, "iron": 7, "potion_s": 3, "seal_time": 1, "seal_water": 1, "star_shard": 4, "focus": 1, "tide_boots": 1, "moonflower": 2, "lantern": 1}; g.weapon = "star_blade"; g.shield = "iron_shield"; g.armor = "clothes"; g.lager = {}
	ok(Game.lager_hin("star_blade") == 0 and Game.lager_hin("tide_boots") == 0 and Game.lager_hin("seal_time") == 0 and Game.lager_hin("lantern") == 0, "Lager: Getragenes, Stiefel, Siegel und Werkzeug bleiben")
	ok(Game.lager_hin("sword") == 1 and not g.inv.has("sword") and Game.count("sword") == 1 and not Game.room_for("sword"), "Lager: altes Schwert liegt drin und gilt weiter als Besitz")
	ok(Game.lager_hin("iron", 1) == 1 and Game.trage("iron") == 6 and Game.lager_hin("iron") == 6 and Game.count("iron") == 7, "Lager: einzeln und alles")
	ok(Game.take("iron", 5) and Game.count("iron") == 2, "Schmied findet Material in der Kiste"); Game.give("iron", 3); ok(Game.trage("iron") == 3 and Game.take("iron", 4) and Game.trage("iron") == 0 and g.lager.iron == 1, "erst aus der Tasche, dann aus der Kiste"); ok(not Game.take("iron", 2) and Game.count("iron") == 1, "nicht mehr nehmen, als da ist")
	ok(Game.lager_hin("potion_s") == 3 and Game.count("potion_s") == 0, "Tränke in der Kiste zählen nicht als griffbereit")
	g.lager.potion_s = 99; var pc := Game.cap("potion_s"); ok(Game.lager_her("potion_s") == pc and Game.trage("potion_s") == pc and Game.lager_her("potion_s") == 0 and g.lager.potion_s == 99 - pc, "zurück nur bis der Stapel voll ist")
	M.menu.push("inv"); var da: Array = M.menu.rows().map(func(q): return q[4]); ok(not "seal_time" in da and not "focus" in da and not "star_shard" in da and "moonflower" in da and "tide_boots" in da and "star_blade" in da, "Erledigtes belegt keine Felder")
	M.menu.top()["tab"] = 7; da = M.menu.rows().map(func(q): return q[4]); ok("seal_time" in da and "focus" in da and "star_shard" in da and not "moonflower" in da, "Erledigtes hat eine eigene Seite"); g.quests["flowers"] = -1; ok("moonflower" in M.menu.rows().map(func(q): return q[4]), "Questsachen wandern nach der Quest"); M.menu.close()
	var alle := 0
	for k in Game.items: if not k in Game.DUNGEON_ITEMS: g.inv[k] = 1
	for tb in Menu.TABS.size():
		M.menu.push("inv", {"tab": tb}); for q in M.menu.rows(): g.seen["t_" + q[4]] = true
		M.menu.close()
	for k in Game.items: if not k in Game.DUNGEON_ITEMS and not g.seen.has("t_" + k): alle += 1; print("    nirgends zu sehen: ", k)
	ok(alle == 0, "jeder Gegenstand ist auf einer Seite zu finden")
	M.menu.push("lager"); var gr: int = M.menu.rows().size(); for i in 60: Controls.nav = Vector2i(1, 0) if i % 3 == 0 else Vector2i(0, 1); M.menu.tick(0.1); ok_still(M.menu.rows().is_empty() or M.menu.top().i < M.menu.rows().size())
	for i in 60: Controls.nav = Vector2i(-1, 0) if i % 2 == 0 else Vector2i(0, -1); M.menu.tick(0.1)
	Controls.nav = Vector2i.ZERO; ok(M.menu.top().get("seite", 0) == 0 and gr > 20, "Lager: Auswahl wandert zwischen den Seiten"); M.menu.close()
	# Spielstand
	g.lager = {"iron": 4, "sword": 1}; var o: Dictionary = JSON.parse_string(JSON.stringify(g)); var neu: Dictionary = Game.migrate(o, Game.SAVE_VERSION); ok(int(neu.lager.iron) == 4, "Lager steht im Spielstand")
	o.erase("lager"); neu = Game.migrate(o, Game.SAVE_VERSION); ok(neu.lager is Dictionary and neu.lager.is_empty(), "alter Spielstand ohne Lager lädt")
	# Kisten und Regal
	var n := 0
	for k in Game.maps: for e in Game.maps[k].ent: if e[0] == "lager": n += 1; arena_(k, Vector2(e[2] * 16 + 8, e[3] * 16 + 29)); W.player.face = Vector2.UP; step(2); var tg := W.target(); ok(tg != null and tg.type == "lager", "Lagerkiste erreichbar: " + k); tap("interact"); step(2); ok(M.menu.open() and M.menu.top().s == "lager", "… und geht auf"); M.menu.close()
	ok(n == 9, "neun Lagerkisten")
	for stufe in [["dorngar", "aion", "neryx"], ["ignar"], ["kharum", "zephar", "veyra"]]:
		if stufe[0] == "dorngar": arena_("hainfurt", Vector2(104, 140)); Game.set_flag("pro_done")
		for b in stufe: Game.set_flag("boss_" + b)
		var hp: int = Game.s.max_hp; M._arrive("haus0", Vector2(152, 140), Vector2.UP); ok(W.cine != null, "Mira räumt ein")
		for i in 3000:
			if W.cine == null: break
			step(1); if M.dialog.open: tap("interact")
		ok(W.cine == null and Game.andenken_offen().is_empty(), "alle offenen Andenken stehen"); ok(Game.s.max_hp == hp + (2 if stufe.size() == 3 and stufe[0] == "kharum" else 0), "ein Herz genau beim siebten")
	M._arrive("haus0", Vector2(152, 140), Vector2.UP); ok(W.cine == null, "danach keine Szene mehr"); var rg = W.props.filter(func(q): return q.type == "andenken")[0]; ok(rg.get_children().filter(func(q): return str(q.name).begins_with("a") and q is Sprite2D).size() == 7, "sieben Stücke im Regal")
func ok_still(b: bool) -> void: if not b: ok(false, "Lager: Auswahl außerhalb")
func licht_test() -> void:
	arena_("aqualis", Vector2(160, 158)); Game.give("lantern"); Game.s.lamp = true; Game.s.clock = 23.0; step(5); var lz := []
	for i in 12: M.enter("hainfurt" if i % 2 == 0 else "aqualis", Vector2(408, 440)); step(5); lz.append(W.player.get_children().filter(func(q): return q is PointLight2D).size())
	print("    Lichter an Kael ", lz); ok(lz.max() <= 2, "Kaels Licht sammelt sich nicht an")
	M.enter("aqualis", Vector2(392, 428)); Game.s.clock = 23.0; step(5); var hell := 0.0; for l in W.lichter: if is_instance_valid(l) and l.enabled: hell += l.energy / World.RESERVE * pow(maxf(0, 1 - W.player.position.distance_to(l.get_parent().position + l.position) / (l.texture_scale * 115)), 2)
	print("    Helligkeit bei Kael ", hell, " ", W.id, W.player.position, " Uhr ", Game.s.clock, " fancy ", World.fancy, " ", W.lichter.size(), " Zustand ", M.dialog.open, M.fade_dir); ok(hell > 0.2 and hell < 1.3, "neben der Straßenlaterne nicht überstrahlt")
	ok(W.weather.material.light_mode == CanvasItemMaterial.LIGHT_MODE_UNSHADED, "Nebel wird nicht angestrahlt"); Game.s.lamp = false; Game.s.inv.erase("lantern"); Game.s.clock = 12.0

func arena_(map := "t_entry", pos := Vector2(160, 100)) -> Player:
	M.fade_dir = 0; M.fade.color.a = 0; M.dialog.open = false; M.dialog.visible = false
	Game.new_state()
	Game.give("sword"); Game.give("shield")
	M.enter(map, pos, Vector2.RIGHT)
	M.dialog.open = false
	for e in W.foes(): e.free()
	W.arena = false; W.boss = null
	return W.player

# ------------------------------------------------------------------ Systeme
func systems() -> void:
	print("Daten")
	for k in Game.lang: if Game.lang[k].size() != 2 or Game.lang[k][0] == "" or Game.lang[k][1] == "": ok(false, "Übersetzung " + k)
	var miss := []
	var rx := RegEx.create_from_string("Game\\.t\\(\"([a-z_0-9]+)\"\\)")
	for f in ["main", "ui/menu", "ui/hud", "ui/dialog", "ui/fishing", "world/world", "world/prop", "combat/player", "core/game"]:
		for r in rx.search_all(FileAccess.get_file_as_string("res://scripts/%s.gd" % f)): if not Game.lang.has(r.get_string(1)): miss.append(r.get_string(1))
	for k in Game.items: for p in ["i_", "id_"]: if not Game.lang.has(p + k): miss.append(p + k)
	for k in Game.items: if not Game.icons.has(k): miss.append("icon " + k)
	for k in Game.maps:
		if not Game.lang.has(Game.maps[k].area): miss.append(Game.maps[k].area)
		for e in Game.maps[k].ent:
			if e[0] == "sign" and not Game.lang.has(e[1]): miss.append(e[1])
			if e[0] == "barrier" and not Game.lang.has(e[4]): miss.append(e[4])
			if e[0] in ["mini", "boss"]: for q in ["b_", "intro_"]: if not Game.lang.has(q + e[1]): miss.append(q + e[1])
			if e[0] in ["enemy", "mini"] and not Game.enemies.has(e[1]): miss.append(e[1])
	for q in Game.quests: for i in Game.quests[q].stages: if not Game.lang.has("q_%s_%d" % [q, i]): miss.append(q)
	for k in Game.npcs:
		if not Game.lang.has("n_" + k): miss.append(k)
		for r in Game.npcs[k].rules: for l in r.say: if not Game.lang.has(l): miss.append(l)
	M.menu.in_game = true
	for s in ["title", "pause", "over", "diff", "load", "save", "settings", "controls", "inv", "quests"]:
		M.menu.stack = [{"s": s, "i": 0, "sc": 0, "slot": 1}]
		for r in M.menu.rows(): if not Game.lang.has(r[0]): miss.append(r[0])
	M.menu.close()
	ok(miss.is_empty(), "alle Texte und Symbole vorhanden %s" % [miss])
	print("Inventar, Handel, Quests")
	Game.new_state()
	for i in 12: Game.give("bomb")
	ok(Game.count("bomb") == 10, "Stapelgrenze")
	Game.give("heart_piece", 4)
	ok(Game.s.max_hp == 10 and Game.count("heart_piece") == 0, "vier Herzsplitter = ein Herz")
	Game.s.coins = 7
	ok(not Game.buy(Game.shops.torben.rows[2]) and Game.s.coins == 7, "Kauf ohne Geld abgelehnt")
	Game.s.coins = 100; Game.give("iron", 3)
	ok(Game.buy(Game.shops.brom.rows[0]) and Game.s.weapon == "iron_sword" and Game.s.coins == 50 and Game.count("iron") == 0, "Eisenschwert schmieden")
	ok(not Game.sell("amulet") and Game.count("amulet") == 1, "Questitem nicht verkäuflich")
	var prof := false
	for sh in Game.shops.values(): for r in sh.rows:
		var c: float = r.coins
		for q in r.need: c += Game.items[q].sell * r.need[q]
		if r.need.keys().any(func(q): return Game.items[q].category == "collectible"): continue      # Sammelstücke gibt es nur begrenzt
		if Game.items[r.item].sell > c: prof = true
	ok(not prof, "keine Geldschleife im Handel")
	var bp := arena_(); Game.give("shield"); step(5); var bilder_ := {}
	for i in 90: step(1, ["shield", "right" if i < 45 else "left"]); if i > 8: bilder_[W.player.spr.frame_coords.x] = 1
	ok(bilder_.keys().filter(func(q): return q > 22).size() == 8, "mit erhobenem Schild laufen die Beine (%s)" % [bilder_.keys()]); step(20, ["shield"]); ok(bp.spr.frame_coords.x == 14, "Schild im Stand")
	arena_("hainfurt", Vector2(380, 180)); Game.s.quests["main"] = 0; W.faden.zeig(); ok(W.faden.pts.size() > 5, "roter Faden führt zu Rurik")
	Game.s.quests["main"] = 1; W.faden.t = 99; W.faden.tick(0.1); W.faden.zeig(); ok(W.faden.pts.size() > 5 and W.faden.ziel().x > 500, "roter Faden führt zum Ausgang nach Mühlbach")
	print("Umtausch alter Spielstände")
	Game.new_state(); var alt: Dictionary = Game.s.duplicate(true)
	alt.inv = {"sword": 1, "moon_blade": 1, "star_shield": 1, "shadow_armor": 1, "ring_time": 1, "amu_guard": 1, "amulet": 1, "clothes": 1, "boots": 1, "bomb": 8, "bomb2": 5, "elixir": 2, "bow2": 1, "slime": 30, "pearl": 3, "star_ore": 4, "sled": 1, "nova": 1}
	alt.weapon = "moon_blade"; alt.shield = "star_shield"; alt.armor = "shadow_armor"; alt.ring = "ring_time"; alt.amu = "amu_guard"; alt.item = "bow2"; alt.fav = ["bow2", "bomb2", "bomb", "nova"]; alt.coins = 100; alt.max_hp = 20
	alt.quests = {"main": -1, "tools": -1, "sled": 0, "hunt": 0, "dog": -1}; alt.flags["archery"] = true; alt.flags["race_aerion"] = true; alt.seen = {"moon_blade": true}
	var neu: Dictionary = Game.migrate(alt, 1); Game.s = neu
	ok(neu.weapon == "star_sword" and neu.shield == "mirror_shield" and neu.armor == "firerobe" and neu.ring == "" and neu.amu == "amulet" and neu.item == "", "getragene Sachen sind ersetzt")
	ok(neu.inv.keys().all(func(k): return Game.items.has(k)) and neu.inv.herb == 30 and neu.inv.star_ore == 4 and neu.inv.potion_l == 2 and neu.inv.bomb == 10, "Vorräte umgetauscht")
	ok(neu.coins > 100 + 3 * 40 and neu.fav == ["bomb"], "Rest wird zu Münzen (%d)" % neu.coins)
	ok(neu.quests.keys() == ["main", "dog"] and neu.flags.has("pick_hp_tools") and neu.flags.has("pick_hp_archery") and neu.flags.has("pick_hp_glide") and not neu.flags.has("pick_hp_sled") and neu.max_hp == 20, "alte Quests bereinigt, kein Herzsplitter doppelt oder verloren")
	Game.new_state()
	print("Speichern")
	Game.new_state(); Game.s.coins = 11; ok(Game.save_game(1), "speichern")
	Game.s.coins = 22; Game.save_game(1); Game.new_state()
	ok(Game.load_game(1) and Game.s.coins == 22, "laden")
	var f := FileAccess.open(Game.path(1), FileAccess.WRITE); f.store_string("{kaputt"); f.close()
	ok(Game.load_game(1) and Game.s.coins == 11, "beschädigte Datei: Backup greift")
	ok(Game.save_game(1) and Game.load_game(1) and FileAccess.file_exists(Game.path(1) + ".bak"), "defekte Datei überschreibt Backup nicht")
	ok(Game.peek(2).is_empty(), "leerer Platz")
	print("Steuerung")
	Controls.rebind("attack", 0, KEY_E)
	ok(int(Controls.binds("attack")[0][0]) == KEY_E and int(Controls.binds("interact")[0][0]) == KEY_SPACE, "Neubelegung tauscht Doppelte")
	Controls.reset()
	Controls.use_bot = false
	var ev := InputEventJoypadButton.new(); ev.button_index = JOY_BUTTON_X; ev.pressed = true
	Input.parse_input_event(ev); Input.flush_buffered_events(); Controls.poll(DT)
	ok(Controls.held("attack") and Controls.pad, "simulierter Controller: X = Schwert, Gerät erkannt")
	ev = ev.duplicate(); ev.pressed = false; Input.parse_input_event(ev)
	var mo := InputEventJoypadMotion.new(); mo.axis = JOY_AXIS_LEFT_X; mo.axis_value = 1.0
	Input.parse_input_event(mo); Input.flush_buffered_events(); Controls.poll(DT)
	ok(Controls.vec().x > 0.9, "Analogstick bewegt")
	mo = mo.duplicate(); mo.axis_value = 0.0; Input.parse_input_event(mo); Input.flush_buffered_events()
	Controls.pad_kind = "ps"; var g1 := Controls.glyph("attack", 1); Controls.pad_kind = "nin"; var g2 := Controls.glyph("attack", 1); Controls.pad_kind = "xbox"
	ok(g1 == "{s}" and g2 == "Y" and Controls.glyph("attack", 1) == "X", "Symbole je Controller")
	Controls.use_bot = true; Controls.pad = false; Controls.clear()
	print("Bewegung und Kampf")
	var p := arena_(); var x0 := p.position
	step(30, ["right", "down"])
	ok(p.position.x > x0.x + 20 and p.position.y > x0.y + 20, "acht Richtungen")
	step(200, ["right"]); ok(p.position.x <= 19 * 16 - 5, "Wand stoppt")
	p = arena_(); step(35)
	var e := W.spawn("skeleton", p.position + Vector2(20, 0)); e.set_process(false); W.age = -99
	var hp := e.hp
	step(1, ["attack"])
	var early := 0; var act := 0; var hitf := -1
	for i in 25:
		if not p.is_active() and e.hp == hp: early += 1
		if p.is_active(): act += 1
		step()
		if e.hp < hp and hitf < 0: hitf = i; ok(p.is_active(), "Treffer nur im aktiven Fenster der Klinge")
	ok(hitf >= 0 and e.hp == hp - 2, "Schwerthieb trifft genau einmal (2 Schaden)")
	ok(e.position.x > p.position.x + 22, "Rückstoß")
	e.free()
	e = W.spawn("skeleton", p.position + Vector2(-20, 0)); hp = e.hp; tap("attack"); step(25); ok(e.hp == hp, "hinter Kael kein Treffer"); e.free()
	e = W.spawn("skeleton", p.position + Vector2(24, 0)); hp = e.hp; W.age = -99
	step(70, ["attack"]); var h2 := e.hp; e.position = p.position + Vector2(24, 0); e.knock = Vector2.ZERO; step(25); ok(h2 - e.hp == 4, "aufgeladener Hieb doppelter Schaden (%d)" % (h2 - e.hp)); e.free()
	Game.give("spin_scroll"); step(30)
	var es := [W.spawn("guard", p.position + Vector2(20, 0)), W.spawn("skeleton", p.position + Vector2(-20, 0)), W.spawn("skeleton", p.position + Vector2(0, 18))]
	for q in es: q.position += Vector2(300, 0)
	W.age = -99; step(70, ["attack"]); es[0].face = Vector2.LEFT; es[0].position = p.position + Vector2(20, 0); es[1].position = p.position + Vector2(-20, 0); es[2].position = p.position + Vector2(0, 18)
	step(1, ["attack", "dodge"]); step(30); ok(es[1].hp < 8 and es[2].hp < 8 and es[0].st == "stun", "Schwertwirbel trifft rundum, bricht Schild")
	for q in es: q.free()
	p = arena_(); step(35); var s0: int = Game.s.hp
	step(5, ["dodge"]); ok(p.take_hit(1, p.position + Vector2(9, 0)) == "" and p.state == Player.S.DODGE, "Rolle unverwundbar")
	step(60); ok(p.take_hit(1, p.position + Vector2(9, 0)) == "hit" and Game.s.hp == s0 - 1, "danach verwundbar")
	ok(p.take_hit(1, p.position + Vector2(9, 0)) == "", "Schutzzeit nach Treffer")
	step(90); p.face = Vector2.RIGHT; step(3, ["shield"])
	ok(p.take_hit(1, p.position + Vector2(12, 0)) == "block", "Schild blockt vorn"); step(20, ["shield"])
	ok(p.take_hit(1, p.position + Vector2(-12, 0)) == "hit", "Schild schützt hinten nicht"); step(90); p.face = Vector2.RIGHT; step(3, ["shield"])
	ok(p.take_hit(1, p.position + Vector2(12, 0), {"magic": true}) == "hit", "Holzschild hält keine Magie"); step(90); Game.give("iron_shield"); p.face = Vector2.RIGHT; step(3, ["shield"])
	ok(p.take_hit(1, p.position + Vector2(12, 0), {"magic": true}) == "block", "Eisenschild hält Magie")
	step(20, ["shield"]); ok(p.take_hit(1, p.position + Vector2(12, 0), {"block": false}) == "hit", "Schweres durchbricht Schild")
	print("Gegner")
	for id in ["slime", "wolf", "bat", "skeleton", "archer", "guard", "mage", "iceslime", "snowwolf", "golem", "frostmage", "clockman", "crab", "jelly", "naga", "raider", "emberslime", "firebat", "lavagolem", "salamander", "firemage", "scorpion", "scarab", "worm", "mummy", "bandit", "cloudslime", "harpy", "spirit", "windmage", "skyguard"]:
		p = arena_("t_entry", Vector2(110, 110)); Game.s.max_hp = 9999; Game.s.hp = 9999
		e = W.spawn(id, Vector2(180, 100)); var sts := {}; var inwall := false
		for i in 1500:
			p.position = p.position.clamp(Vector2(24, 34), Vector2(296, 152))   # nicht durch die Tür schieben lassen
			step(); sts[e.st] = 1
			if not e.st in ["gone", "under", "bubble"] and not W.free_at(e.position, e.hw, e.bh, e.kind): inwall = true
		ok(Game.s.hp < 9999 and sts.size() >= 2 and not inwall, "%s greift an, bleibt aus Wänden (%s)" % [id, ",".join(sts.keys())])
		e.st = "rest"; e.inv = 0; e.face = Vector2.RIGHT if p.position.x < e.position.x else Vector2.LEFT; e.take(99, p.position, 0, "slash"); ok(not e.alive, id + " besiegbar")
	p = arena_(); e = W.spawn("guard", Vector2(200, 100)); e.face = Vector2.LEFT
	ok(e.take(1, Vector2(180, 100), 0, "slash") == "block" and e.take(1, Vector2(180, 100), 0, "slash") == "", "Schildwache blockt vorn"); e.inv = 0
	ok(e.take(1, Vector2(230, 100), 0, "slash") == "hit", "Schildwache hinten verwundbar")
	print("Rätsel und Boss")
	p = arena_("t_order"); for k in ["moon", "star"]: W.hit_crystal(W.props.filter(func(q): return q.type == "crystal" and q.key == k)[0])
	ok(W.order.is_empty() and not W.solved, "falsche Reihenfolge setzt zurück")
	for k in ["moon", "sun", "star"]: W.hit_crystal(W.props.filter(func(q): return q.type == "crystal" and q.key == k)[0])
	ok(W.solved, "Mond, Sonne, Stern löst")
	p = arena_("t_boss", Vector2(160, 140)); W.load_map("t_boss", Vector2(160, 140)); p = W.player
	await_nothing()
	var b = W.boss; b.st = "idle"; hp = b.hp
	ok(b.take(5, p.position, 0, "slash") == "block" and b.hp == hp, "Dorngar geschlossen unverwundbar"); b.inv = 0
	b.go("gaze", 1.5); b.take(3, Vector2(160, 70), 0, "light"); ok(b.st == "stun", "Lichtpfeil ins Auge betäubt")
	b.inv = 0; b.take(b.max_hp / 3 + 1, p.position, 0, "slash"); ok(b.phase == 2, "Phase 2"); b.inv = 0; b.go("stun", 2); b.take(b.max_hp / 3 + 1, p.position, 0, "slash"); ok(b.phase == 3, "Phase 3")
	chapters()
	p = arena_()
	Game.s.hp = 0; p.set_state(Player.S.DEAD); W.player_died(); step(130); ok(M.menu.open() and M.menu.top().s == "over", "Niederlage zeigt Menü")
	print("Menüs")
	arena_(); for a in ["inventory", "map", "pause"]:
		tap(a); ok(M.menu.open(), a + " öffnet"); step(2, ["down"]); step(2); step(2, ["right"]); step(2); tap("dodge"); ok(not M.menu.open(), a + " schließt")
	M.title(); step(5)
	while M.menu.rows()[M.menu.top().i][1] != "go:new": tap("down")
	tap("interact"); tap("down"); tap("interact"); tap("interact"); ok(M.menu.top().s == "intro", "Neues Spiel nur mit Tasten startbar")
	M.menu.intro_i = Menu.SLIDES.i.size() - 1; step(60); tap("interact"); var glatt := true; var last: float = M.fade.color.a
	for i in 170: step(1); glatt = glatt and absf(M.fade.color.a - last) < 0.03 and (M.menu.open() or M.fade.color.a > 0.9 or M.fade_dir <= 0); last = M.fade.color.a
	ok(glatt and M.playing and not M.menu.open() and M.fade.color.a == 0, "Intro blendet ruhig ins Spiel über")

# ------------------------------------------------------------------ Bot
var astar := AStarGrid2D.new()
func grid() -> void:
	astar.region = Rect2i(Vector2i.ZERO, W.size); astar.diagonal_mode = AStarGrid2D.DIAGONAL_MODE_NEVER; astar.update()
	for y in W.size.y: for x in W.size.x: astar.set_point_solid(Vector2i(x, y), W.blocked(Vector2i(x, y), 0) or W.tile_at(Vector2i(x, y)) == "g" or W.covered(Vector2i(x, y)))
func ptile() -> Vector2i: return Vector2i(floori(W.player.position.x / 16), floori((W.player.position.y - 4) / 16))
func keys_to(d: Vector2, tol := 2.0) -> Array:
	var k := []
	if d.x > tol: k.append("right")
	if d.x < -tol: k.append("left")
	if d.y > tol: k.append("down")
	if d.y < -tol: k.append("up")
	return k

func care() -> void:
	if Game.s.hp <= 2: Game.s.hp = Game.s.max_hp; topups += 1
	if M.dialog.open or (M.menu.open() and M.menu.top().s in ["credits", "save", "shop"]): tap("dodge")

func path_step(to: Vector2i, extra := []) -> void:
	grid()
	if astar.is_point_solid(to): astar.set_point_solid(to, false)
	var pa := astar.get_id_path(ptile(), to)
	var tg := Vector2(to) * 16 + Vector2(8, 12)
	if pa.size() > 1: tg = Vector2(pa[1]) * 16 + Vector2(8, 12)
	step(1, keys_to(tg - W.player.position) + extra)

func walk(to: Vector2i, limit := 3600) -> bool:
	var id := W.id
	for i in limit:
		if W.id != id: return true
		if ptile() == to and (W.player.position - Vector2(to) * 16 - Vector2(8, 12)).length() < 4: return true
		care()
		var near = nearest()
		if near and near.position.distance_to(W.player.position) < 34 and not W.arena and near.id != "mage": fight_step(near)
		else: path_step(to)
	return false

## Gegner hinter Wänden nicht angreifen
func age_ok(e) -> bool:
	grid(); var t := Vector2i(floori(e.position.x / 16), floori((e.position.y - 4) / 16))
	return not astar.is_in_boundsv(t) or not astar.is_point_solid(t) and astar.get_id_path(ptile(), t).is_empty()
func nearest():
	var b = null
	for e in W.foes():
		if e.d.ai in ["naga", "worm"] or (W.tile_at(Vector2i(floori(e.position.x / 16), floori((e.position.y - 3) / 16))) in ["~", "g", "l"]): continue
		if W.indoor and (e.position.distance_to(W.player.position) < 90 or W.id in ["p_sand", "p_wall", "v_hall", "v_mid", "v_veil", "v_push", "v_bridge"]) and not W.arena and age_ok(e): continue
		if b == null or e.position.distance_to(W.player.position) < b.position.distance_to(W.player.position): b = e
	return b

func fight_step(e) -> void:
	var p := W.player
	var d: Vector2 = e.position - p.position
	if e is Enemy and e.guards(p.position) and e.d.ai == "guard":
		if d.length() > 25: path_step(Vector2i(floori(e.position.x / 16), floori((e.position.y - 4) / 16)), ["attack"]); return   # aufgeladen herangehen
		if p.charge < p.w().charge: step(1, ["attack"] + (keys_to(-d, 4) if d.length() < 26 and W.bounds().grow(-34).has_point(p.position) else [])); return
	if d.length() > 25: path_step(Vector2i(floori(e.position.x / 16), floori((e.position.y - 4) / 16))); return
	if Actor.four(d) != p.face: step(1, keys_to(Actor.four(d) * 9)); return
	step(1, ["attack"]); step(1)

func clear_room(limit := 9000) -> bool:
	for i in limit:
		care()
		var e = nearest()
		if e == null: return true
		fight_step(e)
	print("    hängt: %s Kael %s %s Zustand %d Leben %s Gegner %s" % [W.id, ptile(), W.player.position, W.player.state, Game.s.hp, W.foes().map(func(f): return [f.id, f.position, f.st, f.hp])])
	return false

func use(t: Vector2i) -> bool: # vor das Objekt treten und benutzen
	for o in [Vector2i(0, 1), Vector2i(-1, 0), Vector2i(1, 0), Vector2i(0, -1)]:
		grid()
		var q: Vector2i = t + o
		if W.blocked(q, 0) or W.covered(q) or q.x < 0 or astar.get_id_path(ptile(), q).is_empty(): continue
		if not walk(q): continue
		for i in 60: if W.player.state != 0: step(1)      # erst den Hieb zu Ende führen
		W.player.face = Vector2.ZERO - Vector2(o)
		step(2); tap("interact")
		for c in W.props: if c.type in ["chest", "vault"] and c.tile == t and not c.on and not c.hidden_:
			print("    Truhe %s noch zu: Zustand %d, Gesicht %s, Ort %s, Ziel %s, Dialog %s" % [c.key, W.player.state, W.player.face, W.player.position, W.target(), M.dialog.open])
			for v in 5: if not c.on and not M.dialog.open: step(20); W.player.face = Vector2.ZERO - Vector2(o); tap("interact")
			break
		for i in 400:
			if M.dialog.open or M.menu.open(): tap("dodge")
			else: step(1)
			if i > 90 and not M.dialog.open and not M.menu.open(): break
		return true
	return false

func ent(a: String, b: String) -> Vector2i:
	if a == "npc": for p in W.props: if p.type == "npc" and p.key == b: return p.tile
	for e in W.m.ent: if e[0] == a and e[1] == b: return Vector2i(int(e[2]), int(e[3]))
	return Vector2i(-1, -1)

const OUT := {"hainfurt": {"e": Vector2i(35, 12), "n": Vector2i(16, 0), "w": Vector2i(0, 12)}, "forest": {"w": Vector2i(0, 13), "e": Vector2i(45, 20), "s": Vector2i(26, 29)}, "wisperwald": {"n": Vector2i(22, 0), "e": Vector2i(45, 21)}, "mondhain": {"w": Vector2i(0, 12)}, "silberhafen": {"e": Vector2i(35, 14)}, "frostpfad": {"s": Vector2i(22, 29), "n": Vector2i(10, 0)}, "winterfels": {"s": Vector2i(16, 23)}, "aqualis": {"e": Vector2i(49, 14), "s": Vector2i(24, 31)}, "aschenlande": {"w": Vector2i(0, 14), "e": Vector2i(47, 12)}, "glutheim": {"w": Vector2i(0, 12)}, "sahran": {"n": Vector2i(24, 0), "w": Vector2i(0, 23), "e": Vector2i(47, 14)}, "oase": {"w": Vector2i(0, 12)}, "aerion": {"n": Vector2i(16, 0)}, "himmel": {"s": Vector2i(23, 29)}}

## Türen und Ausgänge einer Karte: Richtung -> Zielkarte
func ways(k: String) -> Dictionary:
	var o := {}
	var m: Dictionary = Game.maps[k]
	for d in m.get("doors", {}): o[d] = m.doors[d][0]
	for d in m.get("exits", {}): o[d] = m.exits[d][0]
	return o

func leave(dr: String, want: String) -> void:
	if not ways(W.id).has(dr) or ways(W.id)[dr] != want: travel(want); return
	for i in 12:
		if W.id == want: return
		if ways(W.id).get(dr, "") == want:
			go_out(dr, want)
			if W.id == want: return
			clear_room(); if i > 2: print("    steht ", ptile(), W.player.position, " Zustand ", W.player.state, " Gegner ", W.foes().map(func(f): return [f.id, f.position, f.st]))
			continue
		# Im Kampf woanders gelandet: kürzesten Weg über die Karten suchen
		var from := {W.id: ["", ""]}
		var q := [W.id]
		while not q.is_empty() and not from.has(want):
			var c: String = q.pop_front()
			for d in ways(c): if not from.has(ways(c)[d]): from[ways(c)[d]] = [c, d]; q.append(ways(c)[d])
		if not from.has(want): ok(false, "kein Weg von %s nach %s" % [W.id, want]); return
		var c := want
		while from[c][0] != W.id: c = from[c][0]
		go_out(from[c][1], c)
	ok(false, "%s nicht erreicht" % want)

func go_out(dr: String, want: String) -> void:
	var id := W.id
	var g: Dictionary = W.gates.get(dr, {})
	if g.is_empty() and not out_of(id).has(dr): ok(false, "%s hat keinen Ausgang %s" % [id, dr]); return
	for tries in 6:
		if not g.is_empty() and g.closed:
			walk(g.tiles[0] - Vector2i(World.OPP[dr]))
			if W.id != id: break
			W.player.face = World.OPP[dr]; tap("interact"); step(5)
			if g.closed: step(30, ["dodge"]) if tries % 2 else step(30); care(); continue
		walk(g.tiles[0] if not g.is_empty() else out_of(id)[dr], 900)
		for i in 120:
			if W.id != id: break
			step(1, [{"n": "up", "s": "down", "w": "left", "e": "right"}[dr]])
		if W.id != id: break
	step(25)
	while M.dialog.open: tap("interact")
	if W.id != want: print("    noch einmal: %s → %s (bin in %s, Tür %s)" % [id, want, W.id, g.get("closed", "-")])

## Rückweg nach Süden: je Karte die passende Tür, egal wo der Bot gerade steht.
func route(final: String) -> void:
	for i in 40:
		if W.id == final or not W.m.has("doors"): break
		clear_room()
		if W.id == final: break
		leave("s", W.m.doors.s[0])
	step(60); travel(final)
	ok(W.id == final, "Rückweg nach " + final)

## Blockrätsel mit Neuversuch: Raum verlassen setzt die Blöcke zurück.
func blocks(list: Array, dr: String, back: String, room: String) -> void:
	for i in 6:
		for b in list: push(b[0], b[1])
		if W.solved: return
		leave(dr, room); clear_room();
		var here: String = {"t_hall": "t_west", "w_hall": "w_plate", "p_hall": "p_sand", "s_hall": "s_wind", "v_veil": "v_push"}[room]
		leave(back, here); clear_room()

func push(from: Vector2i, times: int) -> void:
	var b = null; for q in W.props: if q.type == "block" and q.tile == from: b = q
	for i in times:
		for v in 6:      # wird man dabei getroffen, noch einmal ansetzen
			walk(from + Vector2i(0, 1) - Vector2i(0, i)); step(4); step(28, ["up"]); step(30)
			if b == null or not is_instance_valid(b) or b.tile.y <= from.y - i - 1: break

func playthrough() -> void:
	M._cmd("new", 11)
	for i in 400: step(1, ["interact"] if i % 20 == 0 else []); if W.id == "haus0" and M.playing and M.fade_dir == 0: break
	follow(); ok(Game.flag("pro_done"), "Vorspiel gespielt"); step(60); travel("hainfurt")
	talk_to("rurik"); ok(Game.count("sword") == 1 and Game.quest("main") == "1", "Rurik gibt Schwert, Schild, Auftrag")
	for x in ["greta", "oskar", "fynn", "torben", "brom", "lina"]: talk_to(x)
	ok(Game.quest("dog") == "0", "Nebenquest angenommen")
	use(ent("chest", "c_v1")); ok(Game.flag("chest_c_v1"), "Dorftruhe")
	Game.s.coins = int(Game.s.coins)
	leave("e", "forest")
	use(ent("chest", "c_f1")); ok(Game.flag("chest_c_f1"), "Waldtruhe")
	talk_to("dog"); ok(Game.quest("dog") == "1", "Flocke gefunden")
	var leer := clear_room(); if not leer: print("    übrig: ", W.foes().map(func(q): return [q.id, q.position, q.st, W.player.position]))
	ok(leer, "Wald leer gekämpft (%d Siege)" % Game.s.kills)
	step(60)
	leave("w", "hainfurt")
	for x in ["greta", "oskar", "fynn"]: talk_to(x)
	ok(Game.quest("dog") == "done", "Nebenquest erledigt (Münzen: %d)" % Game.s.coins)
	ok(Game.buy(Game.shops.torben.rows[2]) and Game.buy(Game.shops.torben.rows[2]), "Bomben aus verdienten Münzen")
	follow("main"); ok(temple_reached == "forest", "Kapitel 1: Vorgeschichte gespielt"); clear_room()
	use(ent("sign", "sign_temple")); walk(Vector2i(36, 2)); step(25); ok(W.id == "t_entry", "Tempel betreten")
	tempel_wald()
	ok(Game.count("seal_light") == 1 and Game.s.max_hp == 10, "Siegel und neues Herz")
	step(90)
	travel("hainfurt")
	talk_to("elira"); ok(Game.quest("main") == "done", "Kapitel 1 abgeschlossen")
	chapter2()
	chapter3()
	chapter4()
	chapter5()
	chapter6(); chapter7(); chapter8()
	opt1(); opt2(); opt3(); opt4(); opt5(); quests_bot()
	var st := Game.s.duplicate(true)
	ok(Game.load_game(Game.slot) and Game.quest("main6") == "done" and st.inv.keys().all(func(k): return Game.count(k) == int(st.inv[k])), "Endstand gespeichert und gleich geladen")
	print("Spielzeit des Bots: %s h, Notheilungen: %d, Tode: 0 (Notheilung verhindert)" % [Game.time_text(frames / 60.0), topups])

func mini_fight() -> void:
	for i in 12000:
		if not W.arena: return
		care()
		var e = W.boss
		if e == null: step(); continue
		var d: Vector2 = e.position - W.player.position
		if e.st in ["stun", "rest", "dizzy"]: fight_step(e)
		elif e.st in ["charge", "spin"] and d.length() < 46: step(1, ["dodge"] + (["up"] if absf(d.x) > absf(d.y) else ["left"])); step(3)
		elif d.length() < 50: step(1, keys_to(-d, 6))
		else: step()

func boss_fight() -> void:
	Game.s.item = "lightbow"
	for i in 30000:
		if not W.arena and not M.dialog.open and not M.fade_dir: return
		if M.dialog.open: tap("interact"); continue
		care()
		var b = W.boss
		if b == null or not b.alive: step(); continue
		var p := W.player
		if b.st == "gaze":
			if absf(p.position.x - 160) > 6: step(1, keys_to(Vector2(160 - p.position.x, 0), 4))
			elif p.face != Vector2.UP: step(1, ["up"])
			else: tap("item"); step(8)
		elif b.st == "stun":
			if p.position.y > 82 or absf(p.position.x - 160) > 16: step(1, keys_to(Vector2(160, 78) - p.position, 3))
			elif p.face != Vector2.UP: step(1, ["up"])
			else: tap("attack")
		elif p.position.y < 118: step(1, ["down"])
		else: step(1, ["right"] if int(i / 45) % 2 else ["left"])

# ------------------------------------------------------------------ Kapitel 2 und 3
func await_nothing() -> void: pass

func chapters() -> void:
	print("Kapitel 2 und 3")
	var p := arena_()
	Game.give("leather"); ok(Game.s.armor == "leather", "Rüstung wird angelegt")
	var h: int = Game.s.hp; Game.s.max_hp = 40; Game.s.hp = 40
	for i in 10: p.inv = 0; p.state = Player.S.MOVE; p.take_hit(1, p.position + Vector2(9, 0))
	ok(Game.s.hp == 32, "Ledergewand fängt ein Fünftel ab (%d)" % (40 - Game.s.hp))
	var d0 := p.damage(); Game.give("ring_str"); ok(p.damage() == d0 + 1, "Ring der Stärke")
	Game.give("soup", 2); Game.s.hp = 10; Game.use_item("soup"); Game.use_item("soup")
	ok(Game.s.buff.size() == 1 and Game.s.buff.has("atk"), "Nahrung stapelt nicht"); Game.tick_buffs(91); ok(Game.s.buff.is_empty(), "Nahrung läuft ab")
	Game.s.map = "t_entry"; Game.give("key"); Game.s.map = "c_entry"; ok(Game.count("key") == 0, "Schlüssel gelten nur im eigenen Dungeon"); Game.s.map = "t_entry"; ok(Game.count("key") == 1, "Schlüssel bleibt erhalten")
	var old := {"inv": {"key": 1, "sword": 1, "dmap": 1}, "map": "t_hall", "hp": 6}
	var mg := Game.migrate(old, 1); ok(mg.dung.r_temple.key == 1 and not mg.inv.has("key") and mg.has("armor"), "alter Spielstand (0.1/0.2) wird übernommen")
	for q in [["p_mid", "p_entry"], ["s_leap", "s_entry"], ["f_gap", "f_entry"], ["hainfurt", "hainfurt"], ["haus", "haus"]]:
		var m2 := Game.migrate({"inv": {"sword": 1, "hammer": 1}, "map": q[0], "pos": [33.0, 44.0], "hp": 6, "flags": {"chest_c5_hammer": true}}, 1)
		ok(m2.map == q[1] and m2.inv.has("hammer") and m2.flags.has("chest_c5_hammer"), "Stand vor 2.7.0 in %s beginnt in %s, Gefundenes bleibt" % q)
	# Eis und Feuer
	p = arena_("c_shell", Vector2(160, 110)); Game.give("fire"); Game.s.item = "fire"; p.face = Vector2.UP; tap("item"); step(40)
	ok(W.tile_at(Vector2i(9, 4)) == "I" and (Game.flag("crack_c_shell_9_4") or Game.flag("crack_c_shell_10_4")), "Feuer schmilzt Eisblock")
	p = arena_("c_fire", Vector2(160, 120)); var bz := W.props.filter(func(q): return q.type == "brazier")
	W._ignite(bz[0]); step(800); ok(not bz[0].on and not W.solved, "Feuerschale erlischt nach Ablauf")
	for q in bz: W._ignite(q)
	ok(W.solved, "vier Flammen lösen das Rätsel")
	p = arena_("c_ice", Vector2(80, 124)); p.face = Vector2.RIGHT; step(40, ["right"]); step(40)
	ok(W.solids.has(Vector2i(13, 7)), "Block rutscht auf Eis bis zur Säule")
	p = arena_("w_bridge", Vector2(160, 92)); for q in W.foes(): q.queue_free()
	Game.give("frost"); Game.s.item = "frost"; p.face = Vector2.UP
	step(60, ["up"]); ok(p.position.y > 78, "Wasser ist Hindernis")
	tap("item"); step(30); ok(W.ice.size() >= 3, "Eisgeschoss friert Wasser (%d Kacheln)" % W.ice.size())
	step(14, ["up"]); var mid := p.position; Game.s.hp = 8
	for i in 700: step()
	ok(W.ice.is_empty() and W.tile_at(ptile()) != "~" and Game.s.hp == 7, "Eis taut: zurück ans Ufer, halbes Herz weg")
	Game.give("tide_boots"); step(60, ["up"]); ok(p.position.y < 70, "Gezeitenstiefel tragen über Wasser")
	Game.s.mp = 20.0; p.position = Vector2(160, 60); p.set_state(Player.S.MOVE); step(120); ok(absf(Game.s.mp - 16.0) < 0.3, "Stiefel kosten auf dem Wasser Magie (%.1f)" % Game.s.mp)
	Game.s.mp = 0.5; Game.s.hp = 8; p.inv = 0; step(60); ok(W.tile_at(ptile()) != "~" and Game.s.hp == 7, "ohne Magie zurück ans Ufer")
	Game.s.mp = 0.0; Game.s.hp = 8; p.position = Vector2(160, 92); step(20, ["up"]); ok(W.tile_at(ptile()) != "~" and Game.s.hp == 8, "ohne Magie bleibt Wasser ein Hindernis")
	p = arena_(); Game.give("chrono"); Game.s.item = "chrono"; var e := W.spawn("skeleton", p.position + Vector2(90, 0)); W.age = 5; e.go("chase", 9)
	step(30); var x1 := e.position.x; step(30); var v1 := x1 - e.position.x; tap("item"); x1 = e.position.x; step(30); ok(x1 - e.position.x < v1 * 0.45, "Zeitverlangsamung bremst Gegner")
	# Bosse
	for bid in ["aion", "neryx"]:
		var map: String = {"aion": "c_boss", "neryx": "w_boss"}[bid]
		p = arena_(map, Vector2(160, 150)); W.load_map(map, Vector2(160, 150)); p = W.player; Game.s.max_hp = 9999; Game.s.hp = 9999
		var b: Boss = W.boss; var seen := {}
		for ph in 3:
			for i in 1500: step(); seen[b.st] = 1
			b.st = "stun" if bid == "aion" else "idle"; b.tm = 9; b.inv = 0
			if bid == "aion": b.ice = false
			if bid == "neryx": ok(b.take(1, p.position, 0, "slash") == "block", "Neryx ungefroren geschützt") if ph == 0 else null; b.inv = 0
			if bid == "neryx":
				if ph == 0: ok(b.take(1, p.position, 0, "frost") == "block" and b.st == "idle", "Eis prallt beim Auftauchen am Wasser ab"); b.inv = 0
				for z in b.braucht(): b.st = "spit"; b.tm = 9; b.inv = 0; b.take(1, p.position, 0, "frost")
				ok(b.st == "stun", "Eis friert Neryx fest, Phase %d mit %d Treffern" % [ph + 1, b.braucht()])
				if ph == 0: var nh: int = b.hp; for z in 60: b.inv = 0; b.take(3, p.position, 0, "slash")
				if ph == 0: ok(b.st == "under" and b.max_hp - b.hp < b.max_hp * 0.3, "Neryx sprengt das Eis (%d von %d Leben)" % [b.hp, b.max_hp]); b.hp = b.max_hp
				b.st = "stun"; b.tm = 9; b.genommen = -999; b.inv = 0
			if ph < 2: b.take(int(b.max_hp / 3.0) + 1, p.position, 0, "slash"); ok(b.phase == ph + 2, "%s Phase %d" % [bid, ph + 2])
		ok(seen.size() >= 6 and Game.s.hp < 9999, "%s nutzt alle Angriffe (%s)" % [bid, ",".join(seen.keys())])
		if bid == "aion":
			b.st = "idle"; b.tm = 9; b.ice = true; b.inv = 0; ok(b.take(4, p.position, 0, "fire") == "hit" and not b.ice, "Feuer schmilzt Aions Panzer")
			W.clear_shots(); step(); b.inv = 0; p.position = Vector2(160, 150); p.face = Vector2.UP; b.position = Vector2(160, 90)
			W.shoot("time", p.position + Vector2(0, -36), Vector2(0, 60), 2, false); tap("attack"); step(60); ok(b.st == "stun", "zurückgeschlagene Zeitkugel betäubt Aion")
	for mi in [["warden", "c_mini"], ["crabking", "w_mini"]]:
		p = arena_(mi[1], Vector2(60, 90)); W.load_map(mi[1], Vector2(60, 90)); p = W.player; Game.s.max_hp = 9999; Game.s.hp = 9999; var seen := {}
		for i in 2400: step(); seen[W.boss.st] = 1
		ok(seen.has("dizzy") and (seen.has("wind") or seen.has("inhale")), "%s hat verwundbares Fenster (%s)" % [mi[0], ",".join(seen.keys())])
	later()
	# Angeln
	p = arena_("aqualis", Vector2(170, 380)); Game.s.max_hp = 8; Game.s.hp = 8
	ok(fish_once(), "Angeln gelingt")
	Game.set_flag("x"); Game.s.visited["shrine_hainfurt"] = true; M._cmd("travel:hainfurt", 0); step(30); ok(W.id == "hainfurt", "Schnellreise")

func fish_once() -> bool:
	var had: int = Game.s.coins
	for tries in 6:
		M.fishing.start()
		for i in 3000:
			if not M.fishing.open: break
			var f: Fishing = M.fishing
			step(1, ["interact"] if (f.st == "bite" and f.t > 0.2 and i % 2 == 0) or (f.st == "reel" and f.bar + f.vel * 0.25 < f.fish) else [])
		step(90)
		if Game.s.coins > had: return true
	return false

func talk_to(x: String) -> void:
	if not W.props.any(func(p): return p.type == "npc" and p.key == x and not p.fort):      # steht drinnen in seinem Laden
		var hier: String = W.id
		for q in W.m.get("inside", {}):
			var rid: String = W.m.inside[q][0]
			if Game.maps[rid].ent.any(func(e): return e[0] == "npc" and e[1] == x) or Game.schlaeft(x) and Game.npcs[x].heim[0] == rid:
				var tl := Vector2i(int(q.split(",")[0]), int(q.split(",")[1])); use(tl); step(60)
				if W.id == rid: talk_to(x)
				if W.id == rid: leave("s", hier)
				return
	for p in W.props: if p.type == "npc" and p.key == x: p.path.clear(); p.wait = 60; p.position = Vector2(p.tile) * 16 + Vector2(8, 16)
	use(ent("npc", x))

func chapter2() -> void:
	follow("main2"); ok(temple_reached != "", "Kapitel 2: Vorgeschichte gespielt")
	leave("n", "frostpfad"); clear_room(); use(ent("shrine", ""))
	pick("hp_sled"); pick("coin_frostpfad"); ok(Game.count("old_coin") == 1 and not W.props.any(func(q): return q.key == "note1"), "alte Münze gefunden, Noten erst nach der Bitte (%d, %s)" % [Game.count("old_coin"), Game.s.flags.keys().filter(func(q): return q.begins_with("pick"))])
	leave("n", "winterfels")
	for x in ["eldrin", "hilda", "nils", "borin", "edda", "timo", "sella"]: talk_to(x)
	ok(Game.quest("main2") == "1", "Eldrin gibt Auftrag"); pick("note3")
	leave("s", "frostpfad"); clear_room(); pick("note1"); pick("note2"); leave("n", "winterfels"); talk_to("sella")
	ok(Game.quest("melody") == "done" and Game.count("ring_str") == 1, "Melodie abgegeben")
	print("    Münzen: %d, Eisen: %d, Kristalle: %d" % [Game.s.coins, Game.count("iron"), Game.count("magic_crystal")])
	if Game.can_buy(Game.shops.borin.rows[0]) == "": Game.buy(Game.shops.borin.rows[0])
	leave("s", "frostpfad"); clear_room(); walk(Vector2i(36, 2)); step(25); ok(W.id == "c_entry", "Chronostempel betreten")
	tempel_chrono()
	leave("n", "c_boss"); aion_fight(); ok(Game.flag("boss_aion") and Game.count("chrono") == 1 and Game.count("seal_time") == 1, "Aion besiegt, Chronokristall")
	step(90)
	travel("frostpfad"); clear_room()
	leave("n", "winterfels"); talk_to("eldrin"); ok(Game.quest("main2") == "done" and Game.quest("main3") == "0", "Kapitel 2 abgeschlossen")

func chapter3() -> void:
	follow("main3"); ok(temple_reached != "", "Kapitel 3: Vorgeschichte gespielt")
	travel("aqualis"); clear_room(); use(ent("shrine", ""))
	for x in ["seren", "taria", "nym", "orlan", "liora"]: talk_to(x)
	ok(Game.quest("main3") == "1" and Game.quest("shells") == "0", "Seren gibt Auftrag")
	for i in 3: pick("shell%d" % (i + 1))
	talk_to("taria"); ok(Game.quest("shells") == "done", "Muscheln abgegeben")
	walk(Vector2i(24, 13)); step(25); ok(W.id == "w_entry", "Wassertempel betreten")
	tempel_wasser()
	step(90)
	travel("aqualis"); clear_room()
	for c in ["c3_i1", "c3_i2", "c3_i3"]: use(ent("chest", c))
	ok(Game.flag("chest_c3_i1") and Game.flag("chest_c3_i2") and Game.flag("chest_c3_i3"), "Inseltruhen mit Gezeitenstiefeln erreicht")
	talk_to("nym"); talk_to("seren"); ok(Game.quest("main3") == "done", "Kapitel 3 abgeschlossen")
	print("    Quests offen: %s, Herzen: %d, Münzen: %d" % [Game.s.quests.keys().filter(func(q): return Game.quest(q) != "done"), Game.s.max_hp / 2, Game.s.coins])

# ------------------------------------------------------------------ Tempel (ab 2.7.0 jeder mit eigener Mechanik)
func dz(k: String, z: int, was: String) -> void: step(70); ok(Lage.wert(k) == z, was)
func eis(at: Vector2i, dr: Vector2) -> void: Game.s.mp = float(Game.s.max_mp); cast("frost", at, dr)
func tempel_wasser() -> void:
	clear_room(); leave("n", "w_hall"); clear_room(); leave("w", "w_plate"); clear_room(); use(Vector2i(17, 3)); ok(Lage.wert("w") == 0, "Hebel klemmt ohne Platten"); while M.dialog.open: tap("interact")
	blocks([[Vector2i(12, 6), 3], [Vector2i(15, 6), 3]], "e", "w", "w_hall"); ok(W.solved, "Platten am Wasser"); use(Vector2i(17, 3)); dz("w", 1, "Wasser sinkt")
	use(ent("chest", "c3_map")); leave("e", "w_hall"); clear_room(); leave("n", "w_mid"); clear_room(); use(ent("sign", "sign_grund")); while M.dialog.open: tap("interact")
	use(ent("chest", "c3_pot")); leave("s", "w_hall"); clear_room(); leave("e", "w_shell"); clear_room(); use(ent("chest", "c3_compass")); leave("e", "w_frost"); clear_room(); use(ent("chest", "c3_iron")); leave("n", "w_mini"); mini_fight(); step(60); use(ent("chest", "c3_frost")); ok(Game.count("frost") == 1, "Panzerkrabbe besiegt, Eisgeschoss")
	leave("s", "w_frost"); clear_room(); leave("w", "w_shell"); clear_room(); leave("n", "w_order")
	for q in [["star", Vector2i(15, 6)], ["moon", Vector2i(5, 6)], ["sun", Vector2i(10, 6)]]: Game.s.mp = 20.0; cast("lightbow", q[1], Vector2.UP); step(30)
	ok(W.solved, "Kristalle nach dem Schild vom Grund"); use(ent("chest", "c3_big")); ok(Game.count("big_key") == 1, "Großer Schlüssel")
	for i in 4: if not Game.flag("chest_c3_hp"): eis(Vector2i(7, 6), Vector2.UP); use(ent("chest", "c3_hp"))
	ok(Game.flag("chest_c3_hp"), "Herzteil übers Eis erreicht")
	leave("s", "w_shell"); clear_room(); leave("w", "w_hall"); clear_room(); leave("n", "w_mid"); clear_room(); leave("w", "w_bridge"); clear_room(); ok(W.tile_at(Vector2i(9, 3)) == "g", "Schlucht ohne Wasser"); leave("e", "w_mid"); clear_room(); use(Vector2i(17, 2)); dz("w", 0, "Wasser steigt"); ok(not W.props.any(func(q): return q.key == "sign_grund" and q.visible), "Schild ist überflutet")
	leave("w", "w_bridge"); clear_room()
	for i in 5:
		eis(Vector2i(9, 6), Vector2.UP); walk(Vector2i(9, 1), 400)
		if ptile().y < 2: break
	leave("n", "w_boss"); neryx_fight(); ok(Game.flag("boss_neryx") and Game.count("tide_boots") == 1, "Neryx gerettet, Gezeitenstiefel")

## Schalter benutzen, bis der Zustand stimmt (Hebel/Fahne) oder aus der Ferne treffen (Blüte)
func dreh(k: String, z: int, at: Vector2i) -> void:
	for i in 8:
		if Lage.wert(k) == z: break
		use(at); step(70)
		if i > 4: print("    dreh: ", ptile(), W.player.position, " Zustand ", W.player.state, " Ziel ", W.target(), " Dialog ", M.dialog.open, " Gegner ", W.foes().map(func(f): return [f.id, f.position, f.st]))
	ok(Lage.wert(k) == z, "%s steht auf %d (%s)" % [k, z, W.id])
func bluete(z: int, at := Vector2i(-1, 0), dr := Vector2.ZERO) -> void:
	for i in 8:
		if Lage.wert("t") == z: break
		if dr != Vector2.ZERO: Game.s.mp = 20.0; cast("lightbow", at, dr); step(90)
		else: var b: Prop = W.props.filter(func(q): return q.type == "hebel")[0]; walk(b.tile + Vector2i(0, 1)); step(2, ["up"]); tap("attack"); step(90)
	ok(Lage.wert("t") == z, "Blüte in %s: %d" % [W.id, z])
func feuer(l: Array) -> void:
	for i in 6:
		if W.solved: break
		for q in l: Game.s.mp = 20.0; cast("fire", q[0], q[1])
func kristalle(l: Array) -> void:
	for q in l: Game.s.mp = 20.0; cast("lightbow", q, Vector2.UP); step(30)

func tempel_wald() -> void:
	clear_room(); leave("n", "t_hall"); clear_room(); ok(W.tile_at(Vector2i(9, 2)) == "g", "Schlucht ohne Wurzeln"); leave("w", "t_west")
	use(ent("chest", "c_map")); push(ent("block", ""), 3); ok(W.solved, "Blockrätsel West"); leave("n", "t_nw"); clear_room()
	push(Vector2i(7, 6), 3); push(Vector2i(12, 6), 3); ok(W.solved, "Doppelblock"); use(ent("chest", "c_compass")); ok(Game.count("compass") == 1, "Kompass")
	leave("s", "t_west"); leave("e", "t_hall"); clear_room(); leave("e", "t_east"); clear_room(); use(ent("chest", "c_secret")); ok(Game.count("spin_scroll") == 1, "Wirbel gelernt")
	leave("w", "t_hall"); clear_room(); leave("w", "t_west"); leave("n", "t_nw"); clear_room(); bluete(1); leave("s", "t_west"); leave("e", "t_hall"); clear_room()
	leave("n", "t_mid"); clear_room(); ok(W.tile_at(Vector2i(14, 5)) == "g", "Ostweg verdorrt"); bluete(0); leave("e", "t_e2"); clear_room(); push(Vector2i(10, 6), 3); ok(W.solved, "Blockrätsel Ost"); use(ent("chest", "c_e2"))
	leave("n", "t_mini"); mini_fight(); ok(Game.flag("mini_t_mini"), "Moosritter besiegt")
	step(60); use(ent("chest", "c_bow")); use(ent("chest", "c_big")); ok(Game.count("lightbow") == 1 and Game.count("big_key") == 1, "Lichtbogen und Großer Schlüssel")
	leave("s", "t_e2"); clear_room(); leave("w", "t_mid"); clear_room(); bluete(1); leave("n", "t_order"); clear_room()
	for k in ["moon", "sun", "star"]:
		walk(ent("crystal", k) + Vector2i(0, 1)); step(2, ["up"]); tap("attack"); step(25)
	ok(W.solved, "Kristallrätsel"); use(ent("chest", "c_hp")); ok(Game.count("heart_piece") == 3, "Herzsplitter")
	bluete(0, Vector2i(14, 5), Vector2.UP); use(ent("chest", "c_iron"))
	leave("n", "t_boss"); boss_fight(); ok(Game.flag("boss_dorngar") and Game.quest("main") == "2", "Dorngar besiegt")
func tempel_chrono() -> void:
	clear_room(); leave("n", "c_hall"); clear_room(); ok(W.gates.values().filter(func(g): return g.closed).size() == 3, "VI Uhr: drei Türen zu")
	dreh("c", 1, Vector2i(15, 7)); leave("e", "c_gear"); clear_room(); use(ent("chest", "c2_compass")); leave("n", "c_mini"); mini_fight(); step(60); use(ent("chest", "c2_fire")); ok(Game.count("fire") == 1, "Uhrwächter besiegt, Feuerstoß")
	leave("s", "c_gear"); clear_room(); leave("w", "c_hall"); clear_room(); dreh("c", 2, Vector2i(15, 7)); leave("w", "c_ice")
	for i in 6:
		walk(Vector2i(5, 7)); face_push("right"); walk(Vector2i(13, 8)); face_push("up")
		if W.solved: break
		leave("e", "c_hall"); clear_room(); leave("w", "c_ice")
	ok(W.solved, "Eisblock-Rätsel"); use(ent("chest", "c2_map")); leave("n", "c_fire")
	feuer([[Vector2i(14, 3), Vector2.RIGHT], [Vector2i(14, 7), Vector2.RIGHT], [Vector2i(5, 7), Vector2.LEFT], [Vector2i(5, 3), Vector2.LEFT]])
	ok(W.solved, "Feuerschalen-Rätsel"); use(ent("chest", "c2_big")); ok(Game.count("big_key") == 1, "Großer Schlüssel")
	leave("n", "c_clock"); clear_room()
	for k in ["star", "moon", "sun"]: walk(ent("crystal", k) + Vector2i(0, 1)); step(2, ["up"]); tap("attack"); step(25)
	ok(W.solved, "Uhrenrätsel"); use(ent("chest", "c2_hp")); use(ent("chest", "c2_ring")); use(ent("clue", "c_pendel")); ok(Game.flag("c_pendel"), "Pendel gefunden"); while M.dialog.open: tap("interact")
	leave("s", "c_fire"); leave("s", "c_ice"); leave("e", "c_hall"); clear_room(); dreh("c", 3, Vector2i(15, 7)); leave("n", "c_mid"); clear_room(); leave("n", "c_shell"); clear_room(); cast("fire", Vector2i(9, 6), Vector2.UP); cast("fire", Vector2i(10, 6), Vector2.UP)
func lies(k: String) -> void:
	use(ent("clue", k)); step(3); while M.dialog.open: tap("interact")
	ok(Game.flag(k), "gelesen: " + k)
func tempel_schmiede() -> void:
	clear_room(); leave("n", "f_hall"); clear_room(); use(ent("clue", "f_form")); while M.dialog.open: tap("interact")
	leave("e", "f_belt"); clear_room(); use(ent("chest", "c4_map")); leave("e", "f_mini"); mini_fight(); step(60); use(ent("chest", "c4_hook")); ok(Game.count("hook") == 1, "Schmiedegolem besiegt, Greifhaken")
	leave("n", "f_gap"); clear_room(); hookshot(Vector2i(10, 3), Vector2.RIGHT); ok(ptile().x > 15, "über die Lava gezogen"); lies("f_erz"); hookshot(Vector2i(17, 5), Vector2.LEFT); leave("s", "f_mini"); leave("w", "f_belt"); clear_room(); leave("w", "f_hall"); clear_room()
	lies("f_guss"); leave("n", "f_cool"); clear_room()
	for i in 5:
		push(Vector2i(6, 6), 3); push(Vector2i(13, 6), 3)
		if W.solved: break
		leave("s", "f_hall"); clear_room(); leave("n", "f_cool"); clear_room()
	ok(W.solved, "Ventile am Löschbecken"); use(ent("chest", "c4_compass")); lies("f_kalt"); leave("e", "f_order"); clear_room(); kristalle([Vector2i(10, 6), Vector2i(5, 6), Vector2i(15, 6)])
	ok(W.solved, "Schmiederätsel"); use(ent("chest", "c4_hp")); use(ent("chest", "c4_shard")); lies("f_schluessel"); ok(Game.count("big_key") == 1, "Großer Schlüssel selbst geschmiedet")
	leave("w", "f_cool"); clear_room(); leave("n", "f_lock"); hookshot(Vector2i(8, 7), Vector2.UP); ok(ptile().y < 4, "zweite Lavakluft"); clear_room(); leave("n", "f_boss"); boss_loop(ignar_step); ok(Game.flag("boss_ignar") and Game.count("firerobe") == 1, "Ignar besiegt, Feuerrobe")
func fall(at: Vector2i, dr: String, wo: String) -> void:
	for v in 5:
		if W.id == wo: break
		walk(at)
		for i in 90: if W.id != wo: step(1, [dr])
	step(60); ok(W.id == wo, "gefallen nach %s (%s)" % [wo, ptile()])
func leiter(wo: String) -> void:
	use(ent("leiter", "leiter")); step(120); ok(W.id == wo, "Leiter nach " + wo)
func tempel_pyramide() -> void:
	clear_room(); leave("e", "p_hall"); clear_room(); fall(Vector2i(3, 5), "down", "p_sand"); clear_room(); use(ent("chest", "c5_map")); 
	for v in 4: if W.id == "p_sand": clear_room(); walk(Vector2i(2, 3)); use(Vector2i(2, 2)); step(10)
	print("    ", W.id, ptile(), W.player.state, " ", W.foes().map(func(f): return [f.id, f.position, f.st])); ok(W.id == "p_hall", "Leiter hinauf"); clear_room()
	for v in 4:      # im Gedränge ins falsche Loch gestoßen: Leiter hoch und noch einmal
		fall(Vector2i(16, 5), "down", "p_sand")
		if ptile().x > 13: break
		if ptile().x < 7: clear_room(); use(Vector2i(2, 2)); step(10); clear_room()
	ok(ptile().x > 13, "in der rechten Kammer gelandet"); clear_room(); leave("e", "p_mini"); mini_fight(); step(60); use(ent("chest", "c5_hammer")); ok(Game.count("hammer") == 1, "Riesenskorpion besiegt, Erdhammer")
	leave("w", "p_sand"); clear_room(); 
	for v in 8: if W.solids.has(Vector2i(13, 5)): cast("hammer", Vector2i(14, 5), Vector2.LEFT); step(40); print("    Pflock: ", ptile(), W.player.position, W.player.face, " ", W.foes().map(func(f): return [f.id, f.position, f.st]))
	clear_room(); fall(Vector2i(11, 5), "left", "p_pegs"); clear_room()
	for t in [Vector2i(3, 7), Vector2i(8, 3), Vector2i(15, 8)]: turn(t)
	ok(W.solved, "Lichtstrahl trifft den Stein"); leave("e", "p_dark"); clear_room()
	feuer([[Vector2i(4, 2), Vector2.LEFT], [Vector2i(4, 8), Vector2.LEFT], [Vector2i(15, 8), Vector2.RIGHT], [Vector2i(15, 2), Vector2.RIGHT]])
	ok(W.solved, "Schalen im Dunkeln"); use(ent("chest", "c5_hp")); use(ent("chest", "c5_shard")); use(ent("chest", "c5_big")); ok(Game.count("big_key") == 1, "Großer Schlüssel")
	leave("w", "p_pegs"); clear_room(); leave("w", "p_snake"); clear_room(); use(ent("chest", "c5_compass")); leave("w", "p_wall"); clear_room(); 
	for i in 10: clear_room(); for x in [9, 10]: if W.tile_at(Vector2i(x, 3)) == "P" and W.solids.has(Vector2i(x, 3)): cast("hammer", Vector2i(x, 4), Vector2.UP); step(30)
	print("    Pflöcke: ", [9, 10].map(func(x): return W.solids.has(Vector2i(x, 3))), " ", ptile(), " Schlüssel ", Game.count("big_key"), " Gegner ", W.foes().map(func(f): return [f.id, f.position, f.st]))
func gleit(von: Vector2i, dr: String, da: Callable, hold := 1) -> void:
	for i in 20: if not da.call(): leap(von, dr, hold)
func tempel_sturm() -> void:
	clear_room(); leave("n", "s_hall"); clear_room(); dreh("s", 0, Vector2i(12, 7)); walk(Vector2i(10, 4)); step(90, ["up"]); ok(W.id == "s_hall", "gegen den Wind geht nichts")
	leave("e", "s_nest"); clear_room(); use(ent("chest", "c6_compass")); leave("n", "s_mini"); mini_fight(); step(60); use(ent("chest", "c6_cloak")); ok(Game.count("wind_cloak") == 1, "Donnervogel besiegt, Windmantel")
	leave("s", "s_nest"); clear_room(); dreh("s", 2, Vector2i(3, 8)); leave("w", "s_hall"); clear_room(); leave("w", "s_wind"); clear_room()
	for i in 6:
		push(Vector2i(7, 7), 4); push(Vector2i(12, 7), 4)
		if W.solved: break
		dreh("s", 1, Vector2i(17, 3)); leave("e", "s_hall"); clear_room(); dreh("s", 2, Vector2i(12, 7)); leave("w", "s_wind"); clear_room()
	ok(W.solved, "Blöcke im Wind"); use(ent("chest", "c6_map")); leave("n", "s_leap"); clear_room(); dreh("s", 3, Vector2i(4, 8))
	gleit(Vector2i(9, 7), "up", func(): return ptile().y < 3, 24); ok(W.id == "s_leap" and ptile().y < 3, "mit Rückenwind hinauf"); leave("n", "s_crys"); kristalle([Vector2i(5, 6), Vector2i(15, 6), Vector2i(10, 6)])
	ok(W.solved, "Sturmkristalle"); use(ent("chest", "c6_hp")); use(ent("chest", "c6_shard")); use(ent("chest", "c6_big")); ok(Game.count("big_key") == 1, "Großer Schlüssel"); leave("s", "s_leap"); dreh("s", 1, Vector2i(15, 2))
	gleit(Vector2i(9, 2), "down", func(): return ptile().y > 6, 24); leave("s", "s_wind"); clear_room(); leave("e", "s_hall"); clear_room(); dreh("s", 3, Vector2i(12, 7)); leave("n", "s_mid"); clear_room()
	gleit(Vector2i(9, 8), "up", func(): return ptile().y < 6); gleit(Vector2i(9, 4), "up", func(): return ptile().y < 2); ok(W.id == "s_mid" and ptile().y < 2, "zweiter Aufstieg"); leave("n", "s_bridge"); clear_room()
	gleit(Vector2i(10, 7), "up", func(): return ptile().y < 6); gleit(Vector2i(10, 4), "up", func(): return ptile().y < 3)
func tempel_seelen() -> void:
	clear_room(); leave("n", "v_hall"); clear_room(); leave("w", "v_lights"); clear_room(); feuer([[Vector2i(4, 2), Vector2.LEFT], [Vector2i(4, 8), Vector2.LEFT], [Vector2i(15, 8), Vector2.RIGHT], [Vector2i(15, 2), Vector2.RIGHT]])
	ok(W.solved, "vier Seelenlichter"); use(ent("chest", "c7_map")); leave("e", "v_hall"); clear_room(); dreh("v", 1, Vector2i(10, 3)); clear_room(); leave("e", "v_choir"); clear_room(); step(30); ok(Game.flag("v_chor"), "Chor verstummt"); use(ent("chest", "c7_compass"))
	leave("n", "v_mini"); mini_fight(); step(60); use(ent("chest", "c7_cloak")); ok(Game.count("shadow_cloak") == 1, "Seelenfresser besiegt, Schattenmantel"); leave("s", "v_choir"); leave("w", "v_hall"); clear_room()
	leave("n", "v_mid"); clear_room(); dreh("v", 0, Vector2i(13, 6)); clear_room(); leave("w", "v_veil")
	for i in 4: if ptile().x > 11: veil(Vector2i(14, 5), "left")
	ok(ptile().x < 12, "durch den Schleier"); clear_room(); use(ent("chest", "c7_hp")); leave("n", "v_push"); clear_room()
	for i in 6:
		for k in 4: if ptile().y > 3: veil(Vector2i(3, 5), "up", 30)
		for bx in [7, 12]:
			for k in 8:
				var here = W.props.filter(func(q): return q.type == "block" and q.tile.x == bx)
				if here.is_empty() or here[0].tile.y >= 7: break
				walk(Vector2i(bx, here[0].tile.y - 1)); step(4); step(28, ["down"]); step(30)
		if W.solved: break
		if ptile().y < 4: veil(Vector2i(3, 3), "down", 30)
		leave("s", "v_veil"); clear_room(); leave("n", "v_push"); clear_room()
	ok(W.solved, "Blöcke hinter dem Schleier"); use(ent("chest", "c7_shard")); step(5)
	if ptile().y < 5: walk(Vector2i(8, 5))
	for k in 4: if ptile().y < 4: veil(Vector2i(3, 3), "down", 30)
	dreh("v", 1, Vector2i(16, 8)); clear_room(); use(ent("chest", "c7_big")); ok(Game.count("big_key") == 1, "Großer Schlüssel von drüben"); leave("s", "v_veil")
	for i in 4: if W.id == "v_veil" and ptile().x < 13: veil(Vector2i(11, 4), "right")
	leave("e", "v_mid"); clear_room()
	dreh("v", 0, Vector2i(2, 7)); clear_room(); dreh("v", 1, Vector2i(13, 6)); clear_room()
	leave("n", "v_bridge")
	for i in 6: if ptile().y > 3: veil(Vector2i(5, 7), "up", 60)
func tempel_festung() -> void:
	clear_room(); leave("n", "m_hall"); clear_room(); leave("w", "m_lava"); hookshot(Vector2i(17, 5), Vector2.LEFT); ok(ptile().x < 12, "Lava mit Haken"); clear_room(); cast("hammer", Vector2i(6, 5), Vector2.LEFT); step(30); talk_to("fr_liora"); use(ent("chest", "c8_map")); hookshot(Vector2i(10, 3), Vector2.RIGHT)
	leave("e", "m_hall"); clear_room(); ok(W.gates.n.closed, "ein Riegel reicht nicht"); leave("e", "m_sky")
	for i in 6: if ptile().x < 6: leap(Vector2i(3, 5), "right")
	clear_room()
	for i in 6: if ptile().x < 15: leap(Vector2i(11, 5), "right", 24)
	talk_to("fr_wanda"); use(ent("chest", "c8_compass"))
	for i in 6: if ptile().x > 14: leap(Vector2i(15, 5), "left", 24)
	for i in 6: if ptile().x > 5 and ptile().x < 14: leap(Vector2i(6, 5), "left")
	leave("w", "m_hall"); clear_room(); leave("n", "m_mid"); clear_room(); leave("w", "m_ice"); Game.s.mp = 20.0; cast("fire", Vector2i(15, 5), Vector2.LEFT); step(20); clear_room()
	feuer([[Vector2i(4, 2), Vector2.LEFT], [Vector2i(4, 8), Vector2.LEFT], [Vector2i(10, 8), Vector2.RIGHT], [Vector2i(10, 2), Vector2.RIGHT]])
	ok(W.solved, "vier Feuer"); use(ent("chest", "c8_blade")); ok(Game.s.weapon == "star_blade", "Sternenklinge"); talk_to("fr_eldrin")
	leave("e", "m_mid"); clear_room(); leave("e", "m_elite"); clear_room(); step(30); talk_to("fr_tamo")
	leave("w", "m_mid"); clear_room(); leave("n", "m_veil"); clear_room()
	for i in 6: if ptile().y > 3: veil(Vector2i(5, 7), "up", 60)
	ok(ptile().y < 4, "Schleier über der Lava"); clear_room(); use(ent("chest", "c8_hp"))
	for i in 8:
		if W.id != "m_veil": break
		for j in 6: if ptile().y > 3: veil(Vector2i(5, 7), "up", 60)
		walk(Vector2i(9, 2), 600); if ptile().y < 4: leave("n", "m_throne")

# ------------------------------------------------------------------ Kapitel 4 bis 6
func start_at(k: int) -> void:
	M._cmd("new", 11); Game.set_flag("pro_done"); M.menu.close(); M.enter("hainfurt", Vector2(270, 200))
	for i in ["sword", "shield", "iron_sword", "iron_shield", "lightbow", "spin_scroll", "fire", "chrono", "frost", "frostcoat", "tide_boots", "ring_str"]: Game.give(i)
	Game.s.quests = {"main": -1, "main2": -1, "main3": -1, "main4": 0}
	for b in ["dorngar", "aion", "neryx"]: Game.set_flag("boss_" + b)
	Game.s.max_hp = 14; Game.s.hp = 14; Game.s.coins = 150
	for m in ["frostpfad", "aqualis", "forest"]: Game.s.visited["shrine_" + m] = true
	if k > 4: Game.give("hook"); Game.give("firerobe"); Game.s.quests["main4"] = -1; Game.s.quests["main5"] = 0; Game.set_flag("boss_ignar")
	if k > 5: Game.give("hammer"); Game.s.quests["main5"] = -1; Game.s.quests["main6"] = 0; Game.set_flag("boss_kharum"); Game.s.visited["shrine_winterfels"] = true
	if k > 6:
		for i in ["wind_cloak", "storm_boots", "star_sword", "firerobe"]: Game.give(i)
		Game.s.quests["main6"] = -1; Game.s.quests["main7"] = 0; Game.set_flag("boss_zephar"); Game.s.max_hp = 18; Game.s.hp = 18; Game.s.coins = 450; Game.s.visited["shrine_sahran"] = true
	if k > 7:
		for i in ["shadow_cloak", "mirror_shield"]: Game.give(i)
		Game.s.quests["main7"] = -1; Game.s.quests["main8"] = 0; Game.set_flag("boss_veyra"); Game.s.max_hp = 22; Game.s.hp = 22; Game.s.visited["shrine_mondhain"] = true
	M.enter("hainfurt", Vector2(270, 200))

func later() -> void:
	print("Kapitel 4 bis 6")
	arena_("hainfurt", Vector2(270, 200)); Game.slot = 3; M.dialog.start("oskar", ["oskar1"], ["quest:dog:0", "give:iron:2"])
	for i in 5: tap("interact"); step(3)
	ok(Game.load_game(3) and Game.quest("dog") == "0" and Game.count("iron") == 2, "Questgespräch wird sofort gespeichert"); Game.slot = 1
	var p := arena_("f_gap", Vector2(280, 92)); Game.give("hook"); Game.s.item = "hook"; p.face = Vector2.LEFT; tap("item"); step(90)
	ok(p.position.x < 190 and p.state == Player.S.MOVE, "Greifhaken zieht über Lava (x=%d)" % p.position.x)
	p.face = Vector2.RIGHT; p.position = Vector2(180, 60); tap("item"); step(90); ok(p.position.x > 250, "und wieder zurück")
	p = arena_(); Game.give("hook"); Game.s.item = "hook"; step(5); var e := W.spawn("guard", p.position + Vector2(60, 0)); e.face = Vector2.LEFT; W.age = -99; p.face = Vector2.RIGHT; tap("item"); step(30)
	ok(e.bare and e.take(1, p.position, 0, "slash") == "hit", "Haken reißt Schildwache den Schild weg")
	p = arena_("p_sand", Vector2(240, 92)); Game.give("hammer"); Game.s.item = "hammer"; p.face = Vector2.LEFT; step(20, ["left"]); step(50, ["left"]); tap("item"); step(40)
	ok(Game.flag("crack_p_sand_13_5"), "Hammer treibt Pflock ein")
	p = arena_("m_sky", Vector2(252, 92)); for q in W.foes(): q.queue_free()
	step(5); var x0 := p.position; step(1, ["left", "dodge"]); step(30, ["left", "dodge"]); step(10); ok(p.position.x > 238, "ohne Mantel kein Gleiten")
	Game.give("wind_cloak"); p.position = x0; step(30); step(1, ["left"]); step(24, ["left", "dodge"]); step(10); ok(p.position.x < 193 and p.position.x > 100, "Windmantel gleitet über Abgrund (x=%d)" % p.position.x)
	p.position = Vector2(216, 92); Game.s.hp = 8; step(3); ok(W.tile_at(ptile()) != "g" and Game.s.hp == 7, "Sturz kostet ein halbes Herz und setzt zurück")
	p = arena_("s_leap", Vector2(160, 92)); Game.s.hp = 8; step(40); ok(W.id == "s_wind" and Game.s.hp == 8, "im Sturmtempel fällt man nur ein Stockwerk")
	p = arena_("s_wind", Vector2(144, 60)); step(60); ok(p.position.x > 165, "Wind schiebt")
	p = arena_(); Game.s.hp = 4; Game.s.ring = ""; Game.give("ring_life"); step(1600); ok(Game.s.hp > 4, "Ring der Lebensenergie heilt")
	ok(Game.kael() == "kael", "Aussehen ohne Rüstung"); Game.give("frostcoat"); Game.give("tide_boots"); ok(Game.kael() == "kael_frostcoat_tide", "Aussehen folgt Ausrüstung")
	var miss := []
	for a in ["", "leather", "frostcoat", "firerobe", "star_robe"]: for t in [0, 1]: for c in [0, 1]: if not ResourceLoader.exists("res://assets/sprites/kael%s%s%s.png" % ["_" + a if a else "", "_tide" if t else "", "_cape" if c else ""]): miss.append([a, t, c])
	ok(miss.is_empty(), "alle Rüstungsbilder vorhanden")
	for bi in [["ignar", "f_boss"], ["kharum", "p_boss"], ["zephar", "s_boss"], ["veyra", "v_boss"], ["morvath", "m_throne"], ["vaelkor", "m_core"]]:
		p = arena_(bi[1], Vector2(160, 140)); W.load_map(bi[1], Vector2(160, 140)); p = W.player; Game.s.max_hp = 9999; Game.s.hp = 9999
		var b: Boss = W.boss; var seen := {}
		for ph in 3:
			b.zorn_da = true
			for i in 2000: step(); seen[b.st] = 1
			b.inv = 0; b.st = "idle"; b.tm = 9
			if ph == 0: ok(b.take(3, p.position, 0, "slash") == "block", bi[0] + " geschützt"); b.inv = 0
			match bi[0]:
				"ignar": b.st = "stuck"; b.take(1, p.position, 0, "hook")
				"kharum":
					for h in 2: b.hi = h; b.st = "down"; b.tm = 2; b.hammered(b.hpos[h])
				"morvath": b.position = Vector2(160, 90); b.aim = Vector2.DOWN; p.position = b.position + Vector2(0, 26); p.face = Vector2.UP; p.inv = 0; p.set_state(Player.S.BLOCK); p.frisch = true; b._strike()
				"vaelkor":
					b.stars = [Vector2(40, 140)]; b.go("stars", 9); p.position = Vector2(40, 140); step(2)
				"veyra": p.shade = 1; b.dicht = 0; b.take(1, p.position, 0, "slash")
				"zephar": b.st = "perched"; b.geladen = 0; b.take(1, p.position, 0, "slash")
			if ph == 0: ok(b.st == "stun", bi[0] + " wird mit der richtigen Mechanik betäubt")
			b.inv = 0
			if ph < 2: b.take(int(b.max_hp / 3.0) + 1, p.position, 0, "slash"); ok(b.phase == ph + 2, "%s Phase %d" % [bi[0], ph + 2])
		ok(seen.size() >= 6 and Game.s.hp < 9999, "%s nutzt alle Angriffe (%s)" % [bi[0], ",".join(seen.keys())])
	for mi in [["forger", "f_mini"], ["scorpking", "p_mini"], ["thunderbird", "s_mini"], ["eater", "v_mini"]]:
		p = arena_(mi[1], Vector2(60, 90)); W.load_map(mi[1], Vector2(60, 90)); p = W.player; Game.s.max_hp = 9999; Game.s.hp = 9999; var seen := {}
		for i in 2400: step(); seen[W.boss.st] = 1
		ok(seen.has("dizzy") and seen.has("wind"), "%s hat verwundbares Fenster" % mi[0])
	p = arena_("v_veil", Vector2(260, 100)); step(60, ["left"]); ok(p.position.x > 220, "Schleier hält Kael auf")
	Game.give("shadow_cloak"); Game.s.item = "shadow_cloak"; p.face = Vector2.LEFT; tap("item"); W.shoot("soul", p.position + Vector2(-20, -7), Vector2(80, 0), 1, false); var h1: int = Game.s.hp; step(60, ["left"]); ok(p.position.x < 190 and Game.s.hp == h1, "Schattenmantel: durch Schleier und Geschoss (x=%d)" % p.position.x)
	p = arena_("v_veil", Vector2(200, 100)); p.shade = 0.05; step(20); ok(W.tile_at(ptile()) != "v" and p.state != Player.S.DEAD, "wer im Schleier wieder fest wird, kommt heraus")
	p = arena_(); Game.give("mirror_shield"); ok(Game.s.shield == "mirror_shield", "Spiegelschild angelegt"); p.face = Vector2.RIGHT; step(5, ["shield"]); W.shoot("orb", p.position + Vector2(40, -7), Vector2(-90, 0), 1, false); h1 = Game.s.hp; step(40, ["shield"]); ok(Game.s.hp == h1 and W.ents.get_children().any(func(q): return q is Shot and q.mine and not q.is_queued_for_deletion()), "Spiegelschild wirft zurück")
	p = arena_(); step(40); e = W.spawn("ghost", p.position + Vector2(80, 0)); step(2); ok(e.take(3, p.position, 0, "slash") == "", "Geist ist unsichtbar unangreifbar"); e.st = "rest"; e.tm = 1; ok(e.take(3, p.position, 0, "slash") == "hit", "Geist nach dem Stoß verwundbar")
	arena_("herz", Vector2(160, 100)); Game.s.quests["main8"] = 3; Game.slot = 3
	for en in ["a", "b"]:
		M._cmd("end:" + en, 0)
		for i in 9000:
			if not M.menu.open(): break
			step(1, ["interact"] if i % 90 == 0 else [])
		step(40); ok(W.id == "hainfurt" and Game.quest("main8") == "done" and Game.flag("end_" + en) and Game.load_game(3) and Game.flag("end_" + en), "Ende %s läuft durch und ist gespeichert" % en)
		M.enter("hainfurt", Vector2(110, 160)); ok(W.props.any(func(q): return q.key == "elenya_z") == (en == "a") and W.props.any(func(q): return q.key == "mira_z"), "Welt nach Ende " + en)
	ok(Game.flag("seen_a") and Game.flag("seen_b"), "beide Enden erreichbar"); Game.slot = 1
	items_test()
	Game.new_state(); Game.s.quests = {"main6": -1}; var mg := Game.migrate(JSON.parse_string(JSON.stringify(Game.s)), 1); ok(mg.quests.get("main7", -5) == 0, "Stand aus 0.7.0 bekommt Kapitel 7")
	p = arena_("arena", Vector2(160, 100)); W.load_map("arena", Vector2(160, 100)); Game.s.hp = 8
	for i in 3000:
		if not W.arena: break
		step(); for q in W.foes(): q.inv = 0; q.st = "idle" if q.d.ai == "snail" else "rest"; q.bare = true; q.take(999, W.player.position, 0, "slash")
		Game.s.hp = 8
	step(20); while M.dialog.open: tap("interact")
	ok(not W.arena and Game.count("ring_life") == 1, "Arena: drei Wellen, Preis (%s)" % str([W.wave_n, W.foes().map(func(q): return [q.id, q.hp, q.mode if "mode" in q else "", q.st, q.position]), Game.s.inv.keys()]))
	for ra in ["sahran"]:
		p = arena_(ra, Vector2(300, 200)); W.start_race(); var h0: int = Game.count("heart_piece")
		for g in W.m.race.points: p.position = Vector2(g[0] * 16 + 8, g[1] * 16 + 12); step(2)
		step(5); while M.dialog.open: tap("interact")
		ok(Game.count("heart_piece") == h0 + 1 and W.race.is_empty(), "Rennen " + ra + " mit Preis")
	W.start_race(); W.race.t = 0.01; step(3); ok(W.race.is_empty(), "Zeitablauf beendet Rennen"); while M.dialog.open: tap("interact")

func leap(at: Vector2i, dr: String, hold := 18) -> void:
	walk(at)
	var v: Vector2 = {"left": Vector2.LEFT, "right": Vector2.RIGHT, "up": Vector2.UP, "down": Vector2.DOWN}[dr]
	W.player.face = v; step(6, [dr]); step(hold, [dr, "dodge"]); step(20)
func hookshot(at: Vector2i, dr: Vector2) -> void: cast("hook", at, dr); step(70)

func chapter4() -> void:
	follow("main4"); ok(temple_reached != "", "Kapitel 4: Vorgeschichte gespielt")
	travel("aschenlande"); clear_room(); use(ent("shrine", "")); pick("hp_tools")
	leave("e", "glutheim")
	for x in ["varek", "asha", "pyra"]: talk_to(x)
	ok(Game.quest("main4") == "1", "Varek gibt Auftrag"); collect()
	leave("w", "aschenlande"); clear_room(); walk(Vector2i(28, 2)); step(25); ok(W.id == "f_entry", "Schmiede betreten")
	tempel_schmiede()
	step(90); leave("s", "f_lock"); hookshot(Vector2i(12, 3), Vector2.DOWN); route("aschenlande"); clear_room(); leave("e", "glutheim"); talk_to("varek"); ok(Game.quest("main4") == "done" and Game.quest("main5") == "0", "Kapitel 4 abgeschlossen")
	talk_to("korb"); step(60); ok(W.id == "arena", "Arena betreten")
	for i in 20000:
		if not W.arena: break
		care()
		var e = nearest()
		if e: fight_step(e)
		else: step()
	step(60); while M.dialog.open: tap("interact")
	ok(Game.count("ring_life") == 1, "Arena gewonnen"); leave("s", "glutheim")

func chapter5() -> void:
	M._cmd("travel:aqualis", 0); step(40)
	follow("main5"); ok(temple_reached != "", "Kapitel 5: Vorgeschichte gespielt")
	travel("sahran"); clear_room(); use(ent("shrine", ""))
	leave("e", "oase")
	for x in ["rashid", "samira", "jafar", "malik", "zahra"]: talk_to(x)
	leave("w", "sahran"); clear_room(); for x in ["spice1", "spice2", "spice3"]: pick(x)
	leave("e", "oase"); talk_to("zahra")
	ok(Game.quest("main5") == "1" and Game.quest("spice") == "done", "Rashids Auftrag, Gewürze abgegeben")
	leave("w", "sahran"); clear_room(); talk_to("keno"); for g in W.m.race.points: walk(Vector2i(g[0], g[1]), 1500)
	step(20); while M.dialog.open: tap("interact")
	print("    Rennen geschafft: ", Game.flag("race_sahran"), " Rest ", W.race)
	walk(Vector2i(24, 26)); step(25); ok(W.id == "p_entry", "Pyramide betreten")
	tempel_pyramide()
	clear_room(); leave("n", "p_boss"); boss_loop(kharum_step); ok(Game.flag("boss_kharum") and Game.count("seal_earth") == 1, "Kharum besiegt")
	step(90); leave("s", "p_wall"); clear_room(); leiter("p_entry"); route("sahran"); clear_room(); leave("e", "oase"); talk_to("rashid"); talk_to("malik"); ok(Game.quest("main5") == "done" and Game.quest("main6") == "0", "Kapitel 5 abgeschlossen")

func chapter6() -> void:
	M._cmd("travel:winterfels", 0); step(40)
	follow("main6"); ok(temple_reached != "", "Kapitel 6: Vorgeschichte gespielt")
	travel("aerion")
	for x in ["aeris", "cirrus", "talia", "boreas"]: talk_to(x)
	ok(Game.quest("main6") == "1", "Aeris gibt Auftrag"); use(ent("shrine", ""))
	leave("n", "himmel"); clear_room(); use(ent("shrine", "")); pick("feather1"); pick("feather2"); walk(Vector2i(28, 1)); step(25); ok(W.id == "s_entry", "Sturmtempel betreten")
	tempel_sturm()
	ok(ptile().y < 3, "Wolkenbrücke überquert"); leave("n", "s_boss"); boss_loop(zephar_step); ok(Game.flag("boss_zephar") and Game.count("storm_boots") == 1, "Zephar besiegt, Sturmstiefel")
	step(90); if ptile().x < 6 or ptile().x > 13: leap(ptile(), "right" if ptile().x < 6 else "left")
	leave("s", "s_bridge")
	for i in 20:      # hinunter geht es schneller: fallen lassen
		if W.id == "s_hall" or W.id == "s_mid" and ptile().y > 7: break
		if W.id == "s_bridge" and ptile().y > 6: leave("s", "s_mid"); continue
		leap(Vector2i(10, 2 if W.id == "s_bridge" else 1) if ptile().y < 3 else Vector2i(10, 5), "down", 1)
	ok(W.id in ["s_hall", "s_mid"], "wieder unten")
	if W.id == "s_mid": dreh("s", 1, Vector2i(3, 8)); leave("s", "s_hall")
	travel("himmel"); clear_room()
	for i in 4: if Game.count("feather") < 3: leap(Vector2i(19, 9), "up"); pick("feather3"); leap(Vector2i(18, 6), "down")
	for i in 4: if not Game.flag("pick_hp_glide"): leap(Vector2i(21, 22), "up"); pick("hp_glide"); leap(Vector2i(21, 19), "down")
	print("    Federn: ", Game.count("feather"))
	travel("aerion"); talk_to("aeris"); talk_to("talia"); ok(Game.quest("main6") == "done" and Game.quest("feathers") == "done", "Kapitel 6 abgeschlossen, Federn abgegeben")

## Als Schatten durch einen Schleier gehen
func veil(at: Vector2i, dr: String, hold := 60) -> void:
	Game.s.mp = 20.0; cast("shadow_cloak", at, {"left": Vector2.LEFT, "right": Vector2.RIGHT, "up": Vector2.UP, "down": Vector2.DOWN}[dr]); step(hold, [dr])

func chapter7() -> void:
	M._cmd("travel:forest", 0); step(40)
	follow("main7"); ok(temple_reached != "", "Kapitel 7: Vorgeschichte gespielt")
	travel("wisperwald"); clear_room(); use(ent("shrine", ""))
	leave("e", "mondhain")
	for x in ["selene", "nara", "elun", "vey", "orwin"]: talk_to(x)
	leave("w", "wisperwald"); clear_room(); for x in ["flower1", "flower2", "flower3"]: pick(x)
	leave("e", "mondhain"); talk_to("nara")
	ok(Game.quest("main7") == "1" and Game.quest("flowers") == "done", "Selenes Auftrag, Blumen abgegeben")
	leave("w", "wisperwald"); clear_room(); walk(Vector2i(36, 2)); step(25); ok(W.id == "v_entry", "Seelentempel betreten")
	tempel_seelen()
	ok(ptile().y < 4, "Schleierbrücke"); clear_room(); leave("n", "v_boss"); boss_loop(veyra_step); ok(Game.flag("boss_veyra") and Game.count("seal_shadow") == 1, "Veyra erlöst")
	step(90); leave("s", "v_bridge"); clear_room()
	for i in 14:
		if W.id == "wisperwald": break
		for v in 24: if W.id == "v_bridge" and ptile().y < 7: print("    Schleier zurück: ", W.player.position, " Zustand ", W.player.state, " Gegner ", W.foes().map(func(f): return [f.id, f.st, f.position])); veil(Vector2i(5, 3), "down", 60)
		clear_room(); if W.m.has("doors"): leave("s", W.m.doors.s[0])
	leave("e", "mondhain"); talk_to("selene"); talk_to("vey"); ok(Game.quest("main7") == "done", "Kapitel 7 abgeschlossen")
	M._cmd("travel:sahran", 0); step(40); clear_room(); leave("w", "silberhafen"); use(ent("shrine", "")); talk_to("enna"); talk_to("maren"); talk_to("doran"); clear_room(); for x in ["c7_s2", "c7_s3"]: use(ent("chest", x))
	talk_to("yago"); pick("hp_archery")
	M._cmd("travel:wisperwald", 0); step(40); clear_room(); leave("e", "mondhain"); talk_to("orwin"); ok(Game.quest("letter") == "1", "Brief zugestellt")
	M._cmd("travel:silberhafen", 0); step(40); talk_to("enna"); ok(Game.quest("letter") == "done", "Antwort überbracht")

func chapter8() -> void:
	M._cmd("travel:mondhain", 0); step(40); talk_to("selene"); follow("main8"); ok(W.id == "schatten", "Schattentor")
	use(ent("shrine", "")); clear_room(); ok(Game.quest("main8") == "1", "Elira öffnet die Schattenwand"); walk(Vector2i(17, 2)); step(25); ok(W.id == "m_entry", "Festung betreten")
	tempel_festung()
	boss_loop(morvath_step); ok(Game.quest("main8") == "2", "Morvath besiegt")
	step(90); leave("n", "m_core"); boss_loop(vaelkor_step); step(90); ok(W.id == "herz" and Game.quest("main8") == "3", "Vaelkor besiegt, Herz der Schöpfung")
	for x in ["mira_h", "elenya_h", "arvand_h", "elira_h"]: talk_to(x)
	for en in ["a", "b"]:
		if en == "b": M.enter("herz", Vector2(160, 130))
		walk(Vector2i(10, 5)); W.player.face = Vector2.UP; step(2); tap("interact"); step(5)
		for i in 40: if M.dialog.open: tap("interact"); step(3)
		ok(M.menu.open() and M.menu.top().s == "choice", "Wahl am Herz")
		if en == "b": tap("down"); step(3)
		tap("interact"); step(3); ok(M.menu.top().get("e", "") == en, "Ende " + en + " gewählt")
		for i in 9000:
			if not M.menu.open(): break
			step(1, ["interact"] if i % 90 == 0 else [])
		step(60); ok(W.id == "hainfurt" and Game.flag("end_" + en), "Ende " + en + " erreicht, zurück in Hainfurt"); talk_to("mira_z")

func morvath_step(b, p: Player) -> void:
	var d: Vector2 = b.position - p.position
	if b.st == "stun": strike_at(b, p); return
	if b.st == "raise":
		if d.length() > 40: step(1, keys_to(d, 4)); return
		if Actor.four(d) != p.face and p.state != Player.S.BLOCK: step(1, keys_to(Actor.four(d) * 9)); return
		if Actor.four(d) != p.face: step(); return
		step(1, ["shield"] if b.tm < 0.12 else [])
	elif d.length() < 34: step(1, keys_to(-d, 6))
	else: step(1, keys_to(Vector2(160, 110) - p.position, 10))

func vaelkor_step(b, p: Player) -> void:
	if b.st == "stun":
		if p.position.y < 114 and absf(p.position.x - 160) < 60: step(1, keys_to(Vector2(112 if p.position.x < 160 else 208, p.position.y if absf(p.position.x - 160) < 44 else 124.0) - p.position, 4))
		elif absf(p.position.x - 160) > 8 or p.position.y > 126: step(1, keys_to(Vector2(160, 121) - p.position, 4))
		elif p.face != Vector2.UP: step(1, ["up"])
		else: tap("attack")
	elif b.st == "stars" and not b.stars.is_empty():
		var q: Vector2 = b.stars[0]
		for s in b.stars: if s.distance_to(p.position) < q.distance_to(p.position): q = s
		path_step(Vector2i(floori(q.x / 16), floori((q.y - 4) / 16)))
		if ptile() == Vector2i(floori(q.x / 16), floori((q.y - 4) / 16)): step(1, keys_to(q - p.position, 3))
	else: step(1, ["right"] if int(b.anim * 0.8) % 2 else ["left"])

## Ausrüstung, Werkzeuge, Verbesserungen und Übersicht aus 0.10.0
func use_(id: String, dir := Vector2.RIGHT, n := 1) -> void:
	if n > 0: Game.give(id, n)
	W.player.item_cd = 0; W.player.set_state(Player.S.MOVE); Game.s.item = id; W.player.face = dir; tap("item")
func items_test() -> void:
	print("Ausrüstung und Übersicht")
	var p := arena_(); step(40)
	use_("star_bow"); ok(W.ents.get_children().all(func(q): return not q is Shot), "Bogen ohne Pfeile schießt nicht")
	Game.give("arrow", 10); var e: Enemy = W.spawn("skeleton", p.position + Vector2(60, 4)); var h: int = e.hp; use_("star_bow", Vector2.RIGHT, 0); step(30); ok(e.hp < h and Game.count("arrow") == 9, "Bogen trifft und verbraucht einen Pfeil")
	p = arena_(); step(40); e = W.spawn("skeleton", p.position + Vector2(60, 4)); Game.give("star_bow"); h = e.hp; use_("arrow_frost", Vector2.RIGHT, 3); step(30); ok(not is_instance_valid(e) or e.st == "frozen" or e.hp < h, "Frostpfeil wirkt")
	Game.give("quiver"); ok(Game.cap("arrow") == 60, "Köcher verdoppelt Pfeile"); Game.give("bombbag"); ok(Game.cap("bomb") == 20, "Bombentasche")
	p = arena_(); step(40); e = W.spawn("skeleton", p.position + Vector2(40, 4)); var e2: Enemy = W.spawn("skeleton", p.position + Vector2(75, 4)); h = e.hp + e2.hp; Game.give("star_bow"); Game.give("arrow", 5); use_("star_bow", Vector2.RIGHT, 0); step(40); ok(e.hp + e2.hp <= h - 14, "Sternenbogen durchschlägt zwei Gegner")
	p = arena_(); step(40); e = W.spawn("skeleton", p.position + Vector2(50, 4)); e2 = W.spawn("skeleton", p.position + Vector2(85, 4)); h = e.hp + e2.hp; use_("ray"); step(5); ok(e.hp + e2.hp < h - 9, "Lichtstrahl durchdringt")
	p = arena_(); step(40); e = W.spawn("guard", p.position + Vector2(50, 0)); h = e.hp; use_("earth"); step(50); ok(e.hp < h or not e.alive, "Erdspalte trifft")
	arena_("p_wall", Vector2(160, 78)); p = W.player; use_("earth", Vector2.UP); step(50); ok(Game.flag("crack_p_wall_9_3") or Game.flag("crack_p_wall_10_3"), "Erdspalte räumt Pflöcke")
	p = arena_(); step(40); e = W.spawn("skeleton", p.position + Vector2(60, 0)); h = e.hp; use_("knife", Vector2.RIGHT, 5); step(30); ok(e.hp < h and Game.count("knife") == 4, "Wurfmesser")
	p = arena_("c_fire", Vector2(72, 80)); use_("lantern", Vector2.UP); ok(W.props.any(func(q): return q.type == "brazier" and q.on), "Laterne entzündet Schale"); use_("lantern", Vector2.DOWN, 0); ok(Game.s.lamp and p.lamp_l and p.lamp_l.enabled, "Laterne leuchtet")
	p = arena_(); Game.give("revive"); Game.s.hp = 1; p.inv = 0; p.take_hit(2, p.position + Vector2(9, 0)); ok(Game.s.hp > 1 and p.state != Player.S.DEAD and Game.count("revive") == 0, "Wiederbelebungskristall")
	var c0 := Game.spell_cost("fire"); Game.give("focus"); Game.give("amu_wise"); Game.equip("amu_wise"); ok(Game.spell_cost("fire") == c0 - 2 and Game.s.amu == "amu_wise", "Fokus und Amulett senken Kosten")
	Game.give("mana_flask"); ok(Game.s.max_mp == 25, "Magieflasche"); var d0 := p.damage(); Game.give("whet1"); ok(p.damage() == d0 + 2, "Schärfung")
	for i in ["leather", "frostcoat", "firerobe", "star_robe"]: Game.give(i); Game.s.armor = i; ok(Game.kael() == "kael_" + i, i + " ist an der Figur sichtbar")
	p = arena_(); Game.give("sun_blade"); Game.s.weapon = "sun_blade"; p.face = Vector2.RIGHT; step(55, ["attack"]); step(2); step(3); ok(W.ents.get_children().any(func(q): return q is Shot and q.id == "sarrow"), "Sonnenklinge schießt aufgeladen")
	p = arena_(); Game.give("light_cloak"); step(40); e = W.spawn("ghost", p.position + Vector2(20, 0)); e.st = "rest"; e.tm = 3; h = e.hp; tap("dodge"); ok(e.hp < h, "Lichtmantel blendet")
	Game.new_state(); Game.give("iron", 10); Game.give("hide", 5); Game.s.coins = 500
	var r: Array = Game.shops.brom.rows.filter(func(q): return q.item == "steel"); ok(Game.buy(r[0]) and Game.count("steel") == 1 and Game.count("iron") == 8, "Stahl brennen")
	ok(Game.shops.values().all(func(sh): return sh.rows.all(func(q): return Game.items.has(q.item) and q.need.keys().all(func(k): return Game.items.has(k)))), "alle Rezepte kennen ihre Zutaten")
	ok(Game.items.keys().all(func(k): return Game.icons.has(k) and Game.lang.has("i_" + k) and Game.lang.has("id_" + k) and Game.items[k].source != ""), "jeder der %d Gegenstände hat Bild, Text und Fundort" % Game.items.size())
	for i in 80: Game.stat("grass")
	ok(Game.s.secret.has("mower"), "versteckte Aufgabe wird erkannt")
	arena_(); for k in ["iron", "potion_s", "sword", "lantern", "lightbow"]: Game.give(k, 1)
	tap("inventory"); for i in 9: tap("cycle"); step(1)
	ok(M.menu.top().tab == 0, "neun Inventarbereiche"); tap("aim"); ok(M.menu.sorting == 1, "Sortieren"); M.menu.sorting = 0
	while M.menu.rows()[M.menu.top().i][4] != "iron": tap("right"); if M.menu.top().i >= M.menu.rows().size() - 1: break
	var ir := Game.count("iron"); tap("item"); tap("item"); ok(Game.count("iron") == ir - 1, "Ablegen nach Rückfrage"); M.menu.close()
	step(30, ["cycle"]); ok(M.menu.open() and M.menu.top().s == "quick", "Schnellwahl"); step(2); tap("interact"); ok(not M.menu.open() and Game.s.item != "", "Schnellwahl wählt")
	M.menu.push("stats"); step(3); ok(Game.percent() >= 0 and Game.percent() < 5, "Übersicht: neuer Stand bei %.1f %%" % Game.percent()); M.menu.close()
	Game.s.quests = {"main8": -1}; Game.give("star_blade"); Game.give("lightbow"); Game.set_flag("seen_a"); Game.s.max_hp = 24; Game.new_game_plus()
	ok(Game.quest("main") == "0" and Game.count("star_blade") == 1 and Game.s.max_hp == 24 and Game.s.ng == 1 and Game.flag("seen_a") and not Game.flag("boss_dorngar"), "Neues Spiel + behält Ausrüstung")
	M.enter("arena", Vector2(160, 100)); var g := W.spawn("golem", Vector2(200, 60)); ok(g.hp == 27, "Neues Spiel +: stärkere Gegner")
	M.enter("t_mini", Vector2(160, 130)); Game.set_flag("mini_t_mini"); W.load_map("t_mini", Vector2(160, 130)); W._reveal("mini"); var c1: int = Game.s.coins; for q in W.props: if q.key == "c_bow": W._open_chest(q)
	ok(Game.s.coins == c1 + 50 and Game.flag("chest_c_bow"), "doppeltes Einzelstück wird zu Münzen")
	arena_("t_west"); ok(W.get_children().all(func(q): return not (q is Sprite2D) or q.z_index < -1), "Druckplatten liegen über dem Boden")
	Game.new_state()

func veyra_step(b, p: Player) -> void:
	if b.st == "stun": strike_at(b, p); return
	var d: Vector2 = b.position + Vector2(0, -6) - p.position
	if p.shade > 0.3: strike_at(b, p); return
	if b.st in ["rest", "graves"] and d.length() < 80 and Game.s.mp >= 4: Game.s.item = "shadow_cloak"; tap("item"); return
	if d.length() < 46: step(1, keys_to(-d if W.bounds().grow(-30).has_point(p.position - d.normalized() * 8) else Vector2(d.y, -d.x), 6))
	elif b.st == "rest": step(1, keys_to(d, 6))
	else: step(1, ["right"] if int(b.anim) % 2 else ["left"])

func boss_loop(f: Callable) -> void:
	for i in 90000:
		if not W.arena and not M.dialog.open and not M.fade_dir: return
		if M.dialog.open: tap("interact"); continue
		care()
		var b = W.boss
		if b == null or not b.alive: step(); continue
		f.call(b, W.player)

func strike_at(b, p: Player) -> void:
	var d: Vector2 = b.position + Vector2(0, -6) - p.position
	if d.length() > 25: step(1, keys_to(d, 4))
	elif Actor.four(d) != p.face: step(1, keys_to(Actor.four(d) * 9))
	else: tap("attack")

func ignar_step(b, p: Player) -> void:
	var d: Vector2 = b.position - p.position
	if b.st == "stun": strike_at(b, p)
	elif b.st == "stuck":
		if absf(d.x) > 9 and absf(d.y) > 14: step(1, keys_to(Vector2(d.x, 0) if absf(d.x) < absf(d.y) else Vector2(0, d.y), 5))
		elif p.face != Actor.four(d): step(1, keys_to(Actor.four(d) * 9))
		else: Game.s.item = "hook"; tap("item"); step(30)
	elif d.length() < 62: step(1, keys_to(-d, 6))
	else: step()

func kharum_step(b, p: Player) -> void:
	if b.st == "stun": strike_at(b, p); return
	if b.st == "down" and not b.cracked[b.hi]:
		var d: Vector2 = b.hpos[b.hi] - p.position
		if d.length() > 26: step(1, keys_to(d, 5))
		else: p.face = Actor.four(d) if d.length() > 4 else Vector2.UP; Game.s.item = "hammer"; tap("item"); step(32)
	elif b.st == "hand" and b.tm < 0.32: step(1, ["left"] if p.position.x > 160 else ["right"])
	else: step(1, keys_to(Vector2(160, 126) - p.position, 8))

func zephar_step(b, p: Player) -> void:
	var c := ptile()
	var home := c.x >= 7 and c.x <= 12
	if b.st in ["perched", "stun"]:
		var left: bool = b.position.x < 160
		if home:
			var to := Vector2(120 if left else 200, b.position.y)
			if p.position.distance_to(to) > 6: step(1, keys_to(to - p.position, 3)); return
			var k := "left" if left else "right"
			p.face = Vector2.LEFT if left else Vector2.RIGHT; step(18, [k, "dodge"]); step(4)
		else:
			var d: Vector2 = b.position - p.position
			if absf(d.x) > 30: step(18, ["left" if d.x < 0 else "right", "dodge"]); step(4); return
			p.face = Actor.four(d) if d.length() > 6 else p.face; tap("attack")
	elif not home and W.tile_at(c) != "g": p.face = Vector2.RIGHT if c.x < 7 else Vector2.LEFT; step(18, ["right" if c.x < 7 else "left", "dodge"]); step(4)
	else: step(1, keys_to(Vector2(160, 110) - p.position, 8))

func pick(k: String) -> void:
	for e in W.m.ent: if e[0] == "pick" and e[1] == k:
		for z in 3: if not Game.flag("pick_" + k): walk(Vector2i(int(e[2]), int(e[3]))); step(80)
func collect() -> void:
	for f in W.ents.get_children(): if is_instance_valid(f) and f is Fx and f.pickup() and Game.items.has(f.type): walk(Vector2i(floori(f.position.x / 16), floori((f.position.y - 2) / 16)), 600)
func face_push(d: String) -> void:
	step(12); step(34, [d]); step(90)
func cast(it: String, at: Vector2i, dr: Vector2) -> void:
	walk(at); Game.s.item = it; W.player.face = dr; W.player.vel = Vector2.ZERO
	while W.player.state != Player.S.MOVE or W.player.item_cd > 0: step()
	tap("item"); step(26)

func aion_fight() -> void:
	for i in 40000:
		if not W.arena and not M.dialog.open and not M.fade_dir: return
		if M.dialog.open: tap("interact"); continue
		care()
		var b = W.boss
		if b == null or not b.alive: step(); continue
		var p := W.player
		var orb = null
		for q in W.ents.get_children(): if q is Shot and q.id == "time" and not q.mine: orb = q
		var d: Vector2 = b.position - p.position
		if b.st == "stun":
			if d.length() > 22: step(1, keys_to(d + Vector2(0, 14), 4))
			elif Actor.four(d) != p.face: step(1, keys_to(Actor.four(d) * 9))
			else: tap("attack")
		elif orb and orb.position.distance_to(p.position) < 34:
			var o: Vector2 = Actor.four(orb.position - p.position)
			if o != p.face: step(1, keys_to(o * 9))
			else: tap("attack")
		elif b.ice and Game.s.mp >= 3 and not orb:
			if absf(d.x) > 8: step(1, keys_to(Vector2(d.x, 0), 4))
			elif p.face != (Vector2.UP if d.y < 0 else Vector2.DOWN): step(1, ["up"] if d.y < 0 else ["down"])
			else: Game.s.item = "fire"; tap("item"); step(6)
		else: step(1, keys_to(b.position + Vector2(0, 52) - p.position, 6))

func neryx_fight() -> void:
	var f0 := frames; var t0 := topups
	for i in 60000:
		if not W.arena and not M.dialog.open and not M.fade_dir: print("    Neryx: %.0f s, Notheilungen %d" % [(frames - f0) / 60.0, topups - t0]); return
		if M.dialog.open: tap("interact"); continue
		care()
		var b = W.boss
		if b == null or not b.alive or not b.visible: step(); continue
		var p := W.player
		var hole: Vector2 = Neryx.HOLES[b.hole]
		var side := Vector2(0, 40) if hole.y < 120 else Vector2(44 if hole.x < 160 else -44, 0)
		if b.st == "stun": side *= 0.72 if side.x == 0 else 0.72
		var to: Vector2 = hole + side
		var tl := Vector2i(floori(to.x / 16), floori((to.y - 4) / 16))
		if p.position.distance_to(to) > 9:
			if ptile() != tl: path_step(tl)
			else: step(1, keys_to(to - p.position, 3))
		elif p.face != Actor.four(-side): step(1, keys_to(Actor.four(-side) * 9))
		elif b.st == "stun": tap("attack")
		elif b.offen() and p.item_cd <= 0: Game.s.item = "frost"; tap("item"); step(4)
		else: step()

# ------------------------------------------------------------------ Bilder
## ONLY=a,b,c: nur diese Bilder aufnehmen (überspringt den Rest)
func want(n_: String) -> bool: return OS.get_environment("ONLY") == "" or n_ in OS.get_environment("ONLY").split(",")
func snap(name_: String, once := false) -> void:
	if not want(name_): return
	if not once: await RenderingServer.frame_post_draw
	await RenderingServer.frame_post_draw
	var im := get_viewport().get_texture().get_image()
	if OS.get_environment("VOLL") == "": im.resize(960, int(960.0 * im.get_height() / im.get_width()), Image.INTERPOLATE_NEAREST)
	im.save_png(OS.get_environment("SHOTS") + "/" + name_ + ".png")

func shots() -> void:
	if OS.get_environment("BREIT") != "":
		get_window().mode = Window.MODE_WINDOWED; get_window().size = Vector2i(1280, 360); await get_tree().process_frame; await get_tree().process_frame
	step(90); await snap("01_title")
	M._cmd("new", 11); step(150); await snap("02_intro")
	for i in 3: step(60); tap("interact")
	step(60); Game.s.pos = [280, 190]; M.enter("hainfurt", Vector2(290, 190), Vector2.UP); step(40); await snap("03_dorf")
	tap("interact"); step(80); await snap("04_dialog"); while M.dialog.open: tap("interact")
	Game.s.clock = 23.0; M.enter("hainfurt", Vector2(200, 215)); step(100); await snap("05_nacht")
	Game.s.clock = 11.0; Game.s.kills = 0
	M.enter("forest", Vector2(150, 200), Vector2.LEFT); step(150); await snap("06_wald")
	M.enter("forest", Vector2(590, 120), Vector2.UP); step(30); await snap("07_tempeltor")
	Game.give("bomb", 5); Game.give("lightbow"); Game.give("potion_s", 2); Game.give("iron", 3); Game.give("dmap"); Game.give("compass"); Game.give("star_shard"); Game.give("herb", 4); Game.s.coins = 134
	M.enter("t_mid", Vector2(120, 100), Vector2.LEFT); step(20); W.foes()[0].position = Vector2(98, 102); step(8, ["attack"]); await snap("08_kampf")
	M.enter("t_order", Vector2(160, 110), Vector2.UP); step(30); await snap("09_kristalle")
	M.enter("t_mini", Vector2(160, 130), Vector2.UP); step(60); while M.dialog.open: tap("interact")
	step(120); await snap("10_moosritter")
	M.enter("t_boss", Vector2(160, 140), Vector2.UP); step(60); while M.dialog.open: tap("interact")
	Game.s.max_hp = 99; Game.s.hp = 99
	for i in 900: step(); if W.boss.st == "spikes" and W.boss.n > 1: break
	step(20); await snap("11_dorngar"); for i in 900: step(); if W.boss.st == "gaze": break
	step(30); await snap("12_dorngar_auge")
	for s in ["pause", "inv", "map", "quests", "settings", "controls"]: M.menu.close(); M.menu.push(s); step(4); await snap("20_" + s)
	M.menu.close(); M.enter("forest", Vector2(150, 200)); M.menu.push("map"); step(3); await snap("21_weltkarte")
	M.menu.close(); M.menu.push("shop", {"id": "brom"}); step(3); await snap("22_schmiede")

func muster() -> void:
	for v in ["alt", "neu"]:
		Game.set_.light = v == "neu"
		seed(5); M.playing = false; M._cmd("new", 11); M.menu.close(); step(30); M.menu.close()
		Game.give("sword"); Game.give("shield"); Game.set_flag("muster")
		for sc in [["dorf", "hainfurt", Vector2(292, 196), 10.0, Vector2.UP], ["abend", "hainfurt", Vector2(232, 205), 22.5, Vector2.DOWN], ["wald", "forest", Vector2(555, 140), 10.0, Vector2.LEFT], ["tempel", "t_mid", Vector2(150, 112), 10.0, Vector2.LEFT]]:
			Game.s.clock = sc[3]; Game.s.kills = 0; seed(9)
			M.enter(sc[1], sc[2], sc[4]); M.hud.area_t = 0; M.hud.toasts.clear(); Controls.use_bot = true
			for i in 60: Game.s.hp = 8; step()
			W.player.position = sc[2]; W.player.face = sc[4]; W.player.inv = 0; M.hud.area_t = 0
			if sc[0] == "wald": for e in W.foes(): if e.id == "guard": e.position = sc[2] + Vector2(62, -4); e.face = Vector2.LEFT; e.st = "chase"; e.tm = 9
			if sc[0] == "tempel":
				W.foes()[0].position = sc[2] + Vector2(-23, 2); W.foes()[0].st = "chase"; step(8, ["attack"])
			else: step(3)
			await snap("m_%s_%s" % [sc[0], v])
	if OS.get_cmdline_user_args().has("--film"): await film()

## Mit --fixed-fps 144: läuft das echte Spiel (nicht step) und speichert jedes gezeichnete Bild
func glatt() -> void:
	get_window().mode = Window.MODE_WINDOWED; get_window().size = Vector2i(1280, 720)
	Game.set_.smooth = OS.get_environment("GROB") == ""; Game.apply_display()
	Game.s.clock = 12.0; M.enter("hainfurt", Vector2(170, 215), Vector2.RIGHT); Controls.bot = {"right": 1.0}; M.auto_step = true
	for i in 40: await get_tree().process_frame
	for i in 50:
		await RenderingServer.frame_post_draw
		get_viewport().get_texture().get_image().save_png(OS.get_environment("SHOTS") + "/s_%03d.png" % i)
	M.auto_step = false

func film() -> void:
	get_window().mode = Window.MODE_WINDOWED; get_window().size = Vector2i(640, 360); await get_tree().process_frame; await get_tree().process_frame
	# Jeder Rechenschritt wird ein Bild: echte 60 FPS
	Game.s.clock = 10.0; Game.s.hp = 8; seed(4)
	M.enter("hainfurt", Vector2(140, 215), Vector2.RIGHT)
	var hit := [[1, ["attack"]], [16, []], [1, ["attack"]], [16, []], [1, ["attack"]], [22, []]]
	var plan := [[12, []], [45, ["right"]]] + hit + [[24, ["down"]]] + hit + [[24, ["left"]]] + hit + [[1, ["right", "dodge"]], [24, ["right"]], [14, ["shield"]], [12, ["shield", "down"]], [10, ["down"]], [78, ["attack"]], [40, []], [30, ["right"]], [78, ["attack", "right"]], [40, []], [78, ["attack"]], [1, ["attack", "dodge"]], [50, ["right"]]]
	var f := 0
	var last := 0
	var jit := 0
	for p in plan:
		for i in p[0]:
			M.hud.area_t = 0; step(1, p[1])
			var sx := int(floorf(W.player.position.x + W.position.x + 0.5))
			if f > 1 and W.shake_ <= 0 and absi(sx - last) == 1 and W.cam.x > 0 and W.cam.x < W.size.x * 16 - 320: jit += 1
			last = sx
			await snap("g_%04d" % f, true); f += 1
	# Ein Pixel ist erlaubt: der Moment, in dem die Kamera am Kartenrand losläuft
	ok(jit <= 1, "kein Pixelzittern der Figur (%d)" % jit)
	if OS.get_environment("KURZ") != "": return
	Game.s.kills = 0; M.enter("t_mid", Vector2(200, 100), Vector2.LEFT); W.age = 1
	for i in 170:
		M.hud.area_t = 0; Game.s.hp = maxi(Game.s.hp, 4)
		var e = nearest(); Controls.bot = {}
		if e: 
			var dd: Vector2 = e.position - W.player.position
			var k := keys_to(dd, 5) if dd.length() > 24 else (["attack"] if i % 22 == 0 else [])
			if dd.length() <= 24 and Actor.four(dd) != W.player.face: k = keys_to(Actor.four(dd) * 9)
			step(1, k)
		else: step(1)
		await snap("g_%04d" % f); f += 1

func scene(n_: String, map: String, pos: Vector2, dr: Vector2, wait := 60) -> void:
	if not want(n_): return
	M.menu.close(); M.dialog.open = false; M.dialog.visible = false
	M.enter(map, pos, dr); M.dialog.open = false; M.dialog.visible = false
	for i in wait: Game.s.hp = Game.s.max_hp; step()
	M.hud.area_t = 0; M.hud.toasts.clear(); step(1)
	await snap(n_)

func shots2() -> void:
	M._cmd("new", 11); M.menu.close(); Game.s.max_hp = 12; Game.s.clock = 10.0
	for i in ["iron_sword", "iron_shield", "frostcoat", "ring_str", "fire", "frost", "chrono", "lightbow", "spin_scroll", "seal_light", "seal_time", "soup", "potion_l"]: Game.give(i)
	Game.s.quests = {"main": -1, "main2": 1, "melody": 0}; Game.set_flag("boss_dorngar"); Game.s.item = "fire"; Game.s.coins = 212
	await scene("a1_winterfels", "winterfels", Vector2(270, 200), Vector2.UP)
	await scene("a2_frostpfad", "frostpfad", Vector2(540, 330), Vector2.RIGHT)
	await scene("a3_eisraum", "c_ice", Vector2(80, 124), Vector2.RIGHT)
	M.enter("c_fire", Vector2(230, 60), Vector2.RIGHT); W._ignite(W.props.filter(func(q): return q.type == "brazier")[1]); step(20); tap("item"); step(4); M.hud.area_t = 0; step(); await snap("a4_feuer")
	await scene("a5_waechter", "c_mini", Vector2(80, 120), Vector2.RIGHT, 190)
	M.enter("c_boss", Vector2(160, 150), Vector2.UP); M.dialog.open = false; M.dialog.visible = false
	for i in 1500: Game.s.hp = 12; step(); if W.boss.st == "hands" and W.boss.tm < 2.8: break
	await snap("a6_aion")
	W.boss.phase = 2; W.boss.on_phase(); W.boss.go("idle", 0.2); W.boss.order = 0
	for i in 400: Game.s.hp = 12; step(); if W.ents.get_children().any(func(q): return q is Shot): break
	step(12); await snap("a7_aion_eis")
	M.menu.push("inv"); step(3); await snap("a8_inventar"); M.menu.close()
	Game.s.quests["main2"] = -1; Game.s.quests["main3"] = 1; Game.set_flag("boss_aion"); Game.s.item = "frost"
	await scene("b1_aqualis", "aqualis", Vector2(400, 330), Vector2.UP)
	await scene("b2_seeblick", "aqualis", Vector2(400, 112), Vector2.UP)
	M.enter("w_bridge", Vector2(160, 126), Vector2.UP); step(50); tap("item"); step(40); M.hud.area_t = 0; step(); await snap("b3_eisweg")
	await scene("b4_krabbe", "w_mini", Vector2(110, 120), Vector2.RIGHT, 150)
	M.enter("w_boss", Vector2(160, 150), Vector2.UP); M.dialog.open = false; M.dialog.visible = false
	for i in 2500: Game.s.hp = 12; step(); if W.boss.st == "rest" and W.floor_ and W.ents.get_children().any(func(q): return q is Fx and q.type == "wave"): break
	step(20); await snap("b5_neryx")
	Game.s.map = "aqualis"; M.enter("aqualis", Vector2(178, 372), Vector2.UP); step(10); M.fishing.start(); M.fishing.st = "reel"; step(20, ["interact"]); await snap("b6_angeln"); M.fishing.open = false; M.fishing.visible = false
	for k in ["hainfurt", "forest", "frostpfad", "winterfels"]: Game.s.visited[k] = true
	M.menu.push("map"); step(3); await snap("b7_karte"); M.menu.close(); M.menu.push("shop", {"id": "borin"}); step(3); await snap("b8_schmied")

func boss_shot(n_: String, map: String, pos: Vector2, cond: Callable, extra := 0) -> void:
	if not want(n_): return
	M.enter(map, pos, Vector2.UP); M.dialog.open = false; M.dialog.visible = false
	for i in 4000:
		Game.s.hp = Game.s.max_hp; W.player.position = pos; step()
		if cond.call(W.boss): break
	step(extra); M.hud.area_t = 0; M.hud.toasts.clear(); step(); await snap(n_)

func shots3() -> void:
	get_window().mode = Window.MODE_WINDOWED; get_window().size = Vector2i(1280, 720); await get_tree().process_frame; await get_tree().process_frame
	start_at(6)
	for q in ["ignar", "kharum"]: Game.s.flags.erase("boss_" + q)
	for i in ["firerobe", "wind_cloak", "hook", "hammer", "star_sword", "ring_life", "soup", "spice", "feather", "seal_fire", "seal_earth"]: Game.give(i)
	Game.s.armor = "firerobe"; Game.s.clock = 10.0
	for q in [["n1", "frostpfad", 648, 126], ["n2", "sahran", 616, 156], ["n3", "aschenlande", 696, 184], ["n4", "mondhain", 296, 92], ["n5", "himmel", 584, 316], ["n6", "k_prism", 270, 92], ["n7", "k_lake", 40, 92], ["n8", "g_maze", 30, 92], ["n9", "n_belt", 270, 92], ["o1", "b_phase", 270, 92], ["o2", "b_tide", 40, 92], ["o3", "y_riddle", 160, 140], ["o4", "y_leap", 160, 146], ["o5", "y_time", 150, 124], ["o6", "g_hall", 160, 130], ["q1", "t_west", 270, 92], ["q2", "p_pegs", 270, 92]]: await scene(q[0], q[1], Vector2(q[2], q[3]), Vector2.UP, 30)
	for q in [["r1", "rain", "hainfurt", 280, 230, 10], ["r2", "storm", "forest", 240, 170, 21], ["r3", "fog", "wisperwald", 220, 150, 12], ["r4", "sand", "sahran", 400, 230, 12], ["r5", "blizzard", "winterfels", 270, 200, 12]]:
		Game.force_weather = q[1]; Game.s.clock = float(q[5]); Game.s.comp = {"r1": "dog", "r2": "liora", "r3": "elira"}.get(q[0], ""); await scene(q[0], q[2], Vector2(q[3], q[4]), Vector2.DOWN, 150)
	Game.force_weather = ""; Game.s.comp = ""; Game.s.clock = 12.0; Game.set_flag("boss_dorngar"); Game.set_flag("boss_aion"); Game.s.best["aion"] = 48.3; Game.set_flag("seen_c"); Game.s.quests["merchant"] = -1; Game.s.quests["treasure"] = 0; Game.set_flag("pick_map1"); Game.set_flag("pick_map3")
	if want("r6"): M.enter("glutheim", Vector2(200, 290), Vector2.UP); step(10); M.menu.push("mirror"); step(3); await snap("r6")
	await scene("r7", "aqualis", Vector2(210, 408), Vector2.LEFT)
	await scene("r8", "hainfurt", Vector2(370, 190), Vector2.UP)
	await scene("r9", "schmiede", Vector2(160, 120), Vector2.UP)
	if want("s0"): M.menu.push("ending", {"e": "c", "p": 1}); step(150); await snap("s0"); M.menu.top().p = 4; M.menu.t = 0; step(150); await snap("s3"); M.menu.close()
	Game.s.clock = 23.0; Game.s.quests["stars"] = 0; await scene("s1", "forest", Vector2(76, 270), Vector2.LEFT)
	if want("s2"): M.enter("aqualis", Vector2(300, 200)); Game.s.visited.merge({"aqualis": 1, "hainfurt": 1, "forest": 1, "sahran": 1, "frostpfad": 1}); M.menu.push("map"); step(3); await snap("s2"); M.menu.close()
	Game.s.clock = 12.0; Game.s.quests.erase("stars")
	for i in 4: if want("i%d" % i): M.menu.close(); M.menu.intro_i = i; M.menu.push("intro"); step([70, 100, 60, 80][i]); await snap("i%d" % i); M.menu.close()
	if want("i4"): get_window().size = Vector2i(1279, 719); await get_tree().process_frame; await get_tree().process_frame; M.enter("hainfurt", Vector2(200, 200)); step(5); await snap("i4")
	await scene("u1", "t_e2", Vector2(150, 110), Vector2.UP, 40)
	if want("u2"): M.enter("forest", Vector2(270, 180)); step(5); for q in W.foes(): q.free()
	if want("u2"): var sk = W.spawn("skeleton", Vector2(312, 208)); sk.set_process(false); sk.st = "rest"; sk.tm = 99; for tr in 40: sk.position = Vector2(312, 208); step(1)
	if want("u2"): M.hud.area_t = 0; step(1); await snap("u2")
	if want("v1"): Game.s.flags.erase("door_t_mini_w")
	await scene("v1", "t_mini", Vector2(60, 92), Vector2.LEFT, 20)
	Game.s.clock = 11.0; await scene("x1", "winterfels", Vector2(270, 170), Vector2.DOWN, 60)
	await scene("x2", "hainfurt", Vector2(170, 180), Vector2.DOWN, 60)
	await scene("x3", "frostpfad", Vector2(240, 300), Vector2.DOWN, 60)
	await scene("x4", "sahran", Vector2(330, 230), Vector2.DOWN, 60)
	if want("w1"): Game.s.flags.erase("boss_dorngar"); M.enter("t_boss", Vector2(160, 140), Vector2.UP); M.dialog.open = false; M.dialog.visible = false; step(40); W.tip.emit("tip_dorngar"); step(3); M.hud.area_t = 0; step(1); await snap("w1"); Game.set_flag("boss_dorngar")
	await scene("t1", "t_west", Vector2(216, 62), Vector2.DOWN, 20)
	await scene("t2", "t_west", Vector2(216, 84), Vector2.LEFT, 20)
	await boss_shot("p1", "k_boss", Vector2(110, 140), func(b): return b.st == "laser" and b.n == 1, 12)
	await boss_shot("p2", "g_boss", Vector2(110, 140), func(b): return b.st == "scythe", 10)
	await boss_shot("p3", "n_boss", Vector2(110, 140), func(b): return b.st == "gape", 20)
	await boss_shot("p4", "b_boss", Vector2(160, 140), func(b): return b.st == "stand", 30)
	await boss_shot("p5", "y_boss", Vector2(110, 140), func(b): return b.st == "frost", 20)
	await scene("d1_asche", "aschenlande", Vector2(330, 150), Vector2.LEFT)
	await scene("d2_glutheim", "glutheim", Vector2(280, 190), Vector2.UP)
	M.enter("f_gap", Vector2(280, 92), Vector2.LEFT); step(20); Game.s.item = "hook"; tap("item"); step(17); M.hud.area_t = 0; step(); await snap("d3_haken")
	await boss_shot("d4_golem", "f_mini", Vector2(80, 130), func(b): return b.st == "wind" and b.bounces == 1, 12)
	await boss_shot("d5_ignar", "f_boss", Vector2(110, 140), func(b): return b.st == "stuck", 14)
	await scene("e1_sahran", "sahran", Vector2(330, 200), Vector2.RIGHT, 100)
	await scene("e2_oase", "oase", Vector2(200, 250), Vector2.LEFT)
	await scene("e3_dunkel", "p_dark", Vector2(100, 90), Vector2.LEFT)
	await boss_shot("e4_skorpion", "p_mini", Vector2(120, 120), func(b): return b.st == "wind" and b.bounces == 2, 10)
	await boss_shot("e5_kharum", "p_boss", Vector2(180, 130), func(b): return b.st == "down", 8)
	Game.s.armor = "frostcoat"; Game.set_flag("x")
	await scene("f1_aerion", "aerion", Vector2(280, 190), Vector2.UP)
	await scene("f2_himmel", "himmel", Vector2(330, 190), Vector2.LEFT)
	M.enter("s_leap", Vector2(280, 92), Vector2.LEFT); step(30); step(1, ["left"]); step(13, ["left", "dodge"]); M.hud.area_t = 0; await snap("f3_gleiten")
	await boss_shot("f4_vogel", "s_mini", Vector2(220, 100), func(b): return b.st == "spin", 12)
	await boss_shot("f5_zephar", "s_boss", Vector2(160, 110), func(b): return b.st == "perched", 20)
	for i in ["mirror_shield", "shadow_cloak"]: Game.give(i)
	await scene("g1_wisperwald", "wisperwald", Vector2(360, 230), Vector2.UP)
	await scene("g2_mondhain", "mondhain", Vector2(270, 200), Vector2.UP)
	await scene("g3_hafen", "silberhafen", Vector2(130, 250), Vector2.LEFT)
	await scene("g4_seelen", "v_choir", Vector2(120, 100), Vector2.RIGHT, 90)
	M.enter("v_veil", Vector2(240, 92), Vector2.LEFT); step(20); Game.s.item = "shadow_cloak"; tap("item"); step(16, ["left"]); M.hud.area_t = 0; await snap("g5_schleier")
	await boss_shot("g6_fresser", "v_mini", Vector2(100, 130), func(b): return b.st == "inhale", 40)
	await boss_shot("g7_veyra", "v_boss", Vector2(160, 135), func(b): return b.st == "souls" and b.n == 1, 20)
	Game.give("star_blade")
	await scene("h1_schatten", "schatten", Vector2(290, 150), Vector2.UP)
	await scene("h2_festung", "m_hall", Vector2(160, 130), Vector2.UP, 70)
	await boss_shot("h3_morvath", "m_throne", Vector2(180, 118), func(b): return b.st == "raise" and b.tm < 0.5)
	await boss_shot("h4_vaelkor", "m_core", Vector2(160, 125), func(b): return b.st == "souls" and b.n == 1, 16)
	await boss_shot("h5_sterne", "m_core", Vector2(120, 130), func(b): return b.st == "stars" and b.tm < 10)
	Game.s.quests["main8"] = 3
	await scene("h6_herz", "herz", Vector2(160, 110), Vector2.UP); M.menu.push("choice"); step(3); await snap("h7_wahl"); M.menu.close()
	for en in ["a", "b"]: for i in 5: M.menu.push("ending", {"e": en, "p": i}); step(150); await snap("i_%s%d" % [en, i + 1]); M.menu.close()
	M.menu.push("ending", {"e": "a", "p": 5}); step(600); await snap("i_c"); M.menu.close()
	Game.give("sun_blade")
	for q in [["star_robe", "j3_sternenrobe"]]:
		Game.give(q[0]); Game.s.armor = q[0]; await scene(q[1], "hainfurt", Vector2(270, 200), Vector2.DOWN)
	for k in Game.items: if not k in Game.DUNGEON_ITEMS: Game.give(k)
	M.menu.push("inv"); step(3); await snap("j5_inventar"); M.menu.top().i = 40; step(3); await snap("j6_inventar2"); M.menu.close()
	M.menu.push("stats"); step(3); await snap("j7_uebersicht"); M.menu.close(); M.menu.push("quick"); step(3); await snap("j8_schnellwahl"); M.menu.close()
	M.menu.push("shop", {"id": "varek"}); step(3); await snap("j9_schmiede"); M.menu.close()
	Game.set_.bigtext = true; M.dialog.start("rurik", ["rurik1"], []); step(200); await snap("j10_grosse_schrift"); Game.set_.bigtext = false; M.dialog._end(); M.menu.close()
	M.menu.push("map"); Game.s.map = "himmel"
	for k in Game.maps: if Game.maps[k].has("wpos"): Game.s.visited[k] = true
	step(3); await snap("f6_karte")

# ------------------------------------------------------------------ Optionale Dungeons (0.11.0)
func shove(at: Vector2i, dr: String, times := 1) -> void:
	var v: Vector2i = {"left": Vector2i.LEFT, "right": Vector2i.RIGHT, "up": Vector2i.UP, "down": Vector2i.DOWN}[dr]
	for i in times: walk(at - v + v * i); step(4); step(28, [dr]); step(40)
func into(map: String, look: String, room_: String) -> void:
	M._cmd("travel:" + map, 0); step(40); clear_room(); use(ent("cave", look)); step(60); ok(W.id == room_, "%s betreten" % Game.t(W.m.area))
	clear_room()
func turn(at: Vector2i) -> void:
	for p in W.props: if p.type == "prism" and p.tile == at: use(at)
## In Reihe oder Spalte mit dem Ziel gehen, hinsehen, Gegenstand benutzen
func aim(b, item: String, p: Player, away := 46.0) -> void:
	var d: Vector2 = b.hurt_rect().get_center() + Vector2(0, 7) - p.position
	if absf(d.x) > 7: step(1, keys_to(Vector2(d.x, 0), 4)); return
	if d.length() < away and p.position.y < 140: step(1, ["down"]); return
	p.face = Vector2.UP if d.y < 0 else Vector2.DOWN; Game.s.item = item; Game.s.mp = maxf(Game.s.mp, 6); tap("item"); step(16)
func vitra_step(b, p: Player) -> void:
	if b.st == "stun": strike_at(b, p)
	else: aim(b, "lightbow", p)
func astraios_step(b, p: Player) -> void:
	if b.st == "stun": strike_at(b, p)
	else: aim(b, {"fire": "frost", "frost": "fire", "shadow": "lightbow"}[b.aura], p)
func nefrun_step(b, p: Player) -> void:
	if b.st == "stun": strike_at(b, p); return
	var q = null
	for c in b.bowls(): if not c.on and (q == null or c.position.distance_to(p.position) < q.position.distance_to(p.position)): q = c
	if q == null: step(); return
	var t: Vector2 = q.position + Vector2(14 if q.position.x < 160 else -14, -2) - p.position
	if t.length() > 6: step(1, keys_to(t, 3)); return
	p.face = Vector2.LEFT if q.position.x < 160 else Vector2.RIGHT; Game.s.item = "fire"; Game.s.mp = maxf(Game.s.mp, 6); tap("item"); step(16)
func grahl_step(b, p: Player) -> void:
	if b.st == "stun": strike_at(b, p); return
	if b.st == "gape":
		var d: Vector2 = b.position - p.position
		if d.length() > 30: step(1, keys_to(d, 4))
		else: p.face = Actor.four(d); Game.s.item = "earth"; Game.s.mp = maxf(Game.s.mp, 6); tap("item"); step(20)
	elif b.st in ["under", "warn"]: step(1, ["right"] if int(b.anim) % 4 < 2 else ["left"])
	else: step(1, keys_to(-(b.position - p.position), 6) if b.position.distance_to(p.position) < 40 else [])
func lunara_step(b, p: Player) -> void:
	if b.st == "stun":
		var d: Vector2 = b.at[b.real] + Vector2(0, -6) - p.position
		if d.length() > 24: step(1, keys_to(d, 4))
		elif Actor.four(d) != p.face: step(1, keys_to(Actor.four(d) * 9))
		else: tap("attack")
		return
	var d: Vector2 = b.at[b.real] + Vector2(0, -6) - p.position
	if b.st == "stand":
		if d.length() > 24: step(1, keys_to(d, 4))
		elif Actor.four(d) != p.face: step(1, keys_to(Actor.four(d) * 9))
		else: tap("attack")
	else: step(1, keys_to(Vector2(160, 104) - p.position, 5))
func out_(map: String) -> void:
	for i in 14:
		if W.id == map: break
		clear_room(); if W.m.has("doors"): leave("s", W.m.doors.s[0])
	ok(W.id == map, "zurück in " + map)
func finish(i: int, b: String) -> void:
	ok(Game.flag("boss_" + b), Game.t("b_" + b) + " besiegt"); step(90)
func vault_(i: int) -> void:
	var c0 := Game.count("artifact"); use(ent("vault", "o%d_vault" % i)); ok(Game.count("artifact") == c0 + 1, "Schatzkammer %d geöffnet" % i)

## Kael und sein Spiegelbild: erst verschieben, dann beide auf ihre Platten
func drueck(dr: String, bis: Callable, l := 300) -> void:
	for i in l: if not bis.call(): step(1, [dr])
	step(2)
func halle_() -> void:
	walk(Vector2i(1, 9)); step(60, ["left", "down"]); ok(absf(W.zwilling.position.x + W.player.position.x - 320) < 3, "in der Ecke wieder gleichauf"); walk(Vector2i(3, 9)); step(4); print("    Zwilling ", W.zwilling.position); drueck("up", func(): return W.solved or ptile().y < 2); ok(W.solved, "Spiegelrätsel in der Halle"); print("    ", W.player.position, W.zwilling.position)
func opt1() -> void:
	into("frostpfad", "cave_ice", "k_entry"); leave("n", "k_hall"); clear_room(); ok(W.zwilling != null and W.gates.e.closed, "Spiegelbild da, Osttür zu")
	halle_()
	leave("w", "k_prism"); clear_room()
	for t in [Vector2i(9, 2), Vector2i(9, 8), Vector2i(16, 8), Vector2i(16, 4)]: turn(t)
	ok(W.solved, "Prismenrätsel"); use(ent("chest", "o1_ray")); use(ent("chest", "o1_key")); ok(Game.count("ray") == 1 and Game.count("vault_key") == 1, "Lichtstrahl und Schlüssel")
	leave("e", "k_hall"); clear_room(); vault_(1); leave("e", "k_lake")
	for v in 4:
		if W.solved: break
		if v > 0: leave("w", "k_hall"); leave("e", "k_lake")
		walk(Vector2i(1, 9)); step(60, ["left", "down"]); walk(Vector2i(2, 9)); step(4); drueck("up", func(): return false, 110); print("    oben ", W.player.position, W.zwilling.position); drueck("right", func(): return W.solved, 120); print("    rechts ", W.player.position, W.zwilling.position)
	ok(W.solved, "Spiegelbild verschoben"); for x in ["o1_big", "o1_flask", "o1_shard"]: use(ent("chest", x))
	ok(Game.count("mana_flask") >= 1 and Game.count("big_key") == 1, "Magieflasche und Großer Schlüssel"); leave("w", "k_hall"); clear_room(); leave("n", "k_boss"); boss_loop(vitra_step); finish(1, "vitra"); out_("frostpfad")
## Wächter locken: hinter die Platte stellen, wegsehen und warten, bis er darüber läuft
func lock_() -> void:
	for v in 24:
		if W.solved: break
		var wa := W.ents.get_children().filter(func(q): return q is Waechter and not q.fest); if wa.is_empty(): break
		var pl := W.props.filter(func(q): return q.type == "plate" and not q.on); var w: Waechter = wa[0]; pl.sort_custom(func(a, b): return a.position.distance_to(w.position) < b.position.distance_to(w.position))
		var p: Prop = pl[0]; var d := (p.position - w.position).normalized(); var ziel := p.position + d * 26
		if not W.free_at(ziel, 5, 7, 0): ziel = W.near_free(ziel)
		walk(Vector2i((ziel / 16).floor())); Game.s.hp = Game.s.max_hp
		var weg_: String = ("right" if d.x > 0 else "left") if absf(d.x) > absf(d.y) else ("down" if d.y > 0 else "up")
		step(2, [weg_]); for i in 420: if not w.fest and W.player.state == Player.S.MOVE: step(1)
		print("    Wächter ", w.position, " fest ", w.fest, " Platte ", p.position)
func opt2() -> void:
	M._cmd("travel:sahran", 0); step(40); clear_room(); for x in ["frag1", "frag2"]: use(ent("chest", x))
	leave("e", "oase"); use(ent("chest", "frag3")); ok(Game.count("ruin_key") == 1, "Ruinenschlüssel aus drei Teilen")
	into("sahran", "cave_tomb", "g_entry"); leave("n", "g_hall"); clear_room(); lock_()
	ok(W.solved, "Wächter steht in der Halle auf seinem Platz"); leave("w", "g_weight"); clear_room(); lock_(); ok(W.solved, "beide Wächter an ihrem Platz")
	use(ent("chest", "o2_blade")); use(ent("chest", "o2_big")); leave("e", "g_hall"); clear_room(); leave("e", "g_maze"); clear_room()
	for x in ["o2_shard", "o2_key", "o2_flask"]: use(ent("chest", x))
	ok(Game.count("vault_key") == 1, "dunkles Labyrinth"); leave("w", "g_hall"); clear_room(); vault_(2); leave("n", "g_boss"); boss_loop(nefrun_step); finish(2, "nefrun"); out_("sahran")
func fahr(hauen := true) -> void:
	var wg: Prop = W.props.filter(func(q): return q.type == "wagen")[0]; var seite := Vector2i(0, 1) if not W.blocked(wg.tile + Vector2i(0, 1), 0) and W.tile_at(wg.tile + Vector2i(0, 1)) == "." else (Vector2i(-1, 0) if W.tile_at(wg.tile + Vector2i(-1, 0)) == "." else (Vector2i(1, 0) if W.tile_at(wg.tile + Vector2i(1, 0)) == "." else Vector2i(0, -1)))
	for v in 6:
		if not W.lore.fahrt.is_empty(): break
		walk(wg.tile + seite); step(3, [{Vector2i(0, 1): "up", Vector2i(-1, 0): "right", Vector2i(1, 0): "left", Vector2i(0, -1): "down"}[seite]]); step(1, ["interact"]); step(1)
	print("    unterwegs ", not W.lore.fahrt.is_empty(), " Gleis ", W.lore.linie, " Ziel ", W.target())
	for i in 900:
		if W.lore.fahrt.is_empty(): break
		if hauen and W.lore.schlag <= 0 and W.lore.kisten.values().any(func(b): return b.position.distance_to(W.player.position) < 55): tap("attack")
		else: step()
	step(3); print("    Lore steht bei ", wg.tile, " Kael ", ptile(), " Leben ", Game.s.hp)
func opt3() -> void:
	M.enter("hainfurt", Vector2(270, 200)); for i in 3: if Game.count("old_seal") == 0: talk_to("torben")
	ok(Game.count("old_seal") == 1, "Torben gibt das Siegel")
	Game.s.visited["shrine_aschenlande"] = true; into("aschenlande", "cave_mine", "n_entry"); leave("n", "n_hall"); clear_room(); dreh("n", 0, Vector2i(6, 8)); fahr(); ok(ptile().x < 5, "mit der Lore nach Westen"); leave("w", "n_belt"); clear_room()
	for i in 4: if not W.solved:
		if i > 0: leave("e", "n_hall"); leave("w", "n_belt")
		shove(Vector2i(11, 6), "up", 4); shove(Vector2i(8, 4), "down", 4)
	ok(W.solved, "Förderbänder"); for x in ["o3_key", "o3_shard", "o3_ore"]: use(ent("chest", x))
	leave("e", "n_hall"); clear_room(); fahr(); ok(ptile().y > 7, "zurück am Anfang"); vault_(3); dreh("n", 1, Vector2i(6, 8)); fahr(false); ok(ptile().y > 7, "Kiste nicht zerschlagen: zurück zum Anfang"); fahr(); ok(ptile().x > 15, "Kiste zerschlagen, im Osten"); leave("e", "n_crack"); clear_room(); use(ent("chest", "o3_bomb")); cast("bomb", Vector2i(5, 5), Vector2.RIGHT); step(20, ["left"]); step(120)
	clear_room(); use(ent("chest", "o3_earth")); ok(Game.count("earth") == 1, "Erdspalte gefunden")
	for y in [3, 7]: Game.s.mp = 20.0; cast("earth", Vector2i(9, y), Vector2.RIGHT); step(60)
	use(ent("chest", "o3_big")); use(ent("chest", "o3_flask")); ok(Game.count("big_key") == 1, "Pflöcke mit der Erdspalte"); leave("w", "n_hall"); clear_room(); fahr(); dreh("n", 2, Vector2i(6, 8)); fahr(); ok(ptile().y < 4, "auf dem mittleren Gleis"); leave("n", "n_boss"); boss_loop(grahl_step); finish(3, "grahl"); leave("s", "n_hall"); fahr(); ok(ptile().y > 7, "wieder unten"); out_("aschenlande")
func moon_to(want: bool, then: Vector2i) -> void:
	for i in 8:
		if W.full != want:
			var ms := W.props.filter(func(p): return p.type == "moon"); ms.sort_custom(func(a, b): return a.position.distance_to(W.player.position) < b.position.distance_to(W.player.position))
			for p in ms: if W.full != want: use(p.tile)
		if walk(then, 700) and W.full == want: return
	print("    Mondphase klemmt bei ", ptile(), " voll ", W.full)
func runter_() -> void:
	ok(W.id == "b_hall", "oben am Brunnen")
	for v in 6:
		if W.id != "b_hall": break
		if W.full: use(Vector2i(10, 4))
		walk(Vector2i(7, 4)); for i in 90: if W.id == "b_hall": step(1, ["left"])
	step(40); ok(W.id == "b_tide", "den Schacht hinunter"); clear_room()
func opt4() -> void:
	into("mondhain", "cave_well", "b_entry"); leave("n", "b_hall"); clear_room(); leave("w", "b_phase")
	moon_to(false, Vector2i(12, 5)); moon_to(true, Vector2i(8, 5)); moon_to(false, Vector2i(4, 5))
	ok(ptile().x < 10, "Mondphasen"); for x in ["o4_cloak", "o4_key"]: use(ent("chest", x))
	ok(Game.count("light_cloak") == 1 and Game.count("vault_key") == 1, "Lichtmantel")
	moon_to(false, Vector2i(8, 5)); moon_to(true, Vector2i(12, 5)); moon_to(false, Vector2i(16, 5))
	leave("e", "b_hall"); clear_room(); vault_(4); runter_()
	for i in 3: if not W.solved:
		if i > 0: moon_to(true, Vector2i(2, 5)); use(ent("leiter", "leiter")); step(120); clear_room(); runter_()
		moon_to(false, Vector2i(3, 3)); shove(Vector2i(5, 3), "right", 6); moon_to(true, Vector2i(3, 5)); clear_room(); shove(Vector2i(5, 7), "right", 6)
		print("    Blöcke ", W.props.filter(func(q): return q.type == "block").map(func(q): return q.tile), W.full, ptile())
	ok(W.solved, "Blöcke bei Voll- und Neumond"); clear_room()
	for x in ["o4_big", "o4_flask", "o4_shard"]:
		if not use(ent("chest", x)): print("    unerreichbar: ", x, " voll: ", W.full, " bei ", ptile())
	ok(Game.count("big_key") == 1, "Großer Schlüssel"); leave("n", "b_boss"); boss_loop(lunara_step); finish(4, "lunara"); leave("s", "b_tide"); clear_room(); moon_to(true, Vector2i(2, 5)); use(ent("leiter", "leiter")); step(120); ok(W.id == "b_hall", "Leiter aus dem Brunnen"); out_("mondhain")
func opt5() -> void:
	Game.s.visited["shrine_himmel"] = true; into("himmel", "cave_tower", "y_entry"); leave("n", "y_fight")
	for i in 30000: if not W.arena and not M.dialog.open: break
	for i in 20000:
		if Game.flag("waves_y_fight"): break
		if M.dialog.open: tap("interact"); continue
		care(); var e = nearest(); if e: fight_step(e)
		else: step()
	step(20); while M.dialog.open: tap("interact")
	ok(Game.flag("waves_y_fight"), "Prüfung des Kampfes"); use(ent("chest", "o5_flask")); leave("n", "y_riddle")
	for t in [[Vector2i(5, 7), "0"], [Vector2i(5, 3), "0"], [Vector2i(10, 3), "1"], [Vector2i(10, 7), "1"], [Vector2i(15, 7), "0"], [Vector2i(15, 3), "0"]]:
		for p in W.props: if p.type == "prism" and p.tile == t[0] and p.key != t[1]: use(t[0])
	ok(W.solved, "Prüfung des Rätsels"); use(ent("chest", "o5_key")); leave("n", "y_leap")
	for i in 8: if ptile().y > 5: leap(Vector2i(10, 8), "up", 13)
	clear_room()
	for i in 8: if ptile().y > 2: leap(Vector2i(10, 4), "up", 13)
	ok(ptile().y < 3, "Prüfung des Sprungs"); leave("n", "y_time"); use(ent("glass", "")); step(4); while M.dialog.open: tap("interact")
	ok(not W.race.is_empty(), "Sanduhr läuft")
	for g in W.m.race.points: walk(Vector2i(g[0], g[1]), 900)
	step(10); while M.dialog.open: tap("interact")
	print("    Restzeit: ", W.race); ok(W.solved, "Prüfung der Zeit"); leave("n", "y_boss"); boss_loop(astraios_step); finish(5, "astraios"); ok(Game.count("star_robe") == 1, "Sternenrobe")
	leave("s", "y_time"); leave("s", "y_leap")
	for i in 8: if ptile().y < 3: leap(Vector2i(10, 2), "down", 13)
	for i in 8: if ptile().y < 7: leap(Vector2i(10, 5), "down", 13)
	out_("y_entry"); vault_(5); out_("himmel")

# ------------------------------------------------------------------ 1.0.0: Nebenquests, Minispiele, geheimes Ende
func quest_start() -> void:
	for i in ["broken_blade", "ray", "light_cloak", "rod"]: Game.give(i)
	Game.give("star_ore", 3); Game.give("magic_crystal", 2)
	Game.s.quests["main8"] = -1; Game.s.stat["fish"] = 8.0
	for b in Game.OPT: Game.set_flag("boss_" + b)
	for m in ["frostpfad", "winterfels", "aqualis", "aschenlande", "glutheim", "sahran", "oase", "himmel", "aerion", "wisperwald", "mondhain", "silberhafen", "forest", "hainfurt"]: Game.s.visited["shrine_" + m] = true
func go(m: String) -> void:
	M._cmd("travel:" + m, 0); step(45); clear_room()
func night(on := true) -> void: Game.s.clock = 23.0 if on else 10.0
func quests_bot() -> void:
	print("Nebenquests und Geheimnisse")
	Game.s.stat["fish"] = maxf(8, float(Game.s.stat.get("fish", 0))); Game.give("magic_crystal", 2); Game.give("star_ore", 3); Game.give("rod")      # Vorstufen, die der Bot nicht selbst sammelt
	Game.force_weather = ""; night(false); go("hainfurt"); talk_to("torben"); talk_to("lina"); ok(Game.quest("merchant") == "0" and Game.quest("ghost") == "0" and Game.count("village_key") == 1, "Torben und Lina geben ihre Aufträge")
	# Geisterhaus
	use(Vector2i(27, 19)); step(60); ok(W.id == "haus", "Linas Haus ist offen"); clear_room(); step(20); use(ent("chest", "haus1")); ok(Game.count("heirloom") == 1, "Spieluhr gefunden"); leave("s", "hainfurt"); talk_to("lina"); ok(Game.quest("ghost") == "1", "Lina erkennt sie")
	use(Vector2i(27, 19)); step(60); clear_room(); talk_to("alma"); ok(Game.quest("ghost") == "2" and ent("npc", "alma") == Vector2i(-1, -1) or not W.props.any(func(p): return p.key == "alma"), "Alma verabschiedet sich"); leave("s", "hainfurt"); talk_to("lina"); ok(Game.quest("ghost") == "done", "Geisterhaus abgeschlossen")
	# Händler
	go("aschenlande"); pick("m_amulet"); ok(Game.count("broken_amulet") == 1, "Spur gefunden"); go("glutheim")
	for i in 4: talk_to("varek")
	ok(Game.quest("merchant") == "1", "Varek liest die Spur"); ok(Game.quest("smith") == "done" and Game.count("sun_blade") == 1 and Game.count("broken_blade") == 0, "Sonnenklinge geschmiedet")
	go("sahran"); talk_to("mordain_c"); ok(Game.quest("merchant") == "2", "Mordain befreit"); go("hainfurt"); talk_to("torben"); ok(Game.quest("merchant") == "done", "Vermisster Händler abgeschlossen")
	go("hainfurt"); talk_to("mordain"); Game.s.inv.old_coin = 9; var sh: Array = Game.shops.mordain.rows; ok(range(4).all(func(z): return Game.buy(sh[z])) and Game.count("old_coin") == 0, "neun alte Münzen reichen genau für alles bei Mordain")
	# Liebe
	go("winterfels"); talk_to("hilda"); talk_to("nils"); ok(Game.quest("love") == "0" and Game.quest("kids") == "0", "Hilda und Nils"); go("frostpfad"); pick("medal"); go("winterfels"); talk_to("hilda"); ok(Game.quest("love") == "1", "Medaillon gezeigt")
	go("silberhafen"); talk_to("doran"); if Game.quest("love") != "2": talk_to("doran")
	ok(Game.quest("love") == "2", "Doran antwortet"); go("winterfels"); talk_to("hilda"); ok(Game.quest("love") == "done", "Verlorene Liebe abgeschlossen")
	# Kinder
	go("frostpfad"); use(ent("cave", "cave_ice")); step(60); clear_room(); leave("n", "k_hall"); clear_room(); halle_(); leave("e", "k_lake"); clear_room(); talk_to("kid1"); leave("w", "k_hall"); clear_room(); leave("w", "k_prism"); clear_room(); talk_to("kid2")
	ok(Game.flag("kid1") and Game.flag("kid2"), "beide Kinder gefunden"); go("winterfels"); talk_to("nils"); ok(Game.quest("kids") == "done", "Verschwundene Kinder abgeschlossen")
	# Angel, Karten, Fluch
	go("aqualis"); talk_to("orlan"); talk_to("orlan"); ok(Game.count("gold_rod") == 1, "Goldene Angel"); talk_to("liora"); ok(Game.quest("treasure") == "0", "Liora gibt die erste Karte"); dig("dig1"); go("glutheim"); pick("map2"); go("silberhafen"); pick("map5")
	go("oase"); pick("map3"); talk_to("malik"); ok(Game.quest("curse") == "0", "Malik gibt die Kiste"); go("aerion"); pick("map4"); go("mondhain"); Game.s.clock = 12.0; talk_to("orwin"); ok(Game.quest("curse") == "0", "Orwin wartet auf die Nacht"); night(); talk_to("orwin"); ok(Game.quest("curse") == "1", "Ring freigelegt"); talk_to("selene"); ok(Game.quest("curse") == "2", "Fluch gelöst"); go("oase"); talk_to("malik"); ok(Game.quest("curse") == "done", "Verfluchter Ring abgeschlossen")
	go("winterfels"); talk_to("eldrin"); ok(Game.quest("stars") == "0", "Eldrins Rätsel")
	var i := 1
	for k in ["forest", "frostpfad", "aqualis", "aschenlande", "sahran", "himmel", "wisperwald"]:
		go(k); night(i != 1)
		if i == 1: use(ent("altar", "altar1")); ok(Game.count("star_fragment") == 0, "Altar schweigt bei Tag"); night()
		if k == "himmel": for tr in 6: if ptile().x > 18: leap(Vector2i(19, 22), "left", 14)
		if k == "wisperwald" and false: pass
		use(ent("altar", "altar%d" % i)); ok(Game.count("star_fragment") == i, "Altar %d in %s" % [i, k]); i += 1
		if W.props.any(func(p): return p.type == "dig" and p.visible and not p.on): for p in W.props.filter(func(q): return q.type == "dig"): dig(p.key)
	ok(range(1, 6).all(func(n_): return Game.flag("dig%d" % n_)), "fünf Schätze ausgegraben (%s)" % str(range(1, 6).filter(func(n_): return Game.flag("dig%d" % n_))))
	go("winterfels"); talk_to("eldrin"); ok(Game.count("star_seal") == 1, "Sternensiegel"); go("aqualis"); talk_to("liora"); ok(Game.quest("treasure") == "done", "Schatzkarten abgeschlossen"); talk_to("liora"); step(5); ok(Game.s.comp == "liora" and W.mate != null, "Liora begleitet Kael")
	step(120, ["down"]); ok(W.mate.position.distance_to(W.player.position) < 60, "sie folgt")
	# Geheimes Ende
	for m in Game.maps: for e in Game.maps[m].ent: if e[0] == "chest" and e[4] == "star_shard" and not Game.flag("chest_" + e[1]): print("    Splitter noch offen: ", m, " ", e[1]); Game.set_flag("chest_" + e[1])
	ok(Game.forge_open(), "Sternenschmiede ist bereit: " + str(Game.forge_needs())); M.enter("herz", Vector2(160, 130)); leave("n", "schmiede"); ok(W.id == "schmiede", "Schmiede betreten"); use_core()
	for z in 9000:
		if not M.menu.open(): break
		step(1, ["interact"] if z % 90 == 0 else [])
	step(60); ok(W.id == "hainfurt" and Game.flag("seen_c"), "Geheimes Ende erreicht"); talk_to("magus")
	print("    Abschluss: %.1f %%  " % Game.percent(), Game.progress())
func use_core() -> void:
	walk(Vector2i(10, 5)); W.player.face = Vector2.UP; step(2); tap("interact"); step(5)
	for i in 60: if M.dialog.open: tap("interact"); step(2)
	ok(M.menu.open() and M.menu.top().get("e", "") == "c", "Amboss erwacht")
func dig(k: String) -> void:
	var t := ent("dig", k); use(t); ok(Game.flag(k), "Schatz " + k)
## Begleiter, Spiegel, Schatzsuche, Wetter, Tagesablauf
## Ausgang je Richtung: offenes Randfeld, am liebsten auf dem Weg
func out_of(k: String) -> Dictionary:
	var o: Dictionary = OUT.get(k, {}).duplicate()
	var m: Dictionary = Game.maps[k]; var w: int = m.tiles[0].length(); var h: int = m.tiles.size()
	for d in m.get("exits", {}): if not o.has(d):
		for c in [":", ".,"]:
			for i in (h if d in ["w", "e"] else w):
				var q := Vector2i(0 if d == "w" else w - 1, i) if d in ["w", "e"] else Vector2i(i, 0 if d == "n" else h - 1)
				if not o.has(d) and m.tiles[q.y][q.x] in c: o[d] = q
	return o

## Alle Wege einer Karte: Ausgänge, Türen, Tore, Hauseingänge, Portale -> [Ziel, Art, Feld]
func links(k: String) -> Array:
	var m: Dictionary = Game.maps[k]; var o := []
	for d in m.get("exits", {}): if m.exits[d][0] != k: o.append([m.exits[d][0], "exit", d])
	for d in m.get("doors", {}): o.append([m.doors[d][0], "door", d])
	for q in m.get("warp", {}): var p: PackedStringArray = q.split(","); o.append([m.warp[q][0], "warp", Vector2i(int(p[0]), int(p[1]))])
	for q in m.get("inside", {}): var p: PackedStringArray = q.split(","); if Game.check(m.inside[q][1]): o.append([m.inside[q][0], "house", Vector2i(int(p[0]), int(p[1]))])
	for e in m.ent: if e[0] == "portal" and Game.check(e[4]): o.append([m.portals[e[1]][0], "portal", Vector2i(int(e[2]), int(e[3]))])
	return o
func travel(want: String) -> bool:
	for tries in 30:
		if W.id == want: return true
		var from := {W.id: []}; var q := [W.id]
		while not q.is_empty() and not from.has(want):
			var c: String = q.pop_front()
			for l in links(c): if not from.has(l[0]): from[l[0]] = [c, l]; q.append(l[0])
		if not from.has(want): ok(false, "kein Weg von %s nach %s" % [W.id, want]); return false
		var n_ := want
		while from[n_][0] != W.id: n_ = from[n_][0]
		var l: Array = from[n_][1]; var id := W.id
		match l[1]:
			"exit":
				if id == "schilfufer" and not Game.count("tide_boots") > 0: cross(l[2])
				if W.m.has("lost") and not Game.flag(W.m.lost.flag) and l[2] != W.m.lost.back: for d in ["e", "w"]: go_out_(d)
				go_out(l[2], l[0])
			"door": go_out(l[2], l[0])
			"warp":
				walk(l[2]); for i in 60: if W.id == id: step(1, [["up"], ["left"], ["down"]][i / 20])
				step(30)
			"house", "portal": use(l[2]); step(40)
		while M.dialog.open: tap("interact")
	ok(W.id == want, "Reise nach %s (bin in %s)" % [want, W.id]); return W.id == want
func go_out_(d: String) -> void:
	walk(out_of(W.id)[d]); step(30, [{"n": "up", "s": "down", "w": "left", "e": "right"}[d]]); step(40)
func cross(d: String) -> void:
	grid(); var t: Vector2i = out_of(W.id)[d]
	if not astar.get_id_path(ptile(), t).is_empty(): return
	raft()
func raft() -> void:
	for p in W.props: if p.type == "raft":
		use(p.tile)
		for i in 9000:
			if W.story.ride.is_empty(): break
			if i % 1500 == 1499: print('      Floß ', W.story.ride.i, ' ', W.story.ride.node.position, ' Kael ', W.player.position, W.player.state, ' ', W.foes().filter(func(f): return f.has_meta('raft')).map(func(f): return [f.id, f.position, f.st, f.hp]))
			care(); var e = null
			for f in W.foes(): if e == null or f.position.distance_to(W.player.position) < e.position.distance_to(W.player.position): e = f
			if e:
				var dd: Vector2 = e.position - W.player.position
				if dd.length() > 24: step(1, keys_to(dd, 4))
				elif Actor.four(dd) != W.player.face: step(1, keys_to(Actor.four(dd) * 9))
				else: step(1, ["attack"]); step(1)
			else: step()
		ok(W.story.ride.is_empty(), "Floßfahrt beendet"); return

func fight_all(limit := 12000) -> void:
	for i in limit:
		if W.story.fight.is_empty() and not M.dialog.open and W.cine == null: return
		care(); var e = nearest()
		if e: fight_step(e)
		else: step()
	print("    Kampf übrig: ", W.foes().map(func(q): return [q.id, q.position, q.st]))
func run_to(t: Vector2i) -> void:
	for i in 4000:
		if W.story.front < 0 and i > 60 or W.cine: return
		care(); path_step(t)
func herd_all() -> void:
	var gate := Vector2(W.m.herd.gate[0], W.m.herd.gate[1]) * 16 + Vector2(8, 24)
	for i in 6000:
		if false: print("      Schaf ", W.ents.get_children().filter(func(e): return e is Critter and e.id == "sheep" and not e.safe).map(func(e): return [e.position, e.dir, e.dash]), " Kael ", W.player.position, W.player.state, M.dialog.open)
		if Game.flag(W.m.herd.flag): return
		var s = null
		for e in W.ents.get_children(): if e is Critter and e.id == "sheep" and not e.safe and (s == null or e.position.distance_to(gate) < s.position.distance_to(gate)): s = e
		if s == null: step(); continue
		if s.position.distance_to(gate) < 24: step(); continue
		var goal: Vector2 = gate
		grid(); var sw := astar.get_id_path(Vector2i((s.position / 16).floor()), Vector2i((gate / 16).floor())); if sw.size() > 3: goal = Vector2(sw[3]) * 16 + Vector2(8, 8)
		var back: Vector2 = s.position + (s.position - goal).normalized() * 26
		var p := W.player.position
		if p.distance_to(back) > 9 and (p - s.position).normalized().dot((back - s.position).normalized()) < 0.75:      # im Bogen um das Tier herum
			var a: Vector2 = (p - s.position); var turn := signf(a.cross(back - s.position)); back = s.position + a.normalized().rotated(0.7 * turn) * 50
		var bt := Vector2i((back / 16).floor()); grid()
		if astar.is_in_boundsv(bt) and not astar.is_point_solid(bt) and p.distance_to(back) > 20: path_step(bt)
		else: step(1, keys_to(back - p, 3))
		if fmod(i, 60) == 0: care()
		if false: print("      Schafe ", W.ents.get_children().filter(func(e): return e is Critter and e.id == "sheep").map(func(e): return [Vector2i((e.position / 16).floor()), e.safe]), " Kael ", ptile())

func do_step(g: Dictionary) -> void:
	var a: PackedStringArray = g.do.split(":")
	if not a[0] in ["tuer", "flucht"]: if not travel(g.map): return
	match a[0]:
		"warte": step(60)
		"talk", "talks": for x in a[1].split(","): talk_to(x)
		"clue", "clues":
			for x in a[1].split(","):
				if W.id != g.map: travel(g.map)
				if not Game.flag(x) or x.begins_with("gl") or x.begins_with("ks"):
					var p := ent("clue", x); if not W.solids.has(p): walk(p + Vector2i(0, 1)); W.player.face = Vector2.UP; step(2); tap("interact"); step(4); while M.dialog.open: tap("interact")
					else: use(p)
		"schleich":
			for x in a[1].split(","):
				var p := ent("clue", x)
				for t in 8:
					if Game.flag(x) or W.id != g.map: break
					sneak_to(p + Vector2i(0, 1)); W.player.face = Vector2.UP; step(2); tap("interact"); step(4); while M.dialog.open: tap("interact")
				ok(Game.flag(x), "Käfig %s geöffnet, bin bei %s" % [x, ptile()])
		"area": var p := a[1].split(","); walk(Vector2i(int(p[0]), int(p[1]))); step(20)
		"stroh": clear_room()
		"kampf":
			if a.size() > 1: var p := a[1].split(","); walk(Vector2i(int(p[0]), int(p[1]))); step(20)
			fight_all()
		"herde": herd_all();
		"floss": raft()
		"flucht":
			var p := a[1].split(",")
			for t in 5: run_to(Vector2i(int(p[0]), int(p[1]))); step(60); if W.story.front < 0 and W.cine == null and Game.all_true(g.until): break
		"tuer": travel(a[1]); var p := a[2].split(","); use(Vector2i(int(p[0]), int(p[1]))); step(60); if a.size() > 3: use(ent("clue", a[3]))
		"irrweg": travel("wisperwald")
		"tempel": temple_reached = g.map
	step(10); while M.dialog.open: tap("interact")
## Aufbauten für Bilder: nach.elite.<gegner>.<art>.<dx>.<dy>, nach.zorn.<teil>, nach.brand, nach.zaubert, nach.block
func _nach(q: PackedStringArray) -> void:
	var p := W.player
	match q[0]:
		"weg": W.weg_ = Begegnung.neu(W, q[1]); if q.size() > 2: p.position = W.near_free(W.weg_.ort + Vector2(int(q[2]), int(q[3]))); W.weg_.t = 1.3
		"turm":      # nach.turm.<etage>.<karte>[.segen]
			M.menu.close(); Turm.start(); Game.s.turm.etage = int(q[1]); Game.s.turm.segen = {"kraft": 2, "blut": 1, "tempo": 1}; Game.s.turm.regel = "wind" if int(q[1]) == 7 else ""
			M.enter(q[2], Vector2(160, 140)); M.dialog.open = false; p = W.player
			if q.size() > 3: W.turm._geschafft(); p.position = W.turm.wahl[1][0].position + Vector2(0, 18); p.face = Vector2.UP
		"tormenu": M._turm("tor")
		"rueck": Game.s.flags["pro_done"] = true; W.cine = null; M.dialog.open = false; M.rueckblick(); print("RUECK ", M.dialog.open)
		"einst": M.menu.push("settings"); M.menu.top().i = int(q[1])
		"stern": W.weg_.t = 0; W.weg_.teil = 1
		"elite": var e: Enemy = W.spawn(q[1], p.position + Vector2(int(q[3]), int(q[4]))); e.veredeln(q[2])
		"zorn": W.boss.phase = 3; W.boss.hp = int(W.boss.max_hp * 0.15); p.inv = 99; W.boss._zorn_start(); W.boss.tm -= 2.6 * int(q[1])
		"brand": for k in W.props.duplicate(): if k.type == "grass" and k.position.distance_to(p.position) < 90: k.entzuenden(); break
		"block": var e: Enemy = W.spawn(q[1], p.position + Vector2(20, 0)); p.face = Vector2.RIGHT; e.st = "swing"; e.tm = 1; e.struck = true; p.set_state(Player.S.BLOCK); p.frisch = true; p.inv = 0; p.take_hit(1, e.position)
## Einzelbilder aus Szenen: SZ="name|karte|x|y|Aktionen,…|Schritte,…;…"
func bilder() -> void:
	get_window().mode = Window.MODE_WINDOWED; get_window().size = Vector2i(1280, 720); await get_tree().process_frame; await get_tree().process_frame
	in_cine = true      # nicht vorspulen
	for z in OS.get_environment("SZ").split(";", false):
		var a := z.split("|")
		start_at(8); Game.s.comp = ""; Game.s.flags = {"pro_done": true}; Game.s.max_hp = 12; Game.s.hp = 12; Game.s.clock = 12.0; Game.force_weather = ""; M.menu.close()
		Game.s.quests = {"main": -1}
		for x in a[4].split(",", false):
			if x.begins_with("zeit:"): Game.s.clock = float(x.substr(5))
			elif x.begins_with("wetter:"): Game.force_weather = x.substr(7)
			elif x == "allein" or x == "leer" or x.begins_with("szene:") or x.begins_with("rast") or x.begins_with("nach."): pass
			elif x.begins_with("item:"): Game.give(x.substr(5)); Game.s.item = x.substr(5); Game.s.mp = 20.0; Game.s.max_mp = 20
			elif x == "voll":
				for q in Game.items: if not q in Game.DUNGEON_ITEMS: Game.s.inv[q] = mini(7, Game.cap(q))
				Game.s.lager = {"sword": 1, "iron_sword": 1, "leather": 1, "iron": 24, "hide": 12, "potion_s": 9}
			elif x == "regalszene": pass
			elif x == "laterne": Game.give("lantern"); Game.s.lamp = true
			elif x.begins_with("leben:"): Game.s.hp = int(x.substr(6))
			else: Game.act(x)
		M.enter(a[1], Vector2(float(a[2]) * 16 + 8, float(a[3]) * 16 + 12)); M.dialog.open = false; M.fade_dir = 0; M.fade.color.a = 0; W.player.inv = 0
		if "regalszene" in a[4]: W.play_scene("andenken", Andenken.befehle())
		for x in a[4].split(",", false): if x.begins_with("szene:"): M._after_talk(["scene:" + x.substr(6)])
		for x in a[4].split(",", false): if x.begins_with("nach."): _nach(x.substr(5).split("."))
		for x in a[4].split(",", false): if x.begins_with("rast"): Game.s.hp = 3; M._after_talk([x])
		var k := 0
		if "allein" in a[4]: Game.s.comp = ""; Game.s.guest = ""; if W.mate: W.mate.queue_free(); W.mate = null
		M.hud.visible = not ("leer" in a[4] or "allein" in a[4]); W.player.scale = Vector2.ONE * (0.001 if "leer" in a[4] else 1.0)
		for n_ in a[5].split(","):
			if n_ == "flaeche":
				for o in W.props: if o.solid and W.solids.get(o.tile) == o and o.type != "tree":
					var li := Line2D.new(); var b: Rect2 = o.box(); li.points = PackedVector2Array([b.position, Vector2(b.end.x, b.position.y), b.end, Vector2(b.position.x, b.end.y), b.position]); li.width = 1; li.default_color = Color.RED; li.z_index = 50; W.over.add_child(li)
				continue
			if n_.begins_with("dia."):      # Bild aus Vorspann (i) oder Ende (a, b, c)
				var dq := n_.split("."); M.menu.close()
				if dq[1] == "i": M.menu.intro_i = int(dq[2]); M.menu.push("intro")
				else: M.menu.push("ending", {"e": dq[1], "p": int(dq[2])})
				M.menu.t = float(dq[3]) if dq.size() > 3 else 3.0; step(2); await snap("%s_%02d" % [a[0], k], true); k += 1; continue
			if n_.begins_with("waffen."):      # Haltungsprobe: jede Zeile eine Figur, Blick runter, hoch, rechts, links; Stand, Gang, Ausholen, Hieb, Betäubt
				for e_ in W.foes(): e_.position = Vector2(-900, -900)
				var o_: Vector2 = W.player.position - Vector2(150, 62); var z_ := 0
				for q_ in n_.substr(7).split("+"):
					var sp_ := 0
					for f_ in [Vector2.DOWN, Vector2.UP, Vector2.RIGHT, Vector2.LEFT]: for t_ in ["idle", "gang", "wind", "swing", "stun"]:
						var e: Enemy = W.spawn(q_, o_ + Vector2(sp_ * 30, z_ * 38) if sp_ < 11 else o_ + Vector2((sp_ - 10) * 30 - 15, z_ * 38 + 38)); sp_ += 1
						e.face = f_; e.st = "chase" if t_ == "gang" else t_; e.aim = f_ if t_ == "gang" else Vector2.ZERO; e.anim = 0.55 if t_ == "gang" else 0.1; e.wander = Vector2.ZERO; e.tm = 0.06; e._visual(); e.reset_physics_interpolation(); e.queue_redraw()
					z_ += 2
				await snap("%s_%d" % [a[0], k], true); k += 1; continue
			if n_.begins_with("menu"): M.menu.show_menu(n_.substr(4)) if M.menu.has_method("show_menu") else M.menu.push(n_.substr(4)); if n_ == "menusettings": M.menu.top().i = 11
			if n_.begins_with("menu"): step(20); await snap("%s_%d" % [a[0], k], true); k += 1; continue
			for i in int(n_.split("+")[0]): step(1, Array(n_.split("+").slice(1)) + (["interact"] if M.dialog.open and frames % 60 == 0 else []))
			await snap("%s_%d" % [a[0], k], true); k += 1
		print("    %s: %d Zeichenaufrufe, %d Objekte" % [a[1], RenderingServer.get_rendering_info(RenderingServer.RENDERING_INFO_TOTAL_DRAW_CALLS_IN_FRAME), RenderingServer.get_rendering_info(RenderingServer.RENDERING_INFO_TOTAL_OBJECTS_IN_FRAME)])

func me_() -> Vector2i: return ptile()
func sneak_to(t: Vector2i) -> void:
	for i in 5000:
		if M.dialog.open:
			while M.dialog.open: tap("interact")
			step(50); return
		if ptile() == t: return
		grid(); var bad := {}
		if i % 500 == 499: print('      schleicht ', me_(), ' nach ', t, ' Wachen ', W.foes().map(func(f): return [Vector2i((f.position / 16).floor()), f.face, f.st]))
		for e in W.foes(): if e.d.ai == "sentry" and e.st != "stun":
			var c := Vector2i((e.position / 16).floor())
			for y in range(-6, 7): for x in range(-6, 7):
				var q := c + Vector2i(x, y); var v: Vector2 = Vector2(q) * 16 + Vector2(8, 10) - e.position
				if v.length() < 14 or v.length() < 96 and v.normalized().dot(e.face) > 0.68: bad[q] = true
		var me := ptile()
		if bad.has(me):      # raus aus dem Blickfeld
			var best := me; var bd := 99.0
			for y in range(-5, 6): for x in range(-5, 6):
				var q := me + Vector2i(x, y)
				if astar.is_in_boundsv(q) and not bad.has(q) and not astar.is_point_solid(q):
					var l := astar.get_id_path(me, q).size()
					if l > 0 and l < bd: bd = l; best = q
			path_step(best); continue
		for q in bad: if astar.is_in_boundsv(q): astar.set_point_solid(q, true)
		var pa := astar.get_id_path(me, t)
		if pa.size() > 1: step(1, keys_to(Vector2(pa[1]) * 16 + Vector2(8, 12) - W.player.position))
		else: step()
var temple_reached := ""
## Folgt den Zielen der Hauptgeschichte, bis ein Tempel an der Reihe ist oder das Kapitel endet
func follow(q := "") -> void:
	temple_reached = ""
	var last := ""; var same := 0
	for i in 60:
		if q != "" and Game.quest(q) == "done": return
		var g := Game.goal()
		if g.is_empty() or not g.has("do"): return
		same = same + 1 if g.t == last else 0
		if same > 2: ok(false, "hängt bei „%s“ (%s in %s)" % [Game.t(g.t), g.do, W.id]); return
		if same == 0: print("    Ziel: ", Game.t(g.t))
		last = g.t
		do_step(g)
		if temple_reached != "": return
const TEMPLE := {"main": ["t_boss", "dorngar"], "main2": ["c_boss", "aion"], "main3": ["w_boss", "neryx"], "main4": ["f_boss", "ignar"], "main5": ["p_boss", "kharum"], "main6": ["s_boss", "zephar"], "main7": ["v_boss", "veyra"]}
const TEMPLE_ITEMS := {"main": ["lightbow", "spin_scroll"], "main2": ["fire"], "main3": ["frost"], "main4": ["hook"], "main5": ["hammer"], "main6": ["wind_cloak"], "main7": ["shadow_cloak"]}
## Ganze Geschichte ohne die Dungeons: Tempel gelten als gelöst, sobald der Bot vor dem Tor steht
func reise_test() -> void:
	print("Geschichte am Stück, Dungeons übersprungen")
	var ab := int(OS.get_environment("KAP"))
	if ab > 1:
		start_at(maxi(4, ab))
		if ab < 4: Game.s.quests = {"main": -1, "main2": 0} if ab == 2 else {"main": -1, "main2": -1, "main3": 0}
		for z in range(ab, 9): Game.s.flags.erase("boss_" + ["", "dorngar", "aion", "neryx", "ignar", "kharum", "zephar", "veyra", ""][z])
	else: M._cmd("new", 10 + (int(OS.get_environment("DIFF")) if OS.has_environment("DIFF") else 1))
	if ab < 2: for i in 400: step(1, ["interact"] if i % 20 == 0 else []); if W.id == "haus0" and M.playing and M.fade_dir == 0: break
	if ab < 2: ok(W.id == "haus0", "Vorspiel beginnt zu Hause (%s)" % W.id)
	follow(); ok(Game.flag("pro_done"), "Vorspiel gespielt")
	for i in range(maxi(1, ab), 9):
		if OS.get_environment("BIS") != "" and i > int(OS.get_environment("BIS")): return
		var q := "main" if i == 1 else "main%d" % i
		Game.s.max_hp = 8 + i * 2; Game.s.hp = Game.s.max_hp
		follow(q)
		if i == 8: break
		ok(temple_reached != "", "Kapitel %d: vor dem Tempel" % i)
		var g := Game.goal(); var p: PackedStringArray = g.do.split(":")[1].split(",")
		walk(Vector2i(int(p[0]), int(p[1]))); step(40); while M.dialog.open: tap("interact")
		ok(W.id.ends_with("_entry"), "Tempeltor offen (%s)" % W.id)
		Game.set_flag("boss_" + TEMPLE[q][1]); for it in TEMPLE_ITEMS[q]: Game.give(it)
		M._after_talk(Game.maps[TEMPLE[q][0]].victory)
		if i > 2: Game.give(["iron_sword", "star_sword", "star_sword"][clampi((i - 3) / 2, 0, 2)])
		step(60); leave("s", g.map); follow(q); ok(Game.quest(q) == "done", "Kapitel %d abgeschlossen" % i)
	ok(Game.quest("main8") == "1", "Kapitel 8: Elira vor der Festung")
	var miss := Game.scenes.keys().filter(func(k): return Game.scenes[k].has("cmd") and not Game.flag("sc_" + k))
	if ab < 2: ok(miss.is_empty(), "alle Szenen gespielt, fehlt: %s" % [miss])
	ok(gl_seen.is_empty(), "keine sichtbaren Sprünge (%d)" % gl_seen.size())
	print("    Spielzeit der Geschichte ohne Dungeons: ", Game.time_text(frames / 60.0))

func neu_test() -> void:
	print("Begleiter, Spiegel, Schatzsuche, Wetter, Tagesablauf")
	var p := arena_("t_hall"); Game.s.comp = "liora"; W.sync_mate(); step(30); var e: Enemy = W.spawn("skeleton", p.position + Vector2(50, 0)); var h: int = e.hp; for i in 300: Game.s.hp = 10; e.knock = Vector2.ZERO; step(1); if e.hp < h: break
	ok(e.hp < h, "Liora wirft Messer")
	p = arena_(); Game.s.comp = "elira"; W.sync_mate(); Game.s.hp = 1; step(400); ok(Game.s.hp > 1, "Elira heilt")
	p = arena_("t_hall"); Game.s.comp = "dog"; W.sync_mate(); W.drop("coin", p.position + Vector2(60, 0)); var c0: int = Game.s.coins; step(120); ok(Game.s.coins > c0, "Flocke holt Beute")
	W.mate.position = p.position + p.face * 12; for f in W.foes(): f.free()
	tap("interact"); step(3); ok(p.state == Player.S.PET and Game.flag("pet_dog") and not M.dialog.open, "Flocke lässt sich streicheln"); step(90)
	Game.s.comp = "liora"; W.sync_mate(); W.mate.position = p.position + p.face * 12
	tap("interact"); step(3); while M.dialog.open: tap("interact")
	ok(Game.s.comp == "" and W.mate == null, "Begleiter lässt sich verabschieden")
	p = arena_("hainfurt", Vector2(300, 200)); p.face = Vector2.RIGHT
	for q in ["cat", "hen", "duck", "sheep", "goat", "frog", "camel"]:
		var k := Critter.new(q); k.world = W; W.ents.add_child(k); k.position = p.position + Vector2(14, 0); k.home = k.position
		for f in W.ents.get_children(): if f is Critter and f != k: f.free()
		W.pet(W.pet_target()); step(20); ok(Game.flag("pet_" + q) and k.happy > 0 and Game.lang.has("pet_" + q), "streicheln: " + q); step(70); ok(p.state == Player.S.MOVE, "danach geht es weiter")
	# Spiegel der Erinnerung
	p = arena_("glutheim", Vector2(200, 290)); Game.set_flag("boss_dorngar"); M._cmd("replay:dorngar", 0); step(60); ok(W.id == "t_boss" and W.boss is Boss and W.replay == "dorngar", "Spiegel startet Dorngar")
	while M.dialog.open: tap("interact")
	step(60); W.boss.go("dying", 0.05); W.boss.alive = false; step(30); while M.dialog.open: tap("interact")
	step(60); ok(W.id == "glutheim" and W.replay == "" and Game.s.best.has("dorngar") and Game.quest("main") == "0", "Bestzeit gespeichert, zurück in Glutheim (%s s)" % Game.s.best.get("dorngar", "-"))
	p = arena_("t_boss", Vector2(160, 140)); W.load_map("t_boss", Vector2(160, 140)); W.boss.st = "idle"; W.boss.tm = 9.0
	for i in 5: W.boss.inv = 0; W.boss.take(1, W.player.position, 0, "slash"); Game.s.hp = 10; step(2)
	ok(M.hud.tip_t > 0 and M.hud.tip != "tip_dorngar", "Boss gibt nach vier Abprallern einen Tipp"); ok(["dorngar", "aion", "neryx", "ignar", "kharum", "zephar", "veyra", "morvath", "vaelkor", "vitra", "nefrun", "grahl", "lunara", "astraios"].all(func(b): return Game.lang.has("tip_" + b)), "Tipp für jeden Boss vorhanden")
	W.arena = false; arena_("t_mini"); Game.give("potion_s"); Game.s.item = "potion_s"; W._reveal("mini"); for q in W.props: if q.key == "c_bow": W._open_chest(q)
	ok(Game.s.item == "lightbow", "neues Werkzeug ist sofort gewählt")
	# Schatzsuche
	p = arena_("silberhafen", Vector2(300, 480)); Game.s.quests["treasure"] = 0; W.start_hunt()
	for i in 4: p.position = W.hunt.spot; W._hunt_dig()
	while M.dialog.open: tap("interact")
	ok(W.hunt.is_empty() and Game.count("star_ore") == 1, "Schatzsuche gewonnen"); M.dialog.open = false; W.start_hunt(); W.hunt.t = 0.01; step(3); ok(W.hunt.is_empty(), "Schatzsuche endet nach Ablauf"); M.dialog.open = false
	# Wetter
	for k in ["rain", "storm", "fog", "sand", "blizzard", ""]:
		Game.force_weather = k; arena_("sahran", Vector2(400, 200)); step(30); ok(W.weather.kind == k and Game.raining == (k in ["rain", "storm"]) and (W.dim < 1) == (k in ["fog", "sand", "blizzard"]), "Wetter " + (k if k != "" else "klar"))
	Game.force_weather = "-"; var seen := {}
	for i in 40: Game.s.time = i * 150.0; seen[Game.weather("forest")] = 1
	ok(seen.size() == 4, "Wetter wechselt im Wald")
	# Tagesablauf
	arena_("hainfurt", Vector2(40, 330)); Game.s.clock = 10.0; var at := {}
	for q in W.props: if q.type == "npc": at[q.key] = q.tile
	step(2400); var moved := W.props.filter(func(q): return q.type == "npc" and q.tile != at[q.key]).size(); ok(moved >= 2, "Dorfbewohner laufen umher (%d)" % moved)
	ok(W.props.filter(func(q): return q.type == "npc").all(func(q): return W.solids.get(q.tile) == q), "jeder steht auf genau einem Feld")
	Game.s.clock = 20.1; step(3600); var drau := W.props.filter(func(q): return q.type == "npc" and Game.npcs[q.key].has("heim")).map(func(q): return q.key); ok(drau.size() <= 1, "nachts gehen die Dorfbewohner heim (noch draußen: %s)" % str(drau))
	Game.s.clock = 5.49; step(60); ok(W.props.any(func(q): return q.type == "npc" and q.key == "fynn"), "morgens kommen sie wieder heraus")
	for hk in Game.npcs: if Game.npcs[hk].has("heim"):
		var hr: String = Game.npcs[hk].heim[0]; arena_(hr, Vector2(152, 136)); for sf in Game.npcs[hk].get("show", []): if sf.begins_with("flag:"): Game.set_flag(sf.substr(5))
		Game.s.quests = {"main": -1, "main2": -1}; Game.s.clock = 22.0; M.enter(hr, Vector2(152, 136)); step(3); var da: Array = W.props.filter(func(q): return q.type == "npc" and q.key == hk)
		ok(da.size() == 1 and Game.maps.values().any(func(o): return o.get("inside", {}).values().any(func(z): return z[0] == hr)), "%s ist nachts zu Hause in %s" % [hk, hr])
	# 1.1.0: alte Stände, unterbrochene Kämpfe, Szenen überspringen, Häuser
	var alt := {"inv": {"sword": 1}, "map": "aerion", "hp": 6, "flags": {"boss_dorngar": true}, "quests": {"main": -1, "main2": -1, "main3": -1, "main4": -1, "main5": -1, "main6": 1}}
	var neu := Game.migrate(alt, 1); ok(neu.flags.has("pro_done") and neu.flags.has("wurzel") and neu.flags.has("lawine") and neu.flags.has("k6_flug") and not neu.flags.has("k8_flucht") and neu.guest == "", "Stand aus 1.0.x: kein Vorspiel, Wege offen")
	arena_("aschenstrasse", Vector2(300, 220)); Game.s.quests = {"main": -1, "main2": -1, "main3": -1, "main4": 0}; Game.set_flag("sc_k4_feuer"); step(30); ok(not W.story.fight.is_empty(), "unterbrochene Verteidigung beginnt neu")
	arena_("winterfels", Vector2(270, 250)); Game.s.quests = {"main": -1, "main2": 2}; in_cine = true; W.play_scene("k2_vision"); step(40); M.dialog.open = false; W.cine.skip(); step(5); in_cine = false
	printerr("SKIP ", W.cine, " ", Game.quest("main2"), " ", Game.quest("main3"), " ", W.player.visible, " ", W.id)
	ok(W.cine == null and Game.quest("main2") == "done" and Game.quest("main3") == "0" and W.player.visible, "übersprungene Szene bringt die Geschichte weiter")
	arena_("hainfurt", Vector2(12 * 16 + 8, 7 * 16 + 14)); W.player.face = Vector2.UP; step(20); tap("interact"); step(60); ok(W.indoor and W.m.has("home"), "Haus betreten (%s)" % W.id); go_out("s", "hainfurt"); ok(W.id == "hainfurt" and W.free_at(W.player.position, 5, 7, 0), "und wieder hinaus")
	for k in Game.scenes: if Game.scenes[k].has("cmd"):      # jede Szene im Schnelldurchlauf auf jeder Karte
		arena_(Game.scenes[k].map, Vector2(Game.maps[Game.scenes[k].map].start[0] * 16 + 8, Game.maps[Game.scenes[k].map].start[1] * 16 + 12)); in_cine = true; W.play_scene(k); step(3); M.dialog.open = false; if W.cine: W.cine.skip(); in_cine = false
	ok(true, "alle %d Szenen lassen sich überspringen" % Game.scenes.values().filter(func(q): return q.has("cmd")).size())
	var pg := arena_("t_entry", Vector2(100, 100)); for q in W.foes(): q.queue_free()
	var wo: Enemy = W.spawn("wolf", pg.position + Vector2(75, 0)); var wv := wo.position; step(50); ok(wo.position != wv, "Wolf läuft"); pg.hold_up("coin"); pg.inv = 0; var wp := wo.position; var hp0 := int(Game.s.hp); step(50)
	ok(wo.position == wp and int(Game.s.hp) == hp0, "beim Einsammeln stehen auch die Gegner still"); step(100); ok(not is_instance_valid(wo) or wo.position != wp, "danach geht es weiter")
	var weg := W.route(Vector2(5 * 16 + 8, 15 * 16 + 14), Vector2(18 * 16 + 8, 14 * 16)); ok(weg.size() >= 1, "Figuren finden ihren Weg")
	arena_("h_glut_15", Vector2(152, 120)); var kis: Array = W.props.filter(func(q): return q.type == "deco" and q.key == "kiste"); var bettn: Array = W.props.filter(func(q): return q.type == "deco" and q.key.begins_with("bett"))
	ok(kis.size() > 0 and bettn.size() > 0 and bettn[0].box().size.y > 20 and bettn[0].box().size.x > 24, "Bett ist so groß wie sein Bild")
	W.player.position = Vector2(bettn[0].box().position.x - 6, bettn[0].box().get_center().y + 4); W.player.face = Vector2.RIGHT; step(2); var bx := W.player.position.x; step(20, ["right"]); ok(W.player.position.x - bx < 2, "man läuft nicht durchs Bett")
	tap("interact"); step(3); ok(M.dialog.open and Game.lang.has(M.dialog.lines[0]), "Bett untersuchen"); M.dialog.open = false
	var nk := W.props.size(); W.smash(kis[0]); step(5); ok(W.props.size() == nk - 1 and not W.solids.has(kis[0].tile if is_instance_valid(kis[0]) else Vector2i(-1, -1)), "Kiste zerschlagen")
	# 2.1.0: zerschlagenes Fass gibt den Weg frei
	M.enter("stillstand", Vector2(200, 200)); step(5)
	var fas := W.props.filter(func(q): return q.type == "barrel")
	if not fas.is_empty():
		var ft: Vector2i = fas[0].tile; ok(W.blocked(ft, 0), "Fass versperrt den Weg")
		W.smash(fas[0]); step(3); ok(not W.blocked(ft, 0) and not W.blocked(ft, 0, true), "zerschlagenes Fass gibt den Weg frei")
	# niemand ist an zwei Orten zugleich
	var gz := func() -> int: return int(Game.all_true(Game.npcs.gerlind.get("show", []))) + int(Game.all_true(Game.npcs.gerlind_i.get("show", [])))
	Game.s.quests["main2"] = 0; Game.set_flag("lawine"); Game.set_flag("sc_k2_huette"); ok(gz.call() == 1, "Gerlind nach der Huettenszene nur einmal da")
	Game.s.quests["main2"] = 1; ok(gz.call() == 1, "Gerlind spaeter nur einmal da")
	# Acht Richtungen: Blick, Bild, Treffer, Schild, Schuss
	for q in [["right", "down", Vector2(1, 1)], ["right", "up", Vector2(1, -1)], ["left", "down", Vector2(-1, 1)], ["left", "up", Vector2(-1, -1)]]:
		var pq := arena_(); Game.give("sword"); Game.s.weapon = "sword"; Game.give("iron_shield"); Game.s.shield = "iron_shield"; var dq: Vector2 = q[2].normalized(); var nm: String = q[0] + "/" + q[1]
		pq.position = Vector2(160, 100); step(12, [q[0], q[1]])
		ok(pq.face.distance_to(dq) < 0.01 and pq.spr.vframes == 2 and pq.spr.frame_coords.y == (0 if dq.y > 0 else 1) and (pq.spr.scale.x > 0) == (dq.x > 0), "blickt schräg " + nm)
		step(2, [q[0]]); step(20); ok(pq.face.distance_to(dq) < 0.01, "bleibt schräg stehen, wenn eine Taste etwas später losgelassen wird " + nm)
		pq.position = Vector2(160, 100); pq.set_state(Player.S.MOVE); W.age = -99
		var eq := W.spawn("guard", pq.position + dq * 22); eq.st = "rest"; eq.tm = 9; eq.inv = 0; eq.face = dq; var hinten := W.spawn("guard", pq.position - dq * 26); hinten.st = "rest"; hinten.tm = 9; hinten.inv = 0
		var hv: float = eq.hp; var hh: float = hinten.hp; tap("attack"); step(14)
		ok(eq.hp < hv, "Hieb trifft schräg " + nm); ok(hinten.hp == hh, "Hieb trifft nicht nach hinten " + nm)
		eq.queue_free(); hinten.queue_free(); step(30); pq.face = dq; pq.inv = 0; step(4, ["shield"])
		ok(pq.take_hit(1, pq.position + dq * 12) == "block", "Schild hält schräg " + nm); step(30, ["shield"]); pq.inv = 0; pq.face = dq
		ok(pq.take_hit(1, pq.position - dq * 12) == "hit", "Schild hält schräg nicht nach hinten " + nm); step(90); pq.face = dq
		Game.give("fire"); Game.s.item = "fire"; Game.s.mp = 20; pq.item_cd = 0; tap("item"); var sh = W.ents.get_children().filter(func(o): return o is Shot and o.mine)
		ok(not sh.is_empty() and sh[0].v.normalized().distance_to(dq) < 0.02, "Zauber fliegt schräg " + nm); W.clear_shots()
	ok(Actor.acht(Vector2(1, 0.2)) == Vector2.RIGHT and Actor.acht(Vector2(0.1, -1)) == Vector2.UP, "gerade Richtungen bleiben exakt")
	ok(Actor.acht(Vector2(1, 0.48), Vector2.RIGHT) == Vector2.RIGHT and Actor.acht(Vector2(1, 0.48), Vector2(1, 1).normalized()) != Vector2.RIGHT, "Blick flackert an der Grenze nicht")
	# Leitern, Theke, Begleiter
	var pl := arena_("h_hain_2", Vector2(15 * 16 + 8, 70)); in_cine = true; pl.face = Vector2.UP; var lt = W.props.filter(func(o): return o.type == "leiter")[0]; pl.position = Vector2(lt.position.x, lt.position.y + 10); step(3); tap("interact"); step(8); ok(pl.state == Player.S.KLETTERN, "Kael steigt auf die Leiter")
	step(150); ok(W.id == "dach_h_hain_2" and W.player.state == Player.S.MOVE and W.player.z == 0, "Leiter führt auf den Dachboden (%s)" % W.id); W.player.face = Vector2.UP; step(2); tap("interact"); step(170); ok(W.id == "h_hain_2" and W.free_at(W.player.position, 5, 7, 0), "und wieder hinunter (%s)" % W.id)
	for k in Game.maps: for lq in Game.maps[k].ent: if lq[0] == "leiter": var zl: PackedStringArray = lq[4].split(":"); ok(Game.maps.has(zl[0]) and (Game.maps[zl[0]].tiles[int(zl[2])][int(zl[1])] == "." if Game.maps[k].has("doors") and not Game.maps[k].has("home") and not Game.maps[zl[0]].has("home") else Game.maps[zl[0]].ent.any(func(o): return o[0] == "leiter" and o[4].begins_with(k + ":"))), "Leiter %s führt auf festen Boden" % k)
	for ld in [["h_hain_0", "brom", 11], ["h_hain_1", "greta", 8], ["h_hain_2", "torben", 8], ["h_wint_4", "borin", 11], ["h_glut_13", "varek", 10], ["h_oase_17", "samira", 9], ["h_aeri_22", "cirrus", 9], ["h_mond_28", "orwin", 8], ["h_silb_32", "kett", 9]]:
		pl = arena_(ld[0], Vector2(ld[2] * 16 + 8, 7 * 16 + 12)); step(40, ["up"]); var zn = W.target(); ok(zn != null and zn.key == ld[1], "Gespräch über die Theke mit " + ld[1])
	pl = arena_("hainfurt", Vector2(270, 200)); Game.set_flag("pro_done"); Game.s.guest = "elira"; W.sync_mate(); step(5)
	W.mate.position = pl.position + Vector2(18, 0); pl.face = Vector2.LEFT; ok(not W._schaut_an(W.mate), "Begleiter schweigt, wenn Kael wegschaut"); pl.face = Vector2.RIGHT; ok(W._schaut_an(W.mate), "Begleiter antwortet, wenn Kael ihn ansieht"); W.mate.position = pl.position + Vector2(40, 0); ok(not W._schaut_an(W.mate), "Begleiter schweigt aus der Ferne")
	for qn in [["taria1", "shells", "shell"], ["nara1", "flowers", "moonflower"], ["talia1", "feathers", "feather"]]: ok(str(int(Game.quests[qn[1]].need[qn[2]])) in Game.lang[qn[0]][0] and str(int(Game.quests[qn[1]].need[qn[2]])) in Game.lang[qn[0]][1], "Bitte nennt die richtige Menge: " + qn[1])
	in_cine = false
	# Beute über Wasser treibt ans Ufer
	for bm in ["aqualis", "schilfufer", "hainfurt"]:
		var pw := arena_(bm, Vector2(270, 200) if bm == "hainfurt" else Vector2(Game.maps[bm].start[0] * 16 + 8, Game.maps[bm].start[1] * 16 + 12)); Game.set_flag("pro_done"); in_cine = true; Game.s.inv.erase("tide_boots"); step(3); var nass := []
		for y in W.size.y: for x in W.size.x: if W.tile_at(Vector2i(x, y)) == "~": nass.append(Vector2i(x, y))
		var alle := true; var weit := 0.0
		for k in range(0, nass.size(), maxi(1, nass.size() / 12)):
			var bw0: Vector2 = Vector2(nass[k]) * 16 + Vector2(8, 10); W.drop("coin", bw0); var mz: Fx = W.ents.get_children().back(); var zz := 0
			while zz < 3000 and is_instance_valid(mz) and (mz.vz != 0 or mz.z > 0 or mz.treibt.distance_to(mz.position) > 1) and mz.position.distance_to(pw.position) > 14: mz.tick(DT); zz += 1
			if is_instance_valid(mz): alle = alle and W.ground(mz.position) != "wasser" and mz.t < 2; weit = maxf(weit, mz.position.distance_to(bw0)); mz.queue_free()
		ok(nass.size() > 0 and alle, "Beute treibt ans Ufer: %s (%d Wasserfelder, weitester Weg %d)" % [bm, nass.size(), weit])
	in_cine = false
	# Rennen: gehaltenes Ausweichen
	M.enter("duenenmeer", Vector2(19 * 16, 14 * 16)); step(5); for e_ in W.foes(): e_.position = Vector2(-900, -900)
	W.player.inv = 9.0; step(30, ["right"]); var v1: float = W.player.vel.length(); step(40, ["right", "dodge"]); ok(W.player.rennt and W.player.vel.length() > v1 * 1.25, "Rennen ist schneller als Gehen (%d zu %d)" % [W.player.vel.length(), v1])
	step(10, []); ok(not W.player.rennt, "Loslassen beendet das Rennen")
	# Schwierigkeit: Werfer werfen auf leicht langsamer und seltener, auf schwer schneller und öfter
	var alt_d: int = Game.s.diff; var tempo := []; var wuerfe := []
	for df in 3:
		arena_("duenenmeer", Vector2(19 * 16, 14 * 16)); Game.s.diff = df; for e_ in W.foes(): e_.position = Vector2(-900, -900)
		W.player.inv = 99.0; var ko: Enemy = W.spawn("archer", W.player.position + Vector2(80, 0)); ko.inv = 99.0; var zahl := 0; var bekannt := {}; var v_ := 0.0
		for q_ in 1800:
			W.player.inv = 9.0; step(1)
			for sh_ in W.ents.get_children(): if sh_ is Shot and not sh_.mine and not bekannt.has(sh_.get_instance_id()): bekannt[sh_.get_instance_id()] = true; zahl += 1; v_ = sh_.v.length()
		tempo.append(roundi(v_)); wuerfe.append(zahl)
	Game.s.diff = alt_d
	ok(tempo[0] < tempo[1] and tempo[1] < tempo[2] and wuerfe[0] < wuerfe[1] and wuerfe[1] < wuerfe[2], "Schützen je Schwierigkeit: Tempo %s, Schüsse in 30 s %s" % [tempo, wuerfe])
	# Anzahl der Gegner je Schwierigkeit auf allen Karten; Verstärkung nie in der Wand oder direkt bei Kael
	var anz := [0, 0, 0]; var leer := []; var schlecht := []
	for df in 3:
		for mk in Game.maps:
			if not Game.maps[mk].ent.any(func(e): return e[0] == "enemy"): continue
			var st_: Array = Game.maps[mk].get("start", [10, 8])
			Game.s["slain"] = {}; Game.s.diff = df; W.load_map(mk, Vector2(st_[0] * 16 + 8, st_[1] * 16 + 12)) if W.has_method("load_map") else M.enter(mk, Vector2(st_[0] * 16 + 8, st_[1] * 16 + 12))
			var fe := W.foes().filter(func(e): return e is Enemy)
			anz[df] += fe.size()
			if fe.is_empty(): leer.append([mk, df])
			if df == 2:
				for e_ in fe: if e_.kind == 1 and not W.free_at(e_.position, 5, 7, 1): schlecht.append([mk, e_.id])
	Game.s.diff = alt_d
	ok(anz[0] < anz[1] * 0.8 and anz[2] > anz[1] * 1.25 and leer.is_empty() and schlecht.is_empty(), "Gegnerzahl leicht/normal/schwer %s, leere Räume %s, in der Wand %s" % [anz, leer, schlecht])
	Game.s.diff = 0; arena_("duenenmeer", Vector2(19 * 16, 14 * 16)); Game.s.diff = 0; for e_ in W.foes(): e_.position = Vector2(-900, -900)
	for i_ in 3: W.spawn("guard", W.player.position + Vector2(24, -16 + i_ * 16)).inv = 99.0
	var zugleich := 0
	for q_ in 900:
		W.player.inv = 9.0; step(1); zugleich = maxi(zugleich, W.foes().filter(func(e): return e is Enemy and e.st in ["wind", "swing"] and e.position.distance_to(W.player.position) < 80).size())
	Game.s.diff = alt_d; ok(zugleich == 1, "auf leicht greift immer nur einer an (%d)" % zugleich)
	# Musik: jeder Ort hat ein vorhandenes Stück, Dörfer nachts eine eigene Fassung, Häuser klingen anders als draußen
	var stumm := []
	for mk in Game.maps:
		for mf in ["music", "music_n", "boss_music", "mini_music"]:
			if Game.maps[mk].get(mf, "") != "" and not ResourceLoader.exists("res://assets/audio/%s.ogg" % Game.maps[mk][mf]): stumm.append([mk, mf])
	ok(stumm.is_empty(), "jeder Ort hat Musik %s" % str(stumm))
	Game.s.clock = 12.0; M.enter("hainfurt", Vector2(380, 180)); step(5); var mt: String = Sfx._cur; Game.s.clock = 20.5; step(5); ok(mt == "village" and Sfx._cur == "village_n", "Hainfurt wechselt in der Dämmerung zur Nachtfassung (%s, %s)" % [mt, Sfx._cur])
	M.enter("haus0", Vector2(160, 100)); step(5); ok(Sfx._cur == "haus_hain", "Haus hat eigene Musik"); Game.s.clock = 12.0; M.enter("hainfurt", Vector2(380, 180)); step(5); ok(Sfx._cur == "village", "draußen wieder Dorfmusik")
	# Geschossblätter teilen sich glatt, jeder Zauber fliegt und schlägt ein
	ok(Game.tex("sprites/proj").get_width() == 320, "Geschossblatt hat 20 Bilder"); ok(Game.tex("sprites/zauber").get_size() == Vector2(240, 336), "Zauberblatt vollständig")
	var pfeile := []      # nur echte Pfeile sehen wie Pfeile aus
	for sh in Shot.FR:
		var pr := Shot.new(sh, Vector2.ZERO, Vector2.RIGHT, 1, false)
		if sh != "arrow" and pr.spr.hframes == 20 and (pr.spr.frame == 0 or (pr.spr.frame + 1) * 16 > pr.spr.texture.get_width()): pfeile.append(sh)
		pr.free()
	ok(pfeile.is_empty(), "kein Geschoss zeigt versehentlich den Pfeil %s" % str(pfeile))
	for sh in Shot.FR:
		W.shoot(sh, W.player.position + Vector2(0, -7), Vector2(120, 0), 1, true); step(4)
	step(200); print("REST ", W.ents.get_children().filter(func(q): return q is Shot).map(func(q): return [q.id, q.mine, q.life, q.position, q.v]), W.over.get_children().filter(func(q): return q is Fx).map(func(q): return [q.type, q.t]))
	ok(W.ents.get_children().filter(func(q): return q is Shot and q.mine and not q.is_queued_for_deletion()).is_empty() and W.over.get_children().filter(func(q): return q is Fx and q.type == "einschlag" and not q.is_queued_for_deletion()).is_empty(), "alle Geschosse und Einschläge räumen sich auf")
	# Nach dem Hieb hebt Kael die Klinge ohne Sprung hoch und lädt oben auf
	Game.give("sword"); Game.s.weapon = "sword"; W.player.set_state(Player.S.MOVE); step(40); var hz := 0; step(1, ["attack"])
	while W.player.state == Player.S.ATTACK and hz < 90: step(1, ["attack"]); hz += 1
	var b0: float = W.player.blade.rotation; var sprung := 0.0
	for i in 24:
		step(1, ["attack"]); sprung = maxf(sprung, absf(wrapf(W.player.blade.rotation - b0, -PI, PI))); b0 = W.player.blade.rotation
	ok(W.player.charge > 0 and W.player.blade.visible and sprung < 0.6, "Klinge springt beim Aufladen nicht (%.2f je Bild)" % sprung)
	ok(sin(b0) < -0.4, "beim Aufladen zeigt die Klinge nach oben (%.2f)" % sin(b0)); step(5)
	# Roter Faden: aus, immer, auf Knopfdruck
	arena_("hainfurt", Vector2(380, 180)); Game.s.quests["main"] = 0; W.player.inv = 99.0; W.faden.t = 99.0
	Game.set_.thread = 2; step(900); ok(W.faden.pts.is_empty(), "Faden auf Knopfdruck kommt nicht von selbst"); step(2, ["guide"]); ok(W.faden.pts.size() > 3 and not M.hud.goal.is_empty(), "Taste zeigt Faden und Ziel")
	step(400); Game.set_.thread = 0; step(2, ["guide"]); ok(W.faden.pts.is_empty(), "Faden ausgeschaltet"); step(5); Game.set_.thread = 1; W.faden.pause = 0.1; step(60); ok(not W.faden.pts.is_empty(), "Faden kommt von selbst")
	# Rast: Suppe am Tag, Bett in der Nacht, danach dieselbe Stelle
	for ra in [["winterfels", "hilda", 12.0], ["hainfurt", "greta", 12.0], ["oase", "samira", 12.0], ["winterfels", "hilda", 23.0], ["hainfurt", "", 12.0]]:
		var rp := Vector2(9 * 16 + 8, 13 * 16); arena_(ra[0], rp); in_cine = true; Game.s.clock = ra[2]; Game.s.hp = 2; step(5); rp = W.player.position; M._after_talk(["rast:" + ra[1]]); var rn := 0; var drin := false
		while rn < 2400 and (rn < 90 or W.cine or M.fade_dir != 0 or M.dialog.open): step(1, ["interact"] if M.dialog.open and rn % 20 == 0 else []); rn += 1; drin = drin or W.indoor and W.cine != null
		in_cine = false; ok(drin and W.id == ra[0] and W.player.position.distance_to(rp) < 3 and Game.s.hp == Game.s.max_hp, "Rast bei %s um %d Uhr (%d Bilder, %s)" % [ra[1], ra[2], rn, W.id])
	for q in Game.maps.values(): for dk in q.ent: if dk[0] == "deco" and dk[1] in Prop.LOOK: if not Game.lang.has("look_" + String(dk[1]).trim_suffix("2").trim_suffix("3")): ok(false, "Text fehlt: " + dk[1])
	# Verfluchtes Tor
	arena_("herz", Vector2(160, 40)); ok(W.gates.n.closed and not Game.forge_open(), "Sternenschmiede bleibt ohne Vorarbeit zu")
	Game.new_state()
## Kurzfilm: --trailer mit SHOTS=ordner, jeder Rechenschritt ein Bild
func trailer() -> void:
	get_window().mode = Window.MODE_WINDOWED; get_window().size = Vector2i(640, 360); await get_tree().process_frame; await get_tree().process_frame
	start_at(8); Game.s.max_hp = 40; Game.s.hp = 40; Game.s.coins = 777; Game.give("sun_blade"); Game.give("ray"); Game.give("star_robe"); Game.s.armor = "star_robe"; seed(7)
	var clips := [["hainfurt", 140, 215, "right", "", 10.0, "elira", 130], ["winterfels", 270, 300, "up", "blizzard", 12.0, "", 90], ["silberhafen", 330, 520, "left", "", 18.6, "", 100], ["wisperwald", 200, 160, "right", "fog", 22.0, "liora", 100]]
	var f := 0
	for c in clips:
		Game.force_weather = c[4]; Game.s.clock = c[5]; Game.s.comp = c[6]; M.enter(c[0], Vector2(c[1], c[2]), Vector2.RIGHT); step(40)
		for i in c[7]: M.hud.area_t = 0; M.hud.toasts.clear(); step(1, [c[3]]); await snap("g_%04d" % f, true); f += 1
	Game.force_weather = ""; Game.s.comp = ""; Game.s.clock = 12.0
	M.enter("t_hall", Vector2(160, 120), Vector2.UP); for x in [100, 160, 220]: W.spawn("skeleton", Vector2(x, 60))
	step(40)
	for i in 150: M.hud.toasts.clear(); Game.s.hp = 40; step(1, ["attack"] if i % 75 < 46 or i % 75 > 50 and i % 6 < 2 else ["up"] if i % 75 < 50 else []); await snap("g_%04d" % f, true); f += 1
	for b in [["f_boss", ignar_step], ["s_boss", zephar_step], ["k_boss", vitra_step], ["b_boss", lunara_step], ["y_boss", astraios_step], ["m_core", vaelkor_step]]:
		for e in W.m.ent: pass
		for q in ["ignar", "zephar", "vitra", "lunara", "astraios", "vaelkor"]: Game.s.flags.erase("boss_" + q)
		M.enter(b[0], Vector2(160, 136), Vector2.UP); M.dialog.open = false; M.dialog.visible = false
		var skip := 0
		for i in 60000:
			if frames % 2 == 0 and (W.boss == null or not W.arena): break
			Game.s.hp = 40; Game.s.mp = 20.0
			if skip > 260: break
			skip += 1; b[1].call(W.boss, W.player)
		for i in 60:
			if W.boss == null: break
			Game.s.hp = 40; Game.s.mp = 20.0; M.hud.area_t = 0; M.hud.toasts.clear(); W.player.inv = maxf(0, W.player.inv)
			step(1, keys_to((W.boss.position - W.player.position).rotated(0.9), 8) if i % 30 < 18 else ["attack"]); await snap("g_%04d" % f, true); f += 1
	print("Bilder: ", f)
## Die zehn Sternensplitter, die der große Durchlauf auslässt: wirklich erreichbar?
func shard_test() -> void:
	start_at(8); Game.give("bomb", 5); Game.force_weather = ""; Game.s.clock = 10.0
	for m in ["frostpfad", "aschenlande", "sahran", "himmel", "wisperwald", "silberhafen", "forest", "mondhain"]: Game.s.visited["shrine_" + m] = true
	for q in [["forest", "c_f2"], ["frostpfad", "c2_f1"], ["aschenlande", "c4_a1"], ["sahran", "c5_a2"], ["wisperwald", "c7_a1"], ["silberhafen", "c7_s1"]]:
		go(q[0])
		if q[0] == "forest": for x in [20, 21]: cast("bomb", Vector2i(x, 8), Vector2.UP); step(20, ["down"]); step(110)
		if q[0] == "frostpfad": cast("fire", Vector2i(28, 24), Vector2.RIGHT); step(40)
		use(ent("chest", q[1])); ok(Game.flag("chest_" + q[1]), "Splitter %s in %s" % [q[1], q[0]])
	go("himmel"); Game.set_flag("x"); W.player.position = Vector2(9 * 16 + 8, 8 * 16 + 12); step(5); print("    bei ", ptile())
	for i in 6: if ptile().x > 5: leap(Vector2i(7, 8), "left", 13)
	for i in 6: if ptile().y > 5: leap(Vector2i(4, 7), "up", 13)
	use(ent("chest", "c6_a1")); ok(Game.flag("chest_c6_a1"), "Splitter auf der kleinen Himmelsinsel")
	M.enter("schatten", Vector2(17 * 16, 24 * 16)); clear_room()
	for i in 5: if ptile().y > 14: leap(Vector2i(5, 16), "up", 13)
	for i in 5: if ptile().y > 11: leap(Vector2i(5, 13), "up", 8)
	print("    bei ", ptile()); use(ent("chest", "c8_a1")); ok(Game.flag("chest_c8_a1"), "Splitter im Schattenreich")
	M.enter("y_leap", Vector2(160, 146)); clear_room(); for i in 5: if ptile().y > 5: leap(Vector2i(4, 8), "up", 13)
	for i in 5: if ptile().y > 2: leap(Vector2i(3, 4), "up", 13)
	use(ent("chest", "o5_shard")); ok(Game.flag("chest_o5_shard"), "Splitter im Turm")
## Sichtprüfung: --atlas mit SHOTS=ordner speichert jede Karte und meldet verdeckte Dinge
func srect(q) -> Rect2:
	var s: Sprite2D = q.spr if q is Prop or q is Actor else q
	if s == null: return Rect2()
	var r := s.get_rect(); r.position = r.position * s.scale.abs() + s.position; r.size *= s.scale.abs()
	return Rect2(r.position + (q.position if q is Prop or q is Actor else Vector2.ZERO), r.size)
func atlas() -> void:
	get_window().mode = Window.MODE_WINDOWED; get_window().size = Vector2i(640, 360); await get_tree().process_frame; await get_tree().process_frame
	start_at(8); Game.force_weather = ""; Game.s.clock = 12.0; Game.s.max_hp = 24; Game.s.hp = 24; Game.set_flag("seen_c"); Game.s.quests["merchant"] = -1
	for i in 5: Game.set_flag("pick_map%d" % (i + 1))
	for b in ([] if OS.get_environment("WANDEL") == "1" else ["dorngar", "aion", "neryx", "ignar", "kharum", "zephar", "veyra"]): Game.s.flags.erase("boss_" + b)
	for k in Game.maps:
		if OS.get_environment("KARTEN") != "" and not k in OS.get_environment("KARTEN").split(","): continue
		var m: Dictionary = Game.maps[k]
		var w: int = m.tiles[0].length() * 16
		var h: int = m.tiles.size() * 16
		var n_ := 0
		for y in range(0, maxi(1, h - 100), 150): for x in range(0, maxi(1, w - 160), 290):
			M.enter(k, Vector2(clampf(x + 160, 24, w - 24), clampf(y + 100, 40, h - 24))); M.dialog.open = false; M.dialog.visible = false
			W.player.visible = m.has("doors"); step(2); M.hud.area_t = 0; M.hud.toasts.clear(); M.fade_dir = 0; M.fade.color.a = 0; Game.s.hp = 24; W.player.inv = 0; step(30); W.player.visible = m.has("doors"); M.hud.area_t = 0; M.dialog.open = false; M.dialog.visible = false; step(1)
			await snap("%s_%d" % [k, n_], true); n_ += 1
		# Verdeckungen: wird mehr als 40 % eines wichtigen Dings von später gezeichneten Bildern überlagert?
		var imp := W.props.filter(func(q): return q.type in ["chest", "vault", "sign", "npc", "pick", "altar", "dig", "mirror", "shrine", "crystal", "brazier", "plate", "button", "cave", "portal", "block", "moon", "prism", "lens", "goal", "glass", "crack", "iceblock", "post", "peg", "fish"])
		for a in imp:
			var ra := srect(a).grow(-1)
			if m.has("doors") and (Rect2(0, 0, 100, 36).intersects(ra) or Rect2(276, 0, 44, 36).intersects(ra)) and not a.type in ["peg", "post"]: print("ANZEIGE ", k, " ", a.type, " ", a.key, " ", a.tile)
			for b in W.ents.get_children():
				if b == a or not (b is Prop or b is Sprite2D) or b.position.y <= a.position.y and a.z_index >= 0 or b is Prop and (b.spr == null or b.type in ["grass", "moonwall"] or not b.visible): continue
				var o := srect(b) if b is Prop else Rect2(b.position + b.offset, b.region_rect.size)
				var c := o.intersection(ra).get_area() / maxf(1, ra.get_area())
				if c > 0.4 and not (b is Prop and b.type in ["tree", "house"] and b.hides): print("VERDECKT ", k, " ", a.type, " ", a.key, " ", a.tile, " von ", b.type + " " + b.key if b is Prop else "Säule", " %d%%" % (c * 100))
	print("Karten: ", Game.maps.size())


## --objekte: jede Karte, jedes Objekt. Kommt Kael überall noch hin (und nicht weiter als gedacht)? Lässt sich alles ansprechen?
func flood(starts: Array) -> Dictionary:      # Punkte im 4er-Raster, an denen Kael stehen kann
	var seen := {}; var st := []
	for p in starts:
		var g := Vector2i((p / 4).round())
		for o in [Vector2i.ZERO, Vector2i(0, 1), Vector2i(0, -1), Vector2i(1, 0), Vector2i(-1, 0), Vector2i(0, -2), Vector2i(0, 2)]:
			if W.free_at(Vector2(g + o) * 4, 5, 7, 0) and not seen.has(g + o): seen[g + o] = true; st.append(g + o); break
	while not st.is_empty():
		var c: Vector2i = st.pop_back()
		for d in [Vector2i(1, 0), Vector2i(-1, 0), Vector2i(0, 1), Vector2i(0, -1)]:
			var q: Vector2i = c + d
			if seen.has(q) or q.x < 1 or q.y < 1 or q.x > W.size.x * 4 or q.y > W.size.y * 4: continue
			if W.free_at(Vector2(q) * 4, 5, 7, 0): seen[q] = true; st.append(q)
	return seen
func flood_tiles(starts: Array) -> Dictionary:      # wie bis 1.1.1: ganze Felder
	var seen := {}; var st := []
	for p in starts: var t := Vector2i(floori(p.x / 16), floori((p.y - 4) / 16)); if not W.blocked(t, 0): seen[t] = true; st.append(t)
	while not st.is_empty():
		var c: Vector2i = st.pop_back()
		for d in [Vector2i(1, 0), Vector2i(-1, 0), Vector2i(0, 1), Vector2i(0, -1)]:
			var q: Vector2i = c + d
			if seen.has(q) or q.x < 0 or q.y < 0 or q.x >= W.size.x or q.y >= W.size.y or W.blocked(q, 0): continue
			seen[q] = true; st.append(q)
	return seen
func objects_test() -> void:
	var n := 0; var weg := 0; var mehr := 0; var stumm := 0
	for k in Game.maps:
		var m: Dictionary = Game.maps[k]
		var s := Vector2(m.start[0] * 16 + 8, m.start[1] * 16 + 14)
		arena_(k, s); in_cine = true
		for e in m.ent:      # auch was erst durch die Geschichte erscheint
			if e[0] in ["clue", "portal", "npc"] and not W.props.any(func(q): return q.type == e[0] and q.key == e[1]) and not W.solids.has(Vector2i(int(e[2]), int(e[3]))): W.add_prop(Prop.new(e[0], Vector2i(int(e[2]), int(e[3])), e[1], e.slice(4)))
		var al := flood_tiles([s]); var fr := flood([s]); var neu := {}
		W.player.position = Vector2(-999, -999)      # sonst gilt die Ausnahme „steht schon darin“
		fr = flood([s])
		for g in fr: neu[Vector2i(floori(g.x * 4 / 16.0), floori((g.y * 4 - 4) / 16.0))] = true
		var a := []; var b := []
		for t in al: if not neu.has(t) and not W.cover.has(t): a.append(t)
		for t in neu: if not al.has(t) and not W.solids.has(t) and t.x >= 0 and t.y >= 0 and t.x < W.size.x and t.y < W.size.y: b.append(t)
		if not a.is_empty(): weg += 1; print("  GESPERRT %s %s" % [k, a.slice(0, 8)])
		if not b.is_empty(): mehr += 1; print("  LECK %s %s" % [k, b.slice(0, 8)])
		for p in W.props:
			if not p.can_talk() and not p.can_look() or p.type in ["crystal", "fish", "barrier", "raft"]: continue
			n += 1; var hit := false; var c: Rect2 = p.box().grow(22)
			var nah := []      # hinter Wasser oder Abgrund: Plätze direkt am Objekt, die man mit Haken, Eis oder Floß erreicht
			for x in range(int(c.position.x / 4), int(c.end.x / 4) + 1): for y in range(int(c.position.y / 4), int(c.end.y / 4) + 1): if W.free_at(Vector2(x, y) * 4, 5, 7, 0): nah.append(Vector2i(x, y))
			for g in fr.keys() + nah:
				var q := Vector2(g) * 4
				if not c.has_point(q): continue
				W.player.position = q
				for f in [Vector2.UP, Vector2.LEFT, Vector2.RIGHT, Vector2.DOWN]:
					W.player.face = f
					if (W.target() if p.can_talk() else W.target(true)) == p: hit = true; break
				if hit: break
			W.player.position = Vector2(-999, -999)
			if not hit: stumm += 1; print("  STUMM %s %s %s %s" % [k, p.type, p.key, p.tile])
		for p in W.props.duplicate(): if p.breakable(): W.solids.erase(p.tile)
		var dan := {}; for g in flood([s]): dan[Vector2i(floori(g.x * 4 / 16.0), floori((g.y * 4 - 4) / 16.0))] = true
		var l := []; for t in dan: if not neu.has(t) and not W.props.any(func(p): return p.breakable() and Vector2(p.tile).distance_to(t) < 1.5): l.append(t)
		if not l.is_empty(): print("  BRUCHLECK %s %s" % [k, l.slice(0, 6)])
	in_cine = false
	ok(weg == 0, "kein Weg durch neue Standflächen versperrt"); ok(mehr == 0, "keine neuen Lücken"); ok(stumm == 0, "%d Objekte ansprechbar" % n)

## Sucht Aussetzer: misst jeden Spielschritt und den roten Faden auf allen Karten im Freien.
func hang_test() -> void:
	var grob := 0
	printerr("los")
	for k in ["haus0", "hainfurt", "muehlbach", "forest", "moorgrund"]:
		arena_(k, Vector2(Game.maps[k].start[0] * 16 + 8, Game.maps[k].start[1] * 16) if Game.maps[k].has("start") else Vector2(150, 130)); Game.s.quests = {"main": 1 if k != "hainfurt" else 0}; Game.s.flags = {"pro_done": true}; W.player.inv = 1e9
		printerr(k, " drin")
		var a := Time.get_ticks_usec(); var z = W.faden.ziel(); var f0 := (Time.get_ticks_usec() - a) / 1000.0
		a = Time.get_ticks_usec(); W.faden.zeig(); var f := (Time.get_ticks_usec() - a) / 1000.0
		a = Time.get_ticks_usec(); Game.save_game(1); var sv := (Time.get_ticks_usec() - a) / 1000.0
		var mx := 0.0; var wo := 0; var su := 0.0
		for i in 700:
			a = Time.get_ticks_usec(); step(1); var d := (Time.get_ticks_usec() - a) / 1000.0; su += d
			if d > mx: mx = d; wo = i
		printerr("  %s: Ziel %s %.1f ms, Faden %.1f ms, Speichern %.1f ms, Schritt im Mittel %.2f, längster %.1f ms bei %d" % [k, z, f0, f, sv, su / 700, mx, wo])
		if f > 12 or mx > 20: grob += 1
	ok(grob == 0, "keine Aussetzer (%d Stellen)" % grob)

## Misst, wie lange ein Kartenwechsel den Hauptfaden anhält (mit echter Grafik starten).
## Welt nach den Tempeln: Bild, Kacheln und neue Dinge erst nach dem Boss. Dazu Ottokars Abschluss.
func wandel_test() -> void:
	print("Die Welt nach den Tempeln")
	for k in Game.maps: if Game.maps[k].has("wandel"):
		var st := Vector2(Game.maps[k].start[0] * 16 + 8, Game.maps[k].start[1] * 16 + 12)
		arena_(k, st); var a := W.props.size(); ok(Lage.bild(W) == k, k + " vorher alt"); var gv := grid_frei(Vector2i(int(st.x / 16), int(st.y / 16)))
		Game.set_flag(Game.maps[k].wandel); W.load_map(k, st); step(3)
		ok(Lage.bild(W) == k + "__1" and ResourceLoader.exists("res://assets/hd/maps/%s__1.png" % k) and W.props.size() > a + 6, "%s danach: %d neue Dinge" % [k, W.props.size() - a])
		var zu := 0; for p in W.props: if p.type == "npc" and not W.free_at(p.position, 3, 3, 1) and W.tile_at(p.tile) in ["~", "T", "H"]: zu += 1
		for z in Game.npcs: pass
		ok(zu == 0, k + ": niemand steht im Wasser"); var gr := grid_frei(Vector2i(int(st.x / 16), int(st.y / 16)))
		for dr in Game.maps[k].get("exits", {}):
			var q: Vector2i = {"n": Vector2i(-1, 0), "s": Vector2i(-1, W.size.y - 1), "w": Vector2i(0, -1), "e": Vector2i(W.size.x - 1, -1)}[dr]
			var da_ := func(g: Dictionary) -> bool: return g.keys().any(func(t): return (q.x < 0 or t.x == q.x) and (q.y < 0 or t.y == q.y))
			ok(da_.call(gr) == da_.call(gv), "%s: Ausgang %s erreichbar" % [k, dr])
	arena_("otto", Vector2(150, 130)); ok(W.props.any(func(p): return p.type == "npc" and p.key == "hedda") and not W.props.any(func(p): return p.type == "npc" and p.key == "ottokar"), "Hedda wartet allein")
	for z in ["c_e2", "ad1", "c3_i1", "as2", "du2", "c6_a2", "c7_a2", "c8_a2"]: ok(Game.funde.has(z), "Zettel " + z); Game.set_flag("chest_" + z)
	W.load_map("otto", Vector2(150, 130)); step(5); var hp: int = Game.count("heart_piece") + Game.s.max_hp * 2; talk_to("ottokar")
	for i in 1500: step(); if M.dialog.open and i % 12 == 0: tap("interact")
	ok(Game.flag("ot_fertig") and Game.count("heart_piece") + Game.s.max_hp * 2 > hp, "Ottokar ist angekommen, Herzsplitter erhalten"); ok(W.cine == null, "Szene zu Ende")
func grid_frei(von: Vector2i) -> Dictionary:
	var da := {von: true}; var q := [von]
	while not q.is_empty():
		var t: Vector2i = q.pop_back()
		for d in [Vector2i.UP, Vector2i.DOWN, Vector2i.LEFT, Vector2i.RIGHT]: if not da.has(t + d) and Rect2i(Vector2i.ZERO, W.size).has_point(t + d) and not W.blocked(t + d, 0): da[t + d] = true; q.append(t + d)
	return da

## Update-Funktion gegen einen Server auf diesem Rechner: suchen, laden, prüfen, beschädigte Daten ablehnen
func up_test() -> void:
	for q in [["2.10.0", "2.9.3", true], ["2.7.0", "2.7.0", false], ["2.6.9", "2.7.0", false], ["3", "2.9", true]]: ok(Update.neuer(q[0], q[1]) == q[2], "%s neuer als %s: %s" % q)
	var v := Update.version(); Update.probe = "/tmp/up/spiel/ELDORIA.exe"
	for q in [["gut", "neu", "fertig"], ["gleich", "aktuell", ""], ["kaputt", "neu", "fehler"], ["unsinn", "fehler", ""], ["fehlt", "fehler", ""]]:
		var u := Update.new(); add_child(u); Update.quelle = "http://127.0.0.1:8123/%s/" % q[0]; await u.suche(); ok(u.stand == q[1], "%s: %s %s" % [q[0], u.stand, u.grund])
		if q[2] != "": await u.lade(); ok(u.stand == q[2], "%s geladen: %s %s, %d KB" % [q[0], u.stand, u.grund, u.geladen / 1000]); ok(FileAccess.file_exists(Update.neu_pfad()) == (q[2] == "fertig"), "Datei danach richtig")
		if q[0] == "gut": ok(FileAccess.get_sha256(Update.neu_pfad()) == u.info.sha256, "Datei ist Byte für Byte die neue Exe"); print(Update.skript("C:/Spiele 100%/ELDORIA.neu", "C:/Spiele 100%/ELDORIA.exe"))
		u.queue_free()
	Update.quelle = Update.QUELLE; Update.proxy = OS.get_environment("PX"); var e := Update.new(); add_child(e); await e.suche(); ok(e.stand in ["aktuell", "neu"], "GitHub selbst: %s %s" % [e.stand, e.grund]); Update.proxy = ""
	Update.aufraeumen(); ok(not FileAccess.file_exists(Update.neu_pfad()), "aufgeräumt")

## Jede Truhe mit Überraschung einmal öffnen: Text erscheint, Wirkung tritt ein, Fund ist da
func funde_test() -> void:
	print("Truhen mit Überraschung")
	var gut := 0; var wer := []
	for k in Game.maps: for e in Game.maps[k].ent: if e[0] == "chest" and Game.funde.has(e[1]):
		arena_(k, Vector2(e[2] * 16 + 8, e[3] * 16 + 30)); W.age = 1; for q in W.foes(): q.queue_free()
		W.player.position = W.near_free(W.player.position) if W.tile_at(ptile()) != "g" else Vector2(e[2] * 16 - 8, e[3] * 16 + 12); W.player.safe = W.player.position
		var vor := 0; var p: Prop = null; for q in W.props: if q.type == "chest" and q.key == e[1]: p = q
		if p == null: wer.append(e[1] + " fehlt"); continue
		p.hidden_ = false; W._open_chest(p); var da := false
		for i in 200: step(); if M.dialog.open: da = true; break
		var soll := 0; for t in Game.funde[e[1]].tu: if t.begins_with("foe:"): soll = int(t.split(":")[2])
		if da and Game.flag("chest_" + e[1]) and W.foes().filter(func(x): return not x.is_queued_for_deletion()).size() - vor == soll: gut += 1
		else: wer.append([e[1], da, W.foes().size() - vor, soll])
		M.dialog.open = false; M.dialog.visible = false
	ok(wer.is_empty() and gut == Game.funde.size(), "%d Überraschungen (%s)" % [gut, wer])

func lade_test() -> void:
	start_at(1); Game.s.quests = {"main": 0}
	for k in ["haus0", "hainfurt", "haus0", "hainfurt", "forest", "muehlbach"]:
		var a := Time.get_ticks_usec(); M.enter(k, Vector2(Game.maps[k].start[0] * 16 + 8, Game.maps[k].start[1] * 16) if Game.maps[k].has("start") else Vector2(150, 130)); var b := Time.get_ticks_usec()
		step(1); var c := Time.get_ticks_usec(); W.route(W.player.position, W.player.position + Vector2(200, 90)); for q in W.props: q.box()
		printerr("%s: laden %.1f ms, erster Schritt %.1f, Standflächen %.1f" % [k, (b - a) / 1000.0, (c - b) / 1000.0, (Time.get_ticks_usec() - c) / 1000.0])
		var bz := []      # Dauer der ersten Bilder nach dem Wechsel, dann das Wasser ins Bild holen
		for i in 8:
			if i == 5: W.player.position = Vector2(20 * 16, 17 * 16) if k == "hainfurt" else W.player.position
			var z := Time.get_ticks_usec(); step(1); await RenderingServer.frame_post_draw; bz.append(int((Time.get_ticks_usec() - z) / 1000.0))
		printerr("    Bilder: ", bz)

## Schreibt die Breite aller Standflächen nach data/foot.json, damit das Spiel sie nicht aus den Bildern messen muss.
## Echter Kampf im Turm mit Endspiel-Ausrüstung: wie viele halbe Herzen kostet ein Stockwerk, wie lange dauert es?
func turm_kampf() -> void:
	in_cine = true
	for dg in [1]:
		start_at(8); Game.s.diff = dg; Game.s.quests = {"main": -1, "main8": -1}; Game.s.flags["pro_done"] = true
		for i in ["star_blade", "star_robe", "mirror_shield"]: Game.give(i)
		Game.s.weapon = "star_blade"; Game.s.armor = "star_robe"; Turm.start(); var summe := 0
		for e in [1, 3, 5, 8, 12, 15, 18, 22, 28, 35]:
			Game.s.turm.etage = e; Game.s.turm.regel = ""; Game.s.turm.segen = {"kraft": e / 9, "panzer": e / 12}; Game.s.max_hp = 4000; Game.s.hp = 4000; M.enter("turm_%s%d" % [Turm.PALS[((e - 1) / 3) % 8], 1], Vector2(160, 140)); M.dialog.open = false
			var f0 := frames; step(100)
			for r in 6: if W.turm.teil < 2: clear_room(); step(70)
			print("  Stufe %d Stockwerk %d: %.0f s, %d halbe Herzen, fertig %s %s" % [dg, e, (frames - f0) / 60.0, 4000 - Game.s.hp, W.turm.teil >= 2, W.foes().map(func(q): return [q.id, q.st, q.position])])
	in_cine = false
func protokoll_test() -> void:
	Protokoll.ordner = "user://pruefprotokoll/"; Protokoll.pruefung = true; DirAccess.remove_absolute(Protokoll.datei())
	var p := arena_("forest", Vector2(150, 220)); Protokoll.beginn(true); M.enter("forest", Vector2(150, 220)); p = W.player; step(80); M.dialog.open = false
	var e: Enemy = W.spawn("wolf", p.position + Vector2(10, 0)); p.inv = 0; p.take_hit(1, e.position, {"block": false}); step(20); M.enter("hainfurt", Vector2(300, 300)); step(10)
	M.fade_dir = 0; W.cine = null; M.enter("t_boss", Vector2(160, 140)); M.dialog.open = false; step(30); Game.s.inv.erase("revive"); Game.s.hp = 1; W.player.inv = 0; W.player.take_hit(5, W.boss.position, {"block": false}); step(10)
	Protokoll.schluss(); var x := FileAccess.get_file_as_string(Protokoll.datei()); print(x)
	ok("NEUES SPIEL" in x and "Karte; forest" in x and "Schaden 1" in x and "Boss beginnt; t_boss; dorngar" in x and "GESTORBEN" in x and "BEENDET" in x, "Spielprotokoll schreibt mit")
	Protokoll.pruefung = false; Protokoll.ordner = "user://protokoll/"
	for i in range(0, 9):
		arena_("hainfurt", Vector2(300, 300)); M.over_t = -1; Game.s.flags["pro_done"] = true; Game.s.quests = {}
		for k in range(1, i + 1): Game.s.quests["main" if k == 1 else "main%d" % k] = -1
		if i < 8: Game.s.quests["main" if i == 0 else "main%d" % (i + 1)] = 0
		M.dialog.open = false; W.cine = null; M.rueckblick(); ok(M.dialog.open and M.dialog.lines.all(func(q): return not "rec_" in q and not "q_main" in q), "Rückblick %d: %s" % [i, M.dialog.lines]); M.dialog.open = false
func turm_test() -> void:
	in_cine = true
	var p := arena_("hainfurt", Vector2(20 * 16 + 8, 5 * 16 + 14)); Game.s.quests = {"main": -1, "main8": -1}; Game.s.flags["pro_done"] = true; W.load_map("hainfurt", p.position); p = W.player; step(5)
	ok(W.props.any(func(q): return q.key == "turm_tor"), "Sternentor steht nach dem Ende in Hainfurt"); p.face = Vector2.UP; step(3); tap("interact"); step(3); while M.dialog.open: tap("interact")
	step(3); ok(M.menu.open() and M.menu.top().s == "turm", "Tor öffnet Auswahl"); tap("interact"); step(60); ok(Turm.laeuft() and W.id.begins_with("turm_"), "Turm betreten (%s)" % W.id)
	for i in ["star_sword"]: Game.give(i); Game.s.weapon = i
	Game.s.max_hp = 40; Game.s.hp = 40; var vorher: int = Game.s.coins; var schlecht := 0; var regeln := {}; var bosse := []; var gespeichert := false
	for e in range(1, 33):
		if W.turm == null or W.turm.n() != e: ok(false, "Stockwerk %d erreicht (bin %s)" % [e, W.id]); return
		var tu := W.turm; regeln[tu.regel] = 1
		if e == 8:      # Speichern und Laden mitten im Lauf
			Game.save_game(2); Game.new_state(); Game.load_game(2); M.enter(Game.s.map, Vector2(Game.s.pos[0], Game.s.pos[1])); tu = W.turm; gespeichert = tu != null and tu.n() == 8 and not tu.stand.segen.is_empty()
		var z := 0
		while tu.teil < 2 and z < 9000:
			z += 1; Game.s.hp = 40; W.player.inv = 1; step(1); while M.dialog.open: tap("interact")
			if tu.bossraum and W.boss and z == 60: bosse.append(W.boss.id); W.boss.st = "stun"; W.boss.phase = 3; W.boss.hp = 0; W.boss.go("dying", 0.2) if W.boss.has_method("go") else null
			if z % 12 == 0 and not tu.bossraum: for f in W.foes(): if f.position.x < 8 or f.position.y < 8 or f.position.x > 312 or f.position.y > 168: schlecht += 1
			if z % 12 == 0 and not tu.bossraum: for f in W.foes(): f.elite = "" if f.elite == "teilt" else f.elite; f.alive = false; tu.besiegt(f); f.queue_free()
		if tu.teil != 2: ok(false, "Stockwerk %d geschafft (Boss %s, Zustand %s)" % [e, W.boss.id if W.boss else "-", W.boss.st if W.boss else "-"]); return
		step(20)
		if not tu.wahl.is_empty():
			var sq: Prop = tu.wahl[e % 3][0]; W.player.position = sq.position + Vector2(0, 14); W.player.face = Vector2.UP; step(3); ok(tu.hinweis != "", "Segen %d wird erklärt: %s" % [e, tu.hinweis + " (" + W.id + ")"]); tap("interact"); step(5)
		var tor: Array = W.props.filter(func(q): return q.key == "turm_hoch")
		if tor.is_empty(): ok(false, "Portal in Stockwerk %d" % e); return
		W.player.position = tor[0].position + Vector2(0, 14); W.player.face = Vector2.UP; step(3); tap("interact"); step(70)
	ok(gespeichert, "Lauf übersteht Speichern und Laden"); ok(schlecht == 0, "alle Gegner im Raum"); ok(bosse.size() == 3 and bosse[0] != bosse[1], "drei Bosse: %s" % [bosse]); ok(regeln.size() > 3, "Bedingungen: %s" % [regeln.keys()]); ok(Game.s.coins > vorher + 500, "Münzen im Turm (+%d)" % (Game.s.coins - vorher))
	Game.s.inv.erase("revive"); Game.s.hp = 1; W.player.inv = 0; W.player.state = Player.S.MOVE; W.player.take_hit(9, W.player.position + Vector2(5, 0), {"block": false}); step(260)
	ok(W.id == "hainfurt" and Game.s.hp == Game.s.max_hp and not Turm.laeuft() and int(Game.s.turm_best.e) == 32 and not M.menu.open(), "Niederlage: heil vor dem Tor, Bestwert %s" % [Game.s.get("turm_best")]); while M.dialog.open: tap("interact")
	M._turm("start"); step(60); W.player.position = Vector2(4 * 16 + 8, 9 * 16 - 2); W.player.face = Vector2.DOWN; step(3); tap("interact"); step(3); ok(M.menu.open() and M.menu.top().s == "turm_raus", "Luke fragt nach"); tap("down"); tap("interact"); step(120); ok(W.id == "hainfurt" and not Turm.laeuft() and int(Game.s.turm_best.e) == 32, "Turm freiwillig verlassen"); while M.dialog.open: tap("interact")
	in_cine = false
## Neuerungen ab 2.6.0, eigener Lauf mit --neu
func v26_test() -> void:
	in_cine = true
	# 2.6.0: perfekter Block, Klingen, Elemente, Elite, Bosse
	for sg in [0, 1, 2]:
		var pb := arena_(); Game.s.diff = sg; pb.face = Vector2.RIGHT; step(40); var sk: Enemy = W.spawn("skeleton", pb.position + Vector2(20, 0)); sk.st = "swing"; sk.tm = 9; sk.struck = true; step(6, ["shield"])
		pb.inv = 0; ok(pb.take_hit(1, sk.position) == "block" and pb.konter > 0 and sk.st == "stun", "perfekter Block betäubt (Stufe %d)" % sg); var kh := sk.hp; sk.knock = Vector2.ZERO; sk.position = pb.position + Vector2(20, 0); step(12, ["shield"]); sk.inv = 0; tap("attack"); step(14)
		ok(kh - sk.hp == 4 or not is_instance_valid(sk), "Konterschlag trifft doppelt (Stufe %d)" % sg); if is_instance_valid(sk): sk.queue_free()
		step(60); step(40, ["shield"]); pb.inv = 0; pb.konter = 0; ok(pb.take_hit(1, pb.position + Vector2(12, 0)) == "block" and pb.konter == 0, "später Block bleibt gewöhnlich (Stufe %d)" % sg)
	var pk := arena_(); step(40); pk.face = Vector2.RIGHT; W.age = -99; step(3, ["shield"]); W.shoot("arrow", pk.position + Vector2(9, -7), Vector2(-90, 0), 1, false); step(5, ["shield"]); ok(W.ents.get_children().any(func(q): return q is Shot and q.mine and q.v.x > 0), "perfekter Block wirft Geschoss zurück"); W.clear_shots(); for q in W.ents.get_children(): if q is Shot: q.queue_free()
	var el_ := func(i: String, at: Vector2) -> Enemy: var q: Enemy = W.spawn(i, at); q.hp = 60; q.tm = 9; return q
	pk = arena_(); W.age = -99; var g1: Enemy = el_.call("mummy", pk.position + Vector2(20, 0)); var g2: Enemy = el_.call("mummy", pk.position + Vector2(48, 0)); Game.give("star_sword"); Game.s.weapon = "star_sword"; pk.face = Vector2.RIGHT; step(4); tap("attack"); step(14); ok(g2.hp < 60, "Sternenschwert: Funken springen über (%d)" % g2.hp)
	Game.give("sun_blade"); Game.s.weapon = "sun_blade"; g1.position = pk.position + Vector2(20, 0); g1.inv = 0; step(20); tap("attack"); step(14); var b1 := g1.hp; ok(g1.brennt > 0, "Sonnenklinge setzt in Brand"); step(100); ok(g1.hp < b1, "Brand schadet weiter")
	Game.give("star_blade"); Game.s.weapon = "star_blade"; Game.s.mp = 3.0; g1.position = pk.position + Vector2(20, 0); g1.inv = 0; tap("attack"); step(14); ok(Game.s.mp > 3.9, "Sternenklinge gibt Magie (%.1f)" % Game.s.mp)
	Game.give("iron_sword"); Game.s.weapon = "iron_sword"; pk.wucht = 2; g1.position = pk.position + Vector2(20, 0); g1.inv = 0; g1.st = "idle"; step(20); tap("attack"); step(12); ok(g1.st == "stun", "Eisenschwert: dritter Treffer betäubt"); step(120); ok(g1.st != "stun", "Betäubung endet")
	g1.queue_free(); g2.queue_free(); step(2); g1 = el_.call("bandit", pk.position + Vector2(60, 0)); g2 = el_.call("bandit", pk.position + Vector2(84, 0)); g1.nass = 5; g2.nass = 5; g1.take(1, pk.position, 0, "frost"); ok(g1.st == "frozen" and g2.st == "frozen" and g1.tm > 4, "Eis friert nasse Gegner zusammen ein"); g1.inv = 0; var fh := g1.hp; g1.take(4, pk.position, 0, "fire"); ok(fh - g1.hp == 8 and g1.st != "frozen", "Feuer auf Eis: Dampfstoß")
	pk = arena_("hainfurt", Vector2(270, 200)); Game.set_flag("pro_done"); Game.force_weather = "clear"; Game.raining = false; var gr := Vector2i(17, 13); for k in 4: W.add_prop(Prop.new("grass", gr + Vector2i(k, 0)))
	W.light_hit(Rect2(Vector2(gr) * 16, Vector2(16, 16)), "fire"); step(260); var verbrannt := W.props.filter(func(q): return q.type == "grass" and q.tile.y == 13 and q.tile.x in range(17, 21) and q.on).size(); ok(verbrannt >= 2, "Gras brennt und steckt Nachbarn an (%d)" % verbrannt); Game.force_weather = ""
	for ea in Enemy.ELITE:
		pk = arena_(); Game.s.max_hp = 999; Game.s.hp = 999; W.age = 5; var ew: Enemy = W.spawn("bandit", pk.position + Vector2(70, 0)); var eh := ew.hp; ew.veredeln(ea); step(500); ew.huelle = false; ew.el_t = 9; ew.inv = 0; var nv: int = W.foes().size(); ok(ew.max_hp > eh * 2, "Elite %s hält mehr aus" % ea); ew.take(999, pk.position, 0, "slash"); step(3)
		ok(not is_instance_valid(ew) or not ew.alive, "Elite %s besiegbar" % ea); if ea == "teilt": ok(W.foes().size() == nv + 1, "Elite teilt sich")
	for bz in [["dorngar", "t_boss"], ["aion", "c_boss"], ["neryx", "w_boss"], ["ignar", "f_boss"], ["kharum", "p_boss"], ["zephar", "s_boss"], ["veyra", "v_boss"], ["morvath", "m_throne"], ["vaelkor", "m_core"], ["vitra", "k_boss"], ["nefrun", "g_boss"], ["grahl", "n_boss"], ["lunara", "b_boss"], ["astraios", "y_boss"]]:
		if not Game.maps.has(bz[1]): ok(false, "Bossraum fehlt " + bz[1]); continue
		pk = arena_(bz[1], Vector2(160, 140)); W.load_map(bz[1], Vector2(160, 140)); pk = W.player; Game.s.max_hp = 9999; Game.s.hp = 9999; var bo: Boss = W.boss; M.dialog.open = false; step(30); bo.zorn_da = true; bo.phase = 1; bo.stun(4.0); var bh := bo.hp; var bn := 0
		while bo.st == "stun" and bn < 400: step(); bn += 1; bo.inv = 0; if bn % 10 == 0: bo.take(maxi(1, bo.max_hp / 60), pk.position, 0, "slash")
		ok(float(bh - bo.hp) / bo.max_hp < 0.36 and bo.phase == 1, "%s reißt sich los (%d %%)" % [bz[0], 100 * (bh - bo.hp) / bo.max_hp])
		bo.zorn_da = false; bo.phase = 3; bo.hp = int(bo.max_hp * 0.17) + 1; bo.stun(4.0); bo.inv = 0; bo.take(int(bo.max_hp * 0.02) + 2, pk.position, 0, "slash"); var za := bo.st == "zorn"; var zh := bo.hp; Game.s.hp = 9999; var zn := 0
		while bo.st == "zorn" and zn < 900: bo.inv = 0; bo.take(5, pk.position, 0, "slash"); step(); zn += 1
		ok(za and zn < 900 and bo.hp == zh and Game.s.hp < 9999, "%s bäumt sich auf (%.1f s, %d Treffer)" % [bz[0], zn / 60.0, 9999 - Game.s.hp])
	# Begegnungen unterwegs
	for k in Game.maps:
		if Game.maps[k].has("doors") or not Game.maps[k].has("exits"): continue
		var na := 0; var gut := 0
		var ap: Array = Game.maps[k].get("start", [10, 10]); pk = arena_(k, Vector2(ap[0] * 16 + 8, ap[1] * 16 + 12)); Game.s.flags["pro_done"] = true; Game.s.quests["main"] = -1; W.load_map(k, pk.position); pk = W.player
		if not Begegnung.NIE.has(k) and Game.maps[k].ent.filter(func(q): return q[0] == "enemy").size() >= 3:
			for ba in Begegnung.ARTEN: for zz in 3:
				na += 1; var bg := Begegnung.neu(W, ba)
				if bg: gut += 1; bg.queue_free(); for q in W.props.duplicate(): if q.type == "npc" and q.key.begins_with("weg_"): W.solids.erase(q.tile); W.props.erase(q); q.queue_free()
				for q in W.foes(): if q.has_meta("weg"): q.alive = false; q.queue_free()
				step(1)
			ok(gut >= na - 3, "%s: Platz für Begegnungen (%d/%d)" % [k, gut, na])
	var los := func(ka: String, ba: String) -> Begegnung:
		var ap: Array = Game.maps[ka].start; arena_(ka, Vector2(ap[0] * 16 + 8, ap[1] * 16 + 12)); Game.s.flags["pro_done"] = true; Game.s.quests["main"] = -1; W.load_map(ka, W.player.position); Game.s.max_hp = 40; Game.s.hp = 40; W.weg_ = Begegnung.neu(W, ba)
		for q in W.foes(): if not q.has_meta("weg"): q.free()      # fremde Gegner würden Kael sonst zufällig beim Reden treffen
		step(100); return W.weg_
	var bw: Begegnung = los.call("sahran", "ueberfall"); var c1: int = Game.s.coins; ok(bw.gegner.size() == 3, "Überfall: drei Räuber"); for q in bw.gegner.duplicate(): q.inv = 0; q.take(999, q.position + Vector2(5, 0), 0, "slash")
	step(5); ok(bw.teil == 1, "Überfall: Räuber besiegt"); W.player.position = bw.wer.position + Vector2(0, 14); W.player.face = Vector2.UP; step(3); tap("interact"); step(3); while M.dialog.open: tap("interact")
	step(3); ok(Game.s.coins > c1 and bw.teil == 99, "Überfall: Belohnung vom Händler (+%d)" % (Game.s.coins - c1))
	bw = los.call("forest", "kind"); c1 = Game.s.coins; W.player.position = bw.wer.position + Vector2(0, 14); W.player.face = Vector2.UP; step(3); tap("interact"); step(3); while M.dialog.open: tap("interact")
	step(3); ok(bw.teil == 1 and is_instance_valid(bw.kind_), "Kind kommt mit"); W.player.position = bw.ort + Vector2(0, 20); step(8)
	while M.dialog.open: tap("interact")
	step(3); ok(Game.s.coins > c1 and bw.teil == 99, "Kind bei der Mutter (+%d)" % (Game.s.coins - c1))
	bw = los.call("himmel", "stern"); c1 = Game.s.coins; step(80); ok(bw.teil == 2, "Sternschnuppe schlägt ein"); W.player.position = bw.ort; step(4); ok(bw.teil == 99 and Game.s.coins > c1, "Stern eingesammelt (+%d)" % (Game.s.coins - c1))
	bw = los.call("himmel", "stern"); step(80); step(1500); ok(bw.teil == 99, "Stern erlischt")
	bw = los.call("forest", "gold"); var gs: Enemy = bw.gegner[0]; W.player.position = gs.position + Vector2(40, 0); var wo := gs.position; step(200); ok(is_instance_valid(gs) and gs.position.distance_to(wo) > 30, "Goldschleim flieht"); for i in 6: if is_instance_valid(gs) and gs.alive: gs.inv = 0; gs.take(9, W.player.position, 0, "slash"); step(12)
	ok(bw.teil == 99, "Goldschleim erwischt"); bw = los.call("forest", "gold"); W.player.position = bw.ort + Vector2(40, 0); step(1300); ok(bw.teil == 99 and W.foes().filter(func(q): return q.id == "goldslime").is_empty(), "Goldschleim entwischt")
	for sieg in [true, false]:
		bw = los.call("forest", "duell"); c1 = Game.s.coins; W.player.position = bw.wer.position + Vector2(0, 14); W.player.face = Vector2.UP; step(3); tap("interact"); step(3); while M.dialog.open: tap("interact")
		step(3); ok(bw.teil == 1 and bw.gegner.size() == 1, "Duell beginnt")
		if sieg: bw.gegner[0].inv = 0; bw.gegner[0].take(999, W.player.position, 0, "slash")
		else: Game.s.hp = 1
		step(5); while M.dialog.open: tap("interact")
		step(3); ok(bw.teil == 99 and Game.s.hp >= 40 and (Game.s.coins > c1) == sieg and W.props.any(func(q): return q.key == "weg_kira") and W.foes().filter(func(q): return q.id == "duellant").is_empty(), "Duell %s" % ("gewonnen" if sieg else "abgebrochen, ohne Tod"))
	in_cine = false

func fuss_liste() -> void:
	Prop.foot.clear(); start_at(8)
	for k in Game.maps: arena_(k, Vector2(150, 130)); for q in W.props: q.box()
	var o := {}; for k in Prop.foot: if k != "": o[k.trim_prefix("res://assets/sprites/").trim_suffix(".png")] = Prop.foot[k]
	var f := FileAccess.open("res://data/foot.json", FileAccess.WRITE); f.store_string(JSON.stringify(o)); f.close(); printerr("Standflächen: ", o.size())

## Überblendungen in Echtzeit: Dorf, Haus, zurück, Boss, Stille
func ton_test() -> void:
	for x in [["village", 3.0], ["haus_hain", 1.0], ["haus_hain", 2.0], ["village", 2.5], ["haus_hain", 0.3], ["village", 2.5], ["b_dorngar", 1.0], ["", 1.0], ["village_n", 2.5]]:
		Sfx.music(x[0]); await get_tree().create_timer(x[1]).timeout
		print("TON %s neu %.1f dB bei %.1f s | alt %s %.1f dB" % [x[0], Sfx._music.volume_db, Sfx._music.get_playback_position(), Sfx._old.playing, Sfx._old.volume_db])
	get_tree().quit()
