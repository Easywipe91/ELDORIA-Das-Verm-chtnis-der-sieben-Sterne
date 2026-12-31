class_name Neryx extends Boss
## Tiefenschlange. Taucht zwischen fünf Becken. Beim Auftauchen schützt sie ein Wasserschleier und eine Ringwelle.
## Eis haftet nur, wenn sie zum Angriff ansetzt oder danach erschöpft ist. Eingefroren hält sie nur begrenzt viel Schaden still, dann sprengt sie das Eis.
const HOLES := [Vector2(72, 66), Vector2(248, 66), Vector2(72, 146), Vector2(248, 146), Vector2(160, 98)]
var hole := 4
var falsch := -1              # zweites Becken mit Blasen, dort taucht sie nicht auf
var frost := 0                # Eistreffer seit dem Auftauchen
var genommen := 0             # Schaden in dieser Starre
func offen() -> bool: return st in ["spit", "wave", "rain", "rest"]
func braucht() -> int: return 1 if phase == 1 or int(Game.s.diff) == 0 else 2

func setup() -> void:
	make_sprite("neryx", 4)
	shadow = 0
	kind = 2
	position = HOLES[4]
	visible = false
	st = "under"
	tm = 0.8

func eye() -> Vector2: return position + Vector2(0, -30)
func hurt_rect() -> Rect2: return Rect2(position.x - 15, position.y - 46, 30, 46)
func up() -> bool: return st in ["rise", "idle", "spit", "wave", "stun", "dying", "rain", "rest"]

func tick(dt: float) -> void:
	boss_tick(dt)
	match st:
		"under":
			visible = false
			if tm <= 0:
				var far := range(5).filter(func(i): return i != hole)
				hole = far[randi() % far.size()]
				position = HOLES[hole]; frost = 0
				falsch = far.filter(func(i): return i != hole).pick_random() if phase > 1 else -1
				go("bubble", 0.9)
		"bubble":  # Blasen kündigen den Auftauchort an
			if fmod(anim, 0.12) < dt: world.fx("drop", position + Vector2(randf_range(-12, 12), randf_range(-6, 2)))
			if falsch >= 0 and fmod(anim + 0.06, 0.12) < dt: world.fx("drop", HOLES[falsch] + Vector2(randf_range(-12, 12), randf_range(-6, 2)))
			if tm <= 0: visible = true; go("rise", 0.35); Sfx.play("roar"); world.fx("ring", position)
		"rise": if tm <= 0: go("idle", 0.55); world.wave(position + Vector2(0, -4), 74)      # wer schon am Becken wartet, muss ausweichen
		"idle":
			if tm <= 0:
				var seq: Array = [["spit", "wave"], ["spit", "rain", "wave"], ["rain", "spit", "wave", "spit"]][phase - 1]
				go(seq[order % seq.size()], 0.7)
				order += 1
		"spit":
			tint = Color(0.4, 0.8, 1, 0.45 if fmod(tm, 0.16) < 0.08 else 0.0)
			if tm <= 0:
				tint.a = 0
				var a := (pl().position + Vector2(0, -7) - position - Vector2(0, -20)).angle()
				Sfx.play("arrow")
				for i in range(-phase, phase + 1): world.shoot("water", position + Vector2(0, -13), Vector2.from_angle(a + i * 0.3) * 94, 1, false)
				n += 1
				tm = 0.6
				if n >= 1 + phase / 2: go("rest", 1.1)
		"wave":    # Ringwelle, Lücke per Ausweichrolle
			tint = Color(0.4, 0.8, 1, 0.45 if fmod(tm, 0.16) < 0.08 else 0.0)
			if tm <= 0:
				tint.a = 0
				Sfx.play("boom")
				world.wave(position + Vector2(0, -4), 82)
				n += 1
				tm = 0.75
				if n >= (2 if phase == 3 else 1): go("rest", 1.2)
		"rain":
			if tm <= 0:
				world.thorn(pl().position + pl().vel * 0.3, 0.65)
				world.thorn(Vector2(randf_range(30, 290), randf_range(80, 156)), 0.65)
				n += 1
				tm = 0.32
				if n >= 4 + phase: go("rest", 1.0)
		"rest": if tm <= 0: go("under", 0.7); world.fx("ring", position); Sfx.play("dodge")
		"stun":
			tint = Color(0.65, 0.9, 1, 0.6)
			if tm <= 0: _tauen()
	if up() and st != "stun" and hurt_rect().grow(-4).intersects(pl().hurt_rect()): pl().take_hit(1, position, {"block": false})
	spr.frame = 3 if st in ["stun", "dying"] else (2 if st in ["spit", "wave", "rain"] else int(anim * 3) % 2)
	if st == "rest": spr.frame = 2; tint = Color(0.5, 0.6, 0.8, 0.22)      # erschöpft
	elif st in ["rise", "idle"]: tint = Color(0.45, 0.85, 1, 0.3 + 0.12 * sin(anim * 14))      # Wasserschleier
	elif st in ["under", "bubble"]: tint.a = 0
	if frost > 0 and offen(): tint = Color(0.7, 0.92, 1, 0.5)
	if light: light.enabled = visible

## Sprengt das Eis: Splitter und eine Welle treiben Kael weg
func _tauen() -> void:
	tint.a = 0; frost = 0; go("under", 0.6); Sfx.play("bruch"); world.wave(position + Vector2(0, -4), 90)
	for i in 5: world.fx("poof", position + Vector2(randf_range(-16, 16), randf_range(-36, -4)))

func take(dmg: int, from: Vector2, _kb: float, how: String) -> String:
	if not alive or inv > 0 or not up(): return ""
	if how == "frost" and offen():
		frost += 1; Game.s.mp = minf(Game.s.max_mp, Game.s.mp + 2)
		if frost < braucht(): inv = 0.25; flash = 0.1; Sfx.play("hit"); world.einschlag("frost", hurt_rect().get_center()); tm = maxf(tm, 0.7); return "hit"
		genommen = 0; stun(3.0); return hurt(1)
	if st != "stun": return deny(from)
	genommen += dmg
	var res := hurt(dmg)
	if alive and st == "stun" and genommen >= max_hp * [0.34, 0.24, 0.2][int(Game.s.diff)]: _tauen()
	return res

func on_phase() -> void: frost = 0; go("under", 1.0)
