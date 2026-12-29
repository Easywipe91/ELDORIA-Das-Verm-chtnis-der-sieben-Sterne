class_name Kharum extends Boss
## Steinerner Pharao. Schlägt mit zwei Händen zu. Trifft der Erdhammer beide, stürzt sein Kopf herab.
const HOME := [Vector2(76, 78), Vector2(244, 78)]
var hands: Array[Sprite2D] = []
var hpos := [HOME[0], HOME[1]]
var cracked := [false, false]
var hi := 0
var mark := Vector2.ZERO

func setup() -> void:
	make_sprite("kharum", 3)
	shadow = 0; kind = 2
	position = Vector2(160, 62)
	solid = Rect2i(8, 0, 4, 3)
	for i in 2:
		var s := Sprite2D.new()
		s.texture = Game.tex("sprites/kharum_hand"); s.hframes = 3; s.z_index = 1
		s.flip_h = i == 1
		add_child(s); hands.append(s)

func eye() -> Vector2: return position + Vector2(0, -34)
func hurt_rect() -> Rect2: return Rect2(position.x - 22, position.y - 48, 44, 50)

func tick(dt: float) -> void:
	boss_tick(dt)
	var home_y := 104.0 if st in ["stun", "dying"] else 62.0 + sin(anim * 1.5) * 2
	position.y = move_toward(position.y, home_y, dt * (160 if st == "stun" else 60))
	match st:
		"sleep": if tm <= 0: go("idle", 0.6)
		"idle":
			for i in 2: hpos[i] = hpos[i].move_toward(HOME[i], 90 * dt)
			if tm <= 0:
				var seq: Array = [["hand", "hand", "seeds"], ["hand", "hand", "wave", "seeds"], ["hand", "hand", "wave", "summon", "seeds"]][phase - 1]
				var a: String = seq[order % seq.size()]
				order += 1
				if a == "hand": hi = 1 if cracked[0] else (0 if cracked[1] else (0 if pl().position.x < 160 else 1))
				go(a, {"hand": 1.0, "seeds": 0.7, "wave": 0.3, "summon": 0.6}[a])
		"hand":     # Schatten folgt Kael, dann Schlag
			mark = mark.move_toward(pl().position, 130 * dt) if tm > 0.3 and mark != Vector2.ZERO else (pl().position if mark == Vector2.ZERO else mark)
			hpos[hi] = hpos[hi].move_toward(mark + Vector2(0, -46), 260 * dt)
			if tm <= 0:
				hpos[hi] = mark
				world.shake(6); Sfx.play("boom"); world.fx("ring", mark)
				if pl().position.distance_to(mark) < 21: pl().take_hit(int(d.damage), mark, {"block": false})
				if phase > 1: world.wave(mark, 80)
				go("down", 2.0 if phase < 3 else 1.7)
		"down": if tm <= 0: mark = Vector2.ZERO; go("idle", 0.5)
		"seeds":
			tint = Color(1, 0.9, 0.4, 0.45 if fmod(tm, 0.16) < 0.08 else 0.0)
			if tm <= 0:
				tint.a = 0; Sfx.play("magic")
				var a := (pl().position + Vector2(0, -7) - eye()).angle()
				for i in range(-1 - phase, 2 + phase): world.shoot("sand", eye() + Vector2(0, 12), Vector2.from_angle(a + i * 0.24) * 96, 1, false)
				go("idle", 0.9)
		"wave":     # Stachelreihen wandern durch den Raum
			if tm <= 0:
				var gap := randi_range(3, 7)
				for y in range(5, 10): if y != gap + 1 and y != gap + 2: world.thorn(Vector2(24 + n * 34, y * 16 + 12), 0.7)
				n += 1; tm = 0.22
				if n >= 9: go("idle", 1.2)
		"summon":
			if tm <= 0:
				if world.foes().size() < 3: for x in [40, 280]: world.spawn("scarab", Vector2(x, 140)); world.fx("poof", Vector2(x, 134))
				go("idle", 0.5)
		"stun":
			tint = Color(1, 0.95, 0.7, 0.3 if fmod(anim, 0.2) < 0.1 else 0.0)
			if tm <= 0: tint.a = 0; cracked = [false, false]; go("idle", 0.8)
	spr.frame = 2 if st in ["stun", "dying"] else (1 if st == "seeds" else 0)
	for i in 2:
		hands[i].position = hpos[i] - position + Vector2(0, -14)
		hands[i].frame = 2 if cracked[i] else (1 if (st in ["hand", "down"] and hi == i) else 0)
	if light: light.enabled = st != "stun"
	queue_redraw()

func hammered(p: Vector2) -> void:
	if st != "down" or cracked[hi] or hpos[hi].distance_to(p) > 32: return
	cracked[hi] = true
	world.fx("boom", hpos[hi]); Sfx.play("die")
	mark = Vector2.ZERO
	if cracked[0] and cracked[1]: stun(4.6)
	else: go("idle", 0.7)

func on_phase() -> void: cracked = [false, false]; mark = Vector2.ZERO

func take(dmg: int, from: Vector2, _kb: float, _how: String) -> String:
	if not alive or inv > 0: return ""
	if st != "stun": return deny(from)
	return hurt(dmg)

func _draw() -> void:
	draw_set_transform(Vector2.ZERO)
	if st == "hand" and mark != Vector2.ZERO:
		draw_set_transform(mark - position, 0, Vector2(1, 0.55))
		draw_circle(Vector2.ZERO, 20 * clampf(1.2 - tm, 0.4, 1), Color(0.1, 0.02, 0.05, 0.5))
