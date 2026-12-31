class_name Companion extends Actor
## Begleiter: folgt Kael auf seiner Spur und hilft mit einer eigenen Fähigkeit.
var id := ""
var trail: Array[Vector2] = []
var dist := 0.0
var cd := 6.0
var act := 0.0
var sniffed := {}
var abstand := 23.0
var steht := false

func _init(i: String) -> void:
	id = i; kind = 2; hw = 3
	if id != "elira": cd = 1.5
	if id == "dog": make_sprite("dog", 2)
	else: make_sprite(Game.npcs[id].look if Game.npcs.has(id) else id, 9, 3)

func tick(dt: float) -> void:
	base_tick(dt)
	cd -= dt; act = maxf(0, act - dt)
	var p: Player = world.player
	if trail.is_empty() or trail.back().distance_to(p.position) > 5: trail.append(p.position)
	if trail.size() > 60: trail.pop_front()
	var gap := position.distance_to(p.position)
	var going := false
	if gap > 150: position = p.position - p.face * 14; trail.clear()
	elif gap > abstand and not steht and not trail.is_empty():
		var t := trail[0]
		var sp := 76.0 + maxf(0, gap - 30) * 3
		var was := position
		position = position.move_toward(t, sp * dt); going = true
		if (t - was).length() > 1: face = four(t - was, face)
		if position.distance_to(t) < 3: trail.pop_front()
		dist += position.distance_to(was)
	else: while trail.size() > 4: trail.pop_front()
	_help(p)
	if id == "dog":
		spr.frame = int(dist / 5) % 2 if going else 0
		if face.x != 0: spr.scale.x = face.x
	else:
		var c := walk_frame(dist) if going else (22 if fmod(dist + cd, 3.1) < 0.1 else 0)
		if act > 0: c = 15 if id in ["elira", "eldrin"] else 11
		spr.frame_coords = Vector2i(c, dir_row()); spr.scale.x = -1 if face.x < 0 else 1

func _help(p: Player) -> void:
	match id:
		"elira":
			if cd <= 0 and Game.s.hp <= int(Game.s.max_hp) / 2 and p.state != Player.S.DEAD:
				cd = 25; act = 0.6; Game.heal(4); Sfx.play("heal"); Game.toast.emit(Game.t("comp_heal"))
				for i in 6: world.fx("spark", p.position + Vector2(randf_range(-9, 9), randf_range(-18, 0)))
		"liora":
			if cd <= 0:
				cd = 0.4
				var b = null
				for e in world.foes(): if not e is Boss and e.d.ai != "sentry" and e.position.distance_to(position) < 95 and (b == null or e.position.distance_to(position) < b.position.distance_to(position)): b = e
				if b:
					var v: Vector2 = b.hurt_rect().get_center() + Vector2(0, 7) - position
					face = four(v); act = 0.25; cd = 2.4; Sfx.play("swing"); world.shoot("knife", position, v.normalized() * 190, 3 + int(Game.s.ng) * 2, true)
		"eldrin":
			if cd <= 0:
				cd = 0.4
				var b = null
				for e in world.foes(): if not e is Boss and e.d.ai != "sentry" and e.position.distance_to(position) < 100 and (b == null or e.position.distance_to(position) < b.position.distance_to(position)): b = e
				if b: var v: Vector2 = b.hurt_rect().get_center() + Vector2(0, 7) - position; face = four(v); act = 0.4; cd = 3.4; Sfx.play("magic"); world.shoot("lorb", position, v.normalized() * 130, 4, true)
		"dog":      # holt Beute und zeigt Verborgenes an
			for f in world.ents.get_children(): if f is Fx and f.pickup() and f.t > 0.6 and f.position.distance_to(p.position) < 80: f.position = f.position.move_toward(p.position, 3)
			for q in world.secrets_near(70): if not sniffed.has(q.tile): sniffed[q.tile] = true; Game.toast.emit(Game.t("comp_sniff")); Sfx.play("charge", 0); world.fx("ring", q.position)
