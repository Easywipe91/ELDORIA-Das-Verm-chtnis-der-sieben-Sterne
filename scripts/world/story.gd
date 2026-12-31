class_name Story extends Node2D
## Ereignisse einer Karte: Szenen und Zwischenrufe auslösen, Herde, Floß, Flucht, Schleichen, Verteidigung.
var world: World
var list := []
var cd := 0.4
var ride := {}                # Floßfahrt: {i, pts, node}
var front := -1.0             # Flucht: Strecke, die die Wand schon zurückgelegt hat (Pixel), -1 = aus
var wall: Node2D
var fight := {}               # Verteidigung: {id, n}
var alarm := 0.0
var song := []
var t := 0.0

func setup(w: World) -> void:
	world = w
	for k in Game.scenes: if Game.scenes[k].get("map", "") == w.id: list.append(k)
	if w.m.has("chase"):
		wall = Node2D.new(); wall.z_index = 12; wall.draw.connect(_draw_wall); w.over.add_child(wall)

## Beginnt hier eine Szene im Dunkeln, läuft sie sofort an, damit man die Karte nicht vorher aufblitzen sieht.
func dark_start() -> void:
	if world.arena: return
	for k in list:
		var s: Dictionary = Game.scenes[k]
		if s.has("cmd") and s.cmd[0][0] == "fade" and s.cmd[0][1] == 1 and not Game.flag("sc_" + k) and (not s.has("area") or inside(s.area, world.player.position)) and Game.all_true(s.get("if", [])):
			world.play_scene(k); world.cine.black = 1.0; world.cine.black_to = 1.0; return

var satz := {}                # Sprung vom Floß ans Ufer
func _satz(dt: float) -> void:
	satz.t += dt / 0.3; var u := minf(1, satz.t); var p := world.player
	p.position = satz.a.lerp(satz.b, u); p.z = sin(u * PI) * 9; p.vel = Vector2.ZERO
	if u >= 1: p.z = 0; satz = {}

func busy() -> bool: return not satz.is_empty() or not ride.is_empty() or front >= 0 or not fight.is_empty()

func inside(a: Array, p: Vector2) -> bool: return Rect2(a[0] * 16, a[1] * 16, a[2] * 16, a[3] * 16).has_point(p + Vector2(0, -3))

func tick(dt: float) -> void:
	t += dt; cd -= dt
	var p := world.player
	if cd <= 0 and p.state in [Player.S.MOVE, Player.S.BLOCK] and not world.arena:
		cd = 0.15
		for k in list:
			var s: Dictionary = Game.scenes[k]
			if not Game.flag("sc_" + k) and (not s.has("area") or inside(s.area, p.position)) and Game.all_true(s.get("if", [])):
				if s.has("bark"): Game.set_flag("sc_" + k); world.bark.emit(s.bark[0], s.bark[1])
				elif not busy(): world.play_scene(k); return
	if not Game.flag("pro_done") and world.id == "hainfurt" and Game.flag("v_uebung") and not Game.flag("v_stroh"): _straw()
	if world.m.has("herd"): _herd()
	if fight.is_empty() and world.m.has("defend"):      # unterbrochener Kampf (Tod, Verlassen der Karte) beginnt von vorn
		for k in world.m.defend: if not Game.flag("def_" + k) and Game.all_true(world.m.defend[k]["if"]): start_fight(k); break
	if not satz.is_empty(): _satz(dt)
	elif not ride.is_empty(): _ride(dt)
	if world.m.has("chase"): _chase(dt)
	if not fight.is_empty(): _fight()

# --- Ruriks Strohmänner im Vorspiel
var straw := false
func _straw() -> void:
	var a := world.foes().filter(func(e): return e.has_meta("stroh"))
	if a.is_empty() and not straw:
		for e in world.m.ent: if e[0] == "stroh": world._spawn_ent(e)
	elif a.is_empty(): Game.set_flag("v_stroh"); Sfx.jingle("j_secret"); world.refresh()
	straw = true

