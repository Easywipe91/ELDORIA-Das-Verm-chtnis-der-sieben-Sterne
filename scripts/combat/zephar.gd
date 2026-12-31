class_name Zephar extends Boss
## Sturmfürst. Landet auf einem Eckpodest und lädt sich auf. Kael muss hinübergleiten und zuschlagen.
const PERCH := [Vector2(56, 62), Vector2(264, 62), Vector2(56, 142), Vector2(264, 142)]
var perch := 0
var geladen := 0.0          # frisch gelandet steht er unter Strom
var goal := Vector2(160, 70)

func setup() -> void:
	make_sprite("zephar", 4)
	shadow = 20; kind = 2; z = 30
	position = Vector2(160, 70)

func eye() -> Vector2: return position + Vector2(0, -26 - z)
func hurt_rect() -> Rect2: return Rect2(position.x - 18, position.y - 40 - z, 36, 40)

func tick(dt: float) -> void:
	boss_tick(dt)
	var up: bool = not st in ["perched", "stun", "dying"]
	z = move_toward(z, (28 + sin(anim * 2) * 3) if up else 0.0, dt * 90)
	if up: position = position.move_toward(goal, (150 if st == "land" else 70) * dt)
	match st:
		"sleep": if tm <= 0: go("idle", 0.6)
		"idle":
			goal = Vector2(160 + cos(anim * 0.9) * 96, 76 + sin(anim * 1.8) * 22)
			if tm <= 0:
				var seq: Array = [["bolts", "land"], ["feathers", "bolts", "land", "gale", "land"], ["gale", "land", "feathers", "bolts", "land"]][phase - 1]
				var a: String = seq[order % seq.size()]
				order += 1
				if a == "land": perch = (perch + 1 + randi() % 3) % 4; goal = PERCH[perch]
				go(a, {"bolts": 0.3, "land": 2.0, "feathers": 0.6, "gale": 0.5}[a])
		"bolts":
			if tm <= 0:
				world.thorn(pl().position + pl().vel * 0.3, 0.7)
				if phase > 1: world.thorn(pl().position + Vector2(randf_range(-50, 50), randf_range(-36, 36)), 0.8)
				n += 1; tm = 0.42 - phase * 0.05
				if n >= 4 + phase: go("idle", 0.8)
		"feathers":
			tint = Color(0.7, 1, 0.9, 0.45 if fmod(tm, 0.16) < 0.08 else 0.0)
			if tm <= 0:
				tint.a = 0; Sfx.play("swing")
				var a := (pl().position + Vector2(0, -7) - eye()).angle()
				for i in range(-phase, phase + 1): world.shoot("bolt", eye() + Vector2(0, 8), Vector2.from_angle(a + i * 0.26) * 100, 1, false)
				n += 1; tm = 0.6
				if n >= 2: go("idle", 0.8)
		"gale":
			if n == 0 and tm <= 0: n = 1; world.gale = Vector2(34 if randf() < 0.5 else -34, 0); tm = 3.2; Sfx.play("roar")
			elif n > 0:
				if fmod(anim, 0.6) < dt: world.thorn(pl().position, 0.7)
				if tm <= 0: world.gale = Vector2.ZERO; go("idle", 0.5)
		"land": if position.distance_to(goal) < 3: position = goal; go("perched", 5.2 - phase * 0.5); geladen = 1.1; world.fx("ring", position); Sfx.play("charge", 0)
		"perched":
			geladen = maxf(0, geladen - dt)
			tint = Color(0.5, 0.7, 1, 0.7 if fmod(anim, 0.08) < 0.04 else 0.3) if geladen > 0 else Color(1, 1, 0.5, 0.35 if fmod(tm, 0.24) < 0.12 else 0.0)
			if tm <= 0:
				tint.a = 0; Sfx.play("boom"); world.wave(position, 90)
				for i in 8: world.shoot("bolt", position + Vector2(0, -14), Vector2.from_angle(i * TAU / 8) * 80, 1, false)
				go("idle", 0.9)
		"stun":
			tint = Color(0.7, 0.9, 1, 0.3 if fmod(anim, 0.2) < 0.1 else 0.0)
			if tm <= 0: tint.a = 0; go("idle", 0.8)
	spr.frame = 3 if st in ["stun", "dying"] else (2 if st == "perched" else int(anim * 5) % 2)
	if st != "stun": spr.scale.x = 1.0 if pl().position.x > position.x else -1.0
	if light: light.enabled = true; light.position = Vector2(0, -26 - z)

func on_phase() -> void: world.gale = Vector2.ZERO

func take(dmg: int, from: Vector2, _kb: float, how: String) -> String:
	if not alive or inv > 0: return ""
	if st == "perched" and geladen > 0 and how in ["slash", "charged", "spin"]:
		if from.distance_to(position) < 44: world.einschlag("bolt", position + Vector2(0, -16)); pl().take_hit(1, position, {"block": false})
		return deny(from)
	if st == "perched" and how in ["slash", "charged", "spin", "hammer"]: stun(3.8); return hurt(dmg)
	if st != "stun": return deny(from)
	return hurt(dmg)
