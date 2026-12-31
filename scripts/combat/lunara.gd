class_name Lunara extends Boss
## Spiegelbild des Mondes. Mehrere Gestalten tanzen im Kreis, nur die echte wirft einen Schatten.
var figs: Array[Sprite2D] = []
var at: Array[Vector2] = []
var gone: Array[bool] = []
var real := 0
var turn := 0.0
var pick := 0                 # Gestalt, die Kael am nächsten ist

func setup() -> void:
	make_sprite("lunara", 4); spr.visible = false
	shadow = 0; kind = 2
	position = Vector2(160, 88)
	for i in 5:
		var s := Sprite2D.new(); s.texture = spr.texture; s.hframes = 4; s.centered = false; s.offset = spr.offset; s.material = spr.material; s.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
		add_child(s); figs.append(s); at.append(position); gone.append(true)
	_shuffle()

func count() -> int: return 2 + phase
func _shuffle() -> void:
	real = randi() % count()
	for i in 5: gone[i] = i >= count()
func eye() -> Vector2: return at[real] + Vector2(0, -34)
func hurt_rect() -> Rect2: return Rect2(at[pick].x - 12, at[pick].y - 46, 24, 46)

func tick(dt: float) -> void:
	boss_tick(dt)
	var solo: bool = st in ["stun", "dying"]
	turn += dt * (0.0 if st in ["aim", "stand"] else 0.5 + phase * 0.12)
	var bd := 9999.0
	for i in 5:
		if gone[i]: figs[i].visible = false; continue
		if not solo:
			var a := turn + i * TAU / count()
			at[i] = at[i].move_toward(Vector2(160 + cos(a) * 88, 96 + sin(a) * 38), 120 * dt)
		if not solo or i == real:
			var q: float = at[i].distance_to(pl().position)
			if q < bd: bd = q; pick = i
		figs[i].visible = not solo or i == real
		figs[i].position = at[i] - position + Vector2(0, 0 if solo else -4 - sin(anim * 2 + i) * 2)
		figs[i].frame = 3 if solo else (2 if st in ["aim", "wail"] else int(anim * 2 + i) % 2)
		figs[i].modulate = Color(1, 1, 1, 1.0 if solo else 0.9)
		if not solo and at[i].distance_to(pl().position) < 15: pl().take_hit(1, at[i])
	match st:
		"sleep": if tm <= 0: go("idle", 0.8)
		"idle":
			if tm <= 0:
				var seq: Array = [["aim", "stand"], ["aim", "wail", "stand"], ["aim", "tide", "wail", "stand"]][phase - 1]
				var a: String = seq[order % seq.size()]
				order += 1
				go(a, {"aim": 0.7, "stand": 3.4 - phase * 0.3, "wail": 0.7, "tide": 0.3}[a])
		"stand": if tm <= 0: go("idle", 0.9)
		"aim":
			tint = Color(0.7, 0.8, 1, 0.4 if fmod(tm, 0.16) < 0.08 else 0.0)
			if tm <= 0:
				tint.a = 0
				while n < count() and gone[n]: n += 1
				if n < count():
					Sfx.play("magic")
					var a := (pl().position + Vector2(0, -7) - at[n] - Vector2(0, -26)).angle()
					for k in ([0.0] if phase < 3 else [-0.16, 0.16]): world.shoot("water", at[n] + Vector2(0, -20), Vector2.from_angle(a + k) * 105, 1, false)
				n += 1; tm = 0.35
				if n >= count(): go("idle", 0.7)
		"wail": if tm <= 0: Sfx.play("geist"); world.wave(at[real], 78); go("idle", 1.0)
		"tide":
			if tm <= 0:
				for y in range(4, 10): world.thorn(Vector2(24 + n * 34 + (17 if y % 2 else 0), y * 16 + 8), 0.75)
				n += 1; tm = 0.28
				if n >= 8: go("idle", 0.9)
		"stun":
			tint = Color(0.85, 0.92, 1, 0.3 if fmod(anim, 0.2) < 0.1 else 0.0)
			if tm <= 0: tint.a = 0; _shuffle(); for i in 5: at[i] = at[real]
			if tm <= 0: inv = 1.3; go("idle", 1.0)
	if light: light.enabled = st == "stun"; light.energy = 0.35
	queue_redraw()

func on_phase() -> void: _shuffle(); for i in 5: at[i] = Vector2(160, 88)

func take(dmg: int, from: Vector2, _kb: float, _how: String) -> String:
	if not alive or inv > 0: return ""
	if st == "stun": return hurt(dmg)
	if st == "sleep": return ""
	if st == "zorn": return deny(from)
	if pick == real:
		for i in 5: if i != real and not gone[i]: world.fx("poof", at[i] + Vector2(0, -20))
		stun(4.4); return hurt(dmg)
	inv = 0.35; gone[pick] = true; Sfx.play("no")
	world.fx("poof", at[pick] + Vector2(0, -20))
	for i in 7: world.shoot("soul", at[pick] + Vector2(0, -12), Vector2.from_angle(i * TAU / 7) * 72, 1, false)
	return "block"

func _draw() -> void:
	if gone[real]: return
	draw_set_transform(at[real] - position + Vector2(0, -1), 0, Vector2(1, 0.42))
	draw_circle(Vector2.ZERO, 15, Color(0.02, 0.01, 0.08, 0.75))
