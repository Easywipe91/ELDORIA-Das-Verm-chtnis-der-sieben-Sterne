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
	Controls.use_bot = true
	Game.save_dir = "user://test_"
	var keep := Game.set_.duplicate(true)
	Game.set_.binds = {}
	Game.set_.lang = 0
	for i in 3: for x in ["", ".bak", ".tmp"]: DirAccess.remove_absolute(Game.path(i + 1) + x)
	var a := OS.get_cmdline_user_args()
	if a.has("--test"): systems()
	if a.has("--bot"): playthrough()
	if a.has("--k2") or a.has("--k3"):   # Kapitel einzeln, mit passendem Startstand
		M._cmd("new", 11); M.menu.close(); M.enter("hainfurt", Vector2(270, 200))
		for i in ["sword", "shield", "iron_sword", "lightbow", "spin_scroll", "seal_light"]: Game.give(i)
		Game.s.quests = {"main": -1, "main2": 0}; Game.set_flag("boss_dorngar"); Game.s.max_hp = 10; Game.s.hp = 10; Game.s.coins = 90
		if a.has("--k3"):
			for i in ["fire", "chrono", "leather"]: Game.give(i)
			Game.s.quests = {"main": -1, "main2": -1, "main3": 0}; Game.set_flag("boss_aion"); Game.s.visited["shrine_frostpfad"] = true
		M.enter("hainfurt", Vector2(270, 200))
		if a.has("--k2"): chapter2()
		else: chapter3()
	if a.has("--shots"): await shots()
	if a.has("--shots2"): await shots2()
	if a.has("--muster"): await muster()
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

func tap(k: String) -> void: step(1, [k]); step(1)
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
	ok(not Game.buy(Game.shops.torben.rows[0]) and Game.s.coins == 7, "Kauf ohne Geld abgelehnt")
	Game.s.coins = 100; Game.give("iron", 3)
	ok(Game.buy(Game.shops.brom.rows[0]) and Game.s.weapon == "iron_sword" and Game.s.coins == 50 and Game.count("iron") == 0, "Eisenschwert schmieden")
	ok(not Game.sell("amulet") and Game.count("amulet") == 1, "Questitem nicht verkäuflich")
	var prof := false
	for sh in Game.shops.values(): for r in sh.rows:
		var c: float = r.coins
		for q in r.need: c += Game.items[q].sell * r.need[q]
		if Game.items[r.item].sell > c: prof = true
	ok(not prof, "keine Geldschleife im Handel")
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
	for id in ["slime", "wolf", "bat", "skeleton", "archer", "guard", "mage", "iceslime", "snowwolf", "golem", "frostmage", "clockman", "crab", "jelly", "naga", "raider"]:
		p = arena_("t_entry", Vector2(110, 110)); Game.s.max_hp = 9999; Game.s.hp = 9999
		e = W.spawn(id, Vector2(180, 100)); var sts := {}; var inwall := false
		for i in 1500:
			p.position = p.position.clamp(Vector2(24, 34), Vector2(296, 152))   # nicht durch die Tür schieben lassen
			step(); sts[e.st] = 1
			if not e.st in ["gone", "under"] and not W.free_at(e.position, e.hw, e.bh, e.kind): inwall = true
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
	b.inv = 0; b.take(17, p.position, 0, "slash"); ok(b.phase == 2, "Phase 2"); b.inv = 0; b.go("stun", 2); b.take(17, p.position, 0, "slash"); ok(b.phase == 3, "Phase 3")
	chapters()
	p = arena_()
	Game.s.hp = 0; p.set_state(Player.S.DEAD); W.player_died(); step(130); ok(M.menu.open() and M.menu.top().s == "over", "Niederlage zeigt Menü")
	print("Menüs")
	arena_(); for a in ["inventory", "map", "pause"]:
		tap(a); ok(M.menu.open(), a + " öffnet"); step(2, ["down"]); step(2); step(2, ["right"]); step(2); tap("dodge"); ok(not M.menu.open(), a + " schließt")
	M.title(); step(5)
	while M.menu.rows()[M.menu.top().i][1] != "go:new": tap("down")
	tap("interact"); tap("down"); tap("interact"); tap("interact"); ok(M.menu.top().s == "intro", "Neues Spiel nur mit Tasten startbar")

