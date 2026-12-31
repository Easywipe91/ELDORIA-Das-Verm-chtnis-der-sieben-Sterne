class_name Begegnung extends Node2D
## Zufällige Begegnungen unterwegs: Überfall, verlorenes Kind, Sternschnuppe, Goldschleim, Duell.
## Entsteht beim Betreten einer Wildniskarte, lebt nur auf dieser Karte und stört keine Geschichte.
static var an := true
const ARTEN := ["ueberfall", "kind", "stern", "gold", "duell"]
const PAUSE := 210.0           # Spielsekunden zwischen zwei Begegnungen
const NIE := ["schatten", "obsidian", "spiegel", "stillstand", "schilfufer", "sternwarte", "adlerpass"]
const RAEUBER := {"forest": ["wolf", "archer", "wolf"], "muehlbach": ["wolf", "igel", "wolf"], "moorgrund": ["kroete", "wolf", "kroete"], "nebelpfad": ["wolf", "irrlicht", "wolf"], "snow": ["snowwolf", "kobold", "snowwolf"], "aqualis": ["raider", "raider", "crab"], "alt_aqualis": ["raider", "naga", "raider"],
	"ash": ["keiler", "firemage", "keiler"], "desert": ["bandit", "bandit", "bandit"], "sky": ["skyguard", "harpy", "windmage"], "mystic": ["shadowwolf", "wraith", "shadowwolf"], "silberhafen": ["pirate", "pirate", "pirate"], "klippen": ["pirate", "gull", "pirate"]}
var world: World
var art := ""
var t := 0.0
var teil := 0                  # Fortschritt innerhalb der Begegnung
var ort := Vector2.ZERO        # wohin der Pfeil am Bildrand zeigt
var wer: Prop
var kind_: Companion
var gegner := []
var leben := 0
var krater: Node2D

static func darf(w: World) -> bool:
	if not an or w.indoor or w.arena or w.replay != "" or w.id in NIE or not w.m.has("ent") or not Game.flag("pro_done") or Game.s.guest != "" or Game.quest("main") in ["0", "1", "none"]: return false
	if w.m.ent.filter(func(e): return e[0] == "enemy").size() < 3: return false
	if float(Game.s.time) - float(Game.s.get("weg", {}).get("t", -9999.0)) < PAUSE: return false
	for k in w.story.list:      # hier wartet gerade ein Stück Geschichte
		if not Game.flag("sc_" + k) and Game.all_true(Game.scenes[k].get("if", [])): return false
	for q in ["herd", "chase", "sneak"]: if w.m.has(q) and Game.all_true(w.m[q].get("if", [])) and not Game.flag(w.m[q].get("flag", "")): return false
	return true

static func wuerfeln(w: World) -> Begegnung:
	if not darf(w) or randf() > 0.3: return null
	var da := ARTEN.filter(func(a): return a != Game.s.get("weg", {}).get("last", "") and (a != "stern" or Game.s.clock < 5.0 or Game.s.clock > 19.0))
	return neu(w, da.pick_random())

static func neu(w: World, a: String) -> Begegnung:
	var b := Begegnung.new(); b.world = w; b.art = a; b.z_index = 20; b.material = CanvasItemMaterial.new(); b.material.light_mode = CanvasItemMaterial.LIGHT_MODE_UNSHADED; w.over.add_child(b)
	if not b._aufbau(): b.queue_free(); return null
	Game.s["weg"] = {"t": float(Game.s.time), "last": a}
	return b

## Freies Feld, das von `von` aus in a bis b Schritten zu Fuß erreichbar ist, mit etwas Platz drumherum
func platz(von: Vector2i, a: int, b: int) -> Vector2i:
	var g := {von: 0}; var offen: Array[Vector2i] = [von]; var gut: Array[Vector2i] = []
	while not offen.is_empty():
		var c: Vector2i = offen.pop_front(); var n: int = g[c]
		if n >= a and c.x > 3 and c.y > 3 and c.x < world.size.x - 4 and c.y < world.size.y - 4 and _luftig(c): gut.append(c)
		if n >= b: continue
		for d in [Vector2i.UP, Vector2i.DOWN, Vector2i.LEFT, Vector2i.RIGHT]:
			var q: Vector2i = c + d
			if not g.has(q) and Rect2i(Vector2i.ZERO, world.size).has_point(q) and not world.blocked(q, 1): g[q] = n + 1; offen.append(q)
	return gut.pick_random() if not gut.is_empty() else Vector2i(-1, -1)
