class_name Fx extends Node2D
## Kurzlebige Effekte und einsammelbare Dinge.
var world
var type := ""
var t := 0.0
var vel := Vector2.ZERO
var z := 0.0
var vz := 0.0
var spr: Sprite2D
var hit := false
static var dmg := 1
var mode := ""             # Bombe: "", big, remote
var delay := 0.6
var schein: PointLight2D
var hell := 0.0
const REIHE := ["fire", "frost", "orb", "time", "water", "ember", "bolt", "gust", "shadow", "soul", "sand", "lorb", "stone"]      # Zeilen im Blatt einschlag.png
static var skin := "thorn"      # Stacheln, Eiszapfen oder Wasserstrahl
const ANIM := {"poof": [4, 0.35], "spark": [3, 0.18], "boom": [4, 0.4]}

func _init(ty: String, p: Vector2) -> void:
	type = ty; position = p
	if ANIM.has(ty): _mk(ty, ANIM[ty][0]); z_index = 5
	elif ty in ["heart", "coin"] or Game.items.has(ty) and ty != "bomb":
		_mk("icons", Game.icons.size()); spr.frame = Game.icons[ty]; spr.scale = Vector2(0.7, 0.7)
		vz = 70; vel = Vector2.from_angle(randf() * TAU) * 22
	elif ty == "einschlag": _mk("einschlag", 7); spr.vframes = 13; z_index = 5
	elif ty == "uhr": z_index = -1
	elif ty == "bomb": _mk("icons", Game.icons.size()); spr.frame = Game.icons.bomb; spr.offset.y = -6
	elif ty == "thorn": _mk(skin, 3); spr.offset.y = -13
	elif ty == "glut" or ty == "ripple": z_index = -1
	elif ty == "strike": z_index = 6
	elif ty == "liebe": _mk("icons", Game.icons.size()); spr.frame = Game.icons.heart; spr.scale = Vector2(0.5, 0.5); spr.visible = false; z_index = 7

func _mk(n: String, hf: int) -> void:
	spr = Sprite2D.new(); spr.texture = Game.tex("sprites/" + n); spr.hframes = hf; add_child(spr)

## Bild aus dem Zauberblatt, Kopf nach unten, Schweif nach oben
func _flamme(p: Vector2, reihe: int, bild: int, gr: float) -> void:
	draw_set_transform(p, PI / 2, Vector2(gr, gr))
	draw_texture_rect_region(Game.tex("sprites/zauber"), Rect2(-20, -14, 40, 28), Rect2(bild * 40, reihe * 28, 40, 28))
	draw_set_transform(Vector2.ZERO)

var treibt := Vector2.INF
func pickup() -> bool: return vz != 0 or z > 0 or (type in ["heart", "coin"] or (Game.items.has(type) and type != "bomb"))