# ------------------------------------------------------------------ Bot
var astar := AStarGrid2D.new()
func grid() -> void:
	astar.region = Rect2i(Vector2i.ZERO, W.size); astar.diagonal_mode = AStarGrid2D.DIAGONAL_MODE_NEVER; astar.update()
	for y in W.size.y: for x in W.size.x: astar.set_point_solid(Vector2i(x, y), W.blocked(Vector2i(x, y), 0))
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

func path_step(to: Vector2i) -> void:
	grid()
	if astar.is_point_solid(to): astar.set_point_solid(to, false)
	var pa := astar.get_id_path(ptile(), to)
	var tg := Vector2(to) * 16 + Vector2(8, 12)
	if pa.size() > 1: tg = Vector2(pa[1]) * 16 + Vector2(8, 12)
	step(1, keys_to(tg - W.player.position))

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

func nearest():
	var b = null
	for e in W.foes():
		if e.id == "naga" or (W.tile_at(Vector2i(floori(e.position.x / 16), floori((e.position.y - 3) / 16))) == "~"): continue
		if b == null or e.position.distance_to(W.player.position) < b.position.distance_to(W.player.position): b = e
	return b

func fight_step(e) -> void:
	var p := W.player
	var d: Vector2 = e.position - p.position
	if e is Enemy and e.guards(p.position) and e.id in ["guard", "clockman"]:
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
	return false

func use(t: Vector2i) -> bool: # vor das Objekt treten und benutzen
	for o in [Vector2i(0, 1), Vector2i(-1, 0), Vector2i(1, 0), Vector2i(0, -1)]:
		grid()
		var q: Vector2i = t + o
		if W.blocked(q, 0) or q.x < 0 or astar.get_id_path(ptile(), q).is_empty(): continue
		if not walk(q): continue
		W.player.face = Vector2.ZERO - Vector2(o)
		step(2); tap("interact")
		for i in 400:
			if M.dialog.open or M.menu.open(): tap("dodge")
			else: step(1)
			if i > 90 and not M.dialog.open and not M.menu.open(): break
		return true
	return false

func ent(a: String, b: String) -> Vector2i:
	for e in W.m.ent: if e[0] == a and e[1] == b: return Vector2i(int(e[2]), int(e[3]))
	return Vector2i(-1, -1)

const OUT := {"hainfurt": {"e": Vector2i(35, 12), "n": Vector2i(16, 0), "w": Vector2i(0, 12)}, "forest": {"w": Vector2i(0, 13)}, "frostpfad": {"s": Vector2i(22, 29), "n": Vector2i(10, 0)}, "winterfels": {"s": Vector2i(16, 23)}, "aqualis": {"e": Vector2i(49, 14)}}

func leave(dr: String, want: String) -> void:
	var id := W.id
	if id == want: return   # im Kampf durch die Tür geraten
	var g: Dictionary = W.gates.get(dr, {})
	if g.is_empty() and not OUT.get(id, {}).has(dr): ok(false, "%s hat keinen Ausgang %s" % [id, dr]); return
	for tries in 6:
		if not g.is_empty() and g.closed:
			walk(g.tiles[0] - Vector2i(World.OPP[dr]))
			if W.id != id: break
			W.player.face = World.OPP[dr]; tap("interact"); step(5)
			if g.closed: step(30, ["dodge"]) if tries % 2 else step(30); care(); continue
		walk(g.tiles[0] if not g.is_empty() else OUT[id][dr], 900)
		for i in 120:
			if W.id != id: break
			step(1, [{"n": "up", "s": "down", "w": "left", "e": "right"}[dr]])
		if W.id != id: break
	step(25)
	while M.dialog.open: tap("interact")
	if W.id != want: ok(false, "%s → %s (bin in %s, Tür %s)" % [id, want, W.id, g.get("closed", "-")])

## Rückweg nach Süden: je Karte die passende Tür, egal wo der Bot gerade steht.
func route(final: String) -> void:
	for i in 40:
		if W.id == final: break
		clear_room()
		if W.id == final: break
		var id := W.id
		var to: String = W.m.doors.s[0] if W.m.has("doors") else W.m.exits[{"forest": "w", "winterfels": "s"}.get(id, "s")][0]
		leave("s" if W.m.has("doors") else {"forest": "w"}.get(id, "s"), to)
	ok(W.id == final, "Rückweg nach " + final)

func push(from: Vector2i, times: int) -> void:
	for i in times:
		walk(from + Vector2i(0, 1) - Vector2i(0, i)); step(4); step(28, ["up"]); step(30)

