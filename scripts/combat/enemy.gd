class_name Enemy extends Actor
## Normale Gegner. Werte aus data/enemies.json, Verhalten je "ai".
const HUMAN := ["skeleton", "archer", "guard", "mage"]
var id := ""
var d := {}
var hp := 1
var st := "idle"
var tm := 0.0
var home := Vector2.ZERO
var aim := Vector2.DOWN
var alive := true
var inv := 0.0
var wander := Vector2.ZERO
var anim := 0.0
var struck := false
var shield_spr: Sprite2D

func setup(i: String) -> void:
	id = i
	d = Game.enemies[i]
	hp = int(ceilf(d.hp * [0.75, 1.0, 1.35][int(Game.s.diff)]))
	tm = randf_range(0.4, 1.1)
	if d.get("flying", false): kind = 2; z = 12
	if id in HUMAN: make_sprite(id, 4, 3)
	elif id == "mini": make_sprite("mini", 3); hw = 9; bh = 9; shadow = 13
	elif id == "bat": make_sprite("bat", 2)
	elif id == "wolf": make_sprite("wolf", 3); shadow = 9; hw = 7
	else: make_sprite("slime", 3)
	if id in ["guard", "mini"]:
		shield_spr = Sprite2D.new()
		if id == "mini": shield_spr.texture = Game.tex("sprites/mini_shield")
		else: shield_spr.texture = Game.tex("sprites/icons"); shield_spr.hframes = Game.icons.size(); shield_spr.frame = Game.icons.iron_shield; shield_spr.scale = Vector2(0.8, 0.8)
		add_child(shield_spr)

func hurt_rect() -> Rect2:
	var h := {"mini": 32.0, "wolf": 12.0, "slime": 11.0, "bat": 9.0}.get(id, 17.0) as float
	return Rect2(position.x - hw - 2, position.y - h - z, hw * 2 + 4, h)

func go(s: String, time: float) -> void: st = s; tm = time; struck = false
func to_p() -> Vector2: return world.player.position - position
func sees() -> bool: return to_p().length() < d.sight and world.player.state != Player.S.DEAD
func telegraph(on: bool) -> void: tint = Color(1, 0.35, 0.25, 0.55 if on and fmod(tm, 0.14) < 0.07 else 0.0)

func tick(dt: float) -> void:
	base_tick(dt)
	inv = maxf(0, inv - dt)
	tm -= dt
	anim += dt
	if knock.length() < 60 and world.age > 0.5: call("_ai_" + d.ai, dt)
	_touch()
	_visual()

func _touch() -> void:
	if st in ["stun", "gone"]: return
	if hurt_rect().grow(-2).intersects(world.player.hurt_rect()):
		var r: String = world.player.take_hit(int(d.damage), position, {"block": st != "charge"})
		if r == "block": knock = -to_p().normalized() * 130
		elif r == "hit" and id == "bat": go("flee", 0.9)

func _roam(dt: float, sp := 0.35) -> void:
	if tm <= 0:
		tm = randf_range(0.6, 1.8)
		wander = Vector2.ZERO if randf() < 0.4 else Vector2.from_angle(randf() * TAU)
		if position.distance_to(home) > 48: wander = (home - position).normalized()
	if wander != Vector2.ZERO:
		face = four(wander)
		if move(wander * d.speed * sp * dt): wander = -wander

# Schleim: ducken, dann springen
func _ai_hop(dt: float) -> void:
	match st:
		"idle":
			z = 0
			if tm <= 0:
				aim = to_p().normalized() if sees() else ((home - position).normalized() if position.distance_to(home) > 40 else Vector2.from_angle(randf() * TAU))
				go("crouch", 0.38)
		"crouch":
			telegraph(sees())
			if tm <= 0: tint.a = 0; go("hop", 0.42)
		"hop":
			z = sin(clampf(1 - tm / 0.42, 0, 1) * PI) * 13
			move(aim * d.speed * dt)
			if tm <= 0: z = 0; go("idle", randf_range(0.35, 0.8))

# Wolf: umkreisen, ducken, anspringen
func _ai_lunge(dt: float) -> void:
	match st:
		"idle":
			if sees(): go("stalk", randf_range(0.5, 1.2))
			else: _roam(dt)
		"stalk":
			var v := to_p().normalized()
			if to_p().length() < 46: v = v.rotated(1.4)
			face = four(to_p())
			move(v * d.speed * dt)
			if not sees(): go("idle", 1)
			elif tm <= 0 and to_p().length() < 72: aim = to_p().normalized(); go("wind", 0.42)
		"wind":
			telegraph(true)
			move(-aim * 14 * dt)
			if tm <= 0: tint.a = 0; go("dash", 0.34)
		"dash":
			if move(aim * 200 * dt): tm = 0
			if tm <= 0: go("rest", 0.7)
		"rest": if tm <= 0: go("stalk", randf_range(0.4, 1.0))

