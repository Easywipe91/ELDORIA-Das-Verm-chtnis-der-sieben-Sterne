class_name World extends Node2D
## Eine geladene Karte: Kacheln, Objekte, Kämpfer, Türen, Rätsel, Licht.
signal dark_left(a: float)
signal leave(map: String, pos: Vector2, dir: Vector2)
signal talk(npc: String, lines: Array, actions: Array)
signal died
signal quick
signal tip(key: String)
signal bark(who: String, key: String)
signal goal(key: String)
const RESERVE := 0.7      # Lichter dürfen im Zwischenbild heller als Weiß werden, light_fx holt sie weich zurück
const SOLID := "THBLFb#~Ilgv"
const OPP := {"n": Vector2(0, -1), "s": Vector2(0, 1), "w": Vector2(-1, 0), "e": Vector2(1, 0)}
var id := ""
var m := {}
var theme := ""
var tiles: Array = []
var size := Vector2i.ZERO
var player: Player
var props: Array[Prop] = []
var solids := {}                # Vector2i -> Prop
var gates := {}                 # Richtung -> {kind, tiles, node, closed}
var floor_: Node2D
var ents: Node2D
var over: Node2D
var water: Sprite2D
var cam := Vector2.ZERO
var shake_ := 0.0
var freeze := 0.0
var age := 0.0
var solved := false
var order := []
var push_t := 0.0
var arena := false
var boss = null
var mod: CanvasModulate
var night_lights: Array[PointLight2D] = []
var weather: Weather
var wt := 0.0
static var fancy := true      # Lichteffekte (Einstellung)
var dark := 0.0
var indoor := false
var ice := {}                 # gefrorenes Wasser: Kachel -> [Restzeit, Sprite]
var slow_t := 0.0             # Zeitverlangsamung
var gale := Vector2.ZERO      # Sturm im Bosskampf
var race := {}                 # laufendes Rennen: {t, i}
var wave_n := 0                # Arena-Welle
var fire_t := 0.0             # Restzeit für das Feuerschalen-Rätsel
var shad: CanvasGroup
var full := true              # Mondphase im Raum: Kacheln M sind bei Vollmond fest, N bei Neumond
var beam: Line2D              # Lichtstrahl des Prismenrätsels
var watched: Array[Vector2] = []     # was Bäume und Anzeige nicht verdecken dürfen
var hunt := {}                # Schatzsuche: {t, n, spot}
var replay := ""              # Bosskampf im Spiegel der Erinnerung
var replay_t := 0.0
var mate: Companion
var talking: Prop
var dim := 1.0                # Sichtweite der Gegner bei Nebel und Sandsturm
var npc_grid := AStarGrid2D.new()
var touched := false          # wurde Kael in diesem Raum getroffen?
var fxl: LightFx
var torches: Array[PointLight2D] = []
var story: Story
var cine: Cine
var faden: Faden
var glide := Vector2.ZERO      # Kamera gleitet nach Szenen sanft zu Kael zurück, statt zu springen

## Geworfener Schatten: gekippte schwarze Kopie des Sprites. Die Gruppe verhindert doppelte Dunkelheit.
func cast(src: Sprite2D, at: Vector2) -> Sprite2D:
	var s := Sprite2D.new()
	s.texture = src.texture; s.hframes = src.hframes; s.vframes = src.vframes; s.frame = src.frame
	s.centered = false; s.offset = src.offset; s.modulate = Color.BLACK
	s.transform = Transform2D(Vector2(1, 0), Vector2(-0.62, -0.42), at + Vector2(0, -2))
	if src.texture.get_width() > 80: s.transform.y *= 0.55   # Häuser: kürzer
	shad.add_child(s)
	return s

func load_map(i: String, pos: Vector2) -> void:
	for c in get_children(): c.free()
	cine = null; weg_ = null; turm = null
	props.clear(); solids.clear(); cover.clear(); gates.clear(); night_lights.clear(); order.clear()
	fancy = Game.set_.light
	if i != id: lost_i = 0
	id = i; m = Game.maps[i]; theme = m.theme; tiles = Lage.kacheln(self); indoor = m.has("doors"); ice.clear(); gale = Vector2.ZERO; race = {}; hunt = {}; talking = null; mate = null; dim = 1.0; wave_n = 0; slow_t = 0; fire_t = 0
	Fx.skin = m.get("spike", "thorn")
	size = Vector2i(tiles[0].length(), tiles.size())
	freeze = 0; shake_ = 0; touched = false; full = true; beam = null
	fund = null; lore = null; zwilling = null; age = 0; solved = Game.flag("solved_" + id); arena = false; boss = null; push_t = 0
	Game.s.map = id; Game.s.pos = [pos.x, pos.y]; Game.s.visited[id] = true
	mod = CanvasModulate.new(); add_child(mod)
	var g := Sprite2D.new()
	boden = g
	g.texture = Game.tex("maps/" + Lage.bild(self)); g.centered = false; g.z_index = -5; add_child(g)      # Druckplatten und Knöpfe liegen bei -1 darüber
	water = null
	glitzern = null; wasser_setzen()
	floor_ = Node2D.new(); add_child(floor_)
	torches.clear(); shad = null; fxl = null
	if fancy: shad = CanvasGroup.new(); add_child(shad)
	ents = Node2D.new(); ents.y_sort_enabled = true; add_child(ents)
	over = Node2D.new(); add_child(over)
	if fancy: fxl = LightFx.new(); fxl.world = self; add_child(fxl)
	weather = Weather.new(); weather.world = self; over.add_child(weather)
	player = Player.new(); player.world = self; player.position = pos; ents.add_child(player)
	for y in size.y:
		for x in size.x:
			var ty: String = {"T": "tree", "B": "barrel", "L": "lamp", "F": "fence", "b": "bush", ",": "grass", "X": "crack", "I": "iceblock", "P": "peg", "o": "post", "c": "cactus", "v": "veil", "M": "moonwall", "N": "moonwall"}.get(tiles[y][x], "")
			if ty in ["crack", "iceblock", "peg"] and Game.flag("crack_%s_%d_%d" % [id, x, y]): continue
			if ty != "": add_prop(Prop.new(ty, Vector2i(x, y), tiles[y][x] if ty == "moonwall" else ""))
	if not indoor: light(player.position, Color(0.75, 0.82, 1), 0.4, player, true)
	if indoor:      # Säulen ragen über ihr Feld hinaus: als eigenes Bild einsortieren, damit sie Figuren dahinter verdecken
		for y in range(1, size.y - 1): for x in range(1, size.x - 1):
			if tiles[y][x] == "#" and tiles[y][x - 1] != "#" and tiles[y][x + 1] != "#" and not tiles[y - 1][x] in ["X", "P", "I"] and _pillar(x, y):
				var q := Sprite2D.new(); q.texture = g.texture; q.region_enabled = true; q.region_rect = Rect2(x * 16, y * 16 - 8, 16, 24)
				q.centered = false; q.offset = Vector2(0, -24); q.position = Vector2(x * 16, y * 16 + 16); ents.add_child(q)
	if indoor:
		for x in ([4, 14] if not m.has("home") else []): add_prop(Prop.new("torch", Vector2i(x, 0)))
		light(player.position, Color(0.8, 0.85, 1), 0.45, player)
		if fancy:
			for y in range(1, size.y - 1): for x in range(1, size.x - 1):
				if tiles[y][x] == "#" and tiles[y][x - 1] != "#" and tiles[y][x + 1] != "#":
					var o := LightOccluder2D.new(); o.occluder = OccluderPolygon2D.new()
					o.occluder.polygon = PackedVector2Array([Vector2(2, 8), Vector2(14, 8), Vector2(14, 14), Vector2(2, 14)]); o.position = Vector2(x, y) * 16; add_child(o)
	story = Story.new(); add_child(story); story.setup(self)
	warm = []; if fancy: _aufwaermen()
	faden = Faden.new(self); over.add_child(faden); glide = Vector2.ZERO
	feind_i = 0; mehr = []
	for e in m.ent: _spawn_ent(e)
	_elite()
	nacht = Game.is_night(); if nacht: _heimkehrer()
	scheiben = []
	if indoor and m.has("home"):      # Fensterscheiben, nachts dunkel
		for x in [61.5, 221.5]:
			var c := ColorRect.new(); c.position = Vector2(x, 8); c.size = Vector2(23, 12.5); c.color = Color(0.05, 0.08, 0.26, 0.8); c.z_index = -4; c.visible = nacht; add_child(c); scheiben.append(c)
	sync_mate()
	for dr in m.get("doors", {}): _make_gate(dr, m.doors[dr])
	if solved: _apply_solved(true)
	_moon_walls()
	Lage.tauchen(self); Lage.hebel(self)
	if m.has("clear_flag") and foes().is_empty() and age == 0 and not Game.flag(m.clear_flag): Game.set_flag(m.clear_flag); update_gates()
	if props.any(func(p): return p.type == "lens"): _beam()
	if m.has("waves") and not arena and not Game.flag("waves_" + id): arena = true; update_gates(); _next_wave()
	_light_color()
	cam = _cam_target()
	_apply_cam()
	reset_physics_interpolation()
	Sfx.ambience(m.get("amb", "amb_cave" if indoor else "amb_out"))
	_verstaerkung()
	if not arena: Sfx.music(musik())
	tick_goal()
	if Turm.laeuft():
		if id.begins_with("turm_") or replay != "": turm = Turm.neu(self)
		else: Game.s.erase("turm")
	elif id == "hainfurt" and Game.quest("main8") == "done" and not Game.flag("turm_da") and player.visible: Game.set_flag("turm_da"); goal.emit("turm_da")
	weg_ = Begegnung.wuerfeln(self)

var boden: Sprite2D
var glitzern: Node2D
## Wasserbild und Glitzern passend zum jetzigen Zustand des Raums
func wasser_setzen(blende := 0.0) -> void:
	var b := Lage.bild(self)
	if ResourceLoader.exists("res://assets/maps/%s_w.png" % b):
		water = Sprite2D.new(); water.texture = Game.tex("maps/%s_w" % b); water.centered = false; water.z_index = -5; add_child(water); move_child(water, boden.get_index() + 1)
		if fancy: water.material = _fluss(boden.texture)
		if blende > 0: water.modulate.a = 0; create_tween().tween_property(water, "modulate:a", 1.0, blende)
	if is_instance_valid(glitzern): glitzern.queue_free()
	glitzern = null
	if fancy: tiles = Lage.kacheln(self); _wellen()
func weg_blenden(n: CanvasItem, dauer: float) -> void:
	var tw := create_tween(); tw.tween_property(n, "modulate:a", 0.0, dauer); tw.tween_callback(n.queue_free)