func playthrough() -> void:
	M._cmd("new", 11)
	for i in 3: step(40); tap("interact")
	step(30); ok(W.id == "hainfurt", "Spielstart")
	use(ent("npc", "rurik")); ok(Game.count("sword") == 1 and Game.quest("main") == "1", "Rurik gibt Schwert, Schild, Auftrag")
	for x in ["greta", "oskar", "fynn", "torben", "brom", "lina"]: use(ent("npc", x))
	ok(Game.quest("herbs") == "0" and Game.quest("dog") == "0" and Game.quest("wager") == "0", "drei Nebenquests angenommen")
	use(ent("chest", "c_v1")); ok(Game.flag("chest_c_v1"), "Dorftruhe")
	Game.s.coins = int(Game.s.coins)
	leave("e", "forest")
	use(ent("chest", "c_f1")); ok(Game.flag("chest_c_f1"), "Waldtruhe")
	use(ent("npc", "dog")); ok(Game.quest("dog") == "1", "Flocke gefunden")
	ok(clear_room(), "Wald leer gekämpft (%d Siege)" % Game.s.kills)
	step(60)
	var tries := 0
	while Game.count("slime") < 3 and tries < 8:
		tries += 1
		leave("w", "hainfurt"); leave("e", "forest"); clear_room()
		for f in W.ents.get_children(): if is_instance_valid(f) and f is Fx and f.pickup(): walk(Vector2i(floori(f.position.x / 16), floori((f.position.y - 2) / 16)), 900)
	leave("w", "hainfurt")
	for x in ["greta", "oskar", "fynn"]: use(ent("npc", x))
	ok(Game.quest("herbs") == "done" and Game.quest("dog") == "done" and Game.quest("wager") == "done", "drei Nebenquests erledigt (Münzen: %d)" % Game.s.coins)
	ok(Game.buy(Game.shops.torben.rows[0]) and Game.buy(Game.shops.torben.rows[0]), "Bomben aus verdienten Münzen")
	leave("e", "forest"); clear_room()
	use(ent("sign", "sign_temple")); walk(Vector2i(36, 2)); step(25); ok(W.id == "t_entry", "Tempel betreten")
	clear_room(); leave("n", "t_hall"); clear_room(); leave("w", "t_west")
	use(ent("chest", "c_map")); push(ent("block", ""), 3); ok(W.solved, "Blockrätsel West"); leave("n", "t_nw"); clear_room()
	push(Vector2i(7, 6), 3); push(Vector2i(12, 6), 3); ok(W.solved, "Doppelblock"); use(ent("chest", "c_compass")); ok(Game.count("compass") == 1, "Kompass")
	leave("s", "t_west"); leave("e", "t_hall"); clear_room(); leave("e", "t_east"); clear_room(); step(30); use(ent("chest", "c_k1")); ok(Game.count("key") == 1, "Schlüssel 1")
	leave("w", "t_hall"); clear_room(); leave("n", "t_mid"); ok(Game.count("key") == 0, "Schlüssel verbraucht"); clear_room(); leave("e", "t_e2"); clear_room()
	push(Vector2i(10, 6), 3); ok(W.solved, "Blockrätsel Ost"); use(ent("chest", "c_k2")); ok(Game.count("key") == 1, "Schlüssel 2")
	walk(Vector2i(17, 4)); Game.s.item = "bomb"; W.player.face = Vector2.UP; tap("item"); step(40, ["down"]); step(100)
	use(ent("chest", "c_secret")); ok(Game.count("spin_scroll") == 1, "Geheimwand gesprengt, Wirbel gelernt")
	leave("w", "t_mid"); clear_room(); leave("n", "t_mini"); mini_fight(); ok(Game.flag("mini_t_mini"), "Moosritter besiegt")
	step(60); use(ent("chest", "c_bow")); use(ent("chest", "c_big")); ok(Game.count("lightbow") == 1 and Game.count("big_key") == 1, "Lichtbogen und Großer Schlüssel")
	leave("w", "t_order"); clear_room()
	for k in ["moon", "sun", "star"]:
		walk(ent("crystal", k) + Vector2i(0, 1)); step(2, ["up"]); tap("attack"); step(25)
	ok(W.solved, "Kristallrätsel"); use(ent("chest", "c_hp")); ok(Game.count("heart_piece") == 3, "Herzsplitter")
	leave("e", "t_mini"); leave("n", "t_boss"); boss_fight(); ok(Game.flag("boss_dorngar") and Game.quest("main") == "2", "Dorngar besiegt")
	ok(Game.count("seal_light") == 1 and Game.s.max_hp == 10, "Siegel und neues Herz")
	step(90)
	route("hainfurt")
	use(ent("npc", "elira")); ok(Game.quest("main") == "done", "Kapitel 1 abgeschlossen")
	chapter2()
	chapter3()
	var st := Game.s.duplicate(true)
	ok(Game.load_game(Game.slot) and Game.quest("main3") == "done" and st.inv.keys().all(func(k): return Game.count(k) == int(st.inv[k])), "Endstand gespeichert und gleich geladen")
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
	Game.give("soup"); Game.give("berries"); Game.s.hp = 10; Game.use_item("soup"); Game.use_item("berries")
	ok(Game.s.buff.size() == 1 and Game.s.buff.has("spd"), "Nahrung stapelt nicht"); Game.tick_buffs(46); ok(Game.s.buff.is_empty(), "Nahrung läuft ab")
	Game.s.map = "t_entry"; Game.give("key"); Game.s.map = "c_entry"; ok(Game.count("key") == 0, "Schlüssel gelten nur im eigenen Dungeon"); Game.s.map = "t_entry"; ok(Game.count("key") == 1, "Schlüssel bleibt erhalten")
	var old := {"inv": {"key": 1, "sword": 1, "dmap": 1}, "map": "t_hall", "hp": 6}
	var mg := Game.migrate(old, 1); ok(mg.dung.r_temple.key == 1 and not mg.inv.has("key") and mg.has("armor"), "alter Spielstand (0.1/0.2) wird übernommen")
	# Eis und Feuer
	p = arena_("c_shell", Vector2(160, 110)); Game.give("fire"); Game.s.item = "fire"; p.face = Vector2.UP; tap("item"); step(40)
	ok(W.tile_at(Vector2i(9, 4)) == "I" and (Game.flag("crack_c_shell_9_4") or Game.flag("crack_c_shell_10_4")), "Feuer schmilzt Eisblock")
	p = arena_("c_fire", Vector2(160, 120)); var bz := W.props.filter(func(q): return q.type == "brazier")
	W._ignite(bz[0]); step(800); ok(not bz[0].on and not W.solved, "Feuerschale erlischt nach Ablauf")
	for q in bz: W._ignite(q)
	ok(W.solved, "vier Flammen lösen das Rätsel")
	p = arena_("c_ice", Vector2(80, 124)); p.face = Vector2.RIGHT; step(40, ["right"]); step(40)
	ok(W.solids.has(Vector2i(13, 7)), "Block rutscht auf Eis bis zur Säule")
	p = arena_("w_bridge", Vector2(160, 120)); Game.give("frost"); Game.s.item = "frost"; p.face = Vector2.UP
	step(60, ["up"]); ok(p.position.y > 111, "Wasser ist Hindernis")
	tap("item"); step(30); ok(W.ice.size() >= 3, "Eisgeschoss friert Wasser (%d Kacheln)" % W.ice.size())
	step(14, ["up"]); var mid := p.position; Game.s.hp = 8
	for i in 700: step()
	ok(W.ice.is_empty() and W.tile_at(ptile()) != "~" and Game.s.hp == 7, "Eis taut: zurück ans Ufer, halbes Herz weg")
	Game.give("tide_boots"); step(60, ["up"]); ok(p.position.y < 100, "Gezeitenstiefel tragen über Wasser")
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
			if bid == "neryx": ok(b.take(1, p.position, 0, "slash") == "block", "Neryx ungefroren geschützt") if ph == 0 else null; b.inv = 0; b.take(1, p.position, 0, "frost"); ok(b.st == "stun", "Eis friert Neryx fest") if ph == 0 else null; b.inv = 0
			if ph < 2: b.take(int(b.max_hp / 3.0) + 1, p.position, 0, "slash"); ok(b.phase == ph + 2, "%s Phase %d" % [bid, ph + 2])
		ok(seen.size() >= 6 and Game.s.hp < 9999, "%s nutzt alle Angriffe (%s)" % [bid, ",".join(seen.keys())])
		if bid == "aion":
			b.st = "idle"; b.tm = 9; b.ice = true; b.inv = 0; ok(b.take(4, p.position, 0, "fire") == "hit" and not b.ice, "Feuer schmilzt Aions Panzer")
			W.clear_shots(); step(); b.inv = 0; p.position = Vector2(160, 150); p.face = Vector2.UP; b.position = Vector2(160, 90)
			W.shoot("time", p.position + Vector2(0, -36), Vector2(0, 60), 2, false); tap("attack"); step(60); ok(b.st == "stun", "zurückgeschlagene Zeitkugel betäubt Aion")
	for mi in [["warden", "c_mini"], ["crabking", "w_mini"]]:
		p = arena_(mi[1], Vector2(60, 90)); W.load_map(mi[1], Vector2(60, 90)); p = W.player; Game.s.max_hp = 9999; Game.s.hp = 9999; var seen := {}
		for i in 2400: step(); seen[W.boss.st] = 1
		ok(seen.has("dizzy") and seen.has("wind"), "%s hat verwundbares Fenster (%s)" % [mi[0], ",".join(seen.keys())])
	# Angeln
	p = arena_("aqualis", Vector2(170, 380)); Game.s.max_hp = 8; Game.s.hp = 8
	ok(fish_once(), "Angeln gelingt")
	Game.set_flag("x"); Game.s.visited["shrine_hainfurt"] = true; M._cmd("travel:hainfurt", 0); step(30); ok(W.id == "hainfurt", "Schnellreise")

