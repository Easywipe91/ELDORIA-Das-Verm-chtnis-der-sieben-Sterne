class_name Enemy extends Actor
## Normale Gegner. Werte aus data/enemies.json, Verhalten je "ai".
const HUMAN := ["skeleton", "archer", "guard", "mage", "frostmage", "raider", "clockman"]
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
var bounces := 0
var was_dizzy := false
var bare := false
var shield_spr: Sprite2D
var waffe: Sprite2D
var waffen_nr := -1
var brennt := 0.0              # Sonnenklinge und Feuer: Schaden über Zeit
var brenn_t := 0.0
var nass := 0.0                # Eis hält länger, Blitze springen weiter
const TROPF := ["crab", "jelly", "naga"]
func ist_nass() -> bool: return nass > 0 or d.ai in TROPF or world.regnet() and kind != 2 or world.tile_at(Vector2i((position / 16).floor())) == "~"
func pariert(von: Vector2) -> void:
	tint.a = 0; knock = (position - von).normalized() * 120
	if is_mini() or d.ai in ["gear", "puppe", "sentry"]: return
	z = 0 if kind != 2 else z; go("stun", 1.7)
## Elite: leuchtet, hält mehr aus, hat eine Zusatzfähigkeit und lässt Gutes fallen
const ELITE := {"glut": "ff7828", "frost": "78d0ff", "sturm": "b8ff90", "schild": "ffd860", "teilt": "d878ff"}
var elite := ""
var el_t := 2.0
var huelle := true
var max_hp := 1
func veredeln(art: String) -> void:
	elite = art; d = d.duplicate(); hp = int(ceilf(hp * 2.2)) + 3; max_hp = hp; scale = Vector2(1.2, 1.2); shadow *= 1.1
	if art == "sturm" and d.has("speed"): d.speed *= 1.35
	if art == "glut": d["immune"] = "fire"; if d.get("weak", "") == "fire": d.weak = "frost"
	if art == "frost": d["cold"] = true
	world.light(position + Vector2(0, -8), Color(ELITE[art]), 0.75, self)
func _elite(dt: float) -> void:
	el_t -= dt * (1.4 if elite == "sturm" else 1.0); queue_redraw()
	if elite == "sturm" and st in ["idle", "rest", "chase", "keep", "side", "after"]: tm -= dt * 0.4
	if el_t > 0 or not visible or st in ["frozen", "stun"]: return
	match elite:
		"glut": el_t = 0.5; if sees() and kind != 2: world.fx("glut", position)
		"frost":
			el_t = 4.5
			if sees(): Sfx.play("magic"); for i in 6: world.shoot("snow", position + Vector2(0, -8), Vector2.from_angle(i * TAU / 6 + anim) * 70, 1, false)
		"sturm":
			el_t = 3.6
			if sees() and to_p().length() > 36: world.fx("poof", position + Vector2(0, -8)); var q := position + to_p().normalized().rotated(randf_range(-0.9, 0.9)) * 30; if world.free_at(q, hw, bh, kind): position = q; world.fx("poof", position + Vector2(0, -8))
		"schild": el_t = 4.0; if not huelle: huelle = true; world.fx("ring", position); Sfx.play("coin")
const WAFFE := {"skeleton": 0, "guard": 1, "raider": 2, "pirate": 2, "bandit": 2, "clockman": 3, "skyguard": 4, "soulknight": 5, "shadeguard": 5, "shadeling": 5, "wache": 5, "schattenkael": 6, "duellant": 6, "schatten": 6,
	"mummy": 7, "mage": 8, "frostmage": 9, "firemage": 10, "windmage": 11, "wraith": 12, "shademage": 12, "archer": 13}      # Zeile im Waffenblatt
const SCHILD := {"clockman": 1, "skyguard": 2, "soulknight": 3, "shadeguard": 4, "shadeling": 4}
static func waffe_neu(nr: int) -> Sprite2D:
	var s := Sprite2D.new()
	s.texture = Game.tex("sprites/waffen"); s.vframes = 18; s.frame = nr; s.centered = false; s.offset = Vector2(-12, -8)
	s.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	return s