# --- Herde: Tiere laufen vor Kael weg, ins Gatter damit
func _herd() -> void:
	var h: Dictionary = world.m.herd
	if not Game.all_true(h["if"]): return
	var c := world.ents.get_children().filter(func(e): return e is Critter and e.id in ["sheep", "goat"])
	var n := 0
	for e in c:
		if not e.safe and inside(h.pen, e.position): e.safe = true; Sfx.play("save", 0); world.fx("ring", e.position); Game.toast.emit("%d/%d" % [c.filter(func(q): return q.safe).size(), c.size()])
		n += int(e.safe)
	if n == c.size() and n > 0 and not Game.flag(h.flag): world.talk.emit("", h.get("say", []), ["flag:" + h.flag] + h.get("acts", [])); Sfx.jingle("j_secret")

# --- Floß: fährt eine Strecke ab, Kael kann sich darauf bewegen und kämpfen
func start_ride(q: Prop) -> void:
	var pts := []
	for a in q.args[0]: pts.append(Cine.at(a[0], a[1]))
	if q.position.distance_to(pts[0]) > q.position.distance_to(pts[-1]): pts.reverse()
	ride = {"i": 1, "pts": pts, "node": q, "spawn": q.args[1] if q.args.size() > 1 and not Game.flag("raft_" + q.key) else {}}
	world.solids.erase(q.tile)
	satz = {"a": world.player.position, "b": q.position + Vector2(0, -2), "t": 0.0}; world.player.vel = Vector2.ZERO; Sfx.play("splash")
func raft_rect() -> Rect2: return Rect2(ride.node.position - Vector2(16, 18), Vector2(32, 22))
func _ride(dt: float) -> void:
	var q: Prop = ride.node
	var was := q.position
	var foes := world.foes().filter(func(e): return e.has_meta("raft"))
	if foes.is_empty(): q.position = q.position.move_toward(ride.pts[ride.i], 44 * dt)      # hält an, solange Angreifer da sind
	var p := world.player
	p.position += q.position - was
	var r := raft_rect().grow(-3)
	p.position = p.position.clamp(r.position + Vector2(0, 5), r.end)
	if q.sh: q.sh.position = q.position
	if fmod(t, 0.35) < dt: world.fx("drop", q.position + Vector2(randf_range(-14, 14), 2))
	if q.position.distance_to(ride.pts[ride.i]) < 0.5:
		for e in ride.spawn.get(str(ride.i), []):
			var f := world.spawn(e, q.position + Vector2.from_angle(randf() * TAU) * 52); f.set_meta("raft", 1); f.kind = 2
		ride.i += 1
		if ride.i >= ride.pts.size():
			Game.set_flag("raft_" + q.key)
			q.tile = Vector2i(((q.position + Vector2(0, -4)) / 16).floor()); world.solids[q.tile] = q
			ride = {}
			satz = {"a": p.position, "b": world.near_shore(q.position), "t": 0.0}; Sfx.play("splash")

# --- Flucht vor Lava, Lawine oder Schatten
func _chase(dt: float) -> void:
	var c: Dictionary = world.m.chase
	var d := Vector2(c.dir[0], c.dir[1])
	var p := world.player
	if front < 0:
		if Game.flag(c.flag) or not Game.all_true(c["if"]) or not inside(c.zone, p.position): return
		front = 0; Sfx.play("roar"); world.shake(7); Sfx.music("flucht")
		Game.toast.emit(Game.t("run"))
		return
	front += c.speed * 16 * dt
	var pos: float = (p.position - Vector2(c.from[0], c.from[1]) * 16).dot(d)
	if pos - front > 150: front = pos - 150      # bleibt spannend, ohne Kael abzuhängen
	if fmod(t, 0.5) < dt: world.shake(2)
	if fmod(t, 0.9) < dt: Sfx.play("boom", 0.3)
	wall.queue_redraw()
	if inside(c.goal, p.position):
		front = -1; wall.queue_redraw(); Game.set_flag(c.flag); Sfx.jingle("j_secret"); Sfx.music(world.musik()); world.talk.emit("", [], c.get("acts", [])); return
	if pos < front + 5 and p.state != Player.S.DEAD:
		front = -1; p.inv = 0
		p.take_hit(2, p.position - d * 9, {"block": false})
		if Game.s.hp > 0: Game.toast.emit(Game.t("again")); world.leave.emit(world.id, Cine.at(c.back[0], c.back[1]), d)