func _spawn_ent(e: Array) -> void:
	var tl := Vector2i(int(e[2]), int(e[3]))
	match e[0]:
		"enemy":
			if e.size() > 4 and not Game.check(e[4]): return
			var nr := "%s:%d:%d" % [id, tl.x, tl.y]
			var falle: bool = Game.enemies[e[1]].get("hazard", false)      # Zahnräder und Ähnliches zählen nicht
			if not falle: feind_i += 1
			if int(Game.s.diff) == 0 and not falle and feind_i % 3 == 2: return      # leicht: jeder dritte fehlt, der erste bleibt immer
			if int(Game.s.diff) == 2 and feind_i % 2 == 0 and not falle and not weg(nr + ":b"): mehr.append([e[1], Vector2(tl) * 16 + Vector2(8, 14), nr + ":b"])      # schwer: jeder zweite bringt einen mit
			if weg(nr): return
			var f := spawn(e[1], Vector2(tl) * 16 + Vector2(8, 14))
			if not indoor: f.set_meta("nr", nr)
		"mini":
			if not Game.flag("mini_" + id): arena = true; spawn(e[1], Vector2(tl) * 16 + Vector2(0, 14))
		"boss":
			if not Game.flag("boss_" + e[1]) or replay == e[1]:
				arena = true; replay_t = 0
				boss = Boss.make(e[1]); boss.world = self; boss.setup(); ents.add_child(boss)
				boss.light = light(boss.eye(), Color(1, 0.85, 0.4), 0.6, boss)
		"npc":
			if Game.all_true(Game.npcs[e[1]].get("show", [])) and not Game.schlaeft(e[1]): add_prop(Prop.new("npc", tl, e[1]))
		"house":
			add_prop(Prop.new("house", tl, e[1]))
			add_prop(Prop.new("housedoor", tl + Vector2i(2, 2), e[1]))
		"sentry":
			if Game.all_true(m.sneak["if"]): var w := spawn(e[1], Vector2(tl) * 16 + Vector2(8, 14)) as Wildlife; for a in e[4]: w.pts.append(Cine.at(a[0], a[1]))
		"stroh": if Game.flag("v_uebung") and not Game.flag("v_stroh") and not Game.flag("pro_done"): spawn(e[1], Vector2(tl) * 16 + Vector2(8, 14)).set_meta("stroh", 1)
		"beast":
			var c := Critter.new(e[1]); c.world = self; c.position = Vector2(tl) * 16 + Vector2(8, 14); c.home = c.position; ents.add_child(c)
			if e[1] in ["sheep", "goat"] and m.has("herd") and Game.flag(m.herd.flag): var g: Array = m.herd.pen; c.position = Vector2(g[0] + 1.5 + randf() * (g[2] - 3), g[1] + 1.5 + randf() * (g[3] - 3)) * 16; c.home = c.position; c.safe = true
		"clue": if Game.check(e[5]): add_prop(Prop.new("clue", tl, e[1], e.slice(4)))
		"portal": if Game.check(e[4]): add_prop(Prop.new("portal", tl, e[1]))
		"wenn": if Game.check(e[4]): _spawn_ent(e[5])      # erscheint erst, wenn die Bedingung gilt (Welt nach einem Tempel)
		"waechter":
			var wa := Waechter.new(); wa.world = self; wa.setup(Vector2(tl) * 16 + Vector2(8, 13)); ents.add_child(wa)
		"zwilling": zwilling = Zwilling.new(); zwilling.world = self; zwilling.achse = int(e[2]) * 16; zwilling.setup(player); ents.add_child(zwilling)
		"lore":
			lore = Lore.new(); lore.setup(self, e); add_prop(Prop.new("wagen", tl if lore.standort.x < 0 else lore.standort, e[1]))
		"barrier": if not Game.check(e[1]): add_prop(Prop.new("barrier", tl, e[4], [e[5] if e.size() > 5 else "barrier", e[1]]))
		"pick": if not Game.flag("pick_" + e[1]) and (e.size() < 7 or Game.check(e[6])): add_prop(Prop.new("pick", tl, e[1], e.slice(4)))
		_: add_prop(Prop.new(e[0], tl, e[1], e.slice(4)))

var turm: Turm                 # laufender Lauf im Sternenturm
var weg_: Begegnung            # zufällige Begegnung auf dieser Karte
var nacht := false
var scheiben := []
## Leute, die nachts in diesem Haus sind
func _heimkehrer() -> void:
	for k in Game.npcs:
		var h: Array = Game.npcs[k].get("heim", [])
		if h.is_empty() or h[0] != id or not Game.schlaeft(k) or not Game.all_true(Game.npcs[k].get("show", [])) or props.any(func(q): return q.type == "npc" and q.key == k): continue
		add_prop(Prop.new("npc", Vector2i(int(h[1]), int(h[2])), k))
## Wechsel zwischen Tag und Nacht, während Kael auf der Karte ist
func _tageswechsel() -> void:
	if cine or Game.is_night() == nacht: return
	nacht = not nacht
	for c in scheiben: c.visible = nacht
	if nacht: _heimkehrer(); return      # draußen gehen sie selbst zur Tür
	for q in props.duplicate(): if q.type == "npc" and Game.npcs[q.key].has("heim") and Game.npcs[q.key].heim[0] == id and talking != q: q.geht()
	for e in m.ent: if e[0] == "npc" and Game.npcs[e[1]].has("heim") and not props.any(func(q): return q.type == "npc" and q.key == e[1]): _spawn_ent(e); if props.back().key == e[1]: props.back().kommt()

var feind_i := 0
var zwilling: Zwilling      # Spiegelbild in der Kristallhöhle
var lore: Lore              # Grubenbahn
var mehr := []
## Zusätzliche Gegner auf schwer, neben ihrem Vorbild, nie direkt bei Kael oder in der Wand
func _verstaerkung() -> void:
	for q in mehr:
		if not free_at(q[1], 5, 7, 1): continue
		for a in [0.0, PI, PI / 2, -PI / 2]:
			var p: Vector2 = q[1] + Vector2.from_angle(a) * 22
			if free_at(p, 5, 7, 1) and p.distance_to(player.position) > 56:
				var f := spawn(q[0], p)
				if not indoor: f.set_meta("nr", q[2])
				break
	mehr = []

## Ab und zu ist unter den Gegnern einer Karte ein Elitegegner
static var elite_an := true
func _elite() -> void:
	if not elite_an or arena or not Game.flag("boss_dorngar") or m.has("sneak") or randf() > [0.16, 0.24, 0.36][int(Game.s.diff)]: return
	var da := foes().filter(func(e): return e is Enemy and not e.is_mini() and not e.d.ai in ["nest", "sentry", "puppe", "worm", "naga", "gear", "cactus", "snail"] and e.position.distance_to(player.position) > 60)
	if da.is_empty(): return
	da.pick_random().veredeln(Enemy.ELITE.keys().pick_random())

func add_prop(p: Prop) -> void:
	p.world = self
	(floor_ if p.type == "plate" else ents).add_child(p)
	props.append(p)
	if p.solid:
		solids[p.tile] = p
		if not p.type in ["npc", "block", "raft"]: _cover(p)

## Besiegte Gegner im Freien bleiben zehn Spielminuten weg oder bis Kael zu Hause schläft.
func weg(nr: String) -> bool: return Game.s.get("slain", {}).has(nr) and float(Game.s.time) - float(Game.s.slain[nr]) < 600.0
func rast() -> void: Game.s["slain"] = {}

## Nach einer Szene steht niemand direkt neben Kael: Gegner im Umkreis kehren an ihren Platz zurück oder verziehen sich.
func luft() -> void:
	if arena or indoor or player == null: return
	for e in foes():
		if e.is_mini() or e.has_meta("def") or e.has_meta("stroh") or e.position.distance_to(player.position) > 150: continue
		if e.home.distance_to(player.position) > 150: e.position = e.home; e.reset_physics_interpolation()
		else: e.queue_free()

func spawn(i: String, p: Vector2) -> Enemy:
	var e: Enemy = Wildlife.new() if Game.enemies[i].has("wild") else Enemy.new()
	e.world = self; e.position = p; e.home = p
	e.setup(i)
	ents.add_child(e)
	if e.is_mini(): boss = e
	return e

func light(p: Vector2, c: Color, en: float, parent: Node2D, night := false) -> PointLight2D:
	var l := PointLight2D.new()
	l.texture = Game.tex("sprites/light"); l.texture_scale = 0.5; l.color = c; l.energy = en * (RESERVE if fancy else 1.0)
	l.position = p - parent.position
	if fancy:
		l.texture = Game.tex("sprites/light"); l.texture_scale = 0.72
		if parent is Prop and parent.type == "torch": l.texture_scale = 1.5; l.color = Color(1, 0.58, 0.24); l.energy = 1.5; l.shadow_enabled = true; torches.append(l)
		if parent is Prop and parent.type == "lamp": l.texture_scale = 0.95; l.color = Color(1, 0.66, 0.32)
		if parent is Player: l.texture_scale = 0.8; l.color = Color(0.7, 0.8, 1); l.energy = 0.34
	parent.add_child(l); lichter.append(l)
	if night: night_lights.append(l)
	return l
## Wie hell es an einer Stelle durch fremde Lichter schon ist. Kaels eigenes Licht nimmt sich dort zurück, sonst addiert sich alles zu Weiß.
var lichter := []
func licht_da(p: Vector2) -> float:
	var s := 0.0; lichter = lichter.filter(func(l): return is_instance_valid(l))
	for l in lichter:
		if l.enabled and l.is_inside_tree() and l.get_parent() != player: s += l.energy / (RESERVE if fancy else 1.0) * pow(maxf(0, 1 - p.distance_to(l.get_parent().position + l.position) / (l.texture_scale * 115)), 2)
	return s

# --- Türen --------------------------------------------------------------------
func _make_gate(dr: String, def: Array) -> void:
	var tl: Array = {"n": [Vector2i(9, 0), Vector2i(10, 0)], "s": [Vector2i(9, 10), Vector2i(10, 10)], "w": [Vector2i(0, 5)], "e": [Vector2i(19, 5)]}[dr]
	var n := Sprite2D.new()
	n.texture = Game.tex("sprites/door" if dr in ["n", "s"] else "sprites/door_side"); n.centered = false; n.region_enabled = true
	n.position = Vector2(tl[0]) * 16
	floor_.add_child(n)
	gates[dr] = {"kind": def[1], "tiles": tl, "node": n, "wide": dr in ["n", "s"], "closed": false}
	_update_gate(dr)

## Freistehender Mauerrest: wird im Untergrund als Säulenreihe gezeichnet
func _pillar(x: int, y: int) -> bool:
	for d in [-1, 1]:
		var q: int = y
		while tiles[q][x] == "#":
			if q == 0 or q == size.y - 1 or tiles[q][x - 1] == "#" or tiles[q][x + 1] == "#": return false
			q += d
	return true

func _watch() -> void:
	watched.clear(); watched.append(player.position)
	for e in ents.get_children():
		if e is Enemy and e.visible and e.alive or e is Fx and e.pickup(): watched.append(e.position)
	for q in props: if q.type in ["pick", "sign", "npc", "altar", "iceblock", "crack", "mirror"] or q.type in ["chest", "vault", "dig"] and q.visible and not q.on: watched.append(q.position)

## Begleiter passend zum Spielstand erscheinen oder verschwinden lassen
func sync_mate() -> void:
	var want := Game.mate()
	if want != "" and props.any(func(p): return p.type == "npc" and p.key == "fr_" + want and not p.hidden_): want = ""      # steht hier schon selbst im Raum
	if mate and mate.id == want: return
	if mate: fx("poof", mate.position + Vector2(0, -8)); mate.queue_free(); mate = null
	if want == "": return
	mate = Companion.new(want); mate.world = self; mate.position = player.position - player.face * 10; ents.add_child(mate)

## Verborgenes in der Nähe: Grabstellen, brüchige Wände, Truhen
func secrets_near(r: float) -> Array:
	return props.filter(func(q): return q.position.distance_to(player.position) < r and (q.type == "dig" and not q.on or q.type == "crack" or q.type == "chest" and not q.on and not q.hidden_))

func npc_path(a: Vector2i, b: Vector2i) -> Array[Vector2i]:
	npc_grid.region = Rect2i(Vector2i.ZERO, size); npc_grid.diagonal_mode = AStarGrid2D.DIAGONAL_MODE_NEVER; npc_grid.update()
	for y in size.y: for x in size.x: npc_grid.set_point_solid(Vector2i(x, y), blocked(Vector2i(x, y), 1))
	npc_grid.set_point_solid(a, false)
	var o: Array[Vector2i] = []
	if npc_grid.is_in_boundsv(b) and not npc_grid.is_point_solid(b): o.assign(npc_grid.get_id_path(a, b).slice(1))
	return o if o.size() < 26 else ([] as Array[Vector2i])

## Weg für Figuren in Szenen: gerade, wenn frei, sonst um Häuser, Bäume und Wasser herum
func _step_ok(tl: Vector2i) -> bool: return not blocked(tl, 1) or solids.has(tl) and solids[tl].type == "npc" and not tile_at(tl) in SOLID
func _line_ok(a: Vector2, b: Vector2) -> bool:
	var n := maxi(1, int(a.distance_to(b) / 4))
	for i in range(0, n + 1):
		var q := a.lerp(b, float(i) / n)
		for o in [Vector2(-4, -3), Vector2(4, -3)]: if not _step_ok(Vector2i(((q + o) / 16).floor())): return false
	return true
