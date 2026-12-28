class_name World extends Node2D
## Eine geladene Karte: Kacheln, Objekte, Kämpfer, Türen, Rätsel, Licht.
signal leave(map: String, pos: Vector2, dir: Vector2)
signal talk(npc: String, lines: Array, actions: Array)
signal died
const SOLID := "THBLFb#~"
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
static var fancy := false     # Grafikmuster
var dark := 0.0
var shad: CanvasGroup
var fxl: LightFx
var torches: Array[PointLight2D] = []

static func neu(n: String) -> String:
	return n + "_neu" if fancy and ResourceLoader.exists("res://assets/sprites/%s_neu.png" % n) else n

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
	props.clear(); solids.clear(); gates.clear(); night_lights.clear(); order.clear()
	id = i; m = Game.maps[i]; theme = m.theme; tiles = m.tiles
	size = Vector2i(tiles[0].length(), tiles.size())
	age = 0; solved = Game.flag("solved_" + id); arena = false; boss = null; push_t = 0
	Game.s.map = id; Game.s.pos = [pos.x, pos.y]; Game.s.visited[id] = true
	mod = CanvasModulate.new(); add_child(mod)
	var g := Sprite2D.new()
	g.texture = Game.tex("maps/" + id); g.centered = false; add_child(g)
	water = null
	if ResourceLoader.exists("res://assets/maps/%s_w.png" % id):
		water = Sprite2D.new(); water.texture = Game.tex("maps/%s_w" % id); water.centered = false; add_child(water)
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
			var ty: String = {"T": "tree", "B": "barrel", "L": "lamp", "F": "fence", "b": "bush", ",": "grass", "X": "crack"}.get(tiles[y][x], "")
			if ty == "crack" and Game.flag("crack_%s_%d_%d" % [id, x, y]): continue
			if ty != "": add_prop(Prop.new(ty, Vector2i(x, y)))
	if theme == "temple":
		for x in [4, 14]: add_prop(Prop.new("torch", Vector2i(x, 0)))
		light(player.position, Color(0.8, 0.85, 1), 0.45, player)
		if fancy:
			for y in range(1, size.y - 1): for x in range(1, size.x - 1):
				if tiles[y][x] == "#":
					var o := LightOccluder2D.new(); o.occluder = OccluderPolygon2D.new()
					o.occluder.polygon = PackedVector2Array([Vector2(2, 8), Vector2(14, 8), Vector2(14, 14), Vector2(2, 14)]); o.position = Vector2(x, y) * 16; add_child(o)
	for e in m.ent: _spawn_ent(e)
	for dr in m.get("doors", {}): _make_gate(dr, m.doors[dr])
	if solved: _apply_solved(true)
	_light_color()
	cam = _cam_target()
	_apply_cam()
	Sfx.ambience("amb_cave" if theme == "temple" else "amb_out")
	if not arena: Sfx.music(theme)

func _spawn_ent(e: Array) -> void:
	var tl := Vector2i(int(e[2]), int(e[3]))
	match e[0]:
		"enemy": spawn(e[1], Vector2(tl) * 16 + Vector2(8, 14))
		"mini":
			if not Game.flag("mini_" + id): arena = true; spawn("mini", Vector2(tl) * 16 + Vector2(0, 14))
		"boss":
			if not Game.flag("boss_dorngar"):
				arena = true
				boss = Dorngar.new(); boss.world = self; boss.position = Vector2(160, 64); boss.setup("dorngar"); ents.add_child(boss)
				boss.light = light(boss.position + Vector2(0, -32), Color(1, 0.85, 0.4), 1.2, boss)
		"npc":
			if Game.all_true(Game.npcs[e[1]].get("show", [])): add_prop(Prop.new("npc", tl, e[1]))
		"house":
			add_prop(Prop.new("house", tl, e[1]))
			add_prop(Prop.new("housedoor", tl + Vector2i(2, 2), e[1]))
		_: add_prop(Prop.new(e[0], tl, e[1], e.slice(4)))

func add_prop(p: Prop) -> void:
	p.world = self
	(floor_ if p.type == "plate" else ents).add_child(p)
	props.append(p)
	if p.solid: solids[p.tile] = p

func spawn(i: String, p: Vector2) -> Enemy:
	var e := Enemy.new()
	e.world = self; e.position = p; e.home = p
	e.setup(i)
	ents.add_child(e)
	if i == "mini": boss = e
	return e