func setup(i: String) -> void:
	id = i
	d = Game.enemies[i]
	if int(Game.s.diff) != 1 and d.has("speed"): d = d.duplicate(); d.speed *= [0.88, 1.0, 1.12][int(Game.s.diff)]
	hp = int(ceilf(d.hp * [0.75, 1.0, 1.35][int(Game.s.diff)] * (1 + 0.5 * int(Game.s.ng))))
	tm = randf_range(0.4, 1.1); max_hp = hp
	if d.get("flying", false): kind = 2; z = 12
	if id in HUMAN or d.has("human"): make_sprite(d.get("look", id), 9, 3)
	elif id == "mini": make_sprite("mini", 3); hw = 9; bh = 9; shadow = 13
	elif d.has("sheet"):
		make_sprite(d.sheet[0], int(d.sheet[1])); hw = d.sheet[2]; shadow = d.sheet[3]
	elif id == "bat": make_sprite("bat", 2)
	elif id == "wolf": make_sprite("wolf", 3); shadow = 9; hw = 7
	else: make_sprite("slime", 3)
	waffen_nr = WAFFE.get(id, -1)
	if waffen_nr >= 0: waffe = waffe_neu(waffen_nr); add_child(waffe)
	if id in ["guard", "mini", "clockman"] or d.has("guard"):
		shield_spr = Sprite2D.new()
		if id == "mini": shield_spr.texture = Game.tex("sprites/mini_shield")
		else: shield_spr.texture = Game.tex("sprites/gegner_schild"); shield_spr.hframes = 4; shield_spr.vframes = 5; shield_spr.frame_coords.y = SCHILD.get(id, 0); shield_spr.centered = false; shield_spr.offset = spr.offset
		shield_spr.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
		add_child(shield_spr)

func hurt_rect() -> Rect2:
	var h := {"mini": 32.0, "wolf": 12.0, "slime": 11.0, "bat": 9.0}.get(id, float(d.sheet[4]) if d.has("sheet") else 17.0) as float
	return Rect2(position.x - hw - 2, position.y - h - z, hw * 2 + 4, h)

## Kampftempo je Schwierigkeit [leicht, normal, schwer]: Vorwarnung und Pausen. Betäubung und Hieb bleiben immer gleich.
const FERN := ["archer", "mage", "naga", "scorpion", "thrower", "puff", "cactus", "shard"]      # schießen: auch die Zeit zwischen den Schüssen
const VOR := [1.3, 1.0, 0.85]
const RUHE := [1.4, 1.0, 0.75]
func go(s: String, time: float) -> void:
	var df := int(Game.s.diff)
	if df == 0 and s in ["wind", "cast"] and st != s and not is_mini() and world.foes().any(func(e): return e != self and e is Enemy and e.st in ["wind", "cast", "swing"] and e.position.distance_to(position) < 130):
		if tm <= 0: tm = 0.35      # leicht: sie greifen nacheinander an
		return
	st = s; struck = false; tm = time
	if s in ["wind", "cast", "bubble"]: tm *= VOR[df]
	elif s == "rest" or d.ai in FERN and s in ["keep", "side", "after", "gone", "under", "idle"]: tm *= RUHE[df]
func to_p() -> Vector2: return world.player.position - position
func sees() -> bool: return to_p().length() < d.sight * world.dim * (0.6 if Game.gear("hide") > 0 and not is_mini() else 1.0) and (world.player.hidden_t <= 0 or is_mini()) and world.player.state != Player.S.DEAD and world.player.shade <= 0
func hazard() -> bool: return d.get("hazard", false)
func telegraph(on: bool) -> void: tint = Color(1, 0.35, 0.25, 0.55 if on and fmod(tm, 0.14) < 0.07 else 0.0)

func tick(dt: float) -> void:
	base_tick(dt)
	inv = maxf(0, inv - dt)
	tm -= dt
	anim += dt
	nass = maxf(0, nass - dt)
	if elite != "": _elite(dt)
	if brennt > 0:
		brennt -= dt; brenn_t -= dt
		if ist_nass(): brennt = 0; world.fx("poof", position + Vector2(0, -10))
		elif brenn_t <= 0:
			brenn_t = 0.7; hp -= 1; flash = 0.05; world.einschlag("ember", hurt_rect().get_center() + Vector2(randf_range(-4, 4), 0), 0.55)
			if hp <= 0: die(); return
	if st == "stun" and tm <= 0 and not is_mini() and not d.ai in ["guard", "knight", "ghost", "sentry"]: go("idle", 0.2)
	if st == "frozen":
		tint = Color(0.6, 0.88, 1, 0.65)
		if tm <= 0: tint.a = 0; go("idle", 0.3)
		return
	if knock.length() < 60 and world.age > 0.5: call("_ai_" + d.ai, dt)
	_touch()
	_visual()

func _touch() -> void:
	if d.ai == "gold": return
	if st in ["stun", "gone", "under", "bubble", "frozen", "dizzy", "inhale"] or d.ai == "ghost" and st != "dash": return
	if hurt_rect().grow(-2).intersects(world.player.hurt_rect()):
		var r: String = world.player.take_hit(int(d.damage), position, {"block": not st in ["charge", "spin"] and not hazard(), "cold": d.get("cold", false)})
		if r == "block":
			knock = -to_p().normalized() * 130
			if self is Wildlife: (self as Wildlife).blocked_by_shield()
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

