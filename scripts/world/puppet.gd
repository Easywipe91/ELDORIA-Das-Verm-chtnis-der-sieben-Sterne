class_name Puppet extends Actor
## Figur in einer gespielten Szene.
const DIR := {"n": Vector2.UP, "s": Vector2.DOWN, "w": Vector2.LEFT, "e": Vector2.RIGHT}
var going := false
var goal := Vector2.ZERO
var way: Array[Vector2] = []     # Wegpunkte um Hindernisse herum
var sp := 48.0
var dist := 0.0
var an := randf() * 3
var pose := -1
var hop := 0.0
var gone := false
var emote := ""
var emote_t := 0.0
var look := ""
var src: Prop = null

func _init(l: String) -> void:
	look = l; kind = 3
	if l == "dog": make_sprite("dog", 2)
	elif Game.is_figure(l): make_sprite(l, 9, 3)
	else: make_sprite(l, 3)
	if l == "fuerst": spr.scale = Vector2(1.25, 1.25); shadow = 9

func go(p: Vector2, s: float) -> void:
	way = world.route(position, p); goal = way.pop_front(); going = true; pose = -1
	var l := position.distance_to(goal); var q := goal
	for w in way: l += q.distance_to(w); q = w
	sp = clampf(l / 3.5, s, maxf(s, 95.0))      # weite Wege im Laufschritt
func jump() -> void: hop = 0.36

func tick(dt: float) -> void:
	base_tick(dt)
	an += dt; emote_t = maxf(0, emote_t - dt); hop = maxf(0, hop - dt)
	z = sin(hop / 0.36 * PI) * 9 if hop > 0 else 0.0
	if going:
		var d := goal - position
		if d.length() > 1: face = four(d, face)
		position = position.move_toward(goal, sp * dt); dist += sp * dt
		if position.distance_to(goal) < 0.5:
			if way.is_empty(): going = false
			else: goal = way.pop_front()
	if not smooth:
		spr.frame = int(dist / 5) % 2 if going else (int(an * 3) % 2 if look == "dog" else 0)
		if face.x != 0 and look == "dog": spr.scale.x = face.x
	else:
		var c := walk_frame(dist) if going else (pose if pose >= 0 else (22 if fmod(an, 3.7) < 0.13 else (21 if fmod(an, 1.7) < 0.75 else 0)))
		spr.frame_coords = Vector2i(c, dir_row()); spr.scale.x = absf(spr.scale.x) * (-1 if face.x < 0 else 1)
	queue_redraw()

func _draw() -> void:
	super()
	draw_set_transform(Vector2.ZERO)
	if emote_t > 0:
		var p := Vector2(0, -37 - z - 3 * minf(1, (1.4 - emote_t) * 6))
		draw_circle(p, 7.5, Color("0c0a18")); draw_circle(p, 6.5, Color("fff8e8"))
		draw_string(UiBase.big, p + Vector2(-8, 6), emote, HORIZONTAL_ALIGNMENT_CENTER, 16, 19, Color("c03050") if emote in ["!", "♥"] else Color("302848"))
