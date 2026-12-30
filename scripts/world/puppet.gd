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
var isst := false
var hop := 0.0
var gone := false
var emote := ""
var emote_t := 0.0
var look := ""
var src: Prop = null
var flug := -1.0             # Zeit im Wegschleudern
var from := Vector2.ZERO
var liegt := false
var satz := false            # kleiner Satz statt Sturz
var kopf: Sprite2D = null    # im Bett sieht man nur den Kopf
const FLUG := 0.62

func fling(p: Vector2) -> void: from = position; goal = p; flug = 0.0; going = true; pose = 16; way.clear(); face = four(from - p, face); z_index = 0
func hop_to(p: Vector2) -> void: fling(p); satz = true; flug = FLUG * 0.4; from = position
func aufstehen(p: Vector2) -> void: position.y -= 15; var ab := position; hop_to(p); flug = 0.0; face = four(p - ab, face); z_index = 2      # setzt sich im Bett auf und springt von dort herunter
func lie(on: bool) -> void:
	liegt = on; pose = 22 if on else -1
	spr.rotation = (PI / 2 * (1 if spr.scale.x > 0 else -1)) if on else 0.0
	if not on: spr.position = Vector2.ZERO
func bed(on: bool) -> void:
	spr.visible = not on; shadow = 0 if on else 7
	if kopf: kopf.queue_free(); kopf = null
	if on:
		kopf = Sprite2D.new(); kopf.texture = spr.texture; kopf.region_enabled = true; kopf.region_rect = Rect2(22 * 32, 0, 32, 16); kopf.position = Vector2(0, -39); add_child(kopf); z_index = 2
	else: z_index = 0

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
	if flug >= 0:
		flug += dt; var u := minf(1, flug / FLUG)
		if satz:
			u = clampf((flug / FLUG - 0.4) / 0.6, 0, 1); position = from.lerp(goal, u); z = sin(u * PI) * 9; spr.frame_coords = Vector2i(3 if u > 0 else 0, dir_row()); spr.scale.x = -1 if face.x < 0 else 1
			if u >= 1: flug = -1; going = false; satz = false; z = 0; pose = -1; z_index = 0
			queue_redraw(); return
		position = from.lerp(goal, 1 - pow(1 - u, 1.6)); z = sin(u * PI) * 26
		spr.rotation = u * TAU * 1.25 * (-1 if goal.x < from.x else 1); spr.frame_coords = Vector2i(16, dir_row())
		if u >= 1:
			flug = -1; going = false; z = 0; lie(true); world.shake(5); Sfx.play("hit")
			for i in 4: world.fx("poof", position + Vector2(randf_range(-12, 12), randf_range(-3, 3)))
		queue_redraw(); return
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
		var c := walk_frame(dist) if going else (pose if pose >= 0 else ((14 if fmod(an, 0.9) < 0.45 else 0) if isst else (22 if fmod(an, 3.7) < 0.13 else (21 if fmod(an, 1.7) < 0.75 else 0))))
		spr.frame_coords = Vector2i(c, dir_row()); spr.scale.x = absf(spr.scale.x) * (-1 if face.x < 0 else 1)
	queue_redraw()

func _draw() -> void:
	super()
	draw_set_transform(Vector2.ZERO)
	if kopf and kopf.visible:      # schläft: kleine z steigen auf
		for i in 3:
			var u := fmod(an * 0.4 + i / 3.0, 1.0)
			draw_string(UiBase.big, Vector2(7 + u * 9 + sin(an * 2 + i) * 1.5, -46 - u * 20), "z", HORIZONTAL_ALIGNMENT_LEFT, -1, 9 + int(u * 8), Color(0.85, 0.92, 1, sin(u * PI)))
	if emote_t > 0:
		var p := Vector2(0, -37 - z - 3 * minf(1, (1.4 - emote_t) * 6))
		draw_circle(p, 7.5, Color("0c0a18")); draw_circle(p, 6.5, Color("fff8e8"))
		if emote == "♥":      # die Schrift kennt kein Herz
			draw_texture_rect_region(Game.tex("sprites/hearts"), Rect2(p - Vector2(4.5, 3.6), Vector2(9, 8)), Rect2(18, 0, 9, 8))
		else: draw_string(UiBase.big, p + Vector2(-8, 6), emote, HORIZONTAL_ALIGNMENT_CENTER, 16, 19, Color("c03050") if emote in ["!", "♥"] else Color("302848"))
