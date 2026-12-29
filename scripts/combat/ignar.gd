class_name Ignar extends Boss
## Herr der Schmiede. Nach dem Hammerschlag steckt seine Waffe fest: Der Greifhaken reißt ihm dann den Panzer auf.
var aim := Vector2.DOWN

func setup() -> void:
	make_sprite("ignar", 4)
	shadow = 24; hw = 16; bh = 14
	position = Vector2(160, 78)

func eye() -> Vector2: return position + Vector2(0, -30)
func hurt_rect() -> Rect2: return Rect2(position.x - 20, position.y - 46, 40, 46)
func to_p() -> Vector2: return pl().position - position
func warn(p := 0.16) -> void: tint = Color(1, 0.8, 0.3, 0.5 if fmod(tm, p) < p / 2 else 0.0)

func tick(dt: float) -> void:
	boss_tick(dt)
	match st:
		"sleep": if tm <= 0: go("idle", 0.6)
		"idle":
			move(to_p().normalized() * (22 + phase * 6) * dt)
			if tm <= 0:
				var seq: Array = [["slam", "embers"], ["slam", "rain", "slam", "embers"], ["rush", "slam", "rain", "embers", "slam"]][phase - 1]
				var a: String = seq[order % seq.size()]
				order += 1
				go(a, {"slam": 0.85, "embers": 0.7, "rain": 0.3, "rush": 0.7}[a])
				if a == "rush": aim = to_p().normalized()
		"slam":
			warn()
			if tm <= 0:
				tint.a = 0
				world.shake(7); Sfx.play("boom")
				world.wave(position + Vector2(0, 2), 88)
				if phase > 1: for i in range(1, 6): world.thorn(position + to_p().normalized() * i * 26, 0.2 + i * 0.13)
				go("stuck", 2.0)
		"stuck": if tm <= 0: go("idle", 1.0)
		"embers":
			warn()
			if tm <= 0:
				tint.a = 0; Sfx.play("magic")
				for i in 6 + phase * 2: world.shoot("ember", position + Vector2(0, -16), Vector2.from_angle(i * TAU / (6 + phase * 2) + n * 0.2) * 84, 1, false)
				n += 1; tm = 0.55
				if n >= phase: go("idle", 1.1)
		"rain":
			if tm <= 0:
				world.thorn(pl().position + pl().vel * 0.3 if n % 2 == 0 else Vector2(randf_range(30, 290), randf_range(40, 156)), 0.65)
				n += 1; tm = 0.2
				if n >= 7 + phase * 2: go("idle", 0.9)
		"rush":
			warn(0.1)
			if tm <= 0: tint.a = 0; go("rushing", 1.2); Sfx.play("roar")
		"rushing":
			if move(aim * 185 * dt) or tm <= 0: world.shake(5); Sfx.play("boom"); go("idle", 0.9)
		"stun":
			tint = Color(1, 0.9, 0.6, 0.3 if fmod(anim, 0.2) < 0.1 else 0.0)
			if tm <= 0: tint.a = 0; go("idle", 0.7)
	if not st in ["dying", "stun", "stuck"] and hurt_rect().grow(-5).intersects(pl().hurt_rect()): pl().take_hit(int(d.damage) if st == "rushing" else 1, position, {"block": false})
	spr.frame = 3 if st in ["stun", "dying"] else (2 if st in ["slam", "rush"] else int(anim * 4) % 2)
	if light: light.enabled = true

func take(dmg: int, from: Vector2, _kb: float, how: String) -> String:
	if not alive or inv > 0: return ""
	if how == "hook" and st == "stuck": stun(3.8); return "hit"
	if st != "stun": return deny(from)
	return hurt(dmg)