# Goldschleim: greift nie an, hüpft davon und sucht sich freie Bahn
func _ai_gold(dt: float) -> void:
	match st:
		"idle":
			z = 0
			if tm <= 0:
				if to_p().length() > 96 and hp == max_hp: aim = Vector2.from_angle(randf() * TAU) * 0.4; go("hop", 0.4); return
				var best := -999.0
				for i in 12:
					var v := Vector2.from_angle(i * TAU / 12 + randf() * 0.4); var frei := 0
					while frei < 4 and world.free_at(position + v * 13 * (frei + 1), 6, 6, 1): frei += 1
					var wert: float = frei * 12 - v.dot(to_p().normalized()) * 26 + randf() * 8
					if wert > best: best = wert; aim = v
				go("hop", 0.42)
		"hop":
			z = sin(clampf(1 - tm / 0.42, 0, 1) * PI) * 11
			move(aim * d.speed * dt)
			if fmod(anim, 0.15) < dt: world.fx("spark", position + Vector2(0, -5 - z))
			if tm <= 0: z = 0; go("idle", randf_range(0.1, 0.32))
		"stun": pass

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
				Sfx.play("spit")
				world.shoot(d.get("shot", "arrow"), position + Vector2(0, -7), aim * 125, int(d.damage), false)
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
				world.shoot(d.get("shot", "orb"), position + Vector2(0, -9), to_p().normalized() * 82, int(d.damage), false)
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
			if tm <= 0: aim = four(to_p()); face = aim; go("wind", 0.65); Sfx.play("growl")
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

# Zahnrad: unzerstörbares Hindernis, prallt ab
func _ai_gear(dt: float) -> void:
	if st == "idle": aim = Vector2(1 if home.x < 160 else -1, 1 if int(home.y / 16) % 2 else -1).normalized(); go("spin", 1)
	spr.rotation = 0
	for ax in [Vector2(aim.x, 0), Vector2(0, aim.y)]:
		if move(ax * d.speed * dt):
			aim *= Vector2(-1, 1) if ax.y == 0 else Vector2(1, -1)

# Eisgolem: langsam, schwerer Bodenschlag
func _ai_golem(dt: float) -> void:
	match st:
		"idle":
			if sees(): go("chase", 9)
			else: _roam(dt)
		"chase":
			move(to_p().normalized() * d.speed * dt)
			if not sees(): go("idle", 1)
			elif to_p().length() < 28: go("wind", 0.75)
		"wind":
			telegraph(true)
			if tm <= 0:
				tint.a = 0
				world.shake(4); Sfx.play("boom"); world.fx("ring", position)
				if to_p().length() < 36: world.player.take_hit(int(d.damage), position, {"block": false, "cold": d.get("cold", false)})
				go("rest", 1.1)
		"rest": if tm <= 0: go("chase", 9)

# Krabbe: läuft seitwärts, Schere vorn schützt
func _ai_crab(dt: float) -> void:
	match st:
		"idle":
			if sees(): go("side", randf_range(0.6, 1.2)); aim = Vector2(signf(to_p().x) if to_p().x != 0 else 1.0, 0)
			else: _roam(dt)
		"side":
			if move(aim * d.speed * dt): aim = -aim
			move(Vector2(0, signf(to_p().y)) * d.speed * 0.4 * dt)
			if tm <= 0: go("wind", 0.4); aim = to_p().normalized()
		"wind":
			telegraph(true)
			if tm <= 0: tint.a = 0; go("dash", 0.4)
		"dash":
			if move(aim * 150 * dt): tm = 0
			if tm <= 0: go("rest", 0.8)
		"rest": if tm <= 0: go("idle", 0.2)

# Qualle: treibt, lädt sich elektrisch auf. Dann nicht berühren oder schlagen
func _ai_jelly(dt: float) -> void:
	z = 6 + sin(anim * 3) * 3
	match st:
		"idle", "chase":
			if sees(): move(to_p().normalized() * d.speed * (0.5 + 0.5 * sin(anim * 3)) * dt)
			else: _roam(dt)
			if tm <= 0: go("wind", 0.5)
		"wind":
			telegraph(true)
			if tm <= 0: tint.a = 0; go("shock", 1.0); Sfx.play("charge")
		"shock":
			tint = Color(1, 1, 0.5, 0.6 if fmod(anim, 0.1) < 0.05 else 0.1)
			if tm <= 0: tint.a = 0; go("chase", randf_range(1.6, 2.6))