func route(a: Vector2, b: Vector2) -> Array[Vector2]:
	var o: Array[Vector2] = [b]
	if _line_ok(a, b): return o
	var g := AStarGrid2D.new(); g.region = Rect2i(Vector2i.ZERO, size); g.diagonal_mode = AStarGrid2D.DIAGONAL_MODE_ONLY_IF_NO_OBSTACLES; g.update()
	for y in size.y: for x in size.x: g.set_point_solid(Vector2i(x, y), not _step_ok(Vector2i(x, y)))
	var s := Vector2i(((a - Vector2(0, 3)) / 16).floor()); var e := Vector2i(((b - Vector2(0, 3)) / 16).floor())
	if not g.is_in_boundsv(s) or not g.is_in_boundsv(e): return o
	g.set_point_solid(s, false); g.set_point_solid(e, false)
	var ids := g.get_id_path(s, e)
	if ids.size() < 2: return o
	var pts: Array[Vector2] = []
	for t in ids.slice(1, -1): pts.append(Vector2(t) * 16 + Vector2(8, 11))
	pts.append(b); o.clear()
	var c := a
	while not pts.is_empty():      # Ecken glätten
		var k := 0
		for i in range(pts.size() - 1, 0, -1): if _line_ok(c, pts[i]): k = i; break
		c = pts[k]; o.append(c); pts = pts.slice(k + 1)
	return o
func door_near(p: Vector2i) -> Vector2i:
	var b := p
	var bd := 14.0
	for q in props: if q.type == "housedoor":
		for o in [Vector2i(-1, 1), Vector2i(1, 1)]:
			var g: Vector2i = q.tile + o
			var dd := Vector2(g).distance_to(p)
			if dd < bd and not blocked(g, 1): bd = dd; b = g
	return b

func gate_flag(dr: String) -> String: return "door_%s_%s" % [id, dr]
func _update_gate(dr: String) -> void:
	var g: Dictionary = gates[dr]
	var locked: bool = g.kind != "open" and not Game.flag(gate_flag(dr))
	if g.kind.begins_with("wenn:"): locked = not Game.check(g.kind.substr(5))
	g.closed = locked or arena
	g.node.visible = g.closed
	var row: int = {"key": 0, "switch": 1, "boss": 2}.get(g.kind, 1) if locked else 1
	g.node.region_rect = Rect2(0, row * 18, 32 if g.wide else 16, 17 if g.wide else 16)

func update_gates() -> void:
	for dr in gates: _update_gate(dr)

func open_gate(dr: String) -> void:
	Game.set_flag(gate_flag(dr))
	_update_gate(dr)
	Sfx.play("door")

func gate_at(tl: Vector2i) -> String:
	for dr in gates: if gates[dr].closed and tl in gates[dr].tiles: return dr
	return ""

# --- Kollision ------------------------------------------------------------------
func tile_at(tl: Vector2i) -> String:
	if tl.x < 0 or tl.y < 0 or tl.x >= size.x or tl.y >= size.y: return ""
	return tiles[tl.y][tl.x]

## bare = nur Gelände und Tore, Objekte prüft free_at über ihre eigene Fläche
func blocked(tl: Vector2i, kind: int, bare := false) -> bool:
	var c := tile_at(tl)
	if c == "":
		if kind != 0: return kind != 3
		c = tile_at(tl.clamp(Vector2i.ZERO, size - Vector2i.ONE))
		return c in SOLID
	if c in "~l" and kind == 0 and story and not story.ride.is_empty(): return false
	if c == "~" and (kind >= 2 or kind == 0 and (ice.has(tl) or player and player.traegt())): return (not bare and solids.has(tl)) and kind != 3
	if bare and c in "TBLFb" and solids.has(tl): return gate_at(tl) != ""
	if c == "B" and not solids.has(tl): c = "."      # zerschlagenes Fass gibt den Weg frei
	if c in ["I", "P", "o", "c"]: return (not bare and solids.has(tl))
	if c == "M" or c == "N": return (c == "M") == full or (not bare and solids.has(tl))
	if c == "v": return kind < 2 and not (kind == 0 and player and player.shade > 0)
	if c == "g" and kind == 0 and m.has("loch"): return false      # offene Löcher im Boden: hineintreten heißt fallen
	if c in ["l", "g"] and (kind >= 2 or kind == 0 and player and player.airborne()): return false
	if c in "bLFB" and kind >= 2: return false
	if c in SOLID: return true
	if (not bare and solids.has(tl)) and not (kind == 3 and solids[tl].type in ["sign", "chest", "npc"]): return true
	if gate_at(tl) != "": return true
	if kind == 1 and not cover.is_empty() and covered(tl): return true
	if boss is Boss and kind == 0 and boss.solid.has_point(tl): return true
	if kind == 1 or kind == 2:   # Gegner verlassen den Raum nicht
		if tl.x == 0 or tl.y == 0 or tl.x == size.x - 1 or tl.y == size.y - 1: return true
	return false

## Wind- und Laufbandzonen aus den Kartendaten: [x, y, b, h, dx, dy]
func wind_at(p: Vector2) -> Vector2:
	var v := Vector2.ZERO
	for z in m.get("wind", []) + m.get("winde", {}).get(str(Lage.jetzt(self)), []):
		if Rect2(z[0] * 16, z[1] * 16, z[2] * 16, z[3] * 16).has_point(p + Vector2(0, -3)): v += Vector2(z[4], z[5])
	return v + gale

## Was trifft der Haken? "pull" = Kael wird gezogen, "stop" = zurück, "" = weiter.
func hook_hit(p: Vector2) -> String:
	for e in foes():
		if e.hurt_rect().grow(3).has_point(p):
			e.take(1, player.position, 0, "hook")
			return "stop"
	for f in ents.get_children():
		if f is Fx and f.pickup() and f.position.distance_to(p + Vector2(0, 5)) < 11: f.position = player.position; f.z = 0; f.vz = 0
	var tl := Vector2i(floori(p.x / 16), floori(p.y / 16))
	var o = solids.get(tl)
	if o and o.type in ["post", "chest", "sign"]: return "pull"
	if o and o.type in ["block", "peg", "npc", "crystal", "brazier", "shrine", "crack", "iceblock", "barrier", "vault", "lens", "prism", "goal", "moon", "glass", "cave"]:
		if o.type == "crystal": hit_crystal(o)
		return "stop"
	return "stop" if blocked(tl, 3) or not bounds().has_point(p) else ""

## Erdhammer: Pflöcke, Risse, Druckknöpfe, Bodengegner
func quake(p: Vector2) -> void:
	fx("ring", p); Sfx.play("boom"); shake(5); Controls.rumble(0.4, 0.6, 0.15)
	for e in foes(): if e.hurt_rect().grow(4).has_point(p) or e.position.distance_to(p) < 26: e.take(4, player.position, 170, "hammer")
	if boss is Boss: boss.hammered(p)
	for q in props.duplicate():
		var c := Vector2(q.tile) * 16 + Vector2(8, 8)
		if c.distance_to(p + Vector2(0, -4)) > 17: continue
		if q.type in ["crack", "peg"]: _clear_tile(q)
		elif q.type == "button" and not q.on:
			q.on = true; q.spr.frame = 1; Sfx.play("door")
			if props.all(func(b): return b.type != "button" or b.on): solve()

## Erdspalte: wie der Hammer, aber als laufender Riss
func rift(p: Vector2, dmg: int) -> void:
	var fe := fx("fels", p); fe.get_parent().remove_child(fe); ents.add_child(fe); fx("poof", p + Vector2(randf_range(-5, 5), -4)).modulate = Color(0.8, 0.6, 0.35); shake(3); Sfx.play("bruch")
	for e in foes(): if e.position.distance_to(p) < 20 and e.kind != 2: e.take(dmg, p, 120, "hammer")
	for q in props.duplicate():
		if q.type in ["crack", "peg"] and (Vector2(q.tile) * 16 + Vector2(8, 8)).distance_to(p) < 15: _clear_tile(q)
	if boss is Boss: boss.hammered(p)

## Lichtstrahl: trifft alles bis zur nächsten Wand
func ray(p: Vector2, d: Vector2) -> void:
	var q := p
	var hit := []
	for i in 40:
		q += d * 4
		if blocked(Vector2i((q / 16).floor()), 3) or not bounds().has_point(q): break
		var r := Rect2(q - Vector2(4, 4), Vector2(8, 8))
		light_hit(r, "light")
		for e in foes(): if not e in hit and e.hurt_rect().grow(2).intersects(r): hit.append(e); e.take(Game.spell_damage("ray"), p, 90, "light")
	fx("beam", p + Vector2(0, -4)).vel = q - p; einschlag("lorb", p + Vector2(0, -4), 0.7); einschlag("lorb", q + Vector2(0, -4), 1.1); shake(2)
	Sfx.play("charge", 0)

func free_at(p: Vector2, hw: float, bh: float, kind: int) -> bool:
	var a := Vector2i(floori((p.x - hw) / 16), floori((p.y - bh) / 16))
	var b := Vector2i(floori((p.x + hw - 0.01) / 16), floori((p.y - 0.01) / 16))
	for y in range(a.y, b.y + 1):
		for x in range(a.x, b.x + 1):
			if blocked(Vector2i(x, y), kind, kind == 0): return false
	return kind != 0 or not _bumps(Rect2(p.x - hw, p.y - bh, hw * 2, bh), a, b)

# --- Standflächen der Objekte -------------------------------------------------------
var cover := {}                 # Vector2i -> Objekte, deren Standfläche in dieses Feld reicht
func _bumps(r: Rect2, a: Vector2i, b: Vector2i) -> bool:
	for y in range(a.y - 1, b.y + 2): for x in range(a.x - 1, b.x + 2):
		var o = solids.get(Vector2i(x, y))
		if o != null and is_instance_valid(o) and _hits(o, r): return true
	for y in range(a.y, b.y + 1): for x in range(a.x, b.x + 1):
		for o in cover.get(Vector2i(x, y), []): if is_instance_valid(o) and solids.get(o.tile) == o and _hits(o, r): return true
	return false
func _hits(o: Prop, r: Rect2) -> bool:
	if o.type in ["veil", "moonwall"]: return false      # regelt das Gelände (Mantel, Mondphase)
	var q := o.box()
	if not q.intersects(r): return false
	# Steht Kael schon darin (Objekt erschien auf ihm oder jemand lief in ihn hinein), darf er heraus
	return player == null or not q.grow(-0.05).intersects(Rect2(player.position.x - 5, player.position.y - 7, 10, 7))
## Breite Dinge (Tisch, Bett, Wrack) sperren auch die Nachbarfelder, für Kael genau, für Gegner und Leute feldweise
func _cover(p: Prop) -> void:
	var q := p.box()
	for y in range(floori(q.position.y / 16), ceili(q.end.y / 16)): for x in range(floori(q.position.x / 16), ceili(q.end.x / 16)):
		var tl := Vector2i(x, y)
		if tl != p.tile: cover[tl] = cover.get(tl, []) + [p]
func covered(tl: Vector2i) -> bool:
	for o in cover.get(tl, []):
		if is_instance_valid(o) and solids.get(o.tile) == o:
			var c: Rect2 = o.box().intersection(Rect2(Vector2(tl) * 16, Vector2(16, 16)))
			if c.size.x >= 6 and c.size.y >= 8: return true
	return false

## Untergrund für Schrittgeräusche
func ground(p: Vector2) -> String:
	var c := tile_at(Vector2i(floori(p.x / 16), floori((p.y - 3) / 16)))
	if c == "~": return "wasser"
	if m.has("home"): return "holz"
	if c == "s": return "sand"
	if indoor or c == "i": return "stein"
	if theme == "snow": return "schnee"
	if theme in ["desert", "coast"]: return "sand"
	if c == ":": return "stein" if theme in ["sky", "void"] else "erde"
	return "erde" if theme in ["ash", "void"] else "gras"