func fish_once() -> bool:
	var had: int = Game.count("fish") + Game.count("pearl")
	for tries in 6:
		M.fishing.start()
		for i in 3000:
			if not M.fishing.open: break
			var f: Fishing = M.fishing
			step(1, ["interact"] if (f.st == "bite" and f.t > 0.2 and i % 2 == 0) or (f.st == "reel" and f.bar + f.vel * 0.25 < f.fish) else [])
		step(90)
		if Game.count("fish") + Game.count("pearl") > had: return true
	return false

func talk_to(x: String) -> void: use(ent("npc", x))

func chapter2() -> void:
	leave("n", "frostpfad"); clear_room(); use(ent("shrine", ""))
	pick("sled"); pick("note1"); pick("note2")
	ok(Game.count("sled") == 1 and Game.count("note") == 2, "Schlitten und zwei Noten gefunden")
	ok(W.props.any(func(q): return q.type == "barrier"), "Schneewehe sperrt den Tempel")
	leave("n", "winterfels"); pick("note3")
	for x in ["eldrin", "hilda", "nils", "borin", "edda", "timo", "sella"]: talk_to(x)
	for x in ["edda", "timo", "sella"]: talk_to(x)
	ok(Game.quest("main2") == "1", "Eldrin gibt Auftrag")
	ok(Game.quest("sled") == "done" and Game.quest("melody") == "done" and Game.count("ring_str") == 1, "Schlitten und Melodie abgegeben")
	for i in 6:
		if Game.count("ice_crystal") >= 3 or Game.quest("ice") == "done": break
		leave("s", "frostpfad"); clear_room(); collect(); leave("n", "winterfels")
	talk_to("edda"); ok(Game.quest("ice") == "done", "Eisforschung erledigt")
	print("    Münzen: %d, Eisen: %d, Eiskristalle: %d" % [Game.s.coins, Game.count("iron"), Game.count("ice_crystal")])
	if Game.can_buy(Game.shops.borin.rows[0]) == "": Game.buy(Game.shops.borin.rows[0])
	leave("s", "frostpfad"); clear_room(); walk(Vector2i(36, 2)); step(25); ok(W.id == "c_entry", "Chronostempel betreten")
	clear_room(); leave("n", "c_hall"); clear_room(); leave("w", "c_ice")
	for i in 6:
		walk(Vector2i(5, 7)); face_push("right"); walk(Vector2i(13, 8)); face_push("up")
		if W.solved: break
		leave("e", "c_hall"); clear_room(); leave("w", "c_ice")
	ok(W.solved, "Eisblock-Rätsel"); use(ent("chest", "c2_k1")); use(ent("chest", "c2_map"))
	leave("e", "c_hall"); clear_room(); leave("e", "c_gear"); clear_room(); step(30); use(ent("chest", "c2_k2")); use(ent("chest", "c2_compass")); ok(Game.count("key") == 2, "zwei Schlüssel")
	leave("w", "c_hall"); clear_room(); leave("n", "c_mid"); clear_room(); leave("e", "c_mini"); mini_fight(); step(60); use(ent("chest", "c2_fire")); ok(Game.count("fire") == 1, "Uhrwächter besiegt, Feuerstoß")
	leave("w", "c_mid"); clear_room(); cast("fire", Vector2i(3, 5), Vector2.LEFT); leave("w", "c_fire")
	for i in 6:
		if W.solved: break
		Game.s.mp = 20.0
		for q in [Vector2i(14, 3), Vector2i(14, 7), Vector2i(5, 7), Vector2i(5, 3)]: cast("fire", q, Vector2.RIGHT if q.x > 9 else Vector2.LEFT)
	ok(W.solved, "Feuerschalen-Rätsel"); use(ent("chest", "c2_big")); ok(Game.count("big_key") == 1, "Großer Schlüssel")
	leave("n", "c_clock"); clear_room()
	for k in ["star", "moon", "sun"]: walk(ent("crystal", k) + Vector2i(0, 1)); step(2, ["up"]); tap("attack"); step(25)
	ok(W.solved, "Uhrenrätsel"); use(ent("chest", "c2_hp")); use(ent("chest", "c2_ring"))
	leave("s", "c_fire"); leave("e", "c_mid"); clear_room(); leave("n", "c_shell"); clear_room(); cast("fire", Vector2i(9, 6), Vector2.UP); cast("fire", Vector2i(10, 6), Vector2.UP)
	leave("n", "c_boss"); aion_fight(); ok(Game.flag("boss_aion") and Game.count("chrono") == 1 and Game.count("seal_time") == 1, "Aion besiegt, Chronokristall")
	step(90)
	route("frostpfad"); clear_room()
	leave("n", "winterfels"); talk_to("eldrin"); ok(Game.quest("main2") == "done" and Game.quest("main3") == "0", "Kapitel 2 abgeschlossen")