func light(p: Vector2, c: Color, en: float, parent: Node2D, night := false) -> PointLight2D:
	var l := PointLight2D.new()
	l.texture = Game.tex("sprites/light"); l.color = c; l.energy = en
	l.position = p - parent.position
	if fancy:
		l.texture = Game.tex("sprites/light_neu"); l.texture_scale = 0.72
		if parent is Prop and parent.type == "torch": l.texture_scale = 1.5; l.color = Color(1, 0.58, 0.24); l.energy = 1.5; l.shadow_enabled = true; torches.append(l)
		if parent is Prop and parent.type == "lamp": l.texture_scale = 0.95; l.color = Color(1, 0.66, 0.32)
		if parent is Player: l.texture_scale = 0.8; l.color = Color(0.7, 0.8, 1); l.energy = 0.34
	parent.add_child(l)
	if night: night_lights.append(l)
	return l

# --- Türen --------------------------------------------------------------------
func _make_gate(dr: String, def: Array) -> void:
	var tl: Array = {"n": [Vector2i(9, 0), Vector2i(10, 0)], "s": [Vector2i(9, 10), Vector2i(10, 10)], "w": [Vector2i(0, 5)], "e": [Vector2i(19, 5)]}[dr]
	var n := Sprite2D.new()
	n.texture = Game.tex("sprites/door"); n.centered = false; n.region_enabled = true
	n.position = Vector2(tl[0]) * 16
	floor_.add_child(n)
	gates[dr] = {"kind": def[1], "tiles": tl, "node": n, "wide": dr in ["n", "s"], "closed": false}
	_update_gate(dr)

func gate_flag(dr: String) -> String: return "door_%s_%s" % [id, dr]
func _update_gate(dr: String) -> void:
	var g: Dictionary = gates[dr]
	var locked: bool = g.kind != "open" and not Game.flag(gate_flag(dr))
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

func blocked(tl: Vector2i, kind: int) -> bool:
	var c := tile_at(tl)
	if c == "":
		if kind != 0: return kind != 3
		c = tile_at(tl.clamp(Vector2i.ZERO, size - Vector2i.ONE))
		return c in SOLID
	if c == "~" and kind >= 2: return false
	if c in "bLFB" and kind >= 2: return false
	if c in SOLID: return true
	if solids.has(tl) and not (kind == 3 and solids[tl].type in ["sign", "chest", "npc"]): return true
	if gate_at(tl) != "": return true
	if boss is Dorngar and kind == 0 and tl.x >= 8 and tl.x <= 11 and tl.y <= 3: return true
	if kind == 1 or kind == 2:   # Gegner verlassen den Raum nicht
		if tl.x == 0 or tl.y == 0 or tl.x == size.x - 1 or tl.y == size.y - 1: return true
	return false

func free_at(p: Vector2, hw: float, bh: float, kind: int) -> bool:
	var a := Vector2i(floori((p.x - hw) / 16), floori((p.y - bh) / 16))
	var b := Vector2i(floori((p.x + hw - 0.01) / 16), floori((p.y - 0.01) / 16))
	for y in range(a.y, b.y + 1):
		for x in range(a.x, b.x + 1):
			if blocked(Vector2i(x, y), kind): return false
	return true

func bounds() -> Rect2: return Rect2(Vector2.ZERO, Vector2(size) * 16)
func foes() -> Array: return ents.get_children().filter(func(e): return (e is Enemy or e is Dorngar) and e.alive and not e.is_queued_for_deletion())

# --- Takt -------------------------------------------------------------------------
func tick(dt: float) -> void:
	shake_ = maxf(0, shake_ - dt * 18)
	if freeze > 0: freeze -= dt; _apply_cam(); return
	age += dt
	Game.s.time += dt
	Game.s.clock = fmod(Game.s.clock + dt / 30.0, 24.0)
	player.tick(dt)
	for e in ents.get_children():
		if e != player and not e.is_queued_for_deletion() and (e is Actor or e is Prop or e is Fx): e.tick(dt)
	for n in [floor_, over]:
		for e in n.get_children(): if e is Fx or e is Prop or e is Weather: e.tick(dt)
	if fxl: fxl.tick(dt)
	_plates()
	wt += dt
	if water: water.visible = fmod(wt, 1.1) < 0.55
	_light_color()
	cam = _cam_target()   # direkt folgen, sonst zittert die Figur um einen Pixel
	_apply_cam()
	_check_exit()