# Flussnatter: taucht auf, spuckt, taucht ab
func _ai_naga(_dt: float) -> void:
	match st:
		"idle": visible = false; go("under", randf_range(0.6, 1.2))
		"under":
			visible = false
			if tm <= 0 and sees(): go("bubble", 0.6)
		"bubble":
			if fmod(anim, 0.12) < 0.02: world.fx("drop", position + Vector2(randf_range(-6, 6), -3))
			if tm <= 0: visible = true; world.fx("ring", position); go("wind", 0.6)
		"wind":
			telegraph(true)
			if tm <= 0:
				tint.a = 0; Sfx.play("spit")
				world.shoot("water", position + Vector2(0, -7), to_p().normalized() * 105, int(d.damage), false)
				go("rest", 1.0)
		"rest": if tm <= 0: go("under", randf_range(1.0, 1.8)); world.fx("ring", position)

# Skorpion: kreist, sticht aus der Entfernung
func _ai_scorpion(dt: float) -> void:
	match st:
		"idle":
			if sees(): go("side", randf_range(0.7, 1.3))
			else: _roam(dt)
		"side":
			var v := to_p().normalized()
			move((v.rotated(1.2) if to_p().length() < 60 else v) * d.speed * dt)
			if tm <= 0: aim = to_p().normalized(); go("wind", 0.5)
		"wind":
			telegraph(true)
			if tm <= 0:
				tint.a = 0; Sfx.play("spit")
				world.shoot(d.get("shot", "seed"), position + Vector2(0, -8), aim * 120, int(d.damage), false)
				go("rest", 0.7)
		"rest": if tm <= 0: go("side", randf_range(0.7, 1.3))

# Sandwurm: taucht unter Kael auf
func _ai_worm(_dt: float) -> void:
	match st:
		"idle": visible = false; go("under", randf_range(0.8, 1.6))
		"under":
			visible = false
			if tm <= 0 and sees():
				var p: Vector2 = world.player.position + world.player.vel * 0.25
				if world.free_at(p, 6, 7, 1): position = p; go("bubble", 0.7)
		"bubble":
			if fmod(anim, 0.1) < 0.02: world.fx("leaf", position + Vector2(randf_range(-8, 8), -2)).vel = Vector2(randf_range(-30, 30), -50)
			if tm <= 0: visible = true; world.shake(2); Sfx.play("grass"); go("bite", 0.25)
		"bite": if tm <= 0: go("rest", 1.5)
		"rest": if tm <= 0: go("under", randf_range(1.0, 2.0))

# Harpyie: hält Höhe, stößt im Sturzflug herab
func _ai_harpy(dt: float) -> void:
	match st:
		"idle":
			z = 16 + sin(anim * 5) * 2
			if sees(): go("side", randf_range(0.8, 1.6))
			else: _roam(dt, 0.6)
		"side":
			z = move_toward(z, 18, dt * 40)
			move(to_p().normalized().rotated(1.3 if int(home.x) % 32 < 16 else -1.3) * d.speed * dt)
			if to_p().length() > 80: move(to_p().normalized() * d.speed * dt)
			if tm <= 0: aim = to_p().normalized(); go("wind", 0.45)
		"wind":
			telegraph(true)
			if tm <= 0: tint.a = 0; aim = to_p().normalized(); go("dash", 0.5); Sfx.play("swing")
		"dash":
			z = move_toward(z, 3, dt * 60)
			move(aim * 190 * dt)
			if tm <= 0: go("rest", 0.7)
		"rest": if tm <= 0: go("side", randf_range(0.8, 1.6))

# Schmiedegolem: drei Hammerwellen, danach überhitzt
func _ai_forger(dt: float) -> void:
	match st:
		"idle", "chase":
			move(to_p().normalized() * d.speed * dt)
			if tm <= 0: bounces = 0; go("wind", 0.7)
		"wind":
			telegraph(true)
			if tm <= 0:
				tint.a = 0; bounces += 1
				world.shake(5); Sfx.play("boom"); world.wave(position + Vector2(0, -2), 96)
				for i in 3: world.shoot("ember", position + Vector2(0, -16), Vector2.from_angle(to_p().angle() + (i - 1) * 0.4) * 95, 1, false)
				if bounces >= 3: go("dizzy", 2.8)
				else: go("wind", 0.85)
		"dizzy": if tm <= 0: go("chase", randf_range(1.0, 1.6))

# Riesenskorpion: drei Stachelstöße, der letzte bleibt stecken
func _ai_scorpking(dt: float) -> void:
	match st:
		"idle", "chase":
			move((to_p().normalized().rotated(0.9) if to_p().length() < 50 else to_p().normalized()) * d.speed * dt)
			if tm <= 0: bounces = 0; go("wind", 0.55); aim = world.player.position
		"wind":
			telegraph(true)
			if tm <= 0:
				tint.a = 0; bounces += 1
				world.shake(3); Sfx.play("boom"); world.fx("ring", aim); world.thorn(aim, 0.05)
				if world.player.position.distance_to(aim) < 16: world.player.take_hit(int(d.damage), aim, {"block": false})
				if bounces >= 3: go("dizzy", 2.5)
				else: aim = world.player.position + world.player.vel * 0.2; go("wind", 0.5)
		"dizzy": if tm <= 0: go("chase", randf_range(0.9, 1.6))