func chapter3() -> void:
	M._cmd("travel:frostpfad", 0); step(40); leave("s", "hainfurt"); leave("w", "aqualis"); clear_room(); use(ent("shrine", ""))
	for x in ["seren", "taria", "nym", "orlan", "liora"]: talk_to(x)
	ok(Game.quest("main3") == "1" and Game.quest("shells") == "0", "Seren gibt Auftrag")
	for i in 4: pick("shell%d" % (i + 1))
	talk_to("taria"); ok(Game.quest("shells") == "done", "Muscheln abgegeben")
	for i in 12: if Game.count("fish") < 3: fish_once()
	talk_to("orlan"); ok(Game.quest("fish") == "done", "Angelquest erledigt")
	walk(Vector2i(24, 13)); step(25); ok(W.id == "w_entry", "Wassertempel betreten")
	clear_room(); leave("n", "w_hall"); clear_room(); leave("w", "w_plate"); clear_room(); push(Vector2i(7, 6), 3); push(Vector2i(12, 6), 3); ok(W.solved, "Blöcke am Wasser"); use(ent("chest", "c3_k1")); use(ent("chest", "c3_map"))
	leave("e", "w_hall"); leave("e", "w_shell"); clear_room(); step(30); use(ent("chest", "c3_k2")); use(ent("chest", "c3_compass")); ok(Game.count("key") == 2, "zwei Schlüssel")
	leave("w", "w_hall"); leave("n", "w_mid"); clear_room(); leave("e", "w_mini"); mini_fight(); step(60); use(ent("chest", "c3_frost")); ok(Game.count("frost") == 1, "Panzerkrabbe besiegt, Eisgeschoss")
	leave("w", "w_mid"); clear_room(); leave("w", "w_frost"); Game.s.mp = 20.0; cast("frost", Vector2i(16, 5), Vector2.LEFT); walk(Vector2i(10, 5)); ok(ptile().x < 12, "Eisweg überquert")
	clear_room(); use(ent("chest", "c3_big")); ok(Game.count("big_key") == 1, "Großer Schlüssel"); leave("n", "w_order")
	for q in [["sun", Vector2i(10, 6)], ["star", Vector2i(15, 6)], ["moon", Vector2i(5, 6)]]: Game.s.mp = 20.0; cast("lightbow", q[1], Vector2.UP); step(30)
	ok(W.solved, "Kristalle über dem Wasser"); use(ent("chest", "c3_hp")); use(ent("chest", "c3_iron"))
	leave("s", "w_frost"); Game.s.mp = 20.0; cast("frost", Vector2i(10, 5), Vector2.RIGHT); leave("e", "w_mid"); clear_room(); leave("n", "w_bridge")
	for i in 5:
		Game.s.mp = 20.0; cast("frost", Vector2i(9, 8), Vector2.UP); walk(Vector2i(9, 2), 400)
		if ptile().y < 4: break
	leave("n", "w_boss"); neryx_fight(); ok(Game.flag("boss_neryx") and Game.count("tide_boots") == 1, "Neryx gerettet, Gezeitenstiefel")
	step(90)
	route("aqualis"); clear_room()
	for c in ["c3_i1", "c3_i2", "c3_i3"]: use(ent("chest", c))
	ok(Game.flag("chest_c3_i1") and Game.flag("chest_c3_i2") and Game.flag("chest_c3_i3"), "Inseltruhen mit Gezeitenstiefeln erreicht")
	talk_to("nym"); talk_to("seren"); ok(Game.quest("main3") == "done", "Kapitel 3 abgeschlossen")
	print("    Quests offen: %s, Herzen: %d, Münzen: %d" % [Game.s.quests.keys().filter(func(q): return Game.quest(q) != "done"), Game.s.max_hp / 2, Game.s.coins])