func _light_color() -> void:
	var c := Color(0.8, 0.8, 0.94)
	var n := 0.0
	if theme != "temple":
		var h: float = Game.s.clock
		n = clampf((h - 19) / 2.0, 0, 1) if h > 12 else clampf((6.5 - h) / 2.0, 0, 1)
		c = Color.WHITE.lerp(Color(0.4, 0.44, 0.74), n)
		var dusk := maxf(0, 1 - absf(h - 19.2) / 1.4) + maxf(0, 1 - absf(h - 6.2) / 1.2)
		c = c.lerp(Color(1, 0.78, 0.62), dusk * 0.4)
		if theme == "forest": c *= Color(0.92, 0.96, 0.95)
		c = c.lerp(c * Color(0.75, 0.8, 0.9), weather.rain)
	if fancy:
		if theme == "temple": c = Color(0.5, 0.54, 0.68)
		elif n > 0: c = Color.WHITE.lerp(Color(0.27, 0.34, 0.68), n)
		dark = n
		shad.self_modulate = Color(1, 1, 1, 0.42 * (1 - n * 0.75) if theme != "temple" else 0.3)
		for i in torches.size(): torches[i].energy = 1.45 + 0.15 * sin(wt * 11 + i * 2) + 0.12 * sin(wt * 23 + i)
		for a in ents.get_children():
			if a is Actor and a.spr and not a is Shot:
				if a.cast_ == null: a.cast_ = cast(a.spr, a.position)
				a.cast_.frame = a.spr.frame; a.cast_.position = a.position + Vector2(a.z * 0.5, -2); a.cast_.transform.x = Vector2(a.spr.scale.x, 0)
			if a is Prop and a.type == "shrine": for q in a.get_children(): if q is PointLight2D: q.energy = 0.2 + n * 0.22
		for q in shad.get_children(): if q.has_meta("o") and not is_instance_valid(q.get_meta("o")): q.queue_free()
	mod.color = c
	for l in night_lights: l.enabled = n > 0.15; l.energy = n * (1.1 if fancy else 0.95)

func _cam_target() -> Vector2:
	var b := Vector2(size) * 16
	var c := player.position + Vector2(-160, -100)
	c.x = clampf(c.x, 0, b.x - 320) if b.x > 320 else (b.x - 320) / 2
	c.y = clampf(c.y, 0, b.y - 180) if b.y > 180 else (b.y - 180) / 2
	return c

func _apply_cam() -> void:
	var o := Vector2(randf_range(-1, 1), randf_range(-1, 1)) * shake_ if shake_ > 0 and Game.set_.shake else Vector2.ZERO
	position = -(cam + o).round()

func shake(a: float) -> void: shake_ = maxf(shake_, a)

func _check_exit() -> void:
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
	if m.has("exits") and m.exits.has(dr):
		var x: Array = m.exits[dr]
		leave.emit(x[0], Vector2(x[1] * 16 + 8, clampf(tl.y, x[2] - 1, x[2] + 1) * 16 + 12), OPP[dr])
	elif m.get("doors", {}).has(dr):
		var d: Array = m.doors[dr]
		if d.size() > 2: leave.emit(d[0], Vector2(d[2] * 16 + 16, d[3] * 16 + 14), OPP[dr]); return
		leave.emit(d[0], {"n": Vector2(p.x, 158), "s": Vector2(p.x, 30), "w": Vector2(296, p.y), "e": Vector2(24, p.y)}[dr], OPP[dr])

# --- Interaktion ------------------------------------------------------------------
func target() -> Prop:
	var best: Prop = null
	var bd := 15.0
	for p in props:
		if not is_instance_valid(p) or not p.can_talk() or p.type == "crystal": continue
		var dd := (player.position + Vector2(0, -4) + player.face * 11).distance_to(Vector2(p.tile) * 16 + Vector2(8, 8))
		if dd < bd: bd = dd; best = p
	return best

func front_gate() -> String:
	var q := player.position + Vector2(0, -4) + player.face * 12
	return gate_at(Vector2i(floori(q.x / 16), floori(q.y / 16)))

func interact() -> void:
	var g := front_gate()
	if g != "": _try_gate(g); return
	var p := target()
	if p == null: return
	match p.type:
		"chest": _open_chest(p)
		"sign": Sfx.play("ok"); talk.emit("", [p.key], [])
		"shrine": Game.s.hp = Game.s.max_hp; Game.s.mp = float(Game.s.max_mp); talk.emit("", [], ["save"])
		"housedoor":
			if p.key == "house0": Game.s.clock = 8.0; talk.emit("", ["home_rest"], ["heal"])
			else: talk.emit("", ["house_locked"], [])
		"npc":
			var r := Game.rule_for(p.key)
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
		"switch": Sfx.play("no"); talk.emit("", ["locked_gate"], [])