# Donnervogel: Sturzflug quer durch den Raum, prallt an die Wand
func _ai_thunderbird(dt: float) -> void:
	match st:
		"idle", "chase":
			z = move_toward(z, 20, dt * 50)
			var side := Vector2(40 if world.player.position.x > 160 else 280, world.player.position.y)
			position = position.move_toward(side, d.speed * 1.6 * dt)
			if tm <= 0: aim = Vector2(signf(world.player.position.x - position.x), 0); go("wind", 0.75); Sfx.play("growl")
		"wind":
			telegraph(true)
			z = move_toward(z, 4, dt * 30)
			if tm <= 0: tint.a = 0; go("spin", 2.0); Sfx.play("spin")
		"spin":
			if fmod(anim, 0.22) < dt: world.thorn(position + Vector2(0, randf_range(-30, 30)), 0.6)
			if move(aim * 230 * dt): world.shake(5); Sfx.play("boom"); z = 0; go("dizzy", 2.2)
		"dizzy": if tm <= 0: go("chase", randf_range(0.8, 1.4))

# Geist: unsichtbar und unangreifbar, bis er zustößt
func _ai_ghost(dt: float) -> void:
	z = 5 + sin(anim * 3) * 2
	match st:
		"idle":
			modulate.a = move_toward(modulate.a, 0.22, dt * 2)
			if sees():
				move(to_p().normalized() * d.speed * dt)
				if to_p().length() < 52 and tm <= 0: go("wind", 0.55)
			else: _roam(dt)
		"wind":
			modulate.a = 1; telegraph(true)
			if tm <= 0: tint.a = 0; aim = to_p().normalized(); go("dash", 0.45); Sfx.play("dodge")
		"dash":
			move(aim * 165 * dt)
			if tm <= 0: go("rest", 1.0)
		"rest", "stun": modulate.a = 1; if tm <= 0: go("idle", randf_range(0.8, 1.6))

# Seelenfresser: saugt Kael an, spuckt Seelen, ist danach erschöpft
func _ai_eater(dt: float) -> void:
	match st:
		"idle", "chase":
			world.gale = Vector2.ZERO
			move(to_p().normalized() * d.speed * dt)
			if tm <= 0: go("inhale", 2.4); Sfx.play("growl")
		"inhale":
			world.gale = -to_p().normalized() * 64
			if fmod(anim, 0.1) < dt: world.fx("drop", position + Vector2(randf_range(-50, 50), randf_range(-40, 40)))
			if to_p().length() < 27: world.player.take_hit(int(d.damage), position, {"block": false}); tm = 0
			if tm <= 0: world.gale = Vector2.ZERO; go("wind", 0.6)
		"wind":
			telegraph(true)
			if tm <= 0:
				tint.a = 0; Sfx.play("magic")
				for i in range(-3, 4): world.shoot("soul", position + Vector2(0, -12), Vector2.from_angle(to_p().angle() + i * 0.3) * 88, 1, false)
				go("dizzy", 2.5)
		"dizzy": if tm <= 0: go("chase", randf_range(1.0, 1.6))

# Uhrwächter: Kreisel prallt viermal ab, danach schwindlig
func _ai_warden(dt: float) -> void:
	match st:
		"idle", "chase":
			move(to_p().normalized() * d.speed * dt)
			if tm <= 0: go("wind", 0.8); Sfx.play("growl")
		"wind":
			telegraph(true)
			if tm <= 0: tint.a = 0; aim = to_p().normalized(); struck = false; bounces = 0; st = "spin"; tm = 9; Sfx.play("spin")
		"spin":
			for ax in [Vector2(aim.x, 0), Vector2(0, aim.y)]:
				if move(ax * 150 * dt):
					aim *= Vector2(-1, 1) if ax.y == 0 else Vector2(1, -1)
					bounces += 1; world.shake(3); Sfx.play("block")
			if bounces >= 5: go("dizzy", 2.6); world.shake(5)
		"dizzy": if tm <= 0: go("chase", randf_range(1.2, 2.0))