# Fledermaus: flattert, stößt herab, flieht kurz
func _ai_flutter(dt: float) -> void:
	z = 12 + sin(anim * 7) * 2
	match st:
		"idle":
			if sees(): go("chase", 2.2)
			else: _roam(dt, 0.6)
		"chase":
			z = clampf(to_p().length() * 0.3, 3, 13)
			move((to_p().normalized() + Vector2.from_angle(anim * 5) * 0.8) * d.speed * dt)
			if tm <= 0: go("flee", 0.8)
		"flee":
			move((-to_p().normalized() + Vector2.from_angle(anim * 4) * 0.5) * d.speed * 1.2 * dt)
			if tm <= 0: go("idle", 0.3)

func swing_rect(r := 15.0) -> Rect2:
	var c := position + Vector2(0, -8) + face * (5 + r / 2)
	var sz := Vector2(r, 20) if face.x != 0 else Vector2(20, r)
	return Rect2(c - sz / 2, sz)

# Skelett: heranlaufen, ausholen, zuschlagen
func _ai_sword(dt: float) -> void:
	match st:
		"idle":
			if sees(): go("chase", 9)
			else: _roam(dt)
		"chase":
			face = four(to_p(), face)
			move(to_p().normalized() * d.speed * dt)
			if not sees(): go("idle", 1)
			elif to_p().length() < 23: face = four(to_p()); go("wind", 0.45)
		"wind":
			telegraph(true)
			if tm <= 0: tint.a = 0; go("swing", 0.16); Sfx.play("swing")
		"swing":
			if not struck and swing_rect().intersects(world.player.hurt_rect()):
				struck = true
				world.player.take_hit(int(d.damage), position)
			if tm <= 0: go("rest", 0.6)
		"rest": if tm <= 0: go("chase", 9)

# Bogenschütze: hält Abstand
func _ai_archer(dt: float) -> void:
	match st:
		"idle":
			if sees(): go("keep", randf_range(0.8, 1.5))
			else: _roam(dt)
		"keep":
			face = four(to_p(), face)
			var l := to_p().length()
			var side := Vector2(face.y, face.x) * signf((to_p() * Vector2(face.y, face.x)).x + (to_p() * Vector2(face.y, face.x)).y)
			move((to_p().normalized() * (-1.0 if l < 62 else (1.0 if l > 96 else 0.0)) + side * 0.7) * d.speed * dt)
			if not sees(): go("idle", 1)
			elif tm <= 0: aim = to_p().normalized(); go("wind", 0.5)
		"wind":
			telegraph(true)
			if tm <= 0:
				tint.a = 0
				Sfx.play("arrow")
				world.shoot("arrow", position + Vector2(0, -7), aim * 125, int(d.damage), false)
				go("keep", randf_range(1.2, 2.0))

# Schildwache: blockt von vorn, dreht sich langsam
func _ai_guard(dt: float) -> void:
	match st:
		"idle":
			if sees(): go("chase", 0.5)
			else: _roam(dt)
		"chase":
			if tm <= 0: face = four(to_p(), face); tm = 0.55
			if to_p().normalized().dot(face) > 0.2: move(to_p().normalized() * d.speed * dt)
			if not sees(): go("idle", 1)
			elif to_p().length() < 22 and to_p().normalized().dot(face) > 0.7: go("wind", 0.5)
		"wind":
			telegraph(true)
			if tm <= 0: tint.a = 0; go("swing", 0.16); Sfx.play("swing")
		"swing":
			if not struck and swing_rect().intersects(world.player.hurt_rect()):
				struck = true
				world.player.take_hit(int(d.damage), position)
			if tm <= 0: go("rest", 0.9)
		"rest", "stun": if tm <= 0: go("chase", 0.1)

# Magier: Zauber, dann Teleport
func _ai_mage(_dt: float) -> void:
	match st:
		"idle":
			face = four(to_p())
			if sees() and tm <= 0: go("cast", 0.75)
		"cast":
			telegraph(true)
			if tm <= 0:
				tint.a = 0
				Sfx.play("magic")
				world.shoot("orb", position + Vector2(0, -9), to_p().normalized() * 82, int(d.damage), false)
				go("after", 0.7)
		"after": if tm <= 0: world.fx("poof", position + Vector2(0, -8)); visible = false; go("gone", 0.5)
		"gone":
			if tm <= 0:
				for i in 20:
					var p := home + Vector2(randf_range(-90, 60), randf_range(-20, 70))
					if world.free_at(p, hw, bh, 1) and p.distance_to(world.player.position) > 40: position = p; break
				visible = true
				world.fx("poof", position + Vector2(0, -8))
				go("idle", 0.6)