func _open_chest(p: Prop) -> void:
	var it: String = p.args[0]
	if not Game.room_for(it, int(p.args[1])): Sfx.play("no"); talk.emit("", ["full"], []); return
	Game.give(it, int(p.args[1]))
	Game.set_flag("chest_" + p.key)
	p.on = true; p.spr.frame = 1
	Sfx.play("chest"); Sfx.jingle("j_item")
	player.hold_up(it)
	var n: String = " ×%d" % p.args[1] if p.args[1] > 1 else ""
	Game.toast.emit("%s: %s%s" % [Game.t("got"), Game.t("i_" + it), n])
	if it == "spin_scroll": Game.toast.emit(Game.t("learn_spin"))

func remove_npc(k: String) -> void:
	for p in props.duplicate():
		if p.type == "npc" and p.key == k: fx("poof", p.position + Vector2(0, -6)); solids.erase(p.tile); props.erase(p); p.queue_free()

# --- Kampf-Hilfen -------------------------------------------------------------------
func strike(r: Rect2, dmg: int, from: Vector2, kb: float, how: String, done: Array) -> void:
	for e in foes():
		if e in done or not r.intersects(e.hurt_rect()): continue
		var res: String = e.take(dmg, from, kb, how)
		if res == "": continue
		done.append(e)
		if res == "hit": freeze = 0.045 if how == "slash" else 0.08; shake(1.5 if how == "slash" else 3.0); Controls.rumble(0.3, 0.2, 0.08)
		else: player.knock = (from - e.position).normalized() * 110
	for p in props.duplicate():
		if p in done or not r.intersects(Rect2(Vector2(p.tile) * 16 + Vector2(2, 2), Vector2(12, 12))): continue
		if p.type == "grass" and not p.on:
			p.on = true; p.spr.frame = 1; Sfx.play("grass")
			for i in 5: var f := fx("leaf", p.position + Vector2(randf_range(-5, 5), -8)); f.vel = Vector2(randf_range(-40, 40), randf_range(-70, -20))
			var q := randf()
			if q < 0.1: drop("heart", p.position)
			elif q < 0.28: drop("coin", p.position)
		elif p.type == "crystal": done.append(p); hit_crystal(p)

func light_hit(r: Rect2) -> bool:
	for p in props:
		if p.type == "crystal" and r.grow(3).intersects(Rect2(p.position + Vector2(-7, -24), Vector2(14, 24))): hit_crystal(p); return true
	return false

func hit_crystal(p: Prop) -> void:
	if p.on or solved: return
	p.on = true; p.spr.frame_coords.x = 1
	Sfx.play("charge", 0)
	fx("spark", p.position + Vector2(0, -14))
	order.append(p.key)
	if order != ["moon", "sun", "star"].slice(0, order.size()):
		order.clear(); Sfx.play("no"); Game.toast.emit(Game.t("wrong"))
		for q in props: if q.type == "crystal": q.on = false; q.spr.frame_coords.x = 0
	elif order.size() == 3: solve()

func shoot(i: String, p: Vector2, v: Vector2, dmg: int, mine: bool) -> void:
	var s := Shot.new(i, p, v, dmg, mine); s.world = self; ents.add_child(s)

func clear_shots() -> void:
	for e in ents.get_children(): if (e is Shot and not e.mine) or (e is Fx and e.type == "thorn"): e.queue_free()

func fx(t: String, p: Vector2) -> Fx:
	var f := Fx.new(t, p); f.world = self
	(ents if t == "thorn" or f.pickup() or t == "bomb" else over).add_child(f)
	return f

func thorn(p: Vector2, delay := 0.62) -> void:
	var f := fx("thorn", p.clamp(Vector2(24, 80), Vector2(296, 158))); f.delay = delay

func drop(i: String, p: Vector2) -> void: fx(i, p)
func drop_bomb(p: Vector2) -> void: fx("bomb", p); Sfx.play("ui")

func ghost(p: Player) -> void:
	var f := Fx.new("ghost", p.position); f.world = self
	var s: Sprite2D = p.spr.duplicate(); s.material = null; s.modulate = Color(0.5, 0.7, 1)
	f.add_child(s); over.add_child(f)