func tick(dt: float) -> void:
	t += dt
	if ANIM.has(type):
		if t >= ANIM[type][1]: queue_free()
		else: spr.frame = int(t / ANIM[type][1] * ANIM[type][0])
	elif type == "ring":
		queue_redraw()
		if t > 0.35: queue_free()
	elif type == "einschlag":
		if t >= 0.42: queue_free()
		else: spr.frame_coords.x = mini(6, int(t / 0.06))
		if schein: schein.energy = hell * maxf(0, 1 - t / 0.36)
	elif type == "uhr" or type == "fels":
		queue_redraw()
		if t > (1.5 if type == "uhr" else 0.75): queue_free()
	elif type == "liebe":      # Herzchen steigt auf
		spr.visible = t > 0; spr.position = Vector2(sin(t * 6) * 2, -t * 15); spr.modulate.a = clampf((1.1 - t) * 3, 0, 1)
		if t > 1.1: queue_free()
	elif type == "ripple":
		queue_redraw()
		if t > 0.9: queue_free()
	elif type == "burst":
		queue_redraw()
		if t > 0.38: queue_free()
	elif type == "zack" or type == "licht":
		queue_redraw()
		if t > (0.2 if type == "zack" else 0.45): queue_free()
	elif type == "beam":
		queue_redraw()
		if t > 0.42: queue_free()
	elif type == "sprout":
		queue_redraw()
		if t > 0.9 and not hit:
			hit = true
			for i in 4: world.drop("heart", position)
		if t > 2.2: queue_free()
	elif type == "wave":
		queue_redraw()
		var r := t * vel.x
		var q: Vector2 = (world.player.position + Vector2(0, -4) - position) * Vector2(1, 1.35)
		if not hit and absf(q.length() - r) < 5: hit = world.player.take_hit(1, position, {"block": false}) != ""
		if t > 2.4: queue_free()
	elif type == "glut":      # brennende Spur
		queue_redraw()
		if t > 0.4 and t < 3.0 and Rect2(position - Vector2(7, 6), Vector2(14, 9)).has_point(world.player.position + Vector2(0, -2)): world.player.take_hit(1, position, {"block": false, "el": "fire"})
		if t > 3.4: queue_free()
	elif type == "strike":      # fällt vom Himmel: Glut, Blitz oder Eis
		queue_redraw()
		if t > 0.5 and not hit:
			hit = true; world.einschlag({"ember": "fire", "bolt": "bolt"}.get(mode, "frost"), position + Vector2(0, -4)); world.fx("ring", position); Sfx.play("boom" if mode == "bolt" else "hit"); world.shake(2)
			if world.player.position.distance_to(position) < 15: world.player.take_hit(1, position, {"block": false, "el": mode})
		if t > 0.75: queue_free()
	elif type == "drop":
		position += vel * dt; vel.y += 180 * dt
		if vel == Vector2.ZERO or t < dt * 1.5: vel = Vector2(randf_range(-20, 20), -60)
		if t > 0.45: queue_free()
		queue_redraw()
	elif type == "ghost":
		modulate.a = 0.45 - t * 2.2
		if t > 0.2: queue_free()
	elif type in ["leaf", "chip"]:
		position += vel * dt; vel.y += 160 * dt
		if t > 0.5: queue_free()
		queue_redraw()
	elif type == "bomb":
		spr.modulate = Color(2, 1, 1) if fmod(t, 0.3 if t < 0.9 else 0.12) < 0.06 else Color.WHITE
		if t > (8.0 if mode == "remote" else 1.4): world.explode(position, mode == "big"); queue_free()
	elif type == "thorn":
		if t < delay: spr.frame = 0; spr.scale = Vector2.ONE * (0.6 + 0.4 * t / delay)
		elif t < delay + 0.45:
			spr.frame = 1 if t < delay + 0.06 or t > delay + 0.38 else 2
			if not hit and t < delay + 0.3 and Rect2(position.x - 8, position.y - 7, 16, 10).has_point(world.player.position + Vector2(0, -2)):
				hit = world.player.take_hit(2 if world.boss is Dorngar and world.boss.phase > 1 else 1, position + Vector2(0, 3), {"block": false}) != ""
		else: queue_free()
	elif pickup():
		if vz != 0 or z > 0:
			z += vz * dt; vz -= 260 * dt
			var np := position + vel * dt
			if world.free_at(np, 3, 4, 1): position = np
			if z <= 0: z = 0; vz = 0; treibt = world.erreichbar(position)      # im Wasser, über Lava oder im Gebüsch gelandet
			spr.position.y = -4 - z
		elif treibt != Vector2.INF and treibt.distance_to(position) > 1:
			t = minf(t, 1.0); position = position.move_toward(treibt, 52 * dt); spr.position.y = -4 + sin(Game.s.time * 5) * 1.2
			var u := fmod(Game.s.time, 0.45)
			if u < dt and world.ground(position) == "wasser": world.fx("ripple", position + Vector2(0, -1))
			if treibt.distance_to(position) <= 1: spr.position.y = -4
		elif t > 9: visible = fmod(t, 0.2) < 0.1
		if t > 11: queue_free()
		if t > 0.3 and world.player.position.distance_to(position) < 13 and world.player.state != Player.S.DEAD: _collect()

func _collect() -> void:
	match type:
		"heart": Game.heal(2); Sfx.play("heal")
		"coin": Game.s.coins = int(Game.s.coins) + 1; Sfx.play("coin")
		_:
			if not Game.give(type): return
			Sfx.play("pickup"); Game.toast.emit("+ " + Game.t("i_" + type))
	queue_free()

