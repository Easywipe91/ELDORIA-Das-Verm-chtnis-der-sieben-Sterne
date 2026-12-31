class_name Veyra extends Boss
## Hüterin der verlorenen Seelen. Ein Nebelschleier schützt sie: Nur in Schattengestalt dringt Kael hindurch.
var goal := Vector2(160, 88)
var dicht := 0.0              # nach dem Erwachen ist der Schleier eine Weile undurchdringlich

func setup() -> void:
	make_sprite("veyra", 4)
	shadow = 16; kind = 2; z = 8
	position = Vector2(160, 88)

func eye() -> Vector2: return position + Vector2(0, -26)
func hurt_rect() -> Rect2: return Rect2(position.x - 15, position.y - 46 - z, 30, 46)
func veil() -> bool: return not st in ["stun", "dying"]

func tick(dt: float) -> void:
	boss_tick(dt)
	dicht = maxf(0, dicht - dt)
	z = 8 + sin(anim * 2) * 3 if veil() else maxf(0, z - 40 * dt)
	if veil(): position = position.move_toward(goal, (30 + phase * 8) * dt)
	match st:
		"sleep": if tm <= 0: go("idle", 0.6)
		"idle":
			if position.distance_to(goal) < 4: goal = Vector2(randf_range(60, 260), randf_range(84, 136))
			if tm <= 0:
				var seq: Array = [["souls", "lament", "rest"], ["blink", "souls", "graves", "rest"], ["ghosts", "blink", "souls", "graves", "lament", "rest"]][phase - 1]
				var a: String = seq[order % seq.size()]
				order += 1
				go(a, {"souls": 0.6, "lament": 0.8, "graves": 0.3, "blink": 0.4, "ghosts": 0.6, "rest": 3.2}[a])
				if a == "blink": Sfx.play("magic")
		"rest": if tm <= 0: go("idle", 0.3)      # ruhiges Fenster zum Angreifen
		"souls":
			tint = Color(0.8, 0.5, 1, 0.45 if fmod(tm, 0.16) < 0.08 else 0.0)
			if tm <= 0:
				tint.a = 0; Sfx.play("magic")
				var k := 7 + phase
				for i in k: world.shoot("soul", position + Vector2(0, -12), Vector2.from_angle(i * TAU / k + n * 0.35 + anim) * (62 + n * 14), 1, false)
				n += 1; tm = 0.5
				if n >= 1 + phase: go("idle", 0.9)
		"lament":
			tint = Color(1, 0.6, 0.9, 0.45 if fmod(tm, 0.16) < 0.08 else 0.0)
			if tm <= 0: tint.a = 0; Sfx.play("geist"); world.wave(position, 78); n += 1; tm = 0.8; if n >= phase: go("idle", 1.0)
		"graves":
			if tm <= 0:
				for i in 5: world.thorn(pl().position + Vector2.from_angle(i * TAU / 5 + n) * (n * 15.0), 0.65)
				n += 1; tm = 0.4
				if n >= 3 + phase: go("idle", 0.9)
		"blink":
			modulate.a = maxf(0.05, tm / 0.4)
			if tm <= 0:
				position = pl().position + Vector2(0, -60 if pl().position.y > 100 else 60)
				position = position.clamp(Vector2(40, 82), Vector2(280, 140)); goal = position
				modulate.a = 1; world.fx("poof", eye()); go("idle", 0.4)
		"ghosts":
			if tm <= 0:
				if world.foes().size() < 3: for x in [50, 270]: world.spawn("ghost", Vector2(x, 130)); world.fx("poof", Vector2(x, 124))
				go("idle", 0.6)
		"stun":
			tint = Color(0.8, 0.8, 1, 0.3 if fmod(anim, 0.2) < 0.1 else 0.0)
			if tm <= 0: tint.a = 0; dicht = 3.5; go("idle", 0.7)
	if veil() and pl().shade <= 0 and (pl().position + Vector2(0, -6)).distance_to(position + Vector2(0, -12)) < 25: pl().take_hit(1, position, {"block": false})
	spr.frame = 3 if not veil() else (2 if st in ["souls", "lament", "graves"] else int(anim * 2) % 2)
	if light: light.enabled = true; light.energy = 0.22; light.color = Color(0.7, 0.5, 1)
	queue_redraw()

func on_phase() -> void: modulate.a = 1; world.drop("mana_s", world.near_free(Vector2(160, 126)))

func take(dmg: int, from: Vector2, _kb: float, how: String) -> String:
	if not alive or inv > 0: return ""
	if veil() and pl().shade > 0 and dicht <= 0 and st != "zorn" and how in ["slash", "charged", "spin", "hammer"]: modulate.a = 1; stun(3.8); return hurt(dmg)
	if veil(): return deny(from)
	return hurt(dmg)

func _draw() -> void:
	super()
	draw_set_transform(Vector2(0, -16 - z), 0, Vector2(1, 0.9))
	if veil(): for i in 9:
		var a := anim * 1.7 + i * TAU / 9
		draw_circle(Vector2.from_angle(a) * 28, 6 + 2 * sin(anim * 3 + i), Color(0.55, 0.3, 0.85, 0.4) if dicht <= 0 and st != "zorn" else Color(0.95, 0.4, 0.75, 0.6))
		draw_circle(Vector2.from_angle(-a * 0.8) * 24, 4, Color(0.8, 0.6, 1, 0.35))
