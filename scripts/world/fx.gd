class_name Fx extends Node2D
## Kurzlebige Effekte und einsammelbare Dinge.
var world
var type := ""
var t := 0.0
var vel := Vector2.ZERO
var z := 0.0
var vz := 0.0
var spr: Sprite2D
var hit := false
static var dmg := 1
var delay := 0.6
static var skin := "thorn"      # Stacheln, Eiszapfen oder Wasserstrahl
const ANIM := {"poof": [4, 0.35], "spark": [3, 0.18], "boom": [4, 0.4]}

func _init(ty: String, p: Vector2) -> void:
	type = ty; position = p
	if ANIM.has(ty): _mk(ty, ANIM[ty][0]); z_index = 5
	elif ty in ["heart", "coin"] or Game.items.has(ty) and ty != "bomb":
		_mk("icons", Game.icons.size()); spr.frame = Game.icons[ty]; spr.scale = Vector2(0.7, 0.7)
		vz = 70; vel = Vector2.from_angle(randf() * TAU) * 22
	elif ty == "bomb": _mk("icons", Game.icons.size()); spr.frame = Game.icons.bomb; spr.offset.y = -6
	elif ty == "thorn": _mk(skin, 3); spr.offset.y = -13

func _mk(n: String, hf: int) -> void:
	spr = Sprite2D.new(); spr.texture = Game.tex("sprites/" + n); spr.hframes = hf; add_child(spr)

func pickup() -> bool: return vz != 0 or z > 0 or (type in ["heart", "coin"] or (Game.items.has(type) and type != "bomb"))

func tick(dt: float) -> void:
	t += dt
	if ANIM.has(type):
		if t >= ANIM[type][1]: queue_free()
		else: spr.frame = int(t / ANIM[type][1] * ANIM[type][0])
	elif type == "ring":
		queue_redraw()
		if t > 0.35: queue_free()
	elif type == "wave":
		queue_redraw()
		var r := t * vel.x
		var q: Vector2 = (world.player.position + Vector2(0, -4) - position) * Vector2(1, 1.35)
		if not hit and absf(q.length() - r) < 5: hit = world.player.take_hit(1, position, {"block": false}) != ""
		if t > 2.4: queue_free()
	elif type == "drop":
		position += vel * dt; vel.y += 180 * dt
		if vel == Vector2.ZERO or t < dt * 1.5: vel = Vector2(randf_range(-20, 20), -60)
		if t > 0.45: queue_free()
		queue_redraw()
	elif type == "ghost":
		modulate.a = 0.45 - t * 2.2
		if t > 0.2: queue_free()
	elif type == "leaf":
		position += vel * dt; vel.y += 160 * dt
		if t > 0.5: queue_free()
		queue_redraw()
	elif type == "bomb":
		spr.modulate = Color(2, 1, 1) if fmod(t, 0.3 if t < 0.9 else 0.12) < 0.06 else Color.WHITE
		if t > 1.4: world.explode(position); queue_free()
	elif type == "thorn":
		if t < delay: spr.frame = 0; spr.scale = Vector2.ONE * (0.6 + 0.4 * t / delay)
		elif t < delay + 0.45:
			spr.frame = 1 if t < delay + 0.06 or t > delay + 0.38 else 2
			if not hit and t < delay + 0.3 and Rect2(position.x - 8, position.y - 7, 16, 10).has_point(world.player.position + Vector2(0, -2)):
				hit = world.player.take_hit(1, position + Vector2(0, 3), {"block": false}) != ""
		else: queue_free()
	elif pickup():
		if vz != 0 or z > 0:
			z += vz * dt; vz -= 260 * dt
			var np := position + vel * dt
			if world.free_at(np, 3, 4, 1): position = np
			if z <= 0: z = 0; vz = 0
			spr.position.y = -4 - z
		elif t > 9: visible = fmod(t, 0.2) < 0.1
		if t > 11: queue_free()
		if t > 0.3 and world.player.position.distance_to(position) < 13 and world.player.state != Player.S.DEAD: _collect()

func _collect() -> void:
	match type:
		"heart": Game.heal(2); Sfx.play("heal")
		"coin": Game.s.coins = int(Game.s.coins) + 1; Sfx.play("coin")
		_:
			if not Game.give(type): return
			Sfx.play("pickup"); Game.toast.emit("+ " + Game.t("i_" + type))
	queue_free()

func _draw() -> void:
	if type == "ring":
		draw_set_transform(Vector2.ZERO, 0, Vector2(1, 0.6))
		draw_arc(Vector2.ZERO, 10 + t * 75, 0, TAU, 32, Color(1, 0.9, 0.7, 1 - t * 2.8), 3)
	elif type == "wave":
		draw_set_transform(Vector2.ZERO, 0, Vector2(1, 0.74))
		draw_arc(Vector2.ZERO, t * vel.x, 0, TAU, 48, Color(0.3, 0.6, 1, 0.5), 8)
		draw_arc(Vector2.ZERO, t * vel.x, 0, TAU, 48, Color(0.85, 0.96, 1, 0.95), 3)
	elif type == "drop": draw_rect(Rect2(0, 0, 2, 2), Color(0.7, 0.9, 1))
	elif type == "leaf": draw_rect(Rect2(0, 0, 2, 2), Color(0.45, 0.72, 0.3))