# Panzerkrabbe: Scherenschlag bleibt im Boden stecken
func _ai_crabking(dt: float) -> void:
	match st:
		"idle", "chase":
			move(Vector2(signf(to_p().x) if absf(to_p().x) > 4 else 0.0, signf(to_p().y) * 0.6 if absf(to_p().y) > 14 else 0.0) * d.speed * dt)
			if tm <= 0:
				if to_p().length() < 60: go("wind", 0.7); aim = world.player.position
				else: go("bubbles", 0.6)
		"wind":
			telegraph(true)
			if tm <= 0:
				tint.a = 0
				world.shake(6); Sfx.play("boom"); world.fx("ring", aim)
				if world.player.position.distance_to(aim) < 22: world.player.take_hit(int(d.damage), aim, {"block": false})
				go("dizzy", 2.3)
		"bubbles":
			telegraph(true)
			if tm <= 0:
				tint.a = 0; Sfx.play("spit")
				var a := to_p().angle()
				for i in range(-2, 3): world.shoot("water", position + Vector2(0, -9), Vector2.from_angle(a + i * 0.3) * 84, 1, false)
				go("chase", 1.3)
		"dizzy": if tm <= 0: go("chase", randf_range(1.0, 1.8))

func guards(from: Vector2) -> bool:
	if bare: return false
	if d.ai in ["warden", "crabking", "forger", "scorpking", "thunderbird", "eater"]: return st != "dizzy"
	if not (id in ["guard", "mini", "clockman"] or d.has("guard")) or st in ["stun", "rest", "swing"]: return false
	return face.dot((from - position).normalized()) > 0.5

func take(dmg: int, from: Vector2, kb: float, how: String) -> String:
	if not alive or inv > 0 or st in ["gone", "under", "bubble"]: return ""
	if d.ai == "ghost" and st == "idle": return ""
	if hazard(): inv = 0.2; Sfx.play("block"); return "block"
	if st == "shock" and how in ["slash", "charged", "spin"]: world.player.take_hit(1, position, {"block": false}); return ""
	if elite == "schild" and huelle and how != "bomb": huelle = false; el_t = 4.0; inv = 0.25; Sfx.play("bruch"); world.fx("ring", position); return "block"
	if d.ai == "gold":
		dmg = 1; for i in 3: world.drop("coin", position)
	if how == "fire" and st == "frozen" and not is_mini():      # Hitze auf Eis: Dampfstoß
		dmg *= 2; st = "idle"; tm = 0.5; tint.a = 0; Sfx.play("bruch")
		for i in 4: world.fx("poof", position + Vector2.from_angle(i * TAU / 4) * 12 + Vector2(0, -8))
		for e in world.foes(): if e != self and e is Enemy and e.position.distance_to(position) < 40: e.take(3, position, 90, "dampf"); e.nass = 5.0
	if how == "bolt" and ist_nass(): dmg = int(ceilf(dmg * 1.5))
	if how == "frost" and not is_mini() and not d.get("cold", false): dmg = 1
	if Game.s.weapon == "sun_blade" and how in ["slash", "charged", "spin"] and d.get("weak", "") == "light": dmg = int(dmg * 1.6)
	if Game.s.weapon == "broken_blade" and how in ["slash", "charged", "spin"]: Game.s.mp = minf(Game.s.max_mp, Game.s.mp + 2)
	if how == d.get("weak", "-"): dmg *= 2
	elif how == d.get("immune", "-"): inv = 0.2; Sfx.play("block"); return "block"
	if how == "hook" and shield_spr and not is_mini():     # Haken reißt den Schild weg
		shield_spr.queue_free(); shield_spr = null; bare = true; go("stun", 1.4); Sfx.play("block"); return "block"
	if guards(from) and how != "bomb":
		if (id in ["guard", "clockman"] or d.has("guard")) and how in ["charged", "spin"]:   # starker Hieb bricht die Deckung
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
	if how in ["hook", "hammer"] and not is_mini() and hp > 0 and kind != 2: go("stun", 1.6 if how == "hook" else 1.0)
	if how == "fire" and not is_mini() and not ist_nass(): brennt = 2.4; brenn_t = 0.7
	if how == "frost" and not is_mini() and hp > 0:
		brennt = 0; var w := ist_nass(); go("frozen", 4.6 if w else 3.0); visible = true
		if w: for e in world.foes(): if e != self and e is Enemy and not e.is_mini() and e.d.get("immune", "") != "frost" and e.position.distance_to(position) < 46 and e.ist_nass() and not e.st in ["frozen", "gone", "under", "bubble"]: e.brennt = 0; e.go("frozen", 2.6); world.einschlag("frost", e.hurt_rect().get_center(), 0.7)
	elif not is_mini() and not d.ai in ["naga", "worm"]:
		knock = (position - from).normalized() * kb
		if st in ["wind", "crouch", "cast", "dash", "hop"]: z = 0 if kind != 2 else z; go("idle", 0.35)
	Sfx.play("hit")
	world.fx("spark", position + Vector2(0, -8 - z))
	if hp <= 0: die()
	return "hit"

func is_mini() -> bool: return d.get("mini", false)

