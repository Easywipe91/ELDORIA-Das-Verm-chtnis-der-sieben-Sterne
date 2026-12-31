class_name Astraios extends Boss
## Prüfer der Sterne. Seine Aura wechselt zwischen Feuer, Frost und Schatten und bricht nur am Gegenstück.
const WEAK := {"fire": ["frost"], "frost": ["fire"], "shadow": ["light", "nova"]}
const COL := {"fire": Color(1, 0.5, 0.2), "frost": Color(0.5, 0.85, 1), "shadow": Color(0.65, 0.3, 1)}
var aura := "fire"
var shell := 1                # so oft muss das Gegenstück noch treffen
var goal := Vector2(160, 76)

func setup() -> void:
	make_sprite("astraios", 4)
	shadow = 16; kind = 2; z = 8
	position = goal

func eye() -> Vector2: return position + Vector2(0, -50 - z)
func hurt_rect() -> Rect2: return Rect2(position.x - 17, position.y - 58 - z, 34, 60 + z)
func up() -> bool: return not st in ["stun", "dying"]
func _next() -> void:
	aura = {"fire": "frost", "frost": "shadow", "shadow": "fire"}[aura]; shell = mini(phase, 2)

func tick(dt: float) -> void:
	boss_tick(dt)
	z = 8 + sin(anim * 2) * 3 if up() else maxf(0, z - 40 * dt)
	if up(): position = position.move_toward(goal, (30 + phase * 7) * dt)
	match st:
		"sleep": if tm <= 0: go("idle", 0.8)
		"idle":
			if position.distance_to(goal) < 4: goal = Vector2(randf_range(60, 260), randf_range(74, 108))
			if tm <= 0:
				order += 1
				if order % 4 == 0: go("stars", 0.4)
				else: go(aura, {"fire": 0.6, "frost": 0.4, "shadow": 0.4}[aura])
		"fire":
			if tm <= 0:
				Sfx.play("magic")
				var a := (pl().position + Vector2(0, -7) - eye()).angle()
				for i in range(-1 - phase, 2 + phase): world.shoot("ember", eye() + Vector2(0, 14), Vector2.from_angle(a + i * 0.22) * (88 + n * 14), 1, false)
				n += 1; tm = 0.55
				if n >= 1 + phase: go("idle", 1.3)
		"frost":
			if tm <= 0:
				for i in 6: world.thorn(pl().position + Vector2.from_angle(i * TAU / 6 + n * 0.5) * (8 + n * 16.0), 0.72)
				n += 1; tm = 0.42
				if n >= 2 + phase: go("idle", 1.2)
		"shadow":
			if n == 0:
				modulate.a = maxf(0.05, tm / 0.4)
				if tm <= 0:
					position = (pl().position + Vector2(randf_range(-70, 70), -58)).clamp(Vector2(40, 76), Vector2(280, 130)); goal = position
					modulate.a = 1; world.fx("poof", eye()); n = 1; tm = 0.5
			elif tm <= 0:
				Sfx.play("magic")
				var k := 7 + phase
				for i in k: world.shoot("soul", position + Vector2(0, -14), Vector2.from_angle(i * TAU / k + n * 0.3) * 72, 1, false)
				n += 1; tm = 0.6
				if n >= 1 + phase: go("idle", 1.3)
		"stars":      # Sternbild aus fünf Zacken um Kael
			if tm <= 0:
				if n == 0: world.wave(position, 80); Sfx.play("roar")
				world.thorn(Vector2(randf_range(30, 290), randf_range(60, 152)), 0.7); world.thorn(pl().position, 0.75)
				n += 1; tm = 0.3
				if n >= 4 + phase * 2: go("idle", 1.4)
		"stun":
			tint = Color(1, 0.95, 0.75, 0.3 if fmod(anim, 0.2) < 0.1 else 0.0)
			if tm <= 0: tint.a = 0; _next(); go("idle", 0.9)
	spr.frame = 3 if not up() else (2 if st in ["fire", "frost", "stars"] else int(anim * 2) % 2)
	if light: light.enabled = true; light.color = COL[aura] if up() else Color.WHITE; light.energy = 0.55
	queue_redraw()

func on_phase() -> void: modulate.a = 1; _next(); world.drop("mana_s", world.near_free(Vector2(160, 126)))

func take(dmg: int, from: Vector2, _kb: float, how: String) -> String:
	if not alive or inv > 0: return ""
	if st == "stun": return hurt(dmg)
	if how in WEAK[aura] and st != "zorn":
		shell -= 1; inv = 0.3; flash = 0.08; Sfx.play("coin"); world.fx("ring", position)
		if shell <= 0: modulate.a = 1; stun(4.4)
		return "hit"
	return deny(from)

func _draw() -> void:
	super()
	if not up(): return
	draw_set_transform(Vector2(0, -28 - z), 0, Vector2(0.8, 1))
	for i in 12:
		var a := anim * 1.5 + i * TAU / 12
		draw_circle(Vector2.from_angle(a) * (38 + 3 * sin(anim * 4 + i)), 3.5 + sin(anim * 3 + i * 2), Color(COL[aura], 0.55))
	for i in shell: draw_arc(Vector2.ZERO, 40 + i * 5, 0, TAU, 40, Color(COL[aura], 0.5), 1.5)
