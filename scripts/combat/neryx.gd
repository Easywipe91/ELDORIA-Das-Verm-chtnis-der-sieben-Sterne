class_name Neryx extends Boss
## Tiefenschlange. Taucht zwischen vier Becken. Aufgetaucht friert ein Eisgeschoss sie fest.
const HOLES := [Vector2(72, 66), Vector2(248, 66), Vector2(72, 146), Vector2(248, 146), Vector2(160, 98)]
var hole := 4

func setup() -> void:
	make_sprite("neryx", 4)
	shadow = 0
	kind = 2
	position = HOLES[4]
	visible = false
	st = "under"
	tm = 0.8

func eye() -> Vector2: return position + Vector2(0, -30)
func hurt_rect() -> Rect2: return Rect2(position.x - 15, position.y - 46, 30, 46)
func up() -> bool: return st in ["rise", "idle", "spit", "wave", "stun", "dying", "rain"]

func tick(dt: float) -> void:
	boss_tick(dt)
	match st:
		"under":
			visible = false
			if tm <= 0:
				var far := range(5).filter(func(i): return i != hole)
				hole = far[randi() % far.size()]
				position = HOLES[hole]
				go("bubble", 0.8)
		"bubble":  # Blasen kündigen den Auftauchort an
			if fmod(anim, 0.12) < dt: world.fx("drop", position + Vector2(randf_range(-12, 12), randf_range(-6, 2)))
			if tm <= 0: visible = true; go("rise", 0.3); Sfx.play("roar"); world.fx("ring", position)
		"rise": if tm <= 0: go("idle", 0.7)
		"idle":
			if tm <= 0:
				var seq: Array = [["spit", "wave"], ["spit", "rain", "wave"], ["rain", "spit", "wave", "spit"]][phase - 1]
				go(seq[order % seq.size()], 0.7)
				order += 1
		"spit":
			tint = Color(0.4, 0.8, 1, 0.45 if fmod(tm, 0.16) < 0.08 else 0.0)
			if tm <= 0:
				tint.a = 0
				var a := (pl().position + Vector2(0, -7) - position - Vector2(0, -20)).angle()
				Sfx.play("arrow")
				for i in range(-phase, phase + 1): world.shoot("water", position + Vector2(0, -13), Vector2.from_angle(a + i * 0.3) * 94, 1, false)
				n += 1
				tm = 0.6
				if n >= 1 + phase / 2: go("rest", 1.3)
		"wave":    # Ringwelle, Lücke per Ausweichrolle
			tint = Color(0.4, 0.8, 1, 0.45 if fmod(tm, 0.16) < 0.08 else 0.0)
			if tm <= 0:
				tint.a = 0
				Sfx.play("boom")
				world.wave(position + Vector2(0, -4), 82)
				n += 1
				tm = 0.75
				if n >= (2 if phase == 3 else 1): go("rest", 1.5)
		"rain":
			if tm <= 0:
				world.thorn(pl().position + pl().vel * 0.3, 0.65)
				world.thorn(Vector2(randf_range(30, 290), randf_range(80, 156)), 0.65)
				n += 1
				tm = 0.32
				if n >= 4 + phase: go("rest", 1.2)
		"rest": if tm <= 0: go("under", 0.7); world.fx("ring", position); Sfx.play("dodge")
		"stun":
			tint = Color(0.65, 0.9, 1, 0.6)
			if tm <= 0: tint.a = 0; go("under", 0.6); world.fx("poof", position + Vector2(0, -20))
	if up() and st != "stun" and hurt_rect().grow(-4).intersects(pl().hurt_rect()): pl().take_hit(1, position, {"block": false})
	spr.frame = 3 if st in ["stun", "dying"] else (2 if st in ["spit", "wave", "rain"] else int(anim * 3) % 2)
	if light: light.enabled = visible

func take(dmg: int, from: Vector2, _kb: float, how: String) -> String:
	if not alive or inv > 0 or not up(): return ""
	if how == "frost" and st != "stun": stun(3.6); return hurt(1)
	if st != "stun": return deny(from)
	return hurt(dmg)

func on_phase() -> void: go("under", 1.0)
