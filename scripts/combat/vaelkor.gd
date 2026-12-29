class_name Vaelkor extends Boss
## Der Drahtzieher. Seine Schattenhülle zerbricht nur, wenn Kael die herabfallenden Sterne einsammelt.
const SPOTS := [Vector2(40, 60), Vector2(280, 60), Vector2(40, 140), Vector2(280, 140), Vector2(100, 146), Vector2(220, 146), Vector2(70, 100), Vector2(250, 100), Vector2(160, 142), Vector2(96, 60), Vector2(224, 60)]
const SEALS := ["fire", "water", "frost", "sand", "bolt", "orb", "ember"]
var stars := []
var got := 0
var layer: Node2D

func setup() -> void:
	make_sprite("vaelkor", 4)
	shadow = 26; kind = 2; z = 12
	position = Vector2(160, 106)
	solid = Rect2i(8, 5, 4, 2)

func eye() -> Vector2: return position + Vector2(0, -56)
func hurt_rect() -> Rect2: return Rect2(position.x - 24, position.y - 62, 48, 64)

func tick(dt: float) -> void:
	if layer == null: layer = Node2D.new(); layer.draw.connect(_stars); world.over.add_child(layer)
	boss_tick(dt)
	z = 12 + sin(anim * 1.6) * 4 if not st in ["stun", "dying"] else maxf(0, z - 50 * dt)
	match st:
		"sleep": if tm <= 0: go("idle", 0.8)
		"idle":
			if tm <= 0:
				var seq: Array = [["hands", "souls", "stars"], ["wave", "hands", "souls", "stars"], ["seals", "wave", "hands", "stars"]][phase - 1]
				var a: String = seq[order % seq.size()]
				order += 1
				go(a, {"hands": 0.4, "souls": 0.7, "stars": 11.0, "wave": 0.8, "seals": 0.8}[a])
				if a == "stars": _rain()
		"hands":
			if tm <= 0:
				world.thorn(pl().position + pl().vel * 0.4, 0.7)
				for i in phase: world.thorn(pl().position + Vector2.from_angle(randf() * TAU) * randf_range(20, 56), 0.75)
				n += 1; tm = 0.45
				if n >= 4 + phase: go("idle", 0.8)
		"souls":
			tint = Color(0.9, 0.4, 0.9, 0.4 if fmod(tm, 0.16) < 0.08 else 0.0)
			if tm <= 0:
				tint.a = 0; Sfx.play("magic")
				for i in 7: world.shoot("soul", eye() + Vector2(0, 24), Vector2.from_angle(PI * (i + 0.5 * (n % 2)) / 7.0) * (70 + phase * 8), 1, false)
				n += 1; tm = 0.6
				if n >= 2 + phase: go("idle", 0.8)
		"wave":
			tint = Color(1, 0.5, 0.6, 0.4 if fmod(tm, 0.16) < 0.08 else 0.0)
			if tm <= 0: tint.a = 0; Sfx.play("roar"); world.wave(position, 84); n += 1; tm = 0.95; if n >= phase: go("idle", 0.9)
		"seals":     # die Kraft aller sieben Siegel
			if tm <= 0:
				Sfx.play("charge", 0)
				for i in 7: world.shoot(SEALS[i], position + Vector2(0, -10), Vector2.from_angle(i * TAU / 7 + n * 0.45) * 78, 1, false)
				n += 1; tm = 0.7
				if n >= 4: go("idle", 0.8)
		"stars":
			for q in stars.duplicate():
				if pl().position.distance_to(q) < 14: stars.erase(q); got += 1; Sfx.play("save", 0); world.fx("spark", q + Vector2(0, -8))
			if fmod(anim, 1.5 - phase * 0.25) < dt: world.thorn(pl().position + pl().vel * 0.3, 0.7)
			if stars.is_empty():
				for i in 12: world.fx("spark", eye() + Vector2.from_angle(i * TAU / 12) * 30)
				Sfx.play("boom"); stun(4.4)
			elif tm <= 0: stars.clear(); Sfx.play("no"); world.wave(position, 90); go("idle", 1.0)
		"stun":
			tint = Color(1, 1, 0.7, 0.3 if fmod(anim, 0.2) < 0.1 else 0.0)
			if tm <= 0: tint.a = 0; go("idle", 0.8)
	spr.frame = 3 if st in ["stun", "dying"] else (2 if st in ["hands", "souls", "seals"] else int(anim * 2) % 2)
	if light: light.enabled = true; light.color = Color(0.8, 0.4, 1); light.energy = 0.3
	layer.queue_redraw()

func _rain() -> void:
	got = 0
	stars = SPOTS.duplicate(); stars.shuffle(); stars = stars.slice(0, 2 + phase)
	Sfx.jingle("j_secret")

func _stars() -> void:
	for q in stars:
		var a := 0.6 + 0.4 * sin(anim * 6 + q.x)
		layer.draw_line(q + Vector2(0, -120), q + Vector2(0, -8), Color(1, 0.95, 0.6, 0.16 * a), 6)
		layer.draw_circle(q + Vector2(0, -7), 9 + 2 * a, Color(1, 0.95, 0.6, 0.28))
		layer.draw_texture_rect_region(Game.tex("sprites/icons"), Rect2(q + Vector2(-8, -16 + sin(anim * 4 + q.x) * 2), Vector2(16, 16)), Rect2(Game.icons.star_shard * 16, 0, 16, 16))

func on_phase() -> void: stars.clear(); world.drop("mana_s", Vector2(160, 130))

func take(dmg: int, from: Vector2, _kb: float, _how: String) -> String:
	if not alive or inv > 0: return ""
	if st != "stun": return deny(from)
	return hurt(dmg)
