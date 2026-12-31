class_name Morvath extends Boss
## König Arvand in Morvaths Rüstung. Ein Duell: Wer seinen schweren Hieb mit dem Schild abfängt, bringt ihn aus dem Tritt.
const REACH := 46.0
var aim := Vector2.DOWN

func setup() -> void:
	make_sprite("morvath", 4)
	shadow = 17; hw = 9; bh = 8; kind = 1
	position = Vector2(160, 78)

func eye() -> Vector2: return position + Vector2(0, -44)
func hurt_rect() -> Rect2: return Rect2(position.x - 15, position.y - 46, 30, 46)
func to_p() -> Vector2: return pl().position - position

func tick(dt: float) -> void:
	boss_tick(dt)
	match st:
		"sleep": if tm <= 0: go("idle", 0.8)
		"idle":
			var d := to_p()
			if d.length() > 30: move(d.normalized() * (34 + phase * 9) * dt)
			if tm <= 0:
				var seq: Array = [["raise", "raise", "wave"], ["raise", "souls", "raise", "wave", "blink"], ["blink", "blink", "souls", "raise", "graves"]][phase - 1]
				var a: String = seq[order % seq.size()]
				if a == "raise" and d.length() > REACH and tm > -2.5: return      # erst herankommen
				order += 1
				_start(a)
		"raise":
			tint = Color(1, 0.35, 0.25, 0.5 if fmod(tm, 0.14) < 0.07 else 0.0)
			if tm > 0.25: aim = to_p().normalized(); move(aim * 26 * dt)
			if tm <= 0: _strike()
		"rest": if tm <= 0: go("idle", randf_range(0.5, 0.9))
		"souls":
			if tm <= 0:
				Sfx.play("magic")
				var a := to_p().angle()
				for i in range(-phase, phase + 1): world.shoot("soul", position + Vector2(0, -16), Vector2.from_angle(a + i * 0.3) * 92, 1, false)
				n += 1; tm = 0.55
				if n >= 2: go("idle", 0.7)
		"wave":
			tint = Color(1, 0.7, 0.3, 0.5 if fmod(tm, 0.14) < 0.07 else 0.0)
			if tm <= 0: tint.a = 0; Sfx.play("boom"); world.shake(5); world.wave(position, 95); n += 1; tm = 0.6; if n >= phase: go("rest", 0.8)
		"graves":
			if tm <= 0:
				world.thorn(pl().position + pl().vel * 0.35, 0.65); world.thorn(pl().position + Vector2(randf_range(-40, 40), randf_range(-30, 30)), 0.75)
				n += 1; tm = 0.4
				if n >= 6: go("idle", 0.7)
		"blink":
			modulate.a = maxf(0.05, tm / 0.35)
			if tm <= 0:
				world.fx("poof", eye()); modulate.a = 1
				for a in [-pl().face, pl().face.orthogonal(), -pl().face.orthogonal(), pl().face]:
					var q: Vector2 = pl().position + a * 32
					if q.x > 30 and q.x < 290 and q.y > 52 and q.y < 150: position = q; break
				world.fx("poof", eye()); _start("raise")
		"stun":
			tint = Color(1, 0.95, 0.6, 0.3 if fmod(anim, 0.2) < 0.1 else 0.0)
			if tm <= 0: tint.a = 0; go("idle", 0.7)
	spr.frame = 3 if st in ["stun", "dying"] else (2 if st in ["raise", "souls", "graves"] else int(anim * 4) % 2)
	if absf(to_p().x) > 4 and st != "stun": spr.scale.x = signf(to_p().x)
	if light: light.enabled = true; light.color = Color(1, 0.35, 0.4); light.energy = 0.25
	queue_redraw()

func _start(a: String) -> void: go(a, {"raise": 0.95 - phase * 0.08, "souls": 0.5, "wave": 0.7, "graves": 0.3, "blink": 0.35}[a])

func _strike() -> void:
	tint.a = 0; Sfx.play("spin"); world.shake(3)
	world.fx("ring", position + aim * 24)
	if to_p().length() < REACH and (to_p().normalized().dot(aim) > 0.2 or to_p().length() < 16):
		if pl().take_hit(int(d.damage) + 1, position, {}) == "block":
			world.fx("spark", pl().position + pl().face * 10 + Vector2(0, -10))
			if phase == 1 or int(Game.s.diff) == 0 or pl().perfekt or pl().frisch and pl().t < [0.5, 0.34, 0.24][int(Game.s.diff)]: stun(3.8); return      # ab Phase 2 muss der Schild spät hoch, etwas großzügiger als beim perfekten Block
			pl().knock = to_p().normalized() * 230; denied += 1; Sfx.play("no")
	go("rest", 0.7)

func on_phase() -> void: modulate.a = 1

func take(dmg: int, from: Vector2, _kb: float, _how: String) -> String:
	if not alive or inv > 0: return ""
	if st != "stun": return deny(from)
	return hurt(dmg)

func _draw() -> void:
	super()
	if st == "raise":     # Reichweite des Hiebs anzeigen
		draw_set_transform(Vector2(0, -4), 0, Vector2(1, 0.8))
		draw_arc(Vector2.ZERO, REACH - 4, aim.angle() - 0.9, aim.angle() + 0.9, 20, Color(1, 0.35, 0.3, 0.75), 2)
