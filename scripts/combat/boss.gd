class_name Boss extends Actor
## Gemeinsames aller Hauptbosse: Leben, Phasen, Betäubung, Sterben.
var id := ""
var d := {}
var max_hp := 1
var hp := 1
var st := "sleep"
var tm := 1.0
var alive := true
var inv := 0.0
var phase := 1
var order := 0
var denied := 0               # abgeprallte Treffer seit dem letzten Erfolg
var dry := 0.0                # Sekunden ohne Schaden
var n := 0
var anim := 0.0
var light: PointLight2D
var solid := Rect2i()          # Kacheln, die Kael nicht betreten kann

static func make(i: String) -> Boss:
	var b: Boss = {"vitra": Vitra, "nefrun": Nefrun, "grahl": Grahl, "lunara": Lunara, "astraios": Astraios, "dorngar": Dorngar, "aion": Aion, "neryx": Neryx, "ignar": Ignar, "kharum": Kharum, "zephar": Zephar, "veyra": Veyra, "morvath": Morvath, "vaelkor": Vaelkor}[i].new()
	b.id = i
	b.d = Game.enemies[i]
	b.max_hp = int(ceilf(b.d.hp * [0.75, 1.0, 1.35][int(Game.s.diff)]))
	b.hp = b.max_hp
	return b

func go(s: String, t: float) -> void: st = s; tm = t; n = 0
func guards(_f: Vector2) -> bool: return false
func pl() -> Player: return world.player

func boss_tick(dt: float) -> void:
	base_tick(dt)
	anim += dt
	inv = maxf(0, inv - dt)
	dry += dt
	if st != "dying" and (denied >= 4 or dry > 30): denied = 0; dry = 0; world.tip.emit("tip_" + id)
	tm -= dt * ([0.75, 1.0, 1.25][int(Game.s.diff)] if st == "idle" else 1.0)      # Pausen zwischen den Angriffen
	if st == "dying":
		if fmod(anim, 0.18) < dt: world.fx("boom", position + Vector2(randf_range(-28, 28), randf_range(-50, 0))); Sfx.play("boom"); flash = 0.06
		if tm <= 0:
			Game.set_flag("boss_" + id)
			world.enemy_died(self)
			queue_free()

func deny(from: Vector2) -> String:
	inv = 0.2; denied += 1
	Sfx.play("block")
	world.fx("spark", position + (from - position).limit_length(20) + Vector2(0, -10))
	return "block"

func stun(t: float) -> void: go("stun", t * [1.25, 1.0, 0.85][int(Game.s.diff)]); Sfx.play("roar"); world.shake(5); flash = 0.12; world.clear_shots()

func hurt(dmg: int) -> String:
	hp -= dmg; denied = 0; dry = 0
	inv = 0.17
	flash = 0.09
	Sfx.play("hit")
	world.fx("spark", hurt_rect().get_center() + Vector2(randf_range(-10, 10), randf_range(-6, 6)))
	if hp <= 0:
		alive = false
		tint.a = 0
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
		on_phase()
	return "hit"

func on_phase() -> void: pass
func hammered(_p: Vector2) -> void: pass