func bounds() -> Rect2: return Rect2(Vector2.ZERO, Vector2(size) * 16)
func foes() -> Array: return ents.get_children().filter(func(e): return (e is Boss or e is Enemy and not e.hazard()) and e.alive and not e.is_queued_for_deletion())
func hazards() -> Array: return ents.get_children().filter(func(e): return e is Enemy and e.hazard() and not e.is_queued_for_deletion())
func unstick(p: Vector2) -> Vector2:
	for r in range(1, 14): for a in 8:
		var q := p + Vector2.from_angle(a * PI / 4) * r
		if free_at(q, 5, 7, 0): return q
	return p
func on_ice(p: Vector2) -> bool: return tile_at(Vector2i(floori(p.x / 16), floori((p.y - 3) / 16))) == "i"
func near_free(p: Vector2) -> Vector2:
	for r in range(0, 60, 8): for a in 8:
		var q := p + Vector2.from_angle(a * PI / 4) * r
		if free_at(q, 5, 7, 1): return q
	return player.position

# --- Takt -------------------------------------------------------------------------
func tick(dt: float) -> void:
	shake_ = maxf(0, shake_ - dt * 18)
	if freeze > 0: freeze -= dt; _apply_cam(); return
	age += dt
	if fund and player.state != Player.S.GET: _fund()
	if age > 0.25 and not warm.is_empty(): for q in warm: q.queue_free()
	if age > 0.25: warm = []
	Game.s.time += dt
	Game.s.clock = fmod(Game.s.clock + dt / 30.0, 24.0)
	if m.has("music_n") and not cine and not arena and Sfx._cur in [m.music, m.music_n]: Sfx.music(musik())      # Dämmerung blendet um
	slow_t = maxf(0, slow_t - dt)
	player.tick(dt)
	if slow_t > 0: dt *= 0.3   # alles außer Kael läuft langsamer
	_watch()
	var still := player.state == Player.S.GET      # Kael hält einen Fund hoch: Gegner, Geschosse und Uhren warten
	for e in ents.get_children():
		if still and (e is Actor and not (e is Companion or e is Critter) or e is Fx and e.type in ["thorn", "wave"]): continue
		if e != player and not e.is_queued_for_deletion() and (e is Actor or e is Prop or e is Fx): e.tick(dt)
	for n in [floor_, over]:
		for e in n.get_children(): if e is Fx or e is Prop or e is Weather: e.tick(dt)
	_tageswechsel()
	if fxl: fxl.tick(dt)
	_ice(dt)
	if not still: _race(dt); _hunt(dt)
	if not still and boss is Boss and arena: replay_t += dt
	if lore: lore.tick(dt)
	_plates()
	wt += dt
	if water and not water.material: water.visible = fmod(wt, 1.1) < 0.55      # mit Effekten fließt es durchgehend (FLUSS)
	_light_color()
	glide *= exp(-dt * 5.0); if glide.length() < 0.3: glide = Vector2.ZERO
	faden.tick(dt)
	cam = _cam_target()   # direkt folgen, sonst zittert die Figur um einen Pixel
	_apply_cam()
	_check_exit()
	if turm and cine == null and not still: turm.tick(dt)
	if weg_ and is_instance_valid(weg_) and cine == null and not still: weg_.tick(dt)
	if story and cine == null and not still: story.tick(dt)

func _light_color() -> void:
	var c := Color(0.8, 0.8, 0.94)
	var n := 0.0
	if not indoor:
		var h: float = Game.s.clock
		n = clampf((h - 19) / 2.0, 0, 1) if h > 12 else clampf((6.5 - h) / 2.0, 0, 1)
		c = Color.WHITE.lerp(Color(0.4, 0.44, 0.74), n)
		if theme in ["mystic", "void"]: n = maxf(n, 0.5 if theme == "mystic" else 0.62); c = c.lerp(Color(0.6, 0.62, 0.95), 0.4)
		var dusk := maxf(0, 1 - absf(h - 19.2) / 1.4) + maxf(0, 1 - absf(h - 6.2) / 1.2)
		c = c.lerp(Color(1, 0.78, 0.62), dusk * 0.4)
		if theme == "forest": c *= Color(0.92, 0.96, 0.95)
		if theme == "snow": c *= Color(0.93, 0.96, 1.0)
		c = c.lerp(c * Color(0.75, 0.8, 0.9), weather.rain)
	if fancy:
		if indoor: c = Color(stein())
		elif n > 0: c = Color.WHITE.lerp(Color(0.4, 0.46, 0.8), n)
		dark = n
		shad.self_modulate = Color(1, 1, 1, 0.42 * (1 - n * 0.75) if not indoor else 0.3)
		for i in torches.size(): torches[i].energy = (float(m.get("torch", 1.45)) + 0.15 * sin(wt * 11 + i * 2) + 0.12 * sin(wt * 23 + i)) * RESERVE
		for a in ents.get_children():
			if a is Actor and a.spr and not a is Shot:
				if a.cast_ == null: a.cast_ = cast(a.spr, a.position)
				a.cast_.visible = a.visible and a.spr.visible and not (a is Critter and a.nass); a.cast_.frame = a.spr.frame; a.cast_.position = a.position + Vector2(a.z * 0.5, -2); if a.cast_.transform.x.x != a.spr.scale.x: a.cast_.transform.x = Vector2(a.spr.scale.x, 0); a.cast_.reset_physics_interpolation()
			if a is Prop and a.type == "shrine": for q in a.get_children(): if q is PointLight2D: q.energy = (0.2 + n * 0.22) * RESERVE
		for q in shad.get_children(): if q.has_meta("o") and not is_instance_valid(q.get_meta("o")): q.queue_free()
	if slow_t > 0: c = c.lerp(Color(0.6, 0.75, 1.1), 0.5)
	if fancy: c = Color(c.r * RESERVE, c.g * RESERVE, c.b * RESERVE)
	mod.color = c
	for l in night_lights: l.enabled = n > 0.15; l.energy = n * (0.85 * RESERVE if fancy else 0.95) if l.get_parent() != player else n * (0.0 if player.lamp_l and player.lamp_l.enabled else 0.45) * (RESERVE if fancy else 1.0) * clampf(1 - licht_da(player.position) * 0.9, 0.2, 1)

func _cam_target() -> Vector2:
	var b := Vector2(size) * 16
	var c: Vector2 = player.position - (Game.view / 2).floor() + Vector2(0, -10)
	if cine and cine.cam != null: c = cine.cam - Game.view / 2 + Vector2(0, 24)      # Platz für das Dialogfenster
	var v := Game.view
	c.x = clampf(c.x, 0, b.x - v.x) if b.x > v.x else (b.x - v.x) / 2
	c.y = clampf(c.y, 0, b.y - v.y) if b.y > v.y else (b.y - v.y) / 2
	return c + glide

func _apply_cam() -> void:
	var o := Vector2(randf_range(-1, 1), randf_range(-1, 1)) * shake_ if shake_ > 0 and Game.set_.shake else Vector2.ZERO
	position = -Game.px(cam + o)
	if weather: weather.position = Game.px(cam)

func shake(a: float) -> void: shake_ = maxf(shake_, a)

## Durch ein Loch ein Stockwerk tiefer, an dieselbe Stelle
func fallen() -> void:
	if player.state == Player.S.HURT and freeze > 90: return
	var k: String = m.unten; var tl := Vector2i(((player.position - Vector2(0, 3)) / 16).floor()); var t: Array = Game.lagen.get(k, {}).get(str(Lage.wert(Game.maps[k].get("dz", ""))), Game.maps[k].tiles)
	var ziel := player.position; var bd := 999.0
	for y in range(1, t.size() - 1): for x in range(1, t[0].length() - 1):
		if t[y][x] == "." and not Game.maps[k].ent.any(func(e): return e[2] == x and e[3] == y) and Vector2(x, y).distance_to(tl) < bd: bd = Vector2(x, y).distance_to(tl); ziel = Vector2(x * 16 + 8, y * 16 + 12)
	Sfx.play("dodge"); fx("ring", player.position); player.visible = false; player.safe = player.position; leave.emit(k, ziel, Vector2.DOWN); player.position = player.safe; sturz = true
static var sturz := false
func _check_exit() -> void:
	if story and not story.ride.is_empty(): return
	var p := player.position
	var tl := Vector2i(floori(p.x / 16), floori((p.y - 3) / 16))
	var k := "%d,%d" % [tl.x, tl.y]
	if m.get("warp", {}).has(k):
		var w: Array = m.warp[k]
		leave.emit(w[0], Vector2(w[1] * 16 + 8, w[2] * 16 + 14), Vector2.UP)
		return
	var dr := ""
	if p.x < 3: dr = "w"
	elif p.x > size.x * 16 - 3: dr = "e"
	elif p.y < 9: dr = "n"
	elif p.y > size.y * 16 - 2: dr = "s"
	if dr == "": return
	if player.state == Player.S.HURT:      # ein Treffer wirft niemanden aus dem Raum
		player.position = Vector2(clampf(p.x, 4, size.x * 16 - 4), clampf(p.y, 10, size.y * 16 - 3)); player.knock = Vector2.ZERO; return
	if m.has("lost") and _lost(dr): return
	if m.has("exits") and m.exits.has(dr):
		var x: Array = m.exits[dr]
		leave.emit(x[0], Vector2(x[1] * 16 + 8, clampf(tl.y, x[2] - 1, x[2] + 1) * 16 + 12) if dr in ["w", "e"] else Vector2(x[1] * 16 + 16, x[2] * 16 + 12), OPP[dr])
	elif m.get("doors", {}).has(dr):
		var d: Array = m.doors[dr]
		if d.size() > 2: leave.emit(d[0], Vector2(d[2] * 16 + 16, d[3] * 16 + 14), OPP[dr]); return
		leave.emit(d[0], {"n": Vector2(p.x, 158), "s": Vector2(p.x, 30), "w": Vector2(296, p.y), "e": Vector2(24, p.y)}[dr], OPP[dr])

# --- Interaktion ------------------------------------------------------------------
## Womit Kael gerade etwas tun kann: das nächste Objekt vor ihm, gemessen an der Standfläche statt an der Feldmitte.
func target(looks := false) -> Prop:
	if player.state == Player.S.KLETTERN: return null
	var best: Prop = null
	var bd := 8.0
	var f: Vector2 = player.position + Vector2(0, -4) + player.face * 8
	for p in props:
		if not is_instance_valid(p) or p.type == "crystal" or not (p.can_look() if looks else p.can_talk()): continue
		if absf(p.position.x - f.x) > 70 or absf(p.position.y - f.y) > 60: continue
		var q: Rect2 = p.box()
		if p.type == "npc": var th = solids.get(p.tile + Vector2i(0, 1)); if th is Prop and th.type == "deco" and th.key.begins_with("theke"): q = q.merge(th.box())      # über die Theke hinweg
		var dd := f.distance_to(f.clamp(q.position, q.end)) + f.distance_to(q.get_center()) * 0.02
		if dd < bd: bd = dd; best = p
	return best

## Tier vor Kael, das sich streicheln lässt: Dorftiere und der Hund, der ihn begleitet
func pet_target() -> Actor:
	var f: Vector2 = player.position + player.face * 9; var best: Actor = null; var bd := 17.0
	for e in ents.get_children():
		if not (e is Critter and e.can_pet() or e == mate and mate.id == "dog") or e.is_queued_for_deletion(): continue
		var dd: float = minf(e.position.distance_to(f), e.position.distance_to(player.position) + 4)
		if dd < bd: bd = dd; best = e
	return best
