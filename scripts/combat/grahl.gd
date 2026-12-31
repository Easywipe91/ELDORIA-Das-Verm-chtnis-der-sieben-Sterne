class_name Grahl extends Boss
## Minenschlund. Wandert unter der Erde, reißt das Maul auf und saugt alles ein. Eine Bombe darin betäubt ihn.
const TOP := 58.0

func setup() -> void:
	make_sprite("grahl", 4)
	shadow = 0; kind = 1
	position = Vector2(160, 84)

func up() -> bool: return st in ["rise", "gape", "spit", "stun", "dying", "sleep", "zorn"]
func eye() -> Vector2: return position + Vector2(0, -48)
func hurt_rect() -> Rect2: return Rect2(position.x - 19, position.y - 60, 38, 62) if up() else Rect2(-99, -99, 1, 1)

func tick(dt: float) -> void:
	boss_tick(dt)
	world.gale = Vector2.ZERO
	match st:
		"sleep": if tm <= 0: go("dive", 0.4)
		"idle": if tm <= 0: go("dive", 0.4)
		"dive": if tm <= 0: go("under", 1.9 - phase * 0.2)
		"under":      # Hügel folgt Kael
			position = position.move_toward(pl().position.clamp(Vector2(36, 70), Vector2(284, 146)), (62 + phase * 12) * dt)
			if fmod(anim, 0.25) < dt: world.fx("poof", position + Vector2(randf_range(-8, 8), 0)).modulate = Color(0.7, 0.55, 0.45); Sfx.play("grass")
			if tm <= 0: go("warn", 0.55); world.shake(2)
		"warn":
			if tm <= 0:
				Sfx.play("boom"); world.shake(6); world.fx("ring", position)
				if pl().position.distance_to(position) < 26: pl().take_hit(int(d.damage), position, {"block": false})
				if phase > 1: world.wave(position, 84)
				go("rise", 0.7)
		"rise":
			if tm <= 0:
				order += 1
				if order % 2 == 0: go("gape", 3.6 - phase * 0.3); Sfx.play("roar")
				else: go("spit", 0.6)
		"spit":
			if tm <= 0:
				Sfx.play("swing")
				var a := (pl().position + Vector2(0, -7) - eye()).angle()
				for i in range(-phase - 1, phase + 2): world.shoot("sand", eye() + Vector2(0, 10), Vector2.from_angle(a + i * 0.22) * 98, 1, false)
				if phase > 1: for i in 3: world.thorn(pl().position + Vector2(randf_range(-40, 40), randf_range(-30, 30)), 0.8)
				n += 1; tm = 0.6
				if n >= 2: go("dive", 0.5)
		"gape":       # saugt an; wer hineingerät, wird ausgespuckt
			var q := position + Vector2(0, -4) - pl().position
			if q.length() > 24: world.gale = q.normalized() * (26 + phase * 5)
			elif pl().inv <= 0: pl().take_hit(int(d.damage), position, {"block": false})
			if fmod(anim, 0.1) < dt: var f = world.fx("leaf", position + Vector2.from_angle(randf() * TAU) * 60); f.vel = (position - f.position) * 2.2 + Vector2(0, -40)
			if tm <= 0: go("dive", 0.5)
		"stun":
			tint = Color(1, 0.95, 0.7, 0.3 if fmod(anim, 0.2) < 0.1 else 0.0)
			if tm <= 0: tint.a = 0; go("dive", 0.5)
	spr.frame = 0 if st in ["under", "warn", "dive", "idle"] else (3 if st in ["stun", "dying"] else (2 if st in ["gape", "sleep"] else 1))
	spr.position.x = sin(anim * 60) * 1.5 if st == "warn" else 0.0
	if light: light.enabled = up(); light.energy = 0.3; light.color = Color(1, 0.8, 0.5)

func gulp() -> void:
	if st != "gape": return
	world.gale = Vector2.ZERO
	for i in 4: world.fx("boom", position + Vector2(randf_range(-14, 14), randf_range(-56, -20)))
	stun(4.6)
func hammered(p: Vector2) -> void: if p.distance_to(position) < 38: gulp()
func on_phase() -> void: world.gale = Vector2.ZERO; world.drop("bomb", world.near_free(Vector2(130, 130))); world.drop("bomb", world.near_free(Vector2(190, 130)))

func take(dmg: int, from: Vector2, _kb: float, how: String) -> String:
	if not alive or inv > 0 or not up(): return ""
	if st == "gape" and how in ["bomb", "hammer"]: gulp(); return "hit"
	return hurt(dmg) if st == "stun" else deny(from)