func _luftig(c: Vector2i) -> bool:
	for y in range(-1, 2): for x in range(-1, 2): if world.blocked(c + Vector2i(x, y), 1) or world.solids.has(c + Vector2i(x, y)): return false
	return not world.props.any(func(q): return q.type in ["npc", "clue", "chest", "sign", "raft", "portal", "barrier", "pick"] and Vector2(q.tile - c).length() < 3)
static func mitte(c: Vector2i) -> Vector2: return Vector2(c) * 16 + Vector2(8, 14)
func _hier() -> Vector2i: return Vector2i(((world.player.position - Vector2(0, 3)) / 16).floor())
func _npc(k: String, c: Vector2i) -> Prop: var q := Prop.new("npc", c, k); world.add_prop(q); return q
func _raeuber() -> Array: return RAEUBER.get(world.id, RAEUBER.get(world.theme, RAEUBER.forest))

func _aufbau() -> bool:
	var c := platz(_hier(), 7, 13) if art != "stern" else platz(_hier(), 10, 20)
	if c.x < 0: return false
	ort = mitte(c)
	match art:
		"ueberfall":
			wer = _npc("weg_jaro", c); var i := 0
			var r: Array = _raeuber().duplicate()
			if int(Game.s.diff) == 0: r.pop_back()
			for k in r:
				var e: Enemy = world.spawn(k, world.near_free(ort + Vector2.from_angle(i * TAU / r.size() + 0.5) * 30)); e.d = e.d.duplicate(); e.d.sight = 74; e.home = e.position; e.set_meta("weg", 1); gegner.append(e); i += 1
		"kind":
			var z := platz(c, 16, 25)
			if z.x < 0: return false
			wer = _npc("weg_pim", c); _npc("weg_wilma", z)
		"stern": pass
		"gold":
			var e: Enemy = world.spawn("goldslime", ort); e.set_meta("weg", 1); gegner = [e]
		"duell": wer = _npc("weg_kira", c)
	return true

func fertig(lohn := 0) -> void:
	teil = 99; ort = Vector2.ZERO; queue_redraw()
	if lohn > 0:
		Sfx.jingle("j_secret"); Game.stat("weg")
		Game.act("coins:%d" % lohn); Game.toast.emit("+%d %s" % [lohn, Game.t("i_coin")])
	if not world.arena: Game.save_game()
func lohn(n: int) -> int: return int(n * (1 + 0.12 * int(clampf(Game.gear("luck"), 0, 1) * 4)))

func rede(p: Prop) -> void:
	Sfx.play("ok")
	match p.key:
		"weg_jaro":
			if teil == 1: teil = 2; world.talk.emit(p.key, ["weg_jaro2", "weg_jaro3"], ["weg:lohn"])
			else: world.talk.emit(p.key, ["weg_jaro1" if teil == 0 else "weg_jaro4"], [])
		"weg_pim": world.talk.emit(p.key, ["weg_pim1", "weg_pim_" + _richtung(world.props.filter(func(q): return q.key == "weg_wilma")[0].position - p.position)], ["weg:folgen"])
		"weg_wilma": world.talk.emit(p.key, ["weg_wilma1" if teil < 2 else "weg_wilma3"], [])
		"weg_kira":
			if teil >= 2: world.talk.emit(p.key, ["weg_kira5" if teil == 99 and leben > 0 else "weg_kira6"], [])
			elif int(Game.s.hp) < int(Game.s.max_hp) / 2: world.talk.emit(p.key, ["weg_kira2"], [])
			else: world.talk.emit(p.key, ["weg_kira1"], ["weg:duell"])
func _richtung(v: Vector2) -> String: return ("o" if v.x > 0 else "w") if absf(v.x) > absf(v.y) else ("s" if v.y > 0 else "n")

func nach(was: String) -> void:
	match was:
		"lohn": fertig(lohn([30, 45, 60, 80][_stufe()])); world.drop("potion_l" if _stufe() > 1 else "potion_s", world.player.position); ort = Vector2.ZERO
		"folgen":
			world.solids.erase(wer.tile); world.props.erase(wer); kind_ = Companion.new("weg_pim"); kind_.world = world; kind_.abstand = 36.0; kind_.position = wer.position; world.ents.add_child(kind_); wer.weg_sofort(); wer = null
			teil = 1; ort = world.props.filter(func(q): return q.key == "weg_wilma")[0].position
		"heim": fertig(lohn([25, 40, 55, 70][_stufe()])); world.fx("liebe", kind_.position + Vector2(0, -15)); world.drop("heart", world.player.position); world.drop("heart", world.player.position)
		"duell":
			var p := wer.position; world.solids.erase(wer.tile); world.props.erase(wer); wer.weg_sofort(); wer = null; teil = 1; leben = int(Game.s.hp); Sfx.play("save", 0); Sfx.music("minikampf"); Game.toast.emit(Game.t("weg_los"))
			var e: Enemy = world.spawn("duellant", p); e.hp = int(int(Game.weapons[Game.s.weapon].damage) * 11 * [0.7, 1.0, 1.25][int(Game.s.diff)]); e.max_hp = e.hp; e.inv = 0.8; e.set_meta("weg", 1); gegner = [e]