func die() -> void:
	alive = false
	if elite == "teilt":
		for s in [-1, 1]:
			var k: Enemy = world.spawn(id, world.near_free(position + Vector2(14 * s, 2))); k.inv = 0.4; world.fx("poof", k.position + Vector2(0, -8))
	elif elite == "frost": world.wave(position, 70)
	Sfx.play("die")
	world.fx("poof", position + Vector2(0, -8 - z))
	Game.s.kills = int(Game.s.kills) + 1
	world.enemy_died(self)
	queue_free()

func _visual() -> void:
	match d.get("like", id):
		"slime": spr.frame = 1 if st == "crouch" else (2 if st == "hop" else (0 if fmod(anim, 0.8) < 0.5 else 1))
		"bat": spr.frame = int(anim * 9) % 2
		"wolf":
			spr.frame = 0 if st in ["wind", "rest"] else 1 + int(anim * (12 if st == "dash" else 7)) % 2
			var fx: float = aim.x if st in ["dash", "wind"] else (to_p().x if st != "idle" else wander.x)
			if absf(fx) > 0.1: spr.scale.x = signf(fx)
		"gear": spr.frame = int(anim * 14) % 3
		"golem": spr.frame = 2 if st in ["wind", "rest"] else int(anim * 4) % 2; spr.scale.x = signf(to_p().x + 0.01)
		"warden": spr.frame = int(anim * 18) % 2 + 2 if st == "spin" else (1 if st == "wind" else 0); spr.rotation = sin(anim * 12) * 0.08 if st == "dizzy" else 0.0
		"crab", "crabking": spr.frame = 2 if st in ["wind", "dizzy", "bubbles"] else int(anim * 8) % 2
		"scorpion", "worm", "harpy", "scorpking", "thunderbird", "forger", "eater", "ghost": spr.frame = 2 if st in ["wind", "rest", "dizzy", "bite", "dash", "spin", "inhale"] else int(anim * 7) % 2; if not d.ai in ["worm", "forger", "eater"]: spr.scale.x = signf(to_p().x + 0.01) if not st in ["dash", "spin"] else (signf(aim.x) if aim.x != 0 else 1.0)
		"jelly", "naga": spr.frame = 2 if st in ["wind", "shock"] else int(anim * 4) % 2
		"iceslime": spr.frame = 1 if st == "crouch" else (2 if st == "hop" else (0 if fmod(anim, 0.8) < 0.5 else 1))
		"snowwolf":
			spr.frame = 0 if st in ["wind", "rest"] else 1 + int(anim * (12 if st == "dash" else 7)) % 2
			if absf(to_p().x) > 2 and st != "dash": spr.scale.x = signf(to_p().x)
		"mini":
			spr.frame = 0 if st in ["wind", "slam", "stun", "rest"] else 1 + int(anim * (10 if st == "charge" else 5)) % 2
			spr.rotation = sin(anim * 12) * 0.05 if st == "stun" else 0.0
		_:
			var c := 21 if fmod(anim, 1.6) < 0.7 else 0
			if flash > 0 or st in ["stun", "dizzy"]: c = 16
			elif st == "wind": c = 9 if d.ai in ["sword", "guard"] else (15 if d.ai == "mage" else 11)
			elif st == "swing": c = 9 + int(clampf(1 - tm / 0.16, 0, 0.99) * 5)
			elif st in ["idle", "chase", "keep"] and wander + aim != Vector2.ZERO: c = walk_frame(anim * (d.speed + 14))
			if shield_spr and id != "mini" and not st in ["wind", "swing", "stun", "rest", "dizzy"] and (c < 9 or c == 21): c = c + 22 if c in range(1, 9) else 14      # Schild vor dem Körper
			spr.frame_coords = Vector2i(c, dir_row())
			spr.scale.x = -1 if face.x < 0 else 1
	if id == "mini" and shield_spr:
		shield_spr.visible = not st in ["stun", "rest", "swing"]
		shield_spr.position = Vector2(0, -15) + face * Vector2(13, 5.2)
		shield_spr.show_behind_parent = face.y < 0
	elif waffe or shield_spr: _halten(spr.frame_coords.x, spr.frame_coords.y)
	if d.ai in ["sword", "guard"] or st in ["stun", "dizzy"] or was_dizzy: queue_redraw()

