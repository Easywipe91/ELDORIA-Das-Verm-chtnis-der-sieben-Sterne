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

## Eine Betäubung lässt nur begrenzt viel Schaden zu, dann reißt sich der Boss los (Anteil der Leben: leicht, normal, schwer)
const GRENZE := [0.34, 0.26, 0.22]
var genommen := 0
var losreissen := false
## Letztes Aufbäumen: einmal bei wenig Leben, unverwundbar, mit eigenem Muster aus Bausteinen
const ZORN := {"dorngar": ["spirale:seed", "regen"], "aion": ["rand:water", "kreuz"], "neryx": ["wellen", "regen"], "ignar": ["spirale:ember", "wellen"], "kharum": ["kreuz", "spirale:sand"], "zephar": ["rand:bolt", "regen"],
	"veyra": ["doppel:soul", "wellen"], "morvath": ["wellen", "kreuz", "doppel:soul"], "vaelkor": ["doppel:orb", "kreuz", "rand:soul"], "vitra": ["doppel:bolt", "regen"], "nefrun": ["kreuz", "rand:soul"],
	"grahl": ["regen", "wellen"], "lunara": ["rand:water", "doppel:water"], "astraios": ["spirale:ember", "regen", "doppel:soul"]}
var zorn_da := false
var zi := 0
var zt := 0.0
func _zorn_start() -> void:
	zorn_da = true; losreissen = false; tint.a = 0; on_phase(); visible = true; modulate.a = 1; st = "zorn"; n = 0; zi = 0; zt = 0.9
	tm = 0.9 + 2.6 * ZORN.get(id, ["regen"]).size(); world.clear_shots(); world.gale = Vector2.ZERO; Sfx.play("roar"); world.shake(9); world.fx("ring", position); world.tip.emit("tip_zorn")
func _zorn(dt: float) -> void:
	tint = Color(1, 0.25, 0.2, 0.3 + 0.2 * sin(anim * 16)); zt -= dt
	var teile: Array = ZORN.get(id, ["regen"]); var i := clampi(int((2.6 * teile.size() - tm) / 2.6), 0, teile.size() - 1)
	if i != zi: zi = i; n = 0; zt = 0.45; Sfx.play("roar")
	if tm <= 0: tint.a = 0; go("idle", 1.6); return
	if zt > 0: return
	var a: PackedStringArray = String(teile[zi]).split(":"); var von: Vector2 = eye().clamp(Vector2(40, 40), Vector2(280, 130)); n += 1
	match a[0]:
		"spirale", "doppel":
			zt = 0.13 if a[0] == "spirale" else 0.2
			if n % 4 == 1: Sfx.play("magic")
			for k in 2: world.shoot(a[1], von, Vector2.from_angle(n * 0.42 * (1 if k == 0 or a[0] == "spirale" else -1) + k * PI) * 78, 1, false)
		"wellen": zt = 0.8; world.wave(position, 86); Sfx.play("boom"); world.shake(4)
		"regen":
			zt = 0.24; world.thorn(pl().position + pl().vel * 0.3, 0.62)
			if n % 2 == 0: world.thorn(Vector2(randf_range(30, 290), randf_range(56, 152)), 0.62)
		"kreuz":      # Reihe und Spalte durch Kael
			zt = 0.95; Sfx.play("charge", 0); var p := pl().position
			for k in range(-9, 10):
				world.thorn(Vector2(p.x + k * 17, p.y), 0.75)
				if k != 0 and absi(k) < 5: world.thorn(Vector2(p.x, p.y + k * 17), 0.75)
		"rand":      # Geschosse vom Rand der Halle
			zt = 0.34; var o: Vector2 = [Vector2(24, randf_range(50, 150)), Vector2(296, randf_range(50, 150)), Vector2(randf_range(40, 280), 44), Vector2(randf_range(40, 280), 152)][n % 4]
			world.fx("spark", o); world.shoot(a[1], o, (pl().position + Vector2(0, -7) - o).normalized() * 82, 1, false)

func go(s: String, t: float) -> void: st = s; tm = t; n = 0
func guards(_f: Vector2) -> bool: return false
func eye() -> Vector2: return position + Vector2(0, -30)
func pl() -> Player: return world.player

func boss_tick(dt: float) -> void:
	base_tick(dt)
	anim += dt
	inv = maxf(0, inv - dt)
	dry += dt
	if st != "dying" and (denied >= 4 or dry > 30): denied = 0; dry = 0; world.tip.emit("tip_" + id)
	if losreissen:
		if st != "stun": losreissen = false; world.wave(position, 84); Sfx.play("bruch"); world.shake(5)
		else: spr.position.x = sin(anim * 70) * 1.6
	elif st == "stun": spr.position.x = 0
	tm -= dt * ([0.75, 1.0, 1.25][int(Game.s.diff)] if st == "idle" else 1.0)      # Pausen zwischen den Angriffen
	if st == "zorn": _zorn(dt)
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

func stun(t: float) -> void: genommen = 0; losreissen = false; go("stun", t * [1.25, 1.0, 0.85][int(Game.s.diff)]); Sfx.play("roar"); world.shake(5); flash = 0.12; world.clear_shots()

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
		losreissen = false
		on_phase()
	elif not zorn_da and phase == 3 and hp <= max_hp * 0.16: _zorn_start()
	elif st == "stun" and id != "neryx":
		genommen += dmg
		if genommen >= max_hp * GRENZE[int(Game.s.diff)] and not losreissen: losreissen = true; tm = minf(tm, 0.45); inv = 0.6; Sfx.play("growl")      # Vorwarnung: weg da!
	return "hit"

func on_phase() -> void: pass
func hammered(_p: Vector2) -> void: pass