func _stufe() -> int: return clampi(Game.enemies.keys().filter(func(k): return Game.enemies[k].ai == "boss" and Game.flag("boss_" + k)).size() / 2, 0, 3)

## Kira gibt auf oder bricht ab: sie steht danach wieder als Person da
func _duell_ende(sieg: bool, p: Vector2) -> void:
	world.clear_shots(); Sfx.music(world.musik()); world.player.set_state(Player.S.MOVE); world.player.knock = Vector2.ZERO
	var c := Vector2i(((p - Vector2(0, 3)) / 16).floor())
	if world.blocked(c, 1) or c == _hier(): c = Vector2i((world.near_free(world.player.position + Vector2(24, 0)) / 16).floor())
	wer = _npc("weg_kira", c); Game.heal(leben); leben = 1 if sieg else 0; teil = 2
	if sieg: world.talk.emit("weg_kira", ["weg_kira3"], []); Game.stat("duell"); fertig(lohn([35, 50, 70, 90][_stufe()]))
	else: world.talk.emit("weg_kira", ["weg_kira4"], []); fertig()

## Ein Gegner dieser Begegnung ist besiegt. true: keine übliche Beute.
func besiegt(e: Enemy) -> bool:
	gegner.erase(e)
	if art == "duell": ort = e.position; return true
	if art == "gold":
		for i in 14: world.drop("coin", e.position)
		world.drop("heart", e.position); fertig(); Sfx.jingle("j_secret"); Game.stat("weg"); return true
	return false

func tick(dt: float) -> void:
	t += dt; queue_redraw()
	if teil == 99: return
	var p := world.player
	match art:
		"ueberfall":
			if teil == 0:
				if t > 1.2 and t - dt <= 1.2: Game.toast.emit(Game.t("weg_hilfe")); Sfx.play("growl")
				for e in gegner:
					if e.position.distance_to(p.position) < 74 or e.hp < e.max_hp and e.max_hp > 1: for f in gegner: f.d.sight = 300
				if gegner.is_empty(): teil = 1; Sfx.jingle("j_victory"); ort = wer.position; Game.toast.emit(Game.t("weg_dank"))
		"kind":
			if teil == 0:
				if t > 1.2 and t - dt <= 1.2: Game.toast.emit(Game.t("weg_ruft"))
			elif teil == 1 and is_instance_valid(kind_) and ort.distance_to(p.position) < 34 and p.state == Player.S.MOVE:
				teil = 2; kind_.steht = true; world.fx("liebe", ort + Vector2(0, -18)); world.talk.emit("weg_wilma", ["weg_wilma2", "weg_pim2"], ["weg:heim"])
		"stern":
			if teil == 0 and t > 1.4: teil = 1; t = 0; Sfx.play("charge", 0); Game.toast.emit(Game.t("weg_stern"))
			elif teil == 1 and t > 1.0: _einschlag()
			elif teil == 2:
				if ort.distance_to(p.position) < 15:
					var rest := clampf(1 - t / 24.0, 0, 1); Game.s.mp = float(Game.s.max_mp); Sfx.jingle("j_item"); world.fx("licht", ort); world.fx("ring", ort)
					world.drop(["star_ore", "magic_crystal", "steel"].pick_random(), ort); krater.queue_redraw(); fertig(int(lohn([30, 45, 60, 80][_stufe()]) * (0.35 + 0.65 * rest)))
				elif t > 24: world.fx("poof", ort); Game.toast.emit(Game.t("weg_aus")); fertig()
		"gold":
			var e = gegner[0] if not gegner.is_empty() and is_instance_valid(gegner[0]) else null
			if e == null: return
			ort = e.position
			if teil == 0:
				if e.position.distance_to(p.position) < 96: teil = 1; t = 0; Game.toast.emit(Game.t("weg_gold")); Sfx.play("coin")
			elif t > 18: world.fx("poof", e.position + Vector2(0, -6)); gegner.clear(); e.alive = false; e.queue_free(); Game.toast.emit(Game.t("weg_fort")); fertig()
		"duell":
			if teil == 1 and gegner.is_empty(): _duell_ende(true, ort)
			elif teil == 1 and not gegner.is_empty() and p.state != Player.S.DEAD:
				if int(Game.s.hp) <= [1, 2, 3][int(Game.s.diff)] or gegner[0].position.distance_to(p.position) > 260: var e: Enemy = gegner[0]; var q := e.position; gegner.clear(); e.alive = false; e.queue_free(); _duell_ende(false, q)