func _draw() -> void:
	if type == "ring":
		draw_set_transform(Vector2.ZERO, 0, Vector2(1, 0.6))
		draw_arc(Vector2.ZERO, 10 + t * 75, 0, TAU, 32, Color(1, 0.9, 0.7, 1 - t * 2.8), 3)
	elif type == "zack":      # Blitz zum nächsten Gegner
		var pts := PackedVector2Array([Vector2.ZERO]); var n := maxi(2, int(vel.length() / 8))
		for i in range(1, n): pts.append(vel * i / n + vel.normalized().orthogonal() * randf_range(-5, 5))
		pts.append(vel); draw_polyline(pts, Color(0.4, 0.6, 1, 0.5), 4); draw_polyline(pts, Color(0.92, 0.97, 1), 1.5)
	elif type == "licht":      # Sternenlicht fließt zu Kael
		var zu: Vector2 = world.player.position + Vector2(0, -10) - position; var u := t / 0.45
		for i in 4: draw_circle(zu * clampf(u * 1.3 - i * 0.1, 0, 1) + Vector2.from_angle(i * 1.6 + t * 9) * (1 - u) * 9, 1.4, Color(1, 0.95, 0.65, 1 - u * 0.6))
	elif type == "ripple":      # leuchtender Ring unter den Gezeitenstiefeln
		draw_set_transform(Vector2.ZERO, 0, Vector2(1, 0.5))
		for i in 2:
			var u := t / 0.9 - i * 0.22
			if u > 0: draw_arc(Vector2.ZERO, 4 + u * 13, 0, TAU, 28, Color(0.6, 1, 0.98, (1 - u) * 0.85), 1.4)
		draw_circle(Vector2.ZERO, 6, Color(0.5, 0.95, 1, 0.28 * (1 - t / 0.9)))
	elif type == "wave":
		draw_set_transform(Vector2.ZERO, 0, Vector2(1, 0.74))
		draw_arc(Vector2.ZERO, t * vel.x, 0, TAU, 48, Color(0.3, 0.6, 1, 0.5), 8)
		draw_arc(Vector2.ZERO, t * vel.x, 0, TAU, 48, Color(0.85, 0.96, 1, 0.95), 3)
	elif type == "burst":       # Druckwelle des aufgeladenen Hiebs
		var u := t / 0.38
		var e := 1 - pow(1 - u, 3)
		draw_set_transform(Vector2(0, 4), 0, Vector2(1, 0.66))
		draw_arc(Vector2.ZERO, 12 + e * 34, 0, TAU, 40, Color(0.6, 0.88, 1, (1 - u) * 0.8), 5 * (1 - u) + 0.5)
		draw_arc(Vector2.ZERO, 8 + e * 26, 0, TAU, 40, Color(1, 1, 1, (1 - u) * 0.7), 1.5)
		draw_set_transform(Vector2.ZERO)
		for i in 12:
			var d := Vector2.from_angle(i * TAU / 12 + 0.2)
			draw_line(d * (14 + e * 26), d * (17 + e * (34 + i % 3 * 6)), Color(1, 0.98, 0.85, 1 - u), 1.5)
	elif type == "beam":
		var l := vel.length(); var d := vel / maxf(l, 1); var n := d.orthogonal(); var u := t / 0.42
		var dick := (1.0 if t < 0.06 else 1 - (t - 0.06) / 0.36) * (0.85 + 0.15 * sin(t * 90))
		for w in [[15, "ff9820", 0.18], [10, "ffc840", 0.4], [6, "ffec90", 0.8], [3, "ffffff", 1.0]]: draw_line(Vector2.ZERO, vel, Color(Color(w[1]), w[2] * minf(1, dick * 1.4)), maxf(0.5, w[0] * dick))
		for s in 2:      # zwei Bänder winden sich um den Strahl
			var p := PackedVector2Array(); var k := 0.0
			while k <= l: p.append(d * k + n * sin(k * 0.16 - t * 40 + s * PI) * (8 * dick + 1)); k += 3
			if p.size() > 1: draw_polyline(p, Color(1, 0.95, 0.65, (1 - u) * 0.9), 1.0)
		for i in 16:
			var k := fmod(i * 37.7 + t * 260, maxf(l, 1)); draw_rect(Rect2(d * k + n * sin(i * 9.1) * (6 + u * 12), Vector2.ONE * (2 if i % 3 == 0 else 1)), Color(1, 1, 0.8, 1 - u))
	elif type == "uhr":       # Chronokristall: Zifferblatt am Boden
		var e := 1 - pow(1 - minf(1, t / 0.5), 3); var q := e * 62; var al := clampf((1.5 - t) * 1.8, 0, 1)
		draw_set_transform(Vector2(0, -2), 0, Vector2(1, 0.62))
		draw_circle(Vector2.ZERO, q, Color(0.3, 0.7, 0.95, 0.13 * al))
		for w in [[4.0, 0.25], [1.5, 0.95]]: draw_arc(Vector2.ZERO, q, 0, TAU, 64, Color(0.65, 0.95, 1, w[1] * al), w[0]); draw_arc(Vector2.ZERO, q * 0.78, 0, TAU, 56, Color(0.55, 0.85, 1, w[1] * 0.6 * al), w[0] * 0.6)
		for i in 12: var g := Vector2.from_angle(i * TAU / 12); draw_line(g * q * (0.82 if i % 3 else 0.7), g * q * 0.95, Color(0.9, 1, 1, al), 2.0 if i % 3 == 0 else 1.0)
		var lauf := t * 9 * maxf(0.12, 1 - t / 1.1)      # die Zeiger werden langsamer
		draw_line(Vector2.ZERO, Vector2.from_angle(lauf * 2.2) * q * 0.7, Color(1, 1, 1, al), 2); draw_line(Vector2.ZERO, Vector2.from_angle(lauf * 0.5 - 1) * q * 0.42, Color(0.8, 0.97, 1, al), 3); draw_circle(Vector2.ZERO, 3, Color(1, 1, 1, al))
	elif type == "fels":      # Erdspalte: Felszacken stoßen aus dem Boden
		var h := (1 - pow(1 - minf(1, t / 0.12), 2)) * clampf((0.75 - t) * 5, 0, 1)
		draw_set_transform(Vector2.ZERO, 0, Vector2(1, 0.45)); draw_circle(Vector2.ZERO, 11 * minf(1, t * 12), Color(0.1, 0.06, 0.04, 0.6 * clampf((0.75 - t) * 4, 0, 1))); draw_set_transform(Vector2.ZERO)
		for z_ in [[-6, 11, -3.5, 4], [6, 13, 3, 4.5], [0, 20, 0.6, 5.5]]:
			var o := Vector2(z_[0], 1 if z_[0] == 0 else -1); var sp := o + Vector2(z_[2], -z_[1] * h); var br: float = z_[3]
			if h < 0.05: continue
			draw_colored_polygon(PackedVector2Array([o + Vector2(-br - 1, 1), sp + Vector2(0, -1.5), o + Vector2(br + 1, 1)]), Color("241812")); draw_colored_polygon(PackedVector2Array([o + Vector2(-br, 0), sp, o + Vector2(br * 0.2, 0.5)]), Color("ccac80")); draw_colored_polygon(PackedVector2Array([o + Vector2(br * 0.2, 0.5), sp, o + Vector2(br, 0)]), Color("7c5c40"))
			draw_line(sp + Vector2(0, 1), o + Vector2(-br * 0.5, -1), Color("ecd8b0"), 1)
	elif type == "sprout":
		var h := minf(1, t / 0.7) * 14
		draw_line(Vector2.ZERO, Vector2(0, -h), Color("3c8450"), 2)
		for i in 6: draw_circle(Vector2(0, -h) + Vector2.from_angle(i * TAU / 6 + t) * h * 0.35, h * 0.22, Color("f078a8") if i % 2 else Color("ffc0d8"))
	elif type == "glut":
		var q := minf(1, t * 3) * clampf((3.4 - t) * 2, 0, 1)
		draw_set_transform(Vector2(0, -2), 0, Vector2(1, 0.55))
		draw_circle(Vector2.ZERO, 8 * q, Color(0.25, 0.05, 0.02, 0.5)); draw_circle(Vector2.ZERO, 6 * q, Color(1, 0.4, 0.1, 0.55))
		if q > 0.05: for i in 3: _flamme(Vector2((i - 1) * 4.5, -4.0 * q + absf(i - 1.0)), 5, int(t * 14 + i * 2) % 6, q * (0.8 if i == 1 else 0.62))
	elif type == "strike":
		draw_set_transform(Vector2.ZERO, 0, Vector2(1, 0.55)); draw_arc(Vector2.ZERO, 14, 0, TAU, 24, Color(1, 0.3, 0.2, 0.4 + 0.4 * sin(t * 25)), 1.5); draw_set_transform(Vector2.ZERO)
		if mode == "bolt":
			if t > 0.5:
				var p0 := Vector2(0, -90)
				for i in 6: var p1 := Vector2(sin(i * 5.3 + position.x) * 7 if i < 5 else 0.0, -75 + i * 15); draw_line(p0, p1, Color("70c0ff"), 4); draw_line(p0, p1, Color.WHITE, 1.5); p0 = p1
		elif t < 0.5:
			var y := -70 * (1 - t / 0.5)
			_flamme(Vector2(0, y - 6), 0 if mode == "ember" else 1, int(t * 15) % 6, 1.0)
	elif type == "drop": draw_rect(Rect2(0, 0, 2, 2), Color(0.7, 0.9, 1))
	elif type == "chip": draw_rect(Rect2(-1, -1, 3, 2), Color.WHITE)
	elif type == "leaf": draw_rect(Rect2(0, 0, 2, 2), Color(0.45, 0.72, 0.3))