func explode(p: Vector2) -> void:
	fx("boom", p + Vector2(0, -6)); Sfx.play("boom"); shake(6)
	for e in foes(): if e.hurt_rect().get_center().distance_to(p) < 30: e.take(4, p, 160, "bomb")
	if player.position.distance_to(p) < 24: player.take_hit(2, p, {"block": false})
	var opened := false
	for q in props.duplicate():
		if q.type == "crack" and (Vector2(q.tile) * 16 + Vector2(8, 8)).distance_to(p) < 34:
			Game.set_flag("crack_%s_%d_%d" % [id, q.tile.x, q.tile.y])
			solids.erase(q.tile); props.erase(q); fx("poof", q.position + Vector2(0, -8)); q.queue_free(); opened = true
	if opened: Sfx.jingle("j_secret")

func enemy_died(e) -> void:
	if e is Enemy and e.id != "mini":
		if randf() < float(e.d.get("chance", 0)): drop(e.d.drop, e.position)
		var q := randf()
		if q < 0.3: drop("heart", e.position)
		elif q < 0.85: for i in randi_range(1, 3): drop("coin", e.position)
	elif e is Enemy:
		Game.set_flag("mini_" + id); arena = false; boss = null
		update_gates(); Sfx.play("door"); Sfx.music(theme); Sfx.jingle("j_secret")
		for i in 3: drop("heart", e.position)
		_reveal("mini")
	else:
		arena = false; boss = null
		update_gates(); Sfx.jingle("j_victory")
		talk.emit("", ["boss_done"], ["give:seal_light:1", "give:heart_piece:1", "coins:50", "quest:main:2", "victory"])
	if foes().filter(func(x): return x != e).is_empty(): _reveal("clear")

func _reveal(cond: String) -> void:
	for p in props: if p.type == "chest" and p.hidden_ and p.args[2] == cond: p.appear(); Sfx.jingle("j_secret")

func player_died() -> void: Sfx.music(""); Sfx.jingle("j_over"); died.emit()

# --- Rätsel -----------------------------------------------------------------------------
func try_push(p: Player, v: Vector2, dt: float) -> void:
	var tl := Vector2i(floori((p.position.x + p.face.x * 9) / 16), floori((p.position.y - 4 + p.face.y * 8) / 16))
	var b = solids.get(tl)
	if b == null or b.type != "block" or v == Vector2.ZERO or v.normalized().dot(p.face) < 0.9 or b.slide != Vector2.ZERO or solved: push_t = 0; return
	push_t += dt
	if push_t < 0.28: return
	push_t = 0
	var n: Vector2i = tl + Vector2i(p.face)
	if blocked(n, 1): return
	for e in foes(): if e.hurt_rect().intersects(Rect2(Vector2(n) * 16, Vector2(16, 16))): return
	solids.erase(tl); solids[n] = b; b.tile = n; b.slide = p.face * 16
	Sfx.play("push")

func _plates() -> void:
	var c := 0
	var n := 0
	for p in props:
		if p.type != "plate": continue
		n += 1
		var o = solids.get(p.tile)
		var down: bool = o != null and o.type == "block" and o.slide == Vector2.ZERO
		if down != p.on: p.on = down; p.spr.frame = int(down); Sfx.play("ok")
		c += int(down)
	if n > 0 and c == n and not solved: solve()

func solve() -> void:
	solved = true
	Game.set_flag("solved_" + id)
	Sfx.jingle("j_secret")
	_apply_solved(false)

func _apply_solved(quiet: bool) -> void:
	for dr in gates:
		if gates[dr].kind == "switch" and not Game.flag(gate_flag(dr)): open_gate(dr)
	if quiet: # Zustand wiederherstellen
		var pl := props.filter(func(p): return p.type == "plate")
		var bl := props.filter(func(p): return p.type == "block")
		for i in pl.size():
			solids.erase(bl[i].tile); bl[i].tile = pl[i].tile; bl[i].position = Vector2(pl[i].tile) * 16 + Vector2(8, 16); solids[pl[i].tile] = bl[i]
			pl[i].on = true; pl[i].spr.frame = 1
		for p in props:
			if p.type == "crystal": p.on = true; p.spr.frame_coords.x = 1
			if p.type == "chest" and p.hidden_ and p.args[2] in ["switch", "order"]: p.hidden_ = false; p.visible = true; p.solid = true
	_reveal("switch"); _reveal("order")
	for p in props: if p.type == "chest" and not p.hidden_: solids[p.tile] = p