func _einschlag() -> void:
	teil = 2; t = 0; world.einschlag("lorb", ort, 1.8); world.fx("ring", ort); world.shake(6); Sfx.play("boom")
	krater = Node2D.new(); krater.position = ort; krater.z_index = -1; world.floor_.add_child(krater); krater.draw.connect(_krater); krater.queue_redraw()
	var l := world.light(ort, Color(0.8, 0.9, 1), 1.2, krater); l.name = "l"
	for i in 2: var e := world.spawn(_raeuber()[i], world.near_free(ort + Vector2(-30 + 60 * i, 8))); e.inv = 0.4; world.fx("poof", e.position + Vector2(0, -8))

func _krater() -> void:
	krater.draw_set_transform(Vector2.ZERO, 0, Vector2(1, 0.55))
	for k in [[17, Color(0.22, 0.14, 0.1, 0.55)], [14, Color(0.13, 0.08, 0.08, 0.8)], [10, Color(0.06, 0.04, 0.09, 0.9)]]: krater.draw_circle(Vector2.ZERO, k[0], k[1])
	for i in 9: var v := Vector2.from_angle(i * 0.7 + 0.2); krater.draw_line(v * 15, v * (20 + i % 3 * 4), Color(0.15, 0.09, 0.08, 0.6), 2)
	krater.draw_set_transform(Vector2.ZERO)
	if teil == 99 and krater.has_node("l"): krater.get_node("l").queue_free()

static func stern(n: CanvasItem, p: Vector2, r: float, dreh: float, c: Color) -> void:
	var q := PackedVector2Array(); for i in 10: q.append(p + Vector2.from_angle(dreh - PI / 2 + i * TAU / 10) * (r if i % 2 == 0 else r * 0.45))
	n.draw_colored_polygon(q, c)

func _draw() -> void:
	if art == "stern" and teil == 1:      # zieht über den Himmel und schlägt ein
		var a := ort + Vector2(150, -210) * (1 - t); var v := Vector2(150, -210).normalized()
		for i in 9: draw_line(a + v * i * 7, a + v * (i * 7 + 8), Color(0.75 - i * 0.03, 0.88, 1, 0.9 - i * 0.095), 6.0 - i * 0.6)
		stern(self, a, 7, t * 9, Color(1, 1, 0.9)); stern(self, a, 4, t * 9, Color(1, 0.92, 0.55))
	if art == "stern" and teil == 2:
		var rest := clampf(1 - t / 24.0, 0, 1); var h := ort + Vector2(0, -7 + sin(t * 3) * 1.5)
		draw_circle(h, 10 * rest + 3, Color(0.7, 0.9, 1, 0.14)); stern(self, h, 7.4, sin(t * 1.6) * 0.3, Color(0.55, 0.75, 1)); stern(self, h, 5.6, sin(t * 1.6) * 0.3, Color(1, 0.97, 0.75).lerp(Color(0.6, 0.65, 0.8), 1 - rest))
		if rest < 0.3 and fmod(t, 0.4) < 0.2: return
	if ort == Vector2.ZERO or teil == 99 or art == "duell" and teil > 0 or t < 1.2 and teil == 0 or art == "ueberfall" and teil > 1: return
	# Wegweiser am Bildrand, solange das Ziel nicht zu sehen ist
	var r := Rect2(world.cam, Game.view).grow(-14); r.size.y -= 4; r.position.y += 22; r.size.y -= 22
	if art == "gold" and teil == 0 or art == "duell" or Rect2(world.cam, Game.view).grow(-4).has_point(ort): return
	var m_ := r.get_center(); var d := ort - m_; var f := minf(r.size.x / 2 / maxf(absf(d.x), 0.01), r.size.y / 2 / maxf(absf(d.y), 0.01)); var q := m_ + d * f; var n := d.normalized(); var s := n.orthogonal(); var w := sin(world.age * 6) * 1.5
	draw_colored_polygon(PackedVector2Array([q + n * (9 + w), q - n * (3 - w) + s * 8, q + n * w, q - n * (3 - w) - s * 8]), Color(0.05, 0.03, 0.12, 0.85)); draw_colored_polygon(PackedVector2Array([q + n * (6.5 + w), q - n * (1 - w) + s * 5, q + n * (1.6 + w), q - n * (1 - w) - s * 5]), Color(1, 0.88, 0.42))
