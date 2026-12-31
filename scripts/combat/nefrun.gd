class_name Nefrun extends Boss
## Vergessener König. In der Finsternis unberührbar. Brennen genug Schalen, muss er sich zeigen.
var goal := Vector2(160, 76)
var prey: Prop = null          # Schale, die er löschen will
var dash := Vector2.ZERO

func setup() -> void:
	make_sprite("nefrun", 4)
	shadow = 15; kind = 2; z = 6
	position = Vector2(160, 76)

func eye() -> Vector2: return position + Vector2(0, -40)
func hurt_rect() -> Rect2: return Rect2(position.x - 15, position.y - 48 - z, 30, 50 + z)
func bowls() -> Array: return world.props.filter(func(p): return p.type == "brazier")
func lit() -> Array: return bowls().filter(func(p): return p.on)
func need() -> int: return [2, 3, 4][phase - 1]

func tick(dt: float) -> void:
	boss_tick(dt)
	var up: bool = not st in ["stun", "dying"]
	z = 6 + sin(anim * 2) * 2 if up else maxf(0, z - 30 * dt)
	spr.modulate.a = move_toward(spr.modulate.a, 1.0 if not up else 0.45 + 0.13 * lit().size(), dt * 2)
	if up and st != "zorn" and lit().size() >= need(): dash = Vector2.ZERO; prey = null; stun(5.2); return
	if up and st != "scythe": position = position.move_toward(goal, (26 + phase * 6) * dt)
	match st:
		"sleep": if tm <= 0: go("idle", 0.6)
		"idle":
			if position.distance_to(goal) < 4: goal = Vector2(randf_range(80, 240), randf_range(70, 120))
			if tm <= 0:
				var seq: Array = [["scythe", "hands", "snuff"], ["hands", "scythe", "scythe", "snuff"], ["court", "scythe", "hands", "scythe", "snuff"]][phase - 1]
				var a: String = seq[order % seq.size()]
				order += 1
				if a == "snuff" and lit().is_empty(): a = "hands"
				go(a, {"scythe": 0.75, "hands": 0.3, "snuff": 6.0, "court": 0.7}[a])
				if a == "snuff": prey = lit().pick_random(); goal = prey.position + Vector2(0, 14)
		"scythe":
			if n == 0:
				tint = Color(0.6, 1, 0.9, 0.45 if fmod(tm, 0.16) < 0.08 else 0.0)
				if tm <= 0: tint.a = 0; n = 1; tm = 0.75; dash = (pl().position - position).normalized() * (190 + phase * 15); Sfx.play("swing")
			else:
				position = (position + dash * dt).clamp(Vector2(30, 50), Vector2(290, 154))
				if pl().position.distance_to(position) < 22: pl().take_hit(int(d.damage), position)
				if tm <= 0: dash = Vector2.ZERO; goal = position; go("idle", 1.1)
		"hands":
			if tm <= 0:
				for i in 3 + phase: world.thorn(pl().position + Vector2.from_angle(i * TAU / (3 + phase) + n) * (n * 17.0), 0.7)
				n += 1; tm = 0.5
				if n >= 2 + phase: go("idle", 1.0)
		"snuff":      # schwebt zu einer Schale; ein Treffer mit Feuer hält sie am Leben
			if prey == null or not prey.on: go("idle", 0.4)
			elif position.distance_to(goal) < 5: prey.light_up(false); Sfx.play("no"); world.fx("poof", prey.position + Vector2(0, -18)); prey = null; goal = Vector2(160, 90); go("idle", 0.8)
			elif tm <= 0: prey = null; go("idle", 0.5)
		"court":
			if tm <= 0:
				if world.foes().size() < 3: for x in [60, 260]: world.spawn("skeleton", Vector2(x, 130)); world.fx("poof", Vector2(x, 124))
				go("idle", 0.6)
		"stun":
			tint = Color(1, 0.95, 0.6, 0.3 if fmod(anim, 0.2) < 0.1 else 0.0)
			if tm <= 0: tint.a = 0; _dark(); go("idle", 0.8)
	spr.frame = 3 if not up else (2 if st in ["scythe", "hands", "court"] and n == 0 else int(anim * 2) % 2)
	if light: light.enabled = true; light.color = Color(0.5, 1, 0.85); light.energy = 0.35
	queue_redraw()

func _dark() -> void: for p in bowls(): p.light_up(false)
func on_phase() -> void: _dark(); dash = Vector2.ZERO; prey = null; world.drop("mana_s", world.near_free(Vector2(160, 126)))

func take(dmg: int, from: Vector2, _kb: float, _how: String) -> String:
	if not alive or inv > 0: return ""
	return hurt(dmg) if st == "stun" else deny(from)
