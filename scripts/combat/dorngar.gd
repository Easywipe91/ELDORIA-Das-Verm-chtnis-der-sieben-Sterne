class_name Dorngar extends Boss
## Hauptboss des Waldtempels. Verwurzelt. Nur ein Lichtpfeil ins offene Auge macht ihn verwundbar.
func setup() -> void:
	solid = Rect2i(8, 0, 4, 4)
	position = Vector2(160, 64)
	make_sprite("dorngar", 4)
	shadow = 34
	bh = 40; hw = 30

func hurt_rect() -> Rect2: return Rect2(position.x - 26, position.y - 58, 52, 58)
func open() -> bool: return st in ["gaze", "stun"]

func eye() -> Vector2: return position + Vector2(0, -32)

func tick(dt: float) -> void:
	boss_tick(dt)
	var pl: Player = world.player
	match st:
		"sleep": if tm <= 0: go("idle", 0.6)
		"idle":
			if tm <= 0:
				var seq: Array = [["spikes", "seeds", "gaze"], ["spikes", "sweep", "gaze", "seeds", "gaze"], ["summon", "sweep", "gaze", "spikes", "seeds", "gaze"]][phase - 1]
				var a: String = seq[order % seq.size()]
				order += 1
				go(a, {"spikes": 0.2, "seeds": 0.7, "gaze": 1.7, "sweep": 0.5, "summon": 0.8}[a])
				if a == "gaze": Sfx.play("charge", 0)
		"spikes":
			if tm <= 0:
				world.thorn(pl.position + pl.vel * 0.25)
				n += 1
				tm = 0.5 if phase < 3 else 0.36
				if n >= 2 + phase: st = "idle"; tm = 0.9
		"seeds":
			tint = Color(1, 0.7, 0.2, 0.4 if fmod(tm, 0.16) < 0.08 else 0.0)
			if tm <= 0:
				tint.a = 0
				Sfx.play("arrow")
				var from := position + Vector2(0, -14)
				var a := (pl.position + Vector2(0, -7) - from).angle()
				for i in range(-1 - phase / 2, 2 + phase / 2): world.shoot("seed", from, Vector2.from_angle(a + i * 0.34) * 92, 1, false)
				n += 1
				tm = 0.55
				if n >= phase: go("idle", 0.9)
		"sweep":  # Dornenreihe mit einer Lücke
			if tm <= 0:
				var gap := randi_range(2, 15)
				for x in range(1, 19):
					if x < gap or x > gap + 2: world.thorn(Vector2(x * 16 + 8, 6 * 16 + 14 + n * 24), 0.95)
				n += 1
				tm = 0.7
				if n >= 2: go("idle", 1.3)
		"summon":
			if tm <= 0:
				if world.foes().size() < 3:
					for x in [4, 15]: world.spawn("slime", Vector2(x * 16 + 8, 6 * 16)); world.fx("poof", Vector2(x * 16 + 8, 90))
				go("idle", 0.6)
		"gaze":
			if tm <= 0:
				Sfx.play("magic")
				for i in 6 + phase * 2: world.shoot("orb", position + Vector2(0, -30), Vector2.from_angle(i * TAU / (6 + phase * 2) + 0.2) * 72, 1, false)
				go("idle", 1.0)
		"stun":
			tint = Color(0.6, 0.8, 1, 0.25 if fmod(anim, 0.2) < 0.1 else 0.0)
			if tm <= 0: tint.a = 0; go("idle", 0.5)
	if not st in ["dying", "stun"] and Rect2(position.x - 24, position.y - 40, 48, 42).intersects(pl.hurt_rect()): pl.take_hit(1, position + Vector2(0, -20), {"block": false})
	spr.frame = 2 if st == "gaze" else (3 if st in ["stun", "dying"] else int(anim * 1.6) % 2)
	if light: light.enabled = open()

func take(dmg: int, from: Vector2, _kb: float, how: String) -> String:
	if not alive or inv > 0: return ""
	if how == "light" and st == "gaze" and absf(from.x - position.x) < 20: stun(3.6)
	elif st != "stun": return deny(from)
	return hurt(dmg)
