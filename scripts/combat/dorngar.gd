class_name Dorngar extends Actor
## Hauptboss des Waldtempels. Verwurzelt. Nur ein Lichtpfeil ins offene Auge macht ihn verwundbar.
var id := "dorngar"
var d: Dictionary = Game.enemies.dorngar
var max_hp := int(ceilf(d.hp * [0.75, 1.0, 1.35][int(Game.s.diff)]))
var hp := max_hp
var st := "sleep"
var tm := 1.0
var alive := true
var inv := 0.0
var phase := 1
var order := 0
var n := 0
var anim := 0.0
var light: PointLight2D

func setup(_i: String) -> void:
	make_sprite("dorngar", 4)
	shadow = 34
	bh = 40; hw = 30

func hurt_rect() -> Rect2: return Rect2(position.x - 26, position.y - 58, 52, 58)
func open() -> bool: return st in ["gaze", "stun"]
func go(s: String, t: float) -> void: st = s; tm = t; n = 0

func tick(dt: float) -> void:
	base_tick(dt)
	anim += dt
	inv = maxf(0, inv - dt)
	tm -= dt
	var pl: Player = world.player
	match st:
		"sleep": if tm <= 0: go("idle", 0.6)
		"idle":
			if tm <= 0:
				var seq: Array = [["spikes", "seeds", "gaze"], ["spikes", "sweep", "gaze", "seeds", "gaze"], ["summon", "sweep", "gaze", "spikes", "seeds", "gaze"]][phase - 1]
				var a: String = seq[order % seq.size()]
				order += 1
				go(a, {"spikes": 0.2, "seeds": 0.7, "gaze": 1.7, "sweep": 0.5, "summon": 0.8}[a])
				if a == "gaze": Sfx.play("charge", 0)
		"spikes":
			if tm <= 0:
				world.thorn(pl.position + pl.vel * 0.25)
				n += 1
				tm = 0.5 if phase < 3 else 0.36
				if n >= 2 + phase: st = "idle"; tm = 0.9
		"seeds":
			tint = Color(1, 0.7, 0.2, 0.4 if fmod(tm, 0.16) < 0.08 else 0.0)
			if tm <= 0:
				tint.a = 0
				Sfx.play("arrow")
				var from := position + Vector2(0, -14)
				var a := (pl.position + Vector2(0, -7) - from).angle()
				for i in range(-1 - phase / 2, 2 + phase / 2): world.shoot("seed", from, Vector2.from_angle(a + i * 0.34) * 92, 1, false)
				n += 1
				tm = 0.55
				if n >= phase: go("idle", 0.9)
		"sweep":  # Dornenreihe mit einer Lücke
			if tm <= 0:
				var gap := randi_range(2, 15)
				for x in range(1, 19):
					if x < gap or x > gap + 2: world.thorn(Vector2(x * 16 + 8, 6 * 16 + 14 + n * 24), 0.95)
				n += 1
				tm = 0.7
				if n >= 2: go("idle", 1.3)
		"summon":
			if tm <= 0:
				if world.foes().size() < 3:
					for x in [4, 15]: world.spawn("slime", Vector2(x * 16 + 8, 6 * 16)); world.fx("poof", Vector2(x * 16 + 8, 90))
				go("idle", 0.6)
		"gaze":
			if tm <= 0:
				Sfx.play("magic")
				for i in 6 + phase * 2: world.shoot("orb", position + Vector2(0, -30), Vector2.from_angle(i * TAU / (6 + phase * 2) + 0.2) * 72, 1, false)
				go("idle", 1.0)
		"stun":
			tint = Color(0.6, 0.8, 1, 0.25 if fmod(anim, 0.2) < 0.1 else 0.0)
			if tm <= 0: tint.a = 0; go("idle", 0.5)
		"dying":
			if fmod(anim, 0.18) < dt: world.fx("boom", position + Vector2(randf_range(-28, 28), randf_range(-56, 0))); Sfx.play("boom"); flash = 0.06
			if tm <= 0: _end()
	if not st in ["dying", "stun"] and Rect2(position.x - 24, position.y - 40, 48, 42).intersects(pl.hurt_rect()): pl.take_hit(1, position + Vector2(0, -20), {"block": false})
	spr.frame = 2 if st == "gaze" else (3 if st in ["stun", "dying"] else int(anim * 1.6) % 2)
	if light: light.enabled = open()

func take(dmg: int, from: Vector2, _kb: float, how: String) -> String:
	if not alive or inv > 0: return ""
	if how == "light" and st == "gaze" and absf(from.x - position.x) < 20:
		go("stun", 3.6)
		Sfx.play("roar")
		world.shake(5)
		flash = 0.12
	elif st != "stun":
		inv = 0.2
		Sfx.play("block")
		world.fx("spark", Vector2(clampf(from.x, position.x - 20, position.x + 20), position.y - 6))
		return "block"
	hp -= dmg
	inv = 0.17
	flash = 0.09
	Sfx.play("hit")
	world.fx("spark", position + Vector2(randf_range(-10, 10), -26))
	if hp <= 0:
		alive = false
		world.clear_shots()
		for e in world.foes(): if e != self: e.die()
		Sfx.music("")
		go("dying", 2.4)
	elif hp <= max_hp * (3 - phase) / 3.0:
		phase += 1
		order = 0
		tint.a = 0
		go("idle", 1.4)
		Sfx.play("roar")
		world.shake(7)
		world.drop("heart", position + Vector2(-24, 34))
		world.drop("heart", position + Vector2(24, 34))
	return "hit"

func _end() -> void:
	Game.set_flag("boss_dorngar")
	world.enemy_died(self)
	queue_free()
