class_name Shot extends Actor
## Projektile: arrow, light, orb, seed.
const FR := {"arrow": 0, "light": 1, "orb": 2, "seed": 3, "fire": 4, "frost": 5, "time": 6, "water": 7, "ember": 8, "sand": 9, "bolt": 10, "gust": 11, "shadow": 12, "soul": 13, "knife": 14, "farrow": 15, "iarrow": 16, "sarrow": 17, "lorb": 18, "earth": 13, "snow": 19}
const HOW := {"farrow": "fire", "iarrow": "frost", "sarrow": "light", "lorb": "light"}   # wirkt wie
var done := []
const MAGIC := ["orb", "time"]
var id := ""
var v := Vector2.ZERO
var dmg := 1
var mine := false
var life := 2.6
var schein: PointLight2D
## Bewegte Zauber: Zeile im Blatt zauber.png, Lichtfarbe, dreht sich nicht mit der Flugrichtung
const ZAUBER := {"fire": [0, "ff9030"], "frost": [1, "60b8ff"], "orb": [2, "b070ff", 1], "time": [3, "70d8ff", 1], "water": [4, "50a0ff"], "ember": [5, "ff8030"], "bolt": [6, "80a8ff"], "gust": [7, "a0ffe0"],
	"shadow": [8, "e050c0"], "soul": [9, "a0a8ff"], "sand": [10, "ffc070", 1], "lorb": [11, "ffd860", 1]}
## Farben der Funkenspur und Einschlag je Geschoss
const SPUR := {"fire": ["ffe068", "f06014", "fire"], "farrow": ["ffe068", "f06014", "fire"], "ember": ["ffe880", "f86818", "ember"], "frost": ["ffffff", "60b0f0", "frost"], "iarrow": ["ffffff", "60b0f0", "frost"], "light": ["ffffff", "68b8f8", "lorb"],
	"sarrow": ["fffff0", "ffc030", "lorb"], "lorb": ["fffff0", "ffc030", "lorb"], "orb": ["f0d0ff", "9050e0", "orb"], "time": ["e0fcff", "50b0d8", "time"], "water": ["d0f0ff", "3c98e0", "water"], "bolt": ["ffffff", "78b0ff", "bolt"],
	"gust": ["f4fffa", "90e0c8", "gust"], "shadow": ["ff90d0", "782890", "shadow"], "soul": ["f4f4ff", "a0a4e8", "soul"], "sand": ["fce8b8", "d0a058", "sand"], "snow": ["ffffff", "b0ccec", "frost"]}
var spur := []                # Funken: [Ort, Tempo, Alter, Größe]
var spur_t := 0.0
var alter := 0.0
## Startet sichtbar auf Handhöhe und sinkt auf die Flughöhe; die Trefferfläche bleibt gleich
func hoehe() -> float: return z + (5.0 * maxf(0, 1 - alter / 0.3) if mine else 0.0)

func _init(i: String, p: Vector2, vel: Vector2, dm: int, own: bool) -> void:
	id = i; v = vel; dmg = dm; mine = own
	kind = 3; hw = 2; bh = 4; shadow = 0
	position = p + Vector2(0, 7)
	z = 7
	var pf: int = {"light": 0, "sarrow": 1, "frost": 2}.get(i, -1)      # eigene, bewegte Bilder mit Lichtschein
	if i in ZAUBER: pf = -1; make_sprite("zauber", 6, 12)
	elif pf >= 0: make_sprite("lichtpfeil", 4, 3)
	else: make_sprite("proj", 20)
	spr.centered = true
	spr.offset = Vector2.ZERO
	if i in ZAUBER:      # mehrzeilig: ein "if" am Zeilenende würde das folgende elif an sich binden
		spr.frame_coords = Vector2i(randi() % 6, ZAUBER[i][0])
		if ZAUBER[i].size() < 3: spr.rotation = vel.angle()
	elif pf >= 0: spr.frame_coords = Vector2i(0, pf)
	else: spr.frame = FR[i]
	if i == "time": hw = 4
	if i == "earth": spr.visible = false; life = 0.75
	if i in ["arrow", "light", "frost", "knife", "farrow", "iarrow", "sarrow"]: spr.rotation = vel.angle()

## Zeitkugeln lassen sich mit dem Schwert zurückschlagen.
func reflect() -> bool:
	if id != "time" or mine: return false
	mine = true
	life = 2.6
	var b = world.boss
	v = ((b.eye() + Vector2(0, 7) - position) if b else -v).normalized() * 190
	Sfx.play("block"); Game.stat("reflect")
	world.fx("spark", position - Vector2(0, z))
	return true

func rect() -> Rect2: return Rect2(position.x - 3, position.y - z - 3, 6, 6)