func pick(k: String) -> void:
	for e in W.m.ent: if e[0] == "pick" and e[1] == k: walk(Vector2i(int(e[2]), int(e[3]))); step(80)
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
	for i in 60000:
		if not W.arena and not M.dialog.open and not M.fade_dir: return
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
		elif b.st != "bubble": Game.s.item = "frost"; tap("item"); step(4)
		else: step()

# ------------------------------------------------------------------ Bilder
func snap(name_: String) -> void:
	await RenderingServer.frame_post_draw
	await RenderingServer.frame_post_draw
	var im := get_viewport().get_texture().get_image()
	im.resize(960, int(960.0 * im.get_height() / im.get_width()), Image.INTERPOLATE_NEAREST)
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
	Game.give("bomb", 5); Game.give("lightbow"); Game.give("potion_s", 2); Game.give("iron", 3); Game.give("dmap"); Game.give("compass"); Game.give("star_shard"); Game.give("slime", 4); Game.s.coins = 134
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

func film() -> void:
	# Jeder Rechenschritt wird ein Bild: echte 60 FPS
	Game.s.clock = 10.0; Game.s.hp = 8; seed(4)
	M.enter("hainfurt", Vector2(140, 215), Vector2.RIGHT)
	var plan := [[70, ["right"]], [40, ["right", "up"]], [35, ["up"]], [50, ["left"]], [55, ["down"]], [1, ["attack"]], [24, []], [1, ["right", "dodge"]], [24, ["right"]], [20, []]]
	var f := 0
	var last := 0
	var jit := 0
	for p in plan:
		for i in p[0]:
			M.hud.area_t = 0; step(1, p[1])
			var sx := int(floorf(W.player.position.x + W.position.x + 0.5))
			if f > 1 and absi(sx - last) == 1 and W.cam.x > 0 and W.cam.x < W.size.x * 16 - 320: jit += 1
			last = sx
			await snap("g_%04d" % f); f += 1
	# Ein Pixel ist erlaubt: der Moment, in dem die Kamera am Kartenrand losläuft
	ok(jit <= 1, "kein Pixelzittern der Figur (%d)" % jit)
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
	M.menu.close(); M.dialog.open = false; M.dialog.visible = false
	M.enter(map, pos, dr); M.dialog.open = false; M.dialog.visible = false
	for i in wait: Game.s.hp = Game.s.max_hp; step()
	M.hud.area_t = 0; M.hud.toasts.clear(); step(1)
	await snap(n_)

func shots2() -> void:
	M._cmd("new", 11); M.menu.close(); Game.s.max_hp = 12; Game.s.clock = 10.0
	for i in ["steel_sword", "iron_shield", "frostcoat", "ring_str", "ring_def", "fire", "frost", "chrono", "lightbow", "spin_scroll", "seal_light", "seal_time", "soup", "fish", "pearl", "potion_l"]: Game.give(i, 2 if i == "fish" else 1)
	Game.s.quests = {"main": -1, "main2": 1, "ice": 0, "sled": 0, "melody": 0}; Game.set_flag("boss_dorngar"); Game.s.item = "fire"; Game.s.coins = 212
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