## Waffe und Schild sitzen an der gezeichneten Hand (data/hand.json, erzeugt von tools/stil2/schilde.py).
func _halten(c: int, row: int) -> void:
	var s := -1.0 if face.x < 0 else 1.0
	var h: Array = Game.hand[row][c]
	var offen := st in ["wind", "swing", "stun", "rest", "dizzy"]
	var hoehe := -z
	if waffe:
		var at := Vector2(h[0] * s, h[1]); var rot := 0.0; var hinten := row != 2
		var bahn := -1.9      # gleiche Winkel wie im Figurenblatt
		if waffen_nr >= 13:
			var zug: bool = st == "wind"
			waffe.frame = 14 if zug else 13
			if zug:
				bahn = face.angle() - 0.225 * s
				at = Vector2(cos(bahn) * 8.4, -13 + sin(bahn) * 6.6); rot = face.angle(); hinten = row == 1
			else: at += Vector2([0.8, -0.8, 1.2 * s][row], -2); hinten = false; rot = [0.2, PI - 0.2, 0.15 if s > 0 else PI - 0.15][row]
		elif waffen_nr >= 8: at += Vector2([1.6, -1.6, 3.0 * s][row], -1.5); hinten = false; rot = -PI / 2 + [0.12, -0.12, 0.1 * s][row]
		elif st in ["wind", "swing"]:
			bahn = face.angle() + lerpf(-1.9, 1.45, 0.0 if st == "wind" else clampf(1 - tm / 0.16, 0, 1)) * s
			at = Vector2(cos(bahn) * 8.4, -13 + sin(bahn) * 6.6); rot = bahn; hinten = sin(bahn) < -0.15 if row != 2 else sin(bahn) < -0.6
		else:
			rot = [-0.75, PI + 0.75, -0.5 if s > 0 else PI + 0.5][row]
			if shield_spr and not offen: at = Vector2([5.0, -5.0, 4.4 * s][row], -10); hinten = row == 1; rot = [-0.95, PI + 0.95, -0.95 if s > 0 else PI + 0.95][row]
		waffe.position = at + Vector2(0, hoehe); waffe.rotation = rot; waffe.scale.y = -1 if cos(rot) < 0 else 1; waffe.show_behind_parent = hinten
	if shield_spr:
		shield_spr.frame_coords.x = 3 if offen else row
		if offen:      # Deckung offen: der Schild hängt am freien Arm
			shield_spr.position = Vector2(h[2] * s - 0.8 if row == 0 else (h[2] * s + 0.8 if row == 1 else 3.0 * s), minf(h[3], -7) + 10.5 + hoehe)
			shield_spr.scale.x = 1.0 if row == 0 else (-1.0 if row == 1 else -s); shield_spr.show_behind_parent = row > 0
		else:
			var g := posmod(c - 23, 4)
			shield_spr.position = Vector2(0, (-0.5 if (g != 0 if row == 2 else g == 2) and c > 22 else 0.0) + hoehe)
			shield_spr.scale.x = s; shield_spr.show_behind_parent = row == 1

func _draw() -> void:
	super()
	draw_set_transform(Vector2.ZERO)
	if elite != "" and visible:
		var c := Color(ELITE[elite]); var h := hurt_rect().size.y + 8
		draw_set_transform(Vector2(0, -1), 0, Vector2(1, 0.45)); draw_circle(Vector2.ZERO, 11 + sin(anim * 4), Color(c, 0.3)); draw_arc(Vector2.ZERO, 11 + sin(anim * 4), 0, TAU, 28, Color(c, 0.75), 1.6); draw_set_transform(Vector2.ZERO)
		for i in 9: var u := fmod(anim * 0.7 + i * 0.111, 1.0); draw_rect(Rect2(cos(i * 2.4 + anim) * 10 - 0.9, -u * (h + 4) - 0.9 - z, 1.8, 1.8), Color(c, 1 - u))
		if elite == "schild" and huelle: draw_arc(Vector2(0, -h * 0.45 - z), h * 0.5 + 2, 0, TAU, 28, Color(c, 0.55 + 0.2 * sin(anim * 6)), 1.4)
		var b := 20.0; draw_rect(Rect2(-b / 2 - 1, -h - 9 - z, b + 2, 3.4), Color(0.05, 0.04, 0.1, 0.85)); draw_rect(Rect2(-b / 2, -h - 8.3 - z, b * clampf(float(hp) / max_hp, 0, 1), 2), c)
	if d.ai in ["sword", "guard"] and st in ["wind", "swing"]:
		var k := 0.0 if st == "wind" else clampf(1 - tm / 0.16, 0, 1)
		var a := face.angle() + lerpf(-1.9, 1.45, k) * (-1 if face.x < 0 else 1)      # gleiche Winkel wie im Figurenblatt
		if st == "swing": draw_arc(Vector2(0, -13), 19, face.angle() - 1.9 * (-1 if face.x < 0 else 1), a, 14, Color(1, 1, 1, 0.35), 3)
	was_dizzy = st in ["stun", "dizzy"]
	if was_dizzy:
		for i in 3:
			var p := Vector2(cos(anim * 5 + i * 2.1) * 10, -hurt_rect().size.y - 4 + sin(anim * 5 + i * 2.1) * 3)
			draw_rect(Rect2(p, Vector2(2, 2)), Color(1, 0.9, 0.3))
