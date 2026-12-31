class_name Vitra extends Boss
## Kristallherz. Splitter kreisen darum und zerspringen nur durch Licht. Ohne Splitter liegt das Herz frei.
var shards := 3
var spin := 0.0
var goal := Vector2(160, 72)
var ray := Vector2.ZERO        # Richtung des eigenen Strahls
var sp: Array[Sprite2D] = []

func setup() -> void:
	make_sprite("vitra", 4)
	shadow = 18; kind = 2; z = 6
	position = goal
	for i in 5:
		var s := Sprite2D.new(); s.texture = Game.tex("sprites/vshard"); s.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF; add_child(s); sp.append(s)

func eye() -> Vector2: return position + Vector2(0, -30 - z)
func hurt_rect() -> Rect2: return Rect2(position.x - 20, position.y - 52 - z, 40, 54 + z)

func tick(dt: float) -> void:
	boss_tick(dt)
	var up: bool = not st in ["stun", "dying"]
	z = 6 + sin(anim * 2) * 2 if up else maxf(0, z - 30 * dt)
	spin += dt * (1.2 + phase * 0.35)
	if up and st != "laser": position = position.move_toward(goal, (22 + phase * 6) * dt)
	match st:
		"sleep": if tm <= 0: go("idle", 0.6)
		"idle":
			if position.distance_to(goal) < 4: goal = Vector2(randf_range(70, 250), randf_range(66, 96))
			if tm <= 0:
				var seq: Array = [["fan", "rain"], ["fan", "laser", "rain"], ["laser", "fan", "rain", "ring"]][phase - 1]
				var a: String = seq[order % seq.size()]
				order += 1
				go(a, {"fan": 0.6, "rain": 0.3, "laser": 1.1, "ring": 0.7}[a])
				if a == "laser": ray = (pl().position + Vector2(0, -6) - eye()).normalized(); Sfx.play("charge", 0)
		"fan":
			tint = Color(1, 0.6, 0.9, 0.45 if fmod(tm, 0.16) < 0.08 else 0.0)
			if tm <= 0:
				tint.a = 0; Sfx.play("magic")
				var a := (pl().position + Vector2(0, -7) - eye()).angle()
				for i in range(-phase, phase + 1): world.shoot("bolt", eye() + Vector2(0, 8), Vector2.from_angle(a + i * 0.25) * 92, 1, false)
				n += 1; tm = 0.6
				if n >= 2: go("idle", 1.0)
		"rain":
			if tm <= 0:
				world.thorn(pl().position + pl().vel * 0.25, 0.7)
				world.thorn(Vector2(randf_range(30, 290), randf_range(60, 150)), 0.8)
				n += 1; tm = 0.45
				if n >= 3 + phase: go("idle", 0.9)
		"laser":      # erst Ziellinie, dann schwenkender Strahl
			if n == 0 and tm <= 0: n = 1; tm = 1.6; Sfx.play("magic"); world.shake(3)
			elif n == 1:
				var want := (pl().position + Vector2(0, -6) - eye()).angle()
				ray = Vector2.from_angle(rotate_toward(ray.angle(), want, (0.45 + phase * 0.1) * dt))
				var q := pl().position + Vector2(0, -6) - eye()
				if q.dot(ray) > 0 and absf(q.cross(ray)) < 6: pl().take_hit(1, eye(), {"block": false})
				if tm <= 0: ray = Vector2.ZERO; go("idle", 1.0)
		"ring": if tm <= 0: Sfx.play("roar"); world.wave(position, 80); go("idle", 1.0)
		"stun":
			tint = Color(1, 1, 0.8, 0.3 if fmod(anim, 0.2) < 0.1 else 0.0)
			if tm <= 0: tint.a = 0; shards = 2 + phase; go("idle", 0.7)
	spr.frame = 3 if not up else (2 if st in ["fan", "laser", "ring"] else int(anim * 2) % 2)
	for i in sp.size():
		sp[i].visible = up and i < shards
		var a := spin + i * TAU / maxi(1, shards)
		sp[i].position = Vector2(cos(a) * 36, -24 - z + sin(a) * 13); sp[i].z_index = 1 if sin(a) > 0 else -1
	if light: light.enabled = true; light.color = Color(0.8, 0.7, 1); light.energy = 0.5
	queue_redraw()

func on_phase() -> void: shards = 2 + phase; ray = Vector2.ZERO; world.drop("mana_s", world.near_free(Vector2(160, 126)))

func take(dmg: int, from: Vector2, _kb: float, how: String) -> String:
	if not alive or inv > 0: return ""
	if st == "stun": return hurt(dmg)
	if shards > 0 and st != "zorn" and how in ["light", "nova"]:
		shards -= 1; inv = 0.25; flash = 0.08; Sfx.play("coin")
		for i in 4: world.fx("spark", position + Vector2(randf_range(-30, 30), randf_range(-46, -10)))
		if shards == 0: ray = Vector2.ZERO; stun(4.4)
		return "hit"
	return deny(from)

func _draw() -> void:
	super()
	if st == "laser" and ray != Vector2.ZERO:
		draw_set_transform(eye() - position)
		if n == 0: draw_line(ray * 14, ray * 330, Color(1, 0.6, 0.9, 0.4 + 0.3 * sin(anim * 30)), 1)
		else: for w in [[11, 0.25], [6, 0.6], [2.5, 1.0]]: draw_line(ray * 12, ray * 330, Color(1, 0.8, 1, w[1]), w[0])