# Moosritter: Ansturm, der an der Wand endet, macht ihn verwundbar
func _ai_knight(dt: float) -> void:
	match st:
		"idle", "chase":
			face = four(to_p(), face)
			move(to_p().normalized() * d.speed * dt)
			if tm <= 0: aim = four(to_p()); face = aim; go("wind", 0.65); Sfx.play("roar")
			elif to_p().length() < 26 and tm < 1.0: go("slam", 0.55)
		"slam":
			telegraph(true)
			if tm <= 0:
				tint.a = 0
				world.shake(4)
				Sfx.play("boom")
				world.fx("ring", position)
				if to_p().length() < 34: world.player.take_hit(int(d.damage), position, {"block": false})
				go("rest", 0.7)
		"wind":
			telegraph(true)
			if tm <= 0: tint.a = 0; go("charge", 2.0)
		"charge":
			if move(aim * 175 * dt):
				world.shake(6)
				Sfx.play("boom")
				world.fx("poof", position + aim * 10 + Vector2(0, -10))
				go("stun", 2.1)
			elif tm <= 0: go("rest", 0.5)
		"stun", "rest": if tm <= 0: go("chase", randf_range(1.4, 2.2))

func guards(from: Vector2) -> bool:
	if not id in ["guard", "mini"] or st in ["stun", "rest", "swing"]: return false
	return face.dot((from - position).normalized()) > 0.5

func take(dmg: int, from: Vector2, kb: float, how: String) -> String:
	if not alive or inv > 0 or st == "gone": return ""
	if guards(from) and how != "bomb":
		if id == "guard" and how in ["charged", "spin"]:   # starker Hieb bricht die Deckung
			go("stun", 1.3); Sfx.play("block"); world.fx("spark", position + face * 8 + Vector2(0, -9)); inv = 0.2
			return "block"
		inv = 0.15
		Sfx.play("block")
		world.fx("spark", position + face * 9 + Vector2(0, -9))
		return "block"
	hp -= dmg
	inv = 0.17
	flash = 0.09
	tint.a = 0
	if id != "mini":
		knock = (position - from).normalized() * kb
		if st in ["wind", "crouch", "cast", "dash", "hop"]: z = 0 if kind != 2 else z; go("idle", 0.35)
	Sfx.play("hit")
	world.fx("spark", position + Vector2(0, -8 - z))
	if hp <= 0: die()
	return "hit"

func die() -> void:
	alive = false
	Sfx.play("die")
	world.fx("poof", position + Vector2(0, -8 - z))
	Game.s.kills = int(Game.s.kills) + 1
	world.enemy_died(self)
	queue_free()

func _visual() -> void:
	match id:
		"slime": spr.frame = 1 if st == "crouch" else (2 if st == "hop" else (0 if fmod(anim, 0.8) < 0.5 else 1))
		"bat": spr.frame = int(anim * 9) % 2
		"wolf":
			spr.frame = 0 if st in ["wind", "rest"] else 1 + int(anim * (12 if st == "dash" else 7)) % 2
			var fx: float = aim.x if st in ["dash", "wind"] else (to_p().x if st != "idle" else wander.x)
			if absf(fx) > 0.1: spr.scale.x = signf(fx)
		"mini":
			spr.frame = 0 if st in ["wind", "slam", "stun", "rest"] else 1 + int(anim * (10 if st == "charge" else 5)) % 2
			spr.rotation = sin(anim * 12) * 0.05 if st == "stun" else 0.0
		_:
			spr.frame_coords = Vector2i(walk_frame(anim * (d.speed + 14)) if st in ["idle", "chase", "keep"] and wander + aim != Vector2.ZERO else (1 if st in ["swing", "wind"] else 0), dir_row())
			spr.scale.x = -1 if face.x < 0 else 1
	if shield_spr:
		shield_spr.visible = not st in ["stun", "rest", "swing"]
		var o := 13.0 if id == "mini" else 7.0
		shield_spr.position = Vector2(0, -15 if id == "mini" else -8) + face * Vector2(o, o * 0.4)
		shield_spr.show_behind_parent = face.y < 0
	if id in ["skeleton", "guard"] or st == "stun": queue_redraw()

func _draw() -> void:
	super()
	draw_set_transform(Vector2.ZERO)
	if id in ["skeleton", "guard"] and st in ["wind", "swing"]:
		var a := face.angle() + (-1.4 if st == "wind" else lerpf(1.2, -1.4, clampf(tm / 0.16, 0, 1)))
		var c := Vector2(0, -8)
		draw_line(c + Vector2.from_angle(a) * 5, c + Vector2.from_angle(a) * 19, Color(0.1, 0.07, 0.15), 4)
		draw_line(c + Vector2.from_angle(a) * 5, c + Vector2.from_angle(a) * 18, Color(0.8, 0.85, 0.92), 2)
	if st == "stun":
		for i in 3:
			var p := Vector2(cos(anim * 5 + i * 2.1) * 10, -hurt_rect().size.y - 4 + sin(anim * 5 + i * 2.1) * 3)
			draw_rect(Rect2(p, Vector2(2, 2)), Color(1, 0.9, 0.3))