func _draw_wall() -> void:
	if front < 0: return
	var c: Dictionary = world.m.chase
	var d := Vector2(c.dir[0], c.dir[1]); var n := d.orthogonal()
	var o := Vector2(c.from[0], c.from[1]) * 16 + d * front
	var cols: Array = {"lava": ["ffd050", "f87820", "a82010"], "snow": ["ffffff", "d8ecfc", "90b4d8"], "shadow": ["9050c8", "3c1860", "0c0618"]}[c.look]
	var len_ := maxf(world.size.x, world.size.y) * 16.0
	for l in 3:
		for k in int(len_ / 13) * 2:
			var q := (k - len_ / 13) * 13.0
			var wob := sin(t * (5 - l) + k * 1.7 + l) * 5 + sin(k * 2.3) * 4
			wall.draw_circle(o + n * q - d * (l * 9 + 4 - wob), 11, Color(cols[l]))
	var a := o - d * 22 - n * len_; var b := o - d * 22 + n * len_
	wall.draw_polygon([a, b, b - d * 900, a - d * 900], [Color(cols[2]), Color(cols[2]), Color(cols[2]).darkened(0.5), Color(cols[2]).darkened(0.5)])

# --- Verteidigung: Wellen, bis alle besiegt sind
func start_fight(id: String) -> void: fight = {"id": id, "n": 0}; Sfx.music(world.m.defend[id].get("music", "boss")); Sfx.play("roar")
func _fight() -> void:
	if world.foes().any(func(e): return e.has_meta("def")): return
	var f: Dictionary = world.m.defend[fight.id]
	if fight.n >= f.waves.size():
		Game.set_flag("def_" + str(fight.id)); fight = {}; Sfx.jingle("j_victory"); Sfx.music(world.musik()); world.talk.emit("", f.get("say", []), f.acts); return
	var i := 0
	var welle: Array = f.waves[fight.n].duplicate()      # leicht einer weniger, schwer einer mehr
	if welle.size() > 1 and int(Game.s.diff) == 0: welle.pop_back()
	elif welle.size() > 1 and int(Game.s.diff) == 2: welle.append(welle[0])
	for w in welle:
		var a: Array = f.pts[(i + fight.n) % f.pts.size()]
		var e := world.spawn(w, world.near_free(Cine.at(a[0], a[1]))); e.set_meta("def", 1); e.d = e.d.duplicate(); e.d.sight = 400; world.fx("poof", e.position); i += 1
	fight.n += 1
	Game.toast.emit("%s %d/%d" % [Game.t("wave"), fight.n, f.waves.size()])

# --- Schleichen
func caught() -> void:
	if alarm > 0: return
	alarm = 1.0
	Sfx.play("no"); world.shake(3)
	var b: Array = world.m.sneak.back
	world.talk.emit("", [world.m.sneak.say], ["goto:%s:%d:%d" % [world.id, b[0], b[1]]])

# --- Klangfolge: Steine, Glocken oder Bilder in der richtigen Reihenfolge
func note(q: Prop) -> bool:
	var s: Dictionary = world.m.song
	if Game.flag(s.flag): return false
	var n: int = s.keys.find(q.key)
	Sfx.tone([0, 4, 7, 12, 16][n]); world.fx("ring", q.position + Vector2(0, -8)); q.pulse = 1.0
	song.append(q.key)
	if song != s.order.slice(0, song.size()):
		song.clear(); Sfx.play("no"); Game.toast.emit(Game.t("song_wrong"))
	elif song.size() == s.order.size(): song.clear(); Sfx.jingle("j_secret"); world.talk.emit("", s.get("say", []), ["flag:" + s.flag] + s.get("acts", []))
	return true