func pet(e: Actor) -> void:
	player.face = Actor.four(e.position - player.position, player.face); player.set_state(Player.S.PET)
	if e is Critter: e.pet()
	Sfx.play("wuff" if e.id == "dog" else "feder")
	for i in 3: var h := fx("liebe", e.position + Vector2((i - 1) * 6, -15)); h.t = -i * 0.22
	Game.stat("pet")
	if not Game.flag("pet_" + e.id): Game.set_flag("pet_" + e.id); Game.toast.emit(Game.t("pet_" + e.id))

## Begleiter antworten nur, wenn Kael neben ihnen steht und sie ansieht
func _schaut_an(e: Actor) -> bool:
	var d := e.position - player.position
	return d.length() < 26 and (d.length() < 3 or player.face.dot(d.normalized()) > 0.6)

func front_gate() -> String:
	var q := player.position + Vector2(0, -4) + player.face * 12
	return gate_at(Vector2i(floori(q.x / 16), floori(q.y / 16)))

func interact() -> void:
	var g := front_gate()
	if g != "": _try_gate(g); return
	var p := target()
	if p == null:
		if not hunt.is_empty(): _hunt_dig(); return
		var tier := pet_target()
		if tier: pet(tier); return
		if mate and Game.s.guest != "" and _schaut_an(mate): Sfx.play("ok"); talk.emit(mate.id, [Game.guest_line()], []); return
		if mate and _schaut_an(mate) and foes().filter(func(e): return e.position.distance_to(player.position) < 120).is_empty(): Sfx.play("ok"); talk.emit("" if mate.id == "dog" else mate.id, ["bye_" + mate.id], ["comp:" + mate.id]); return
		p = target(true)      # Möbel und Kleinkram: ein kurzer Gedanke
		if p: Sfx.play("ui"); talk.emit("", [p.look_text()], [])
		return
	if p.type == "npc": talking = p; p.path.clear()
	match p.type:
		"chest": _open_chest(p)
		"vault":
			if Game.take("vault_key"): _open_chest(p)
			else: Sfx.play("no"); talk.emit("", ["vault_locked"], [])
		"cave":
			if Game.check(p.args[0]): Sfx.play("door"); talk.emit("", [], ["goto:%s:%d:%d" % p.args[2]])
			else: Sfx.play("no"); talk.emit("", [p.args[1]], [])
		"prism": turn_prism(p)
		"moon": turn_moon(p)
		"glass": if race.is_empty() and not solved: talk.emit("", ["trial_time"], ["race"])
		"sign": Sfx.play("ok"); talk.emit("", [p.key], [])
		"raft": if story.ride.is_empty(): story.start_ride(p)
		"clue" when p.key == "turm_tor": Sfx.play("ok"); talk.emit("", ["turm_tor1", Turm.bestwert()], ["turm:tor"])
		"clue" when p.key.begins_with("turm_"): turm.rede(p)
		"clue":
			var say: Array = p.args[2]
			if m.has("song") and p.key in m.song.keys and story.note(p): return
			Sfx.play("ok")
			var first := not Game.flag(p.key)
			Game.set_flag(p.key)
			if first and p.args.size() > 3: Sfx.play("pickup"); fx("ring", p.position + Vector2(0, -6))
			talk.emit("", say, p.args[3] if first and p.args.size() > 3 else (p.args[4] if p.args.size() > 4 else []))
		"shrine":
			if not Game.s.visited.has("shrine_" + id): Game.stat("shrine")
			if id == "forest" and (Game.s.clock > 23 or Game.s.clock < 1): Game.stat("stars")
			Game.s.hp = Game.s.max_hp; Game.s.mp = float(Game.s.max_mp); Game.s.visited["shrine_" + id] = true; talk.emit("", [], ["shrine"])
		"hebel":
			if p.args.size() < 5: Lage.ziehe(self, p)
			else: talk.emit("", [p.args[3]], [])
		"lager": p.pulse = 0.5; p.spr.frame = 1; Sfx.play("chest"); talk.emit("", [], ["lager"])
		"andenken":
			var da: Array = Game.ANDENKEN.filter(func(b): return Game.flag("an_" + b))
			talk.emit("", ["an_leer"] if da.is_empty() else da.map(func(b): return "ar_" + b) + (["an_voll"] if Game.flag("an_alle") else []), [])
		"mirror": talk.emit("", [], ["mirror"]) if Game.s.best.size() > 0 or Game.enemies.keys().any(func(b): return Game.enemies[b].ai == "boss" and Game.flag("boss_" + b)) else talk.emit("", ["mirror_none"], [])
		"altar":
			if Game.quest("stars") != "0": talk.emit("", ["altar_done" if p.on else "altar_day"], [])
			elif p.on: talk.emit("", ["altar_done"], [])
			elif not Game.is_night(): Sfx.play("no"); talk.emit("", ["altar_day"], [])
			else: p.on = true; p.spr.frame = 1; Sfx.jingle("j_secret"); fx("ring", p.position); talk.emit("", ["altar_night"], ["flag:" + p.key, "give:star_fragment:1"])
		"dig":
			if not Game.room_for(p.args[0], int(p.args[1])): Sfx.play("no"); talk.emit("", ["full"], []); return
			p.on = true; p.spr.frame = 1; Game.set_flag(p.key); Game.give(p.args[0], int(p.args[1])); Sfx.play("grass"); Sfx.jingle("j_item"); player.hold_up(p.args[0]); fx("poof", p.position)
			Game.toast.emit("%s: %s%s" % [Game.t("got"), Game.t("i_" + p.args[0]), " ×%d" % p.args[1] if p.args[1] > 1 else ""])
		"leiter": player.klettern(p)
		"wagen": lore.los(p)
		"housedoor":
			var ik := "%d,%d" % [p.tile.x, p.tile.y]
			if m.get("inside", {}).has(ik) and Game.check(m.inside[ik][1]): Sfx.play("door"); talk.emit("", [], ["goto:%s:9:8" % m.inside[ik][0]]); return
			if p.key == "house4" and id == "hainfurt" and Game.count("village_key") > 0: Sfx.play("door"); talk.emit("", [], ["goto:haus:9:8"]); return
			if p.key == "house0" and id == "hainfurt": talk.emit("", ["home_rest"], ["rast:"])
			else: talk.emit("", ["house_locked"], [])
		"portal": talk.emit("", [], ["portal:" + p.key])
		"core": var c := Game.rule_for("forge" if p.key == "forge" else "heart"); Sfx.play("magic"); talk.emit("", c.say, c.get("do", []))
		"barrier": Sfx.play("no"); talk.emit("", [p.key], [])
		"fish":
			if Game.count("rod") == 0: talk.emit("", ["rod_found"], ["give:rod:1", "fish"])
			else: talk.emit("", [], ["fish"])
		"npc" when p.key.begins_with("weg_"): weg_.rede(p)
		"npc":
			var r := Game.rule_for(p.key)
			if p.key == "dog_home": Game.stat("feed"); fx("spark", p.position + Vector2(0, -14))
			Sfx.play("ok")
			talk.emit(p.key, r.say, r.get("do", []))

func _try_gate(dr: String) -> void:
	if arena: return
	match gates[dr].kind:
		"key":
			if Game.take("key"): open_gate(dr); Game.toast.emit(Game.t("key_opened"))
			else: Sfx.play("no"); talk.emit("", ["locked"], [])
		"boss":
			if Game.count("big_key") > 0: open_gate(dr)
			else: Sfx.play("no"); talk.emit("", ["need_boss_key"], [])
		"star":
			if Game.forge_open(): open_gate(dr); Sfx.jingle("j_secret")
			else:
				Sfx.play("no"); talk.emit("", ["forge_door"], [])
				for n in Game.forge_needs(): if n[1] < n[2]: Game.toast.emit("%s %d/%d" % [Game.t(n[0]), n[1], n[2]])
		"switch": Sfx.play("no"); talk.emit("", ["locked_gate"], [])
		_: if gates[dr].closed: Sfx.play("no"); talk.emit("", [m.get("tortext", {}).get(dr, "locked_gate")], [])

## Truhe mit Überraschung: erst hält Kael den Fund hoch, dann passiert der Rest
var fund: Prop = null
func _fund() -> void:
	var p := fund; fund = null
	var u: Dictionary = Game.funde[p.key]; var da := p.position + Vector2(0, 14)
	for a in u.tu:
		var q: PackedStringArray = a.split(":")
		match q[0]:
			"foe": for i in int(q[2]): var ort := near_free(da + Vector2.from_angle(PI * (i + 0.5) / int(q[2])) * 34); fx("poof", ort); var e := spawn(q[1], ort); e.face = Actor.four(player.position - ort); e.go("idle", 0.7)
			"tier": for i in int(q[2]): var c := Critter.new(q[1]); c.world = self; c.position = near_free(da + Vector2(12 * i - 8, 10)); c.home = c.position; ents.add_child(c)
			"heil": Game.heal(4); Game.s.mp = float(Game.s.max_mp); Sfx.play("heal")
			"fx": for i in 7: fx(q[1], p.position + Vector2(randf_range(-22, 22), randf_range(-26, 2)))
			"ton": Sfx.jingle(q[1])
	talk.emit("", u.say, [])

func _open_chest(p: Prop) -> void:
	var it: String = p.args[0]
	if Game.funde.has(p.key) and (it == "coin" or Game.room_for(it, int(p.args[1]))): fund = p
	if it == "coin":
		Game.give(it, int(p.args[1])); Game.set_flag("chest_" + p.key); p.on = true; p.spr.frame = 1; Sfx.play("chest"); Sfx.jingle("j_item"); player.hold_up(it); Game.toast.emit("+%d" % p.args[1]); return
	if int(Game.items[it].stack) == 1 and Game.count(it) > 0:     # schon vorhanden (Neues Spiel +): Münzen statt Gegenstand
		Game.s.coins = int(Game.s.coins) + 50; Game.set_flag("chest_" + p.key); p.on = true; p.spr.frame = 1; Sfx.play("chest"); Game.toast.emit("+50"); return
	if not Game.room_for(it, int(p.args[1])): Sfx.play("no"); talk.emit("", ["full"], []); return
	Game.give(it, int(p.args[1]))
	Game.set_flag("chest_" + p.key)
	p.on = true; p.spr.frame = 1
	Sfx.play("chest"); Sfx.jingle("j_item")
	player.hold_up(it)
	var n: String = " ×%d" % p.args[1] if p.args[1] > 1 else ""
	Game.toast.emit("%s: %s%s" % [Game.t("got"), Game.t("i_" + it), n])
	if Game.items[it].category in ["tool", "spell"] and Game.items[it].use != "" or it in ["lightbow", "hook", "hammer", "shadow_cloak"]:      # Neues Werkzeug liegt sofort auf der Item-Taste
		Game.choose(it); Game.toast.emit("%s: %s %s" % [Controls.glyph("item").trim_prefix("{").trim_suffix("}"), Game.t("i_" + it), Game.t("selected")])
	if Game.lang.has("learn_" + it): Game.toast.emit(Game.t("learn_" + it))

# Schatzsuche: heiß und kalt
func start_hunt() -> void: hunt = {"t": float(m.hunt.time), "n": 0}; Sfx.jingle("j_secret"); _hunt_spot()
func _hunt_spot() -> void:
	for i in 60:
		var q := Vector2i((player.position / 16).floor()) + Vector2i(randi_range(-9, 9), randi_range(-7, 7))
		if q.x > 0 and q.y > 0 and q.x < size.x - 1 and q.y < size.y - 1 and tile_at(q) in [".", ":", ","] and Vector2(q * 16).distance_to(player.position) > 64 and not npc_path(Vector2i((player.position / 16).floor()), q).is_empty(): hunt.spot = Vector2(q) * 16 + Vector2(8, 12); return
	hunt.spot = player.position
func hunt_heat() -> int:
	var q: float = hunt.spot.distance_to(player.position)
	return 4 if q < 15 else 3 if q < 34 else 2 if q < 64 else 1 if q < 110 else 0
