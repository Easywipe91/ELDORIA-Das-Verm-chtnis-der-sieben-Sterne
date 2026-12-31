class_name Aion extends Boss
## Wächter der Zeit. Schwebt. Man schlägt seine Zeitkugel mit dem Schwert zurück.
## Ab Phase 2 schützt ihn ein Eispanzer, den nur Feuer schmilzt.
var ice := false
var hand := 0.0            # Winkel der Zeigerklingen
var goal := Vector2(160, 72)
var dirn := 1.0

func setup() -> void:
	make_sprite("aion", 4)
	shadow = 20
	z = 10
	kind = 2
	position = Vector2(160, 72)
	z_index = 1

func eye() -> Vector2: return position + Vector2(0, -34)
func hurt_rect() -> Rect2: return Rect2(position.x - 18, position.y - 54 - z, 36, 50)

func tick(dt: float) -> void:
	boss_tick(dt)
	z = 10 + sin(anim * 2.2) * 3 if st != "stun" else maxf(0, z - dt * 60)
	if not st in ["stun", "dying", "hands", "handwarn"]: position = position.move_toward(goal, 46 * dt)
	match st:
		"sleep": if tm <= 0: go("idle", 0.6)
		"idle":
			if tm <= 0:
				var seq: Array = [["orb", "ticks", "orb", "handwarn"], ["orb", "handwarn", "orb", "gears"], ["ticks", "orb", "handwarn", "orb", "gears", "orb"]][phase - 1]
				var a: String = seq[order % seq.size()]
				order += 1
				goal = [Vector2(160, 72), Vector2(90, 84), Vector2(230, 84), Vector2(160, 104)][order % 4]
				if a == "handwarn": goal = Vector2(160, 100); position = position.move_toward(goal, 1)
				go(a, {"orb": 0.9, "ticks": 0.4, "handwarn": 1.5, "gears": 0.6}[a])
				if a == "orb": Sfx.play("charge", 0)
		"orb":     # große Kugel, zurückschlagbar
			tint = Color(0.5, 0.9, 1, 0.45 if fmod(tm, 0.16) < 0.08 else 0.0)
			if tm <= 0:
				tint.a = 0
				Sfx.play("magic")
				world.shoot("time", position + Vector2(0, -14), (pl().position - position - Vector2(0, -4)).normalized() * (70 + phase * 12), 2, false)
				go("idle", 1.9)
		"ticks":   # zwölf Stundenmarken explodieren reihum
			if tm <= 0:
				var a := n * TAU / 12 - PI / 2
				for r in ([44, 78] if phase > 1 else [60]): world.thorn(Vector2(160, 96) + Vector2(cos(a) * r * 1.35, sin(a) * r * 0.8), 0.7)
				n += 1
				tm = 0.13
				if n >= 12: go("idle", 1.4)
		"handwarn":
			position = position.move_toward(Vector2(160, 100), 90 * dt)
			hand = -PI / 2
			dirn = 1.0 if pl().position.x < 160 else -1.0
			if tm <= 0: go("hands", 3.4); Sfx.play("spin")
		"hands":
			hand += dirn * dt * (1.25 + phase * 0.25)
			for i in (2 if phase > 1 else 1):
				var v := Vector2.from_angle(hand + i * PI) * Vector2(1, 0.82)
				for r in range(18, 150, 7):
					if (position + Vector2(0, -8) + v * r).distance_to(pl().position + Vector2(0, -6)) < 7: pl().take_hit(1, position, {"block": false}); break
			if tm <= 0: go("idle", 1.2)
		"gears":
			if tm <= 0:
				if world.hazards().size() < 2:
					for x in [60, 260]: world.spawn("gear", Vector2(x, 130)); world.fx("poof", Vector2(x, 124))
				go("idle", 0.7)
		"stun":
			tint = Color(0.6, 0.8, 1, 0.25 if fmod(anim, 0.2) < 0.1 else 0.0)
			if tm <= 0: tint.a = 0; ice = phase > 1; go("idle", 0.7)
	if ice and st != "dying": tint = Color(0.4, 0.7, 0.95, 0.35)
	spr.frame = 3 if st in ["stun", "dying"] else (2 if ice else int(anim * 2) % 2)
	if light: light.enabled = st != "stun"; light.energy = 0.2 if ice else 0.45
	queue_redraw()

func on_phase() -> void: ice = true

func take(dmg: int, from: Vector2, _kb: float, how: String) -> String:
	if not alive or inv > 0: return ""
	if how == "fire" and ice and st != "zorn":
		ice = false
		tint.a = 0
		Sfx.play("boom")
		world.fx("boom", eye())
		inv = 0.3
		return "hit"
	if how == "time" and not ice and st != "zorn": stun(3.4); return hurt(3)
	if st != "stun": return deny(from)
	return hurt(dmg)

func _draw() -> void:
	super()
	draw_set_transform(Vector2.ZERO)
	if st in ["handwarn", "hands"]:
		for i in (2 if phase > 1 else 1):
			var v := Vector2.from_angle(hand + i * PI) * Vector2(1, 0.82)
			var a := Vector2(0, -8) + v * 14
			var b := Vector2(0, -8) + v * 150
			if st == "handwarn": draw_line(a, b, Color(0.6, 0.9, 1, 0.25 + 0.2 * sin(anim * 20)), 1)
			else: draw_line(a, b, Color(0.3, 0.6, 1, 0.5), 9); draw_line(a, b, Color(0.7, 0.92, 1), 5); draw_line(a, b, Color.WHITE, 2)