func tick(dt: float) -> void:
	life -= dt; alter += dt
	if spr.visible: _spur(dt)
	if id in ZAUBER:
		spr.frame_coords.x = int(life * 15) % 6 if id != "bolt" else int(life * 24) % 6
		if ZAUBER[id].size() < 3: spr.rotation = v.angle()
		if schein == null and id != "earth": schein = world.light(position + Vector2(0, -z), Color(ZAUBER[id][1]), 0.6, self)
	if spr.vframes == 3:
		spr.frame_coords.x = int(life * 16) % 4
		if schein == null: schein = world.light(position + Vector2(0, -z), Color(1, 0.85, 0.45) if id == "sarrow" else Color(0.45, 0.8, 1), 0.55, self)
	if id == "seed": spr.rotation += dt * 6
	if id == "shadow" and mine:      # sucht den nächsten Gegner
		var best = null
		for e in world.foes(): if best == null or e.position.distance_to(position) < best.position.distance_to(position): best = e
		if best: v = v.move_toward((best.hurt_rect().get_center() + Vector2(0, 7) - position).normalized() * v.length(), 1000 * dt).normalized() * v.length()
	if id == "earth":      # Riss läuft über den Boden
		var k := int((life + dt) / 0.1)
		position += v * dt
		if int(life / 0.1) != k: world.rift(position, dmg)
		var tl := Vector2i((position / 16).floor())
		if life <= 0 or world.blocked(tl, 3) and not world.solids.has(tl): queue_free()
		return
	if id in ["frost", "iarrow"]: world.freeze_water(Vector2i(floori(position.x / 16), floori((position.y - 1) / 16)))
	if move(v * dt) or life <= 0 or not world.bounds().grow(8).has_point(position):
		if mine: world.light_hit(rect(), HOW.get(id, id))
		_treffer()
		return
	spr.position.y = -hoehe()
	if id == "gust":      # Windstoß bläst feindliche Geschosse weg
		for q in world.ents.get_children(): if q is Shot and not q.mine and q.rect().grow(6).intersects(rect()): world.fx("spark", q.position); q.queue_free()
	if mine:
		if world.light_hit(rect(), HOW.get(id, id)): _treffer(); return
		for e in world.foes():
			if e.hurt_rect().grow(2).intersects(rect()):
				if e in done: continue
				var r: String = e.take(dmg, position, 260 if id == "gust" else 90, HOW.get(id, id))
				if r == "": continue
				done.append(e)
				if id != "sarrow" or r == "block": _treffer(); return
				world.einschlag("lorb", position - Vector2(0, z), 0.6)
	elif rect().intersects(world.player.hurt_rect()):
		var r: String = world.player.take_hit(dmg, position, {"block": true, "magic": id in MAGIC, "shot": true, "el": id})
		if r == "block" and (world.player.perfekt or float(Game.items[Game.s.shield].stats.get("mirror", 0)) > 0): mine = true; v = -v * 1.4; dmg += 2; life = 2; Game.stat("reflect")   # Spiegelschild
		elif r != "": _treffer()

func _treffer() -> void:
	var p := position - Vector2(0, z)
	if id in SPUR: world.einschlag(SPUR[id][2], p, 0.75 if id in ["ember", "soul", "sand", "light", "water", "bolt", "snow"] else 1.0, Color(0.62, 0.86, 1.4) if id == "light" else Color.WHITE)
	else: world.fx("spark", p)
	queue_free()

func _spur(dt: float) -> void:
	if not id in SPUR: return
	spur_t -= dt
	if spur_t <= 0 and spur.size() < 22:
		spur_t = 0.028
		var q := v.normalized()
		spur.append([position - Vector2(0, hoehe()) - q * randf_range(2, 8) + q.orthogonal() * randf_range(-3.5, 3.5), v * 0.12 + Vector2(randf_range(-9, 9), randf_range(-16, 2) if id in ["fire", "farrow", "ember", "shadow", "soul"] else randf_range(-3, 14)), 0.0, 2.0 if randf() < 0.4 else 1.0])
	for s in spur: s[0] += s[1] * dt; s[2] += dt
	spur = spur.filter(func(s): return s[2] < 0.45)
	queue_redraw()

func _draw() -> void:
	super()
	if spur.is_empty(): return
	draw_set_transform(Vector2.ZERO)
	var a := Color(SPUR[id][0]); var b := Color(SPUR[id][1])
	for s in spur:
		var u: float = s[2] / 0.45; var c := a.lerp(b, minf(1, u * 1.6)); c.a = 1 - u * u
		draw_rect(Rect2(((s[0] - position) * 2).round() / 2, Vector2.ONE * s[3] * (1.0 if u < 0.6 else 0.5)), c)