func _hunt_dig() -> void:
	fx("poof", player.position + player.face * 8); Sfx.play("grass")
	if hunt_heat() < 4: return
	hunt.n += 1; Sfx.play("save", 0); drop("coin", player.position); fx("ring", player.position)
	if hunt.n < int(m.hunt.need): _hunt_spot(); return
	hunt = {}
	talk.emit("pip", ["hunt_won"], (["give:%s:1" % m.hunt.prize, "flag:hunt"] if not Game.flag("hunt") else []) + ["coins:40"])
func _hunt(dt: float) -> void:
	if hunt.is_empty(): return
	hunt.t -= dt
	if hunt.t <= 0: hunt = {}; Sfx.play("no"); talk.emit("", ["race_lost"], [])

## Sperren, deren Bedingung nach einem Gespräch erfüllt ist, verschwinden sofort.
## Grundfarbe des Raums; im Seelentempel drüben bei den Toten fahl und kalt
func stein() -> String: return "588488" if id.begins_with("v_") and Lage.wert("v") == 1 else m.get("dark", "808aad")

func refresh() -> void:
	if cine == null: refresh_npcs()
	if Game.flag_n != story_n:      # Hinweise erscheinen oder verschwinden mit der Geschichte
		story_n = Game.flag_n
		for e in m.ent: if e[0] in ["clue", "portal"] or e[0] == "pick" and e.size() > 6 and not Game.flag("pick_" + e[1]):
			var had := props.filter(func(q): return q.type == e[0] and q.key == e[1])
			var on := Game.check(e[5] if e[0] == "clue" else e[6] if e[0] == "pick" else e[4])
			if on and had.is_empty(): _spawn_ent(e)
			elif not on and not had.is_empty(): solids.erase(had[0].tile); props.erase(had[0]); had[0].queue_free()
	if m.has("dz") or m.has("tortext"): update_gates()
	tick_goal()
	for q in props: if q.type == "dig" and Game.flag("pick_map" + q.key.substr(3)): q.visible = true
	for p in props.duplicate():
		if p.type == "barrier" and Game.check(p.args[1]): solids.erase(p.tile); props.erase(p); fx("poof", p.position + Vector2(0, -8)); p.queue_free()

func remove_npc(k: String) -> void:
	for p in props.duplicate():
		if p.type == "npc" and p.key == k: fx("poof", p.position + Vector2(0, -6)); solids.erase(p.tile); props.erase(p); p.queue_free()

## Leute erscheinen und gehen, sobald sich ihre Bedingung ändert
func refresh_npcs() -> void:
	for e in m.ent: if e[0] == "npc":
		var on := Game.all_true(Game.npcs[e[1]].get("show", []))
		var had := props.filter(func(q): return q.type == "npc" and q.key == e[1])
		if on and had.is_empty() and not solids.has(Vector2i(int(e[2]), int(e[3]))): _spawn_ent(e)
		elif not on and not had.is_empty(): solids.erase(had[0].tile); props.erase(had[0]); had[0].queue_free()

var story_n := -1
var goal_seen := ""
func tick_goal() -> void:
	var g := Game.goal()
	var k: String = g.get("t", "")
	if k != goal_seen and k != "": goal_seen = k; goal.emit(k)

# --- Szenen
func play_scene(k: String, liste := []) -> void:
	if cine: return
	Controls.rumble(0, 0, 0)
	glide = Vector2.ZERO; cine = Cine.new(); add_child(cine); cine.start(self, k, liste)

## Kamera von ihrer jetzigen Stelle aus weich zum neuen Ziel führen
func glide_from(old: Vector2) -> void:
	glide = Vector2.ZERO; glide = old - _cam_target()
	if glide.length() > 400: glide = Vector2.ZERO

## Figur löst sich an der alten Stelle auf und erscheint an der neuen
func blend_out(n: Node2D) -> void: n.create_tween().tween_property(n, "modulate:a", 0.0, 0.35); n.get_tree().create_timer(0.4).timeout.connect(func(): if is_instance_valid(n): n.queue_free())
func blend_in(n: Node2D) -> void: n.modulate.a = 0.0; n.create_tween().tween_property(n, "modulate:a", 1.0, 0.35)

func cine_tick(dt: float) -> void:
	cine.tick(dt)
	if cine: cine_breathe(dt)

## Während gesprochen wird, lebt die Szene weiter
func cine_breathe(dt: float) -> void:
	age += dt; wt += dt
	cine.fades(dt)
	faden.tick(dt)
	for e in ents.get_children(): if not e.is_queued_for_deletion() and (e is Puppet or e is Fx or e is Critter or e is Prop): e.tick(dt)
	for n in [floor_, over]: for e in n.get_children(): if e is Fx or e is Weather: e.tick(dt)
	if fxl: fxl.tick(dt)
	if water and not water.material: water.visible = fmod(wt, 1.1) < 0.55      # mit Effekten fließt es durchgehend (FLUSS)
	shake_ = maxf(0, shake_ - dt * 18)
	_light_color(); cam = _cam_target(); _apply_cam()

## Nächste Stelle, zu der Kael von hier aus laufen kann. Liegt p schon griffbereit, bleibt es dort.
func erreichbar(p: Vector2) -> Vector2:
	var los := Vector2i(floori(player.position.x / 16), floori((player.position.y - 3) / 16))
	var da := {los: true}; var q := [los]; var best := p; var bd := 1e9
	var nass: bool = tile_at(los) == "~"      # steht Kael selbst auf dem Wasser, darf die Suche darüber
	while not q.is_empty():
		var c: Vector2i = q.pop_back()
		if tile_at(c) != "~":      # Eis schmilzt wieder, und Stiefel kosten Magie
			var o := Vector2(c) * 16; var s := p.clamp(o + Vector2(5, 7), o + Vector2(11, 14))
			if s.distance_to(p) < bd and free_at(s, 4, 4, 1): bd = s.distance_to(p); best = s
		for d in [Vector2i(1, 0), Vector2i(-1, 0), Vector2i(0, 1), Vector2i(0, -1)]:
			var n: Vector2i = c + d
			if not da.has(n) and n.x >= 0 and n.y >= 0 and n.x < size.x and n.y < size.y and (nass or tile_at(n) != "~") and not blocked(n, 0): da[n] = true; q.append(n)
	return p if bd < 9 else best

func near_shore(p: Vector2) -> Vector2:
	for r in range(12, 70, 3): for a in 16:
		var q := p + Vector2.from_angle(a * TAU / 16) * r
		if free_at(q, 5, 7, 1) and tile_at(Vector2i((q / 16).floor())) != "~": return q
	return p

## Irrweg: nur die richtige Folge von Ausgängen führt weiter, sonst landet man wieder am Anfang
var lost_i := 0:
	set(v): lost_i = v; Game.s.marks["lost"] = v; Game.flag_n += 1
func _lost(dr: String) -> bool:
	var l: Dictionary = m.lost
	if Game.flag(l.flag): return false
	if lost_i == 0 and dr == l.back: return false
	if dr == l.way[lost_i]:
		lost_i += 1; Sfx.play("save", 0)
		if lost_i >= l.way.size(): lost_i = 0; Game.set_flag(l.flag); Sfx.jingle("j_secret"); Game.toast.emit(Game.t("lost_done")); return false
	else: lost_i = 0; Sfx.play("no"); Game.toast.emit(Game.t("lost_wrong"))
	var n := lost_i
	leave.emit(id, Cine.at(l.start[0], l.start[1]), OPP[dr])
	lost_i = n
	return true

# --- Kampf-Hilfen -------------------------------------------------------------------
func strike(r: Rect2, dmg: int, from: Vector2, kb: float, how: String, done: Array) -> void:
	for q in ents.get_children():
		if q is Shot and not q in done and r.grow(3).intersects(q.rect()) and q.reflect(): done.append(q); freeze = 0.07
	for e in foes() + hazards():
		if e in done or not r.intersects(e.hurt_rect()): continue
		var res: String = e.take(dmg, from, kb, how)
		if res == "": continue
		done.append(e)
		if res == "hit": player.getroffen(e, how)
		if res == "hit": freeze = 0.045 if how == "slash" else 0.08; shake(1.5 if how == "slash" else 3.0); Controls.rumble(0.3, 0.2, 0.08)
		else: player.knock = (from - e.position).normalized() * 110
	for p in props.duplicate():
		if p in done or not r.intersects(Rect2(Vector2(p.tile) * 16 + Vector2(2, 2), Vector2(12, 12))): continue
		if p.type == "grass" and not p.on:
			p.on = true; p.spr.frame = 1; Sfx.play("grass"); Game.stat("grass")
			if randf() < 0.07: drop("herb", p.position)
			for i in 5: var f := fx("leaf", p.position + Vector2(randf_range(-5, 5), -8)); f.vel = Vector2(randf_range(-40, 40), randf_range(-70, -20))
			var q := randf()
			if q < 0.1: drop("heart", p.position)
			elif q < 0.28: drop("coin", p.position)
		elif p.type == "crystal": done.append(p); hit_crystal(p)
		elif p.type == "hebel" and p.args.size() > 4 and p.visible: done.append(p); Lage.ziehe(self, p)
		elif p.breakable(): done.append(p); smash(p)

## Fässer, Kisten und Töpfe gehen zu Bruch. Beim nächsten Betreten stehen sie wieder da.
func smash(p: Prop) -> void:
	solids.erase(p.tile); props.erase(p); Sfx.play("bruch"); shake(1.5); Game.stat("smash")
	fx("poof", p.position + Vector2(0, -8))
	for i in 7: var f := fx("chip", p.position + Vector2(randf_range(-6, 6), -8)); f.vel = Vector2(randf_range(-55, 55), randf_range(-90, -30)); f.modulate = Color("c87848") if p.key == "topf" else Color("a87038")
	var q := randf()
	if q < 0.12: drop("heart", p.position)
	elif q < 0.3: drop("coin", p.position)
	if is_instance_valid(p.sh) and p.sh: p.sh.queue_free()
	p.queue_free()

func light_hit(r: Rect2, how := "light") -> bool:
	for p in props.duplicate():
		if how == "fire" and p.type == "grass" and not p.on and r.grow(2).intersects(Rect2(Vector2(p.tile) * 16, Vector2(16, 16))): p.entzuenden(); continue
		if how == "fire" and p.type in ["brazier", "iceblock"] and r.grow(3).intersects(Rect2(p.position + Vector2(-8, -18), Vector2(16, 18))):
			if p.type == "brazier": _ignite(p)
			else: _clear_tile(p); Sfx.play("grass")
			return true
		if p.type == "crystal" and r.grow(3).intersects(Rect2(p.position + Vector2(-7, -24), Vector2(14, 24))): hit_crystal(p); return true
		if p.type == "hebel" and p.args.size() > 4 and p.visible and r.grow(3).intersects(Rect2(p.position + Vector2(-8, -24), Vector2(16, 24))): Lage.ziehe(self, p); return true
	return false

## Blitze springen von einem getroffenen Gegner auf die nächsten über
func funken(von: Actor, dmg: int) -> void:
	var da := [von]; var ort: Vector2 = von.hurt_rect().get_center(); var nass: bool = von is Enemy and von.ist_nass()
	for i in (4 if nass else 2):
		var best = null; var bd := 104.0 if nass else 62.0
		for e in foes():
			if e in da or e is Boss or not e.visible: continue
			var dd: float = e.hurt_rect().get_center().distance_to(ort) * (0.6 if nass and e.ist_nass() else 1.0)
			if dd < bd: bd = dd; best = e
		if best == null: break
		var z: Vector2 = best.hurt_rect().get_center(); var f := fx("zack", ort); f.vel = z - ort
		da.append(best); best.take(dmg * (2 if best.ist_nass() else 1), ort, 40, "bolt"); ort = z
	if da.size() > 1: Sfx.play("magic")
func regnet() -> bool: return not indoor and Game.raining

