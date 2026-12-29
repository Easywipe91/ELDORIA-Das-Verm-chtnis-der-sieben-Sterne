class_name Critter extends Actor
## Zahmes Tier: grast, läuft vor Kael weg, bleibt im Gatter. Hühner und Katzen streunen nur herum.
var id := ""
var safe := false
var home := Vector2.ZERO
var tm := randf() * 2
var dir := Vector2.ZERO
var an := randf() * 3
var dash := 0.0             # in die Enge getrieben: bricht Richtung Gatter aus
const SHEETS := {"sheep": [4, 7], "hen": [3, 4], "cat": [3, 5], "goat": [4, 7], "frog": [3, 4], "camel": [3, 9], "duck": [3, 4]}

func _init(i: String) -> void:
	id = i; kind = 1; hw = 5; bh = 6
	make_sprite(i, SHEETS[i][0]); shadow = SHEETS[i][1]

func tick(dt: float) -> void:
	base_tick(dt)
	tm -= dt; an += dt
	var p = position - world.player.position
	var herd: bool = world.m.has("herd") and id in ["sheep", "goat"]
	var sp := 14.0
	var gate = Vector2(world.m.herd.gate[0], world.m.herd.gate[1]) * 16 + Vector2(8, 8) if herd else Vector2.ZERO
	if herd and not safe and position.distance_to(gate) < 50 and (position.y > gate.y + 2 or absf(position.x - gate.x) < 14) and Game.flag("m_hirt"):      # sieht das Heu und läuft von selbst hinein
		var q: Vector2 = gate if position.y > gate.y + 3 else gate - Vector2(0, 40)
		dir = (q - position).normalized(); sp = 46.0; tm = 0.3; home = position
	elif herd and dash > 0: dash -= dt; dir = (gate - position).normalized(); sp = 58.0; home = position
	elif herd and not safe and p.length() < 44: dir = p.normalized(); sp = 62.0; tm = 0.25; home = position
	elif not herd and p.length() < 20 and id != "camel": dir = p.normalized(); sp = 50.0; tm = 0.4
	elif tm <= 0:
		tm = randf_range(0.8, 2.6); dir = Vector2.ZERO if randf() < 0.6 else Vector2.from_angle(randf() * TAU)
		if position.distance_to(home) > (20.0 if safe else 60.0): dir = (home - position).normalized()
	var was := position
	if dir != Vector2.ZERO:
		if move(dir * sp * dt):
			if herd and not safe and sp > 50 and dash <= 0: dash = 1.1
			elif position.distance_to(was) < 0.05: dir = dir.rotated(1.2)
	if safe and not world.story.inside(world.m.herd.pen, position): position = was; dir = -dir
	if safe and home.distance_to(position) > 20: home = position
	var moving := position.distance_to(was) > 0.05
	spr.frame = 1 + int(an * (9 if sp > 30 else 4)) % 2 if moving else (3 if id in ["sheep", "goat"] and fmod(an, 4) > 2 else 0)
	if absf(dir.x) > 0.1: spr.scale.x = signf(dir.x)