func hit_crystal(p: Prop) -> void:
	if p.on or solved: return
	p.on = true; p.spr.frame_coords.x = 1
	Sfx.play("charge", 0)
	fx("spark", p.position + Vector2(0, -14))
	order.append(p.key)
	if order != m.get("order", ["moon", "sun", "star"]).slice(0, order.size()):
		order.clear(); Sfx.play("no"); Game.toast.emit(Game.t("wrong"))
		for q in props: if q.type == "crystal": q.on = false; q.spr.frame_coords.x = 0
	elif order.size() == 3: solve()

func shoot(i: String, p: Vector2, v: Vector2, dmg: int, mine: bool) -> void:
	if not mine: v *= [0.72, 1.0, 1.25][int(Game.s.diff)]      # gegnerische Geschosse fliegen je nach Schwierigkeit langsamer oder schneller
	var s := Shot.new(i, p, v, dmg, mine); s.world = self; ents.add_child(s)

func clear_shots() -> void:
	for e in ents.get_children(): if (e is Shot and not e.mine) or (e is Fx and e.type in ["thorn", "wave"]): e.queue_free()

func fx(t: String, p: Vector2) -> Fx:
	var f := Fx.new(t, p); f.world = self
	(ents if t in ["thorn", "wave"] or f.pickup() or t == "bomb" else over).add_child(f)
	return f

## Einschlag eines Zaubers samt kurzem Lichtschein
func einschlag(art: String, p: Vector2, gr := 1.0, c := Color.WHITE) -> void:
	var f := fx("einschlag", p); f.spr.frame_coords = Vector2i(0, Fx.REIHE.find(art)); f.scale = Vector2(gr, gr); f.modulate = c
	f.schein = light(p, Color({"fire": "ff9030", "ember": "ff8030", "frost": "80c8ff", "water": "60a8ff", "bolt": "90b0ff", "orb": "b070ff", "time": "70d8ff", "shadow": "e050c0", "soul": "a0a8ff", "gust": "a0ffe0", "lorb": "ffe080"}.get(art, "ffc890")), 0.9 * gr, f); f.hell = f.schein.energy

func thorn(p: Vector2, delay := 0.62) -> void:
	var f := fx("thorn", p.clamp(Vector2(24, 80 if boss is Dorngar else 36), Vector2(296, 158))); f.delay = delay

func wave(p: Vector2, sp: float) -> void: fx("wave", p).vel = Vector2(sp, 0)

func drop(i: String, p: Vector2) -> void: fx(i, p)
func drop_bomb(p: Vector2) -> void: fx("bomb", p); Sfx.play("lunte")

func ghost(p: Player) -> void:
	var f := Fx.new("ghost", p.position); f.world = self
	var s: Sprite2D = p.spr.duplicate(); s.material = null; s.modulate = Color(0.5, 0.7, 1)
	f.add_child(s); over.add_child(f)

func explode(p: Vector2, big := false) -> void:
	var rad := (46.0 if big else 30.0)
	var dm := (10 if big else 4)
	Game.stat("bomb")
	if big: for i in 5: einschlag("fire", p + Vector2.from_angle(i * TAU / 5) * 22, 1.2)
	einschlag("fire", p + Vector2(0, -6), 1.7); Sfx.play("boom"); shake(6)
	for e in foes(): if e.hurt_rect().get_center().distance_to(p) < rad: e.take(dm, p, 160, "bomb")
	if player.position.distance_to(p) < 24: player.take_hit(2, p, {"block": false})
	var opened := false
	for q in props.duplicate():
		if q.breakable() and q.position.distance_to(p) < rad: smash(q); continue
		if q.type in ["crack", "iceblock"] and (Vector2(q.tile) * 16 + Vector2(8, 8)).distance_to(p) < rad + 4:
			_clear_tile(q); opened = true
	if opened: Sfx.jingle("j_secret")

func _clear_tile(q: Prop) -> void:
	Game.set_flag("crack_%s_%d_%d" % [id, q.tile.x, q.tile.y])
	solids.erase(q.tile); props.erase(q); fx("poof", q.position + Vector2(0, -8)); q.queue_free()

func _ignite(p: Prop) -> void:
	if p.on or solved: return
	p.light_up(true)
	Sfx.play("feuer")
	if boss is Boss: return      # im Bosskampf zählt der Gegner selbst
	if fire_t <= 0: fire_t = float(m.get("fire_time", 9))
	if props.all(func(q): return q.type != "brazier" or q.on): solve()

func freeze_water(tl: Vector2i) -> void:
	if tile_at(tl) != "~" or solids.has(tl): return
	if ice.has(tl): ice[tl][0] = 9.0; return
	var s := Sprite2D.new()
	s.texture = Game.tex("sprites/ice"); s.centered = false; s.position = Vector2(tl) * 16
	floor_.add_child(s)
	ice[tl] = [9.0, s]
	Sfx.play("coin")

func _ice(dt: float) -> void:
	for k in ice.keys():
		ice[k][0] -= dt
		ice[k][1].modulate.a = 1.0 if ice[k][0] > 2.5 else (0.45 + 0.4 * absf(sin(ice[k][0] * 8)))
		if ice[k][0] <= 0: ice[k][1].queue_free(); ice.erase(k)
	if fire_t > 0 and not solved:
		fire_t -= dt
		if fire_t <= 0:
			Sfx.play("no")
			for q in props: if q.type == "brazier": q.light_up(false)

func enemy_died(e) -> void:
	if e == boss: Protokoll.sieg()
	if e.has_meta("weg") and is_instance_valid(weg_) and weg_.besiegt(e): return
	if turm and turm.besiegt(e): return
	if e.has_meta("nr"):
		if not Game.s.has("slain"): Game.s["slain"] = {}
		Game.s.slain[e.get_meta("nr")] = float(Game.s.time)
	if e is Enemy and e.elite != "":
		Game.stat("elite"); Sfx.jingle("j_secret"); shake(3); fx("ring", e.position)
		for i in randi_range(6, 9): drop("coin", e.position)
		drop(["potion_s", "mana_s", "star_ore", "magic_crystal", "steel", "potion_l"][[0, 0, 1, 1, 2, 3, 3, 4, 5].pick_random()], e.position); drop("heart", e.position)
	if e is Enemy and not e.is_mini():
		if randf() < float(e.d.get("chance", 0)) * (1.5 if Game.gear("luck") > 0 else 1.0): drop(e.d.drop, e.position)
		var d2: Array = e.d.get("drop2", [])
		if not d2.is_empty() and randf() < d2[1] * (1.4 if Game.gear("luck") > 0 else 1.0): drop(d2[0], e.position)
		if Game.gear("soul") > 0: Game.s.mp = minf(Game.s.max_mp, Game.s.mp + 2)
		var q := randf()
		if q < 0.3: drop("heart", e.position)
		elif q < 0.85: for i in randi_range(1, 3): drop("coin", e.position)
	elif e is Enemy:
		Game.set_flag("mini_" + id); arena = false; boss = null; gale = Vector2.ZERO
		update_gates(); Sfx.play("door"); Sfx.music(musik()); Sfx.jingle("j_secret")
		for i in 3: drop("heart", e.position)
		_reveal("mini")
	else:
		arena = false; boss = null
		if not touched: Game.stat("flawless")
		update_gates(); Sfx.jingle("j_victory")
		var rec := replay_t < float(Game.s.best.get(e.id, 9999))
		if rec: Game.s.best[e.id] = snappedf(replay_t, 0.1)
		if replay != "":
			Game.toast.emit("%s: %.1f s" % [Game.t("best" if rec else "time_r"), replay_t])
			replay = ""; gale = Vector2.ZERO
			talk.emit("", ["replay_won"], ["coins:25", "goto:glutheim:%d:%d" % [int(Game.s.marks.get("mx", 14)), int(Game.s.marks.get("my", 17))]]); return
		talk.emit("", m.victory_say, m.victory)
	if foes().filter(func(x): return x != e).is_empty():
		if m.has("waves") and arena: _next_wave()
		else: _reveal("clear"); geraeumt()

## Raum ist leer gekämpft: manche Räume merken sich das (öffnet Türen anderswo), dazu ein Zuruf
func geraeumt() -> void:
	if not m.has("clear_flag") or Game.flag(m.clear_flag): return
	Game.set_flag(m.clear_flag); Sfx.jingle("j_secret"); refresh(); update_gates()
	if m.has("clear_ruf"): bark.emit(m.clear_ruf[0], m.clear_ruf[1])

## Arena: Wellen aus den Kartendaten
func _next_wave() -> void:
	if wave_n >= m.waves.size():
		arena = false; update_gates(); Sfx.jingle("j_victory")
		if m.has("once"):
			Game.set_flag("waves_" + id); _reveal("clear"); talk.emit("", ["trial_won"], ["give:%s:1" % m.prize]); return
		talk.emit("", ["arena_won"], (["give:%s:1" % m.prize, "flag:arena_won"] if not Game.flag("arena_won") else []) + ["coins:30"])
		return
	var i := 0
	for w in m.waves[wave_n]:
		var p := near_free(Vector2([48, 272, 48, 272, 160][i % 5], [40, 40, 140, 140, 40][i % 5]))
		var e := spawn(w, p); e.inv = 0.5; fx("poof", p); i += 1
	wave_n += 1
	Game.toast.emit("%s %d/%d" % [Game.t("wave"), wave_n, m.waves.size()])

func start_race() -> void:
	race = {"t": float(m.race.time), "i": 0}
	Sfx.jingle("j_secret")

func _race(dt: float) -> void:
	if race.is_empty(): return
	race.t -= dt
	var g: Array = m.race.points[race.i]
	if player.position.distance_to(Vector2(g[0] * 16 + 8, g[1] * 16 + 12)) < 18:
		race.i += 1; Sfx.play("save", 0); fx("ring", player.position)
		if race.i >= m.race.points.size():
			var f: String = "race_" + id
			if m.race.has("solve"): solve()
			talk.emit("", ["race_won"], (["give:%s:1" % m.race.prize, "flag:" + f] if not Game.flag(f) else []) + ["coins:25"])
			race = {}
			return
	if race.t <= 0: race = {}; Sfx.play("no"); talk.emit("", ["race_lost"], [])

func _reveal(cond: String) -> void:
	for p in props: if p.type == "chest" and p.hidden_ and p.args[2] == cond: p.appear(); Sfx.jingle("j_secret")

## Musik des Ortes, nachts in den Dörfern die Nachtfassung
func musik() -> String:
	return m.music_n if m.has("music_n") and Game.is_night() else m.music

func player_died() -> void:
	Protokoll.tod()
	if turm: Sfx.music(""); turm.gefallen(); return
	Sfx.music(""); Sfx.jingle("j_over"); died.emit()

# --- Rätsel -----------------------------------------------------------------------------
func try_push(p: Player, v: Vector2, dt: float) -> void:
	var tl := Vector2i(floori((p.position.x + p.face.x * 9) / 16), floori((p.position.y - 4 + p.face.y * 8) / 16))
	var b = solids.get(tl)
	if b == null or b.type != "block" or v == Vector2.ZERO or p.face.x * p.face.y != 0 or v.normalized().dot(p.face) < 0.9 or b.slide != Vector2.ZERO or solved: push_t = 0; return
	push_t += dt
	if push_t < 0.28: return
	push_t = 0
	var n: Vector2i = tl + Vector2i(p.face)
	if blocked(n, 1): return
	while tile_at(n) == "i" and not blocked(n + Vector2i(p.face), 1): n += Vector2i(p.face)   # rutscht auf Eis weiter
	for e in foes(): if e.visible and e.hurt_rect().intersects(Rect2(Vector2(n) * 16, Vector2(16, 16))): return   # Eingegrabene stören nicht
	fx("poof", player.position + player.face * 4).modulate.a = 0.5
	solids.erase(tl); solids[n] = b; b.tile = n; b.slide = Vector2(n - tl) * 16
	Sfx.play("push")

func _plates() -> void:
	var c := 0
	var n := 0
	for p in props:
		if p.type != "plate": continue
		n += 1
		var o = solids.get(p.tile)
		var down: bool = o != null and o.type == "block" and o.slide == Vector2.ZERO
		if solved and (zwilling or ents.get_children().any(func(q): return q is Waechter)): down = true
		elif zwilling: for q in [player, zwilling]: if q.position.distance_to(p.position + Vector2(0, -2)) < 9: down = true
		for q in ents.get_children(): if q is Waechter and q.fest and q.position.distance_to(p.position) < 6: down = true
		if down != p.on: p.on = down; p.spr.frame = int(down); Sfx.play("ok")
		c += int(down)
	if n > 0 and c == n and not solved: solve()

# Mondphase: schaltet die Säulen im Raum um
func turn_moon(p: Prop) -> void:
	for q in props: if q.type == "moonwall":
		var r := Rect2(Vector2(q.tile) * 16, Vector2(16, 16))
		if solids.has(q.tile) or r.intersects(Rect2(player.position - Vector2(5, 7), Vector2(10, 7))): Sfx.play("no"); Game.toast.emit(Game.t("moon_block")); return
	full = not full
	Sfx.play("magic"); fx("ring", p.position)
	_moon_walls()
func _moon_walls() -> void:
	for q in props:
		if q.type == "moon": q.spr.frame = int(full)
		if q.type == "moonwall":
			var up: bool = (q.key == "M") == full
			q.spr.frame = (0 if q.key == "M" else 2) + int(not up); q.z_index = 0 if up else -1
			for e in foes(): if up and e.kind == 1 and Rect2(Vector2(q.tile) * 16, Vector2(16, 16)).grow(5).has_point(e.position): e.position = near_free(e.position)

# Lichtstrahl: von der Linse über gedrehte Prismen zum Kristall
func turn_prism(p: Prop) -> void:
	if solved: return
	p.key = "0" if p.key == "1" else "1"; p.spr.frame = int(p.key)
	Sfx.play("push"); _beam()
func _beam() -> void:
	if beam: beam.queue_free()
	beam = Line2D.new(); beam.width = 3; beam.default_color = Color(1, 0.94, 0.6, 0.85); beam.begin_cap_mode = Line2D.LINE_CAP_ROUND; over.add_child(beam)
	var ls: Prop = props.filter(func(p): return p.type == "lens")[0]
	var d: Vector2i = {"r": Vector2i.RIGHT, "u": Vector2i.UP, "d": Vector2i.DOWN, "l": Vector2i.LEFT}[ls.key]
	var q: Vector2i = ls.tile
	var hit := false
	beam.add_point(Vector2(q) * 16 + Vector2(8, -1))
	if solved: for p in props: if p.type == "prism" and Game.s.stat.has("prism_%s_%d_%d" % [id, p.tile.x, p.tile.y]): p.key = str(int(Game.s.stat["prism_%s_%d_%d" % [id, p.tile.x, p.tile.y]])); p.spr.frame = int(p.key)
	for i in 80:
		q += d
		var o = solids.get(q)
		if o and o.type == "prism":
			beam.add_point(Vector2(q) * 16 + Vector2(8, -1))
			d = Vector2i(-d.y, -d.x) if o.key == "0" else Vector2i(d.y, d.x)      # 0 = /, 1 = \
		elif o and o.type == "goal": hit = true; o.spr.frame = 1; break
		elif blocked(q, 3) and not (o and o.type == "chest"): q -= d; break
	beam.add_point(Vector2(q) * 16 + Vector2(8, -1))
	for p in props: if p.type == "goal" and not hit: p.spr.frame = 0
	if hit and not solved:
		for p in props: if p.type == "prism": Game.s.stat["prism_%s_%d_%d" % [id, p.tile.x, p.tile.y]] = int(p.key)
		solve()

func solve() -> void:
	solved = true
	Game.set_flag("solved_" + id)
	Sfx.jingle("j_secret")
	_apply_solved(false); refresh()

func _apply_solved(quiet: bool) -> void:
	for dr in gates:
		if gates[dr].kind == "switch" and not Game.flag(gate_flag(dr)): open_gate(dr)
	if quiet: # Zustand wiederherstellen
		var pl := props.filter(func(p): return p.type == "plate")
		var bl := props.filter(func(p): return p.type == "block")
		var wa := ents.get_children().filter(func(q): return q is Waechter)
		for i in mini(wa.size(), pl.size()): wa[i].fest = true; wa[i].position = pl[i].position + Vector2(0, -1); wa[i].spr.frame = 1; pl[i].on = true; pl[i].spr.frame = 1
		for i in mini(bl.size(), pl.size()):
			solids.erase(bl[i].tile); bl[i].tile = pl[i].tile; bl[i].position = Vector2(pl[i].tile) * 16 + Vector2(8, 16); solids[pl[i].tile] = bl[i]
			pl[i].on = true; pl[i].spr.frame = 1
		for p in props:
			if p.type == "crystal": p.on = true; p.spr.frame_coords.x = 1
			if p.type == "brazier": p.light_up(true)
			if p.type == "chest" and p.hidden_ and m.has("once"): p.hidden_ = false; p.visible = true; p.solid = true
			if p.type == "button": p.on = true; p.spr.frame = 1
			if p.type == "chest" and p.hidden_ and p.args[2] in ["switch", "order"]: p.hidden_ = false; p.visible = true; p.solid = true
	_reveal("switch"); _reveal("order")
	for p in props: if p.type == "chest" and not p.hidden_: solids[p.tile] = p


# --- Wasser und Wind auf der Grafikkarte -------------------------------------------------------
## Das Wasserbild selbst fließt: Beide gemalten Bilder werden von wanderndem Rauschen verbogen und gehen örtlich ineinander über, statt im Takt umzuspringen.
const FLUSS := """shader_type canvas_item; uniform sampler2D zufall : filter_nearest, repeat_enable; uniform sampler2D grund : filter_nearest; uniform vec2 mass; varying vec2 w;
void vertex(){ w=VERTEX; }
float h(vec2 p){ return texelFetch(zufall, ivec2(p) & ivec2(63), 0).r; }
float n(vec2 p){ vec2 i=floor(p), f=fract(p); f=f*f*(3.0-2.0*f); return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y); }
void fragment(){ vec2 p=floor(w*2.0)*0.5+0.25; float T=TIME;
	vec2 o=(vec2(n(p/23.0+vec2(T*0.42,T*0.11)),n(p/21.0+vec2(9.3-T*0.13,T*0.37)))-0.5)*13.0+(vec2(n(p/8.0+vec2(T*0.5,3.7)),n(p/8.0+vec2(5.1,-T*0.55)))-0.5)*3.5;
	vec2 e=1.0/mass; float u=0.0; if(texture(TEXTURE,UV).a<0.5) discard;      // zum Ufer hin ruhiger, damit der gemalte Schaum am Rand bleibt
	for(int i=1;i<5;i++){ vec2 q=float(i)*3.0*e; u+=0.25*min(min(texture(TEXTURE,UV+vec2(q.x,0.0)).a,texture(TEXTURE,UV-vec2(q.x,0.0)).a),min(texture(TEXTURE,UV+vec2(0.0,q.y)).a,texture(TEXTURE,UV-vec2(0.0,q.y)).a)); }
	o=floor(o*(0.08+0.92*u)*2.0)*0.5; vec2 a=UV+o*e;
	if(texture(TEXTURE,a).a<0.5){ a=UV+floor(o)*0.5*e; if(texture(TEXTURE,a).a<0.5) a=UV; }
	float k=smoothstep(0.38,0.62,n(p/27.0+vec2(-T*0.27,T*0.33)));
	vec4 c=texture(TEXTURE,a); COLOR=vec4(mix(texture(grund,a).rgb,c.rgb,k),texture(TEXTURE,UV).a); }"""
static var _flussbild: Shader
static func _fluss(grund: Texture2D) -> ShaderMaterial:
	if _flussbild == null: _flussbild = Shader.new(); _flussbild.code = FLUSS
	var sm := ShaderMaterial.new(); sm.shader = _flussbild; sm.set_shader_parameter("zufall", LightFx.rauschen()); sm.set_shader_parameter("grund", grund); sm.set_shader_parameter("mass", grund.get_size()); return sm
const WELLEN := """shader_type canvas_item; render_mode blend_add; uniform sampler2D zufall : filter_nearest, repeat_enable; varying vec2 w;
void vertex(){ w=VERTEX; }
float h(vec2 p){ return texelFetch(zufall, ivec2(p) & ivec2(63), 0).r; }
float n(vec2 p){ vec2 i=floor(p), f=fract(p); f=f*f*(3.0-2.0*f); return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y); }
void fragment(){ vec2 p=floor(w*2.0)*0.5; vec2 q=p/vec2(15.0,8.0); q+=vec2(n(p/22.0+TIME*0.22),n(p/19.0-TIME*0.19))*2.4;
	float a=abs(n(q+vec2(TIME*0.3,0.0))-0.5), b=abs(n(q*1.7-vec2(TIME*0.24,TIME*0.12))-0.5);
	float k=smoothstep(0.07,0.0,a)*0.75+smoothstep(0.05,0.0,b)*0.4; COLOR=vec4(COLOR.rgb,k*COLOR.a); }"""
static var _welle: ShaderMaterial
## Alle Effekte einmal winzig im Bild zeigen, solange es beim Kartenwechsel dunkel ist: Die Grafikkarte übersetzt sie dann und nicht mitten im Spiel.
func _aufwaermen() -> void:
	for mt in [_welle, wind(1.0), _fluss(Game.tex("sprites/light"))]:
		for bild in [null, Game.tex("sprites/light")]:
			var s := Node2D.new(); s.material = mt; s.position = player.position; s.modulate.a = 0.01
			s.draw.connect(func(): if bild: s.draw_texture_rect(bild, Rect2(0, 0, 1, 1), false) else: s.draw_rect(Rect2(0, 0, 1, 1), Color.WHITE))
			add_child(s); warm.append(s)
var warm := []
func _wellen() -> void:
	var fl := []
	for y in size.y: for x in size.x: if tiles[y][x] == "~" or theme == "ash" and tiles[y][x] == "l":
		var hoch := 16.0      # über einem Tempeltor endet das Glitzern am Balken
		for q in m.get("warp", {}): var wp: PackedStringArray = q.split(","); if tile_at(Vector2i(int(wp[0]), int(wp[1]))) == "O" and absi(int(wp[0]) - x) <= 1: hoch = 0.0 if y == int(wp[1]) - 1 else minf(hoch, 11.0 if y == int(wp[1]) - 2 else 16.0)
		if hoch > 0: fl.append(Rect2(x * 16, y * 16, 16, hoch))
	if _welle == null:
		_welle = ShaderMaterial.new(); _welle.shader = Shader.new(); _welle.shader.code = WELLEN; _welle.set_shader_parameter("zufall", LightFx.rauschen())
	if fl.is_empty(): return
	var q := Node2D.new(); q.z_index = -5; q.material = _welle
	var c := Color(1.0, 0.55, 0.15, 0.4) if theme == "ash" else Color(0.65, 0.9, 1.0, 0.25)
	q.draw.connect(func(): for r in fl: q.draw_rect(r, c))
	add_child(q); glitzern = q; if boden: move_child(q, (water if water else boden).get_index() + 1)      # über dem Wasserbild, sonst verdeckt es das Glitzern im Takt
const WIND := """shader_type canvas_item; uniform float stark = 1.0;
void vertex(){ vec2 o=(MODEL_MATRIX*vec4(0.0,0.0,0.0,1.0)).xy; float b=sin(TIME*0.9-o.x*0.018+o.y*0.007)*0.5+0.5; float s=sin(TIME*2.1+o.x*0.21+o.y*0.13);
	VERTEX.x+=(1.0-UV.y)*(b*1.5+s*0.55*(0.4+b))*stark; }"""
static var _wind: Shader
static func wind(st: float) -> ShaderMaterial:
	if _wind == null: _wind = Shader.new(); _wind.code = WIND
	var sm := ShaderMaterial.new(); sm.shader = _wind; sm.set_shader_parameter("stark", st); return sm
