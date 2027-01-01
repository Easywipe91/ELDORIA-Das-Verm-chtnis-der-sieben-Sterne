class_name Wildlife extends Enemy
## Tierwelt von Eldoria: Gegner mit eigenem Körper und eigenem Verhalten.
var kids := 0
var line := 0.0                # Zunge, Strahl oder Stoß: Länge
var pts := []                  # Wachgang
var pi := 0
var seen := 0.0
var loot := 0
var shards := 4
var side := 1.0 if randf() < 0.5 else -1.0

func _ai_puppe(_dt: float) -> void: pass

func hit_near(r: float, o := {"block": false}) -> void:
	if to_p().length() < r: world.player.take_hit(int(d.damage), position, o)

# Igel und Magmaschildkröte: rollen sich ein, prallen ab, sind danach benommen
func _ai_roll(dt: float) -> void:
	match st:
		"idle":
			if sees(): go("wind", 0.55)
			else: _roam(dt)
		"wind":
			telegraph(true)
			if tm <= 0: tint.a = 0; aim = to_p().normalized(); bounces = 0; go("spin", 2.6); Sfx.play("spin")
		"spin":
			for ax in [Vector2(aim.x, 0), Vector2(0, aim.y)]:
				if move(ax * float(d.get("roll", 135)) * dt): aim *= Vector2(-1, 1) if ax.y == 0 else Vector2(1, -1); bounces += 1; Sfx.play("block", 0.2)
			if bounces >= int(d.get("bounce", 2)) or tm <= 0: go("dizzy", 1.8)
		"dizzy", "stun": if tm <= 0: go("idle", 0.4)
		_: go("idle", 0.4)

# Hirschkäfer: rammt, liegt nach Wand oder Schild auf dem Rücken
func _ai_ram(dt: float) -> void:
	match st:
		"idle":
			if sees():
				face = four(to_p(), face); move(to_p().normalized() * d.speed * dt)
				if tm <= 0 and to_p().length() < 90: go("wind", 0.6)
			else: _roam(dt)
		"wind":
			telegraph(true); face = four(to_p(), face)
			if tm <= 0: tint.a = 0; aim = to_p().normalized(); go("dash", 0.85)
		"dash":
			if move(aim * 165 * dt): world.shake(3); Sfx.play("boom"); go("dizzy", 2.4)
			elif tm <= 0: go("rest", 0.6)
		"rest", "dizzy", "stun": if tm <= 0: go("idle", 0.8)

# Wespe: tänzelt heran, sticht zu
func _ai_wasp(dt: float) -> void:
	z = 11 + sin(anim * 9) * 2
	match st:
		"idle":
			if sees(): go("side", randf_range(0.8, 1.7))
			else: _roam(dt, 0.8)
		"side":
			var v := to_p()
			move((v.normalized() * (1.0 if v.length() > 52 else -0.6) + v.normalized().orthogonal() * side * sin(anim * 4) * 1.6) * d.speed * dt)
			if tm <= 0: go("wind", 0.32)
		"wind":
			telegraph(true)
			if tm <= 0: tint.a = 0; aim = to_p().normalized(); go("dash", 0.3)
		"dash":
			z = 5; move(aim * 185 * dt)
			if tm <= 0: go("rest", 0.5)
		"rest": move(-aim * 45 * dt); if tm <= 0: go("side", randf_range(0.8, 1.7))

# Nest: schickt Wespen, bis es zerstört ist
func _ai_nest(_dt: float) -> void:
	if sees() and tm <= 0 and world.foes().filter(func(e): return e.id == "wasp").size() < 3:
		tm = 2.6; var e: Enemy = world.spawn("wasp", position + Vector2(randf_range(-12, 12), 6)); e.d = e.d.duplicate(); e.d.chance = 0.0; e.d.drop2 = []; world.fx("poof", position + Vector2(0, -10))

# Sporling: sieht aus wie ein Pilz und bläst eine Sporenwolke
func _ai_spore(_dt: float) -> void:
	match st:
		"idle": if to_p().length() < 42 and sees(): go("wind", 0.75)
		"wind":
			telegraph(true)
			if tm <= 0:
				tint.a = 0; Sfx.play("grass"); go("puff", 1.0)
				for i in 9: var f: Fx = world.fx("poof", position + Vector2.from_angle(i * TAU / 9) * randf_range(10, 28) + Vector2(0, -5)); f.modulate = Color(0.75, 0.95, 0.4)
		"puff": hit_near(31); if tm <= 0: go("rest", 1.3)
		"rest", "stun": if tm <= 0: go("idle", 0.2)
		_: go("idle", 0.3)

# Kröte: hüpft auf Abstand und angelt mit der Zunge
func _ai_toad(dt: float) -> void:
	match st:
		"idle":
			z = 0; line = 0
			if tm <= 0:
				if sees() and to_p().length() < 74: aim = to_p().normalized(); go("wind", 0.5)
				else: aim = to_p().normalized() if sees() else Vector2.from_angle(randf() * TAU); go("hop", 0.42)
		"hop": z = sin(clampf(1 - tm / 0.42, 0, 1) * PI) * 12; move(aim * d.speed * dt); if tm <= 0: go("idle", randf_range(0.5, 1.0))
		"wind": telegraph(true); if tm <= 0: tint.a = 0; go("lash", 0.36); Sfx.play("swing")
		"lash":
			line = sin((1 - tm / 0.36) * PI) * 78
			var tip := position + aim * line + Vector2(0, -4)
			if not struck and world.player.hurt_rect().grow(3).has_point(tip):
				struck = true
				if world.player.take_hit(int(d.damage), position) == "hit": world.player.knock = -aim * 240
			if tm <= 0: line = 0; go("rest", 0.9)
		"rest", "stun": z = 0; if tm <= 0: go("idle", 0.3)

# Keiler: lange Ansturmbahn, lenkt etwas nach
func _ai_boar(dt: float) -> void:
	match st:
		"idle":
			if sees(): go("wind", 0.7); Sfx.play("growl")
			else: _roam(dt)
		"wind": telegraph(true); face = four(to_p()); if tm <= 0: tint.a = 0; aim = to_p().normalized(); go("dash", 1.5)
		"dash":
			aim = aim.lerp(to_p().normalized(), dt * 1.1).normalized()
			if fmod(anim, 0.12) < dt: world.fx("leaf", position)
			if move(aim * 150 * dt): world.shake(4); Sfx.play("boom"); go("dizzy", 1.9)
			elif tm <= 0: go("rest", 0.8)
		"rest", "dizzy", "stun": if tm <= 0: go("idle", 0.3)

# Schneekobold: wirft Schneebälle, taucht im Schnee weg
func _ai_thrower(dt: float) -> void:
	match st:
		"idle":
			if sees(): go("wind", 0.55)
			else: _roam(dt)
		"wind":
			telegraph(true)
			if tm <= 0:
				# Der Ball verlässt die Hand vorn am ausgestreckten Arm und fliegt von dort auf Kael zu
				var hand := position + Vector2((1 if to_p().x >= 0 else -1) * 11, -12)
				tint.a = 0; bounces += 1; Sfx.play("swing"); world.shoot(d.get("shot", "snow"), hand, (world.player.position + Vector2(0, -7) + world.player.vel * 0.35 - hand).normalized() * 118, int(d.damage), false); go("wurf", 0.2)
		"wurf": if tm <= 0: go("rest" if bounces >= 3 else "greif", 0.5 if bounces >= 3 else 0.2); if bounces >= 3: bounces = 0
		"greif": if tm <= 0: go("wind", 0.4)
		"rest": if tm <= 0: world.fx("poof", position); visible = false; go("under", 1.1)
		"under":
			if tm <= 0:
				for i in 20:
					var q = world.player.position + Vector2.from_angle(randf() * TAU) * randf_range(62, 95) as Vector2
					if world.free_at(q, hw, bh, 1) and q.distance_to(home) < 130: position = q; break
				visible = true; world.fx("poof", position); go("idle", 0.5)
		"stun": if tm <= 0: go("idle", 0.3)

# Walross: rutscht auf dem Bauch und lenkt kaum
func _ai_slide(dt: float) -> void:
	match st:
		"idle":
			if sees():
				move(to_p().normalized() * d.speed * dt); face = four(to_p(), face)
				if tm <= 0: go("wind", 0.7)
			else: _roam(dt)
		"wind": telegraph(true); if tm <= 0: tint.a = 0; aim = to_p().normalized() * 190; go("dash", 2.0); Sfx.play("push")
		"dash":
			aim = aim.move_toward(to_p().normalized() * 60, dt * 95)
			if fmod(anim, 0.1) < dt: world.fx("drop", position)
			for ax in [Vector2(aim.x, 0), Vector2(0, aim.y)]: if move(ax * dt): aim *= Vector2(-0.7, 1) if ax.y == 0 else Vector2(1, -0.7); world.shake(2)
			if tm <= 0 or aim.length() < 35: go("dizzy", 1.6)
		"dizzy", "rest", "stun": if tm <= 0: go("idle", randf_range(0.8, 1.6))

# Kugelfisch: bläht sich auf und verschießt Stacheln
func _ai_puff(dt: float) -> void:
	z = 7 + sin(anim * 3) * 2
	match st:
		"idle":
			if sees():
				move(to_p().normalized() * d.speed * dt)
				if to_p().length() < 58 and tm <= 0: go("wind", 0.8)
			else: _roam(dt)
		"wind":
			telegraph(true)
			if tm <= 0: tint.a = 0; Sfx.play("spit"); go("rest", 1.4); for i in 8: world.shoot(d.get("shot", "seed"), position + Vector2(0, -8), Vector2.from_angle(i * TAU / 8 + 0.2) * 92, int(d.damage), false)
		"rest", "stun": if tm <= 0: go("idle", 1.0)

# Glutschnecke: zieht eine brennende Spur, verkriecht sich nach jedem Treffer
func _ai_snail(dt: float) -> void:
	match st:
		"idle":
			if sees(): move(to_p().normalized() * d.speed * dt); face = four(to_p(), face)
			else: _roam(dt, 0.7)
			if fmod(anim, 0.5) < dt: world.fx("glut", position)
		"rest": if tm <= 0: go("idle", 0.2)
		_: if tm <= 0: go("idle", 0.2)

# Krähe und Gewitterwolke: fliegen über Kael und werfen etwas ab
func _ai_bomber(dt: float) -> void:
	z = move_toward(z, (5.0 if st == "rest" and tm > 0.35 else 24.0) + sin(anim * 4) * 2, dt * 70)      # nach dem Wurf sinkt sie ab und ist zu treffen
	match st:
		"idle":
			if sees(): go("over", 2.4)
			else: _roam(dt, 0.6)
		"over":
			var g: Vector2 = world.player.position + world.player.vel * 0.2
			position = position.move_toward(g, d.speed * dt)
			if position.distance_to(g) < 9: go("wind", 0.45)
			elif tm <= 0: go("rest", 0.4)
		"wind":
			telegraph(true)
			if tm <= 0: tint.a = 0; go("rest", 2.0); Sfx.play("spit"); _bomb(position)
		"rest": position += Vector2(cos(home.x), sin(home.x)) * 12 * dt; if tm <= 0: go("idle", 0.2)
		_: if tm <= 0: go("idle", 0.2)
func _bomb(p: Vector2) -> void: world.fx("strike", p).mode = d.get("strike", "ember")

# Funke: zuckt umher und teilt sich beim ersten Mal
func _ai_spark(dt: float) -> void:
	z = 5 + absf(sin(anim * 8)) * 4
	if tm <= 0:
		tm = randf_range(0.25, 0.55)
		aim = (to_p().normalized().rotated(randf_range(-0.9, 0.9)) if sees() else Vector2.from_angle(randf() * TAU))
	if move(aim * d.speed * dt): aim = -aim

# Echse: klaut Münzen und rennt davon
func _ai_thief(dt: float) -> void:
	match st:
		"idle":
			if sees(): go("chase", 6)
			else: _roam(dt)
		"chase":
			move(to_p().normalized() * d.speed * dt); face = four(to_p(), face)
			if to_p().length() < 13 and world.player.state != Player.S.DODGE:
				loot = mini(12, int(Game.s.coins)); Game.s.coins = int(Game.s.coins) - loot; Sfx.play("coin"); Game.toast.emit("-%d" % loot); go("flee", 7)
			elif tm <= 0: go("idle", 1)
		"flee":
			if move((-to_p().normalized()).rotated(sin(anim * 3) * 0.7) * d.speed * 1.12 * dt): aim = Vector2.from_angle(randf() * TAU); move(aim * d.speed * dt)
			if tm <= 0: world.fx("poof", position); loot = 0; go("idle", 1)
		"stun", "rest": if tm <= 0: go("flee" if loot > 0 else "idle", 4)
func die() -> void:
	for i in loot: world.drop("coin", position)
	if d.has("split"): for i in 2: var e: Enemy = world.spawn(d.split, position + Vector2(-9 + i * 18, 0)); e.inv = 0.4
	super()

# Kaktusling: stellt sich tot, schießt Stacheln, hüpft weiter
func _ai_cactus(dt: float) -> void:
	match st:
		"idle": if to_p().length() < 60 and sees(): go("wind", 0.6)
		"wind":
			telegraph(true)
			if tm <= 0: tint.a = 0; Sfx.play("spit"); go("rest", 0.7); for i in 6: world.shoot("seed", position + Vector2(0, -9), Vector2.from_angle(to_p().angle() + (i - 2.5) * 0.32) * 100, int(d.damage), false)
		"rest": if tm <= 0: aim = to_p().normalized().rotated(randf_range(-0.8, 0.8)); go("hop", 0.45)
		"hop": z = sin(clampf(1 - tm / 0.45, 0, 1) * PI) * 11; move(aim * 66 * dt); if tm <= 0: z = 0; go("idle", 0.6)
		"stun": z = 0; if tm <= 0: go("idle", 0.3)

# Wolkenschaf: holt Luft und pustet Kael weg
func _ai_gust(dt: float) -> void:
	z = 8 + sin(anim * 2) * 3
	match st:
		"idle":
			if sees():
				move(to_p().normalized().rotated(1.1 * side) * d.speed * dt)
				if tm <= 0: go("wind", 0.8)
			else: _roam(dt)
		"wind": telegraph(true); if tm <= 0: tint.a = 0; aim = to_p().normalized(); go("blow", 1.0); Sfx.play("dodge")
		"blow":
			if to_p().length() < 105 and to_p().normalized().dot(aim) > 0.72: world.player.position += Vector2.ZERO; world.player.move(aim * 78 * dt)
			if fmod(anim, 0.09) < dt: world.fx("drop", position + aim * randf_range(12, 60) + Vector2(0, -8)).vel = aim * 90
			if not struck and to_p().length() < 18: struck = true; hit_near(18, {})
			if tm <= 0: go("rest", 0.8)
		"rest", "stun": if tm <= 0: go("idle", randf_range(0.8, 1.6))

# Irrlicht: umkreist Kael, wird schneller, platzt
func _ai_wisp(dt: float) -> void:
	z = 9 + sin(anim * 4) * 4
	match st:
		"idle":
			if sees(): go("chase", 2.6)
			else: _roam(dt, 0.9)
		"chase":
			move((to_p().normalized() * (0.9 if to_p().length() > 34 else -0.2) + to_p().normalized().orthogonal() * side) * d.speed * dt)
			if tm <= 0 and to_p().length() < 48: go("wind", 0.85)
			elif tm < -2: go("idle", 0.5)
		"wind":
			telegraph(true); move(to_p().normalized() * 26 * dt)
			if tm <= 0:
				world.fx("boom", position + Vector2(0, -9)); Sfx.play("boom"); world.shake(3); hit_near(27)
				alive = false; world.enemy_died(self); queue_free()
		_: if tm <= 0: go("idle", 0.3)

# Nachtmahr: verschwindet und bricht aus dem Schatten hervor
func _ai_mare(dt: float) -> void:
	match st:
		"idle":
			modulate.a = 1
			if sees(): go("fade", 0.5)
			else: _roam(dt)
		"fade": modulate.a = maxf(0.12, tm / 0.5); if tm <= 0: go("gone", 0.7)
		"gone":
			if tm <= 0:
				for i in 16:
					var q: Vector2 = world.player.position + Vector2.from_angle(randf() * TAU) * 74
					if world.free_at(q, hw, bh, 1): position = q; break
				modulate.a = 1; world.fx("poof", position + Vector2(0, -10)); go("wind", 0.55); Sfx.play("geist")
		"wind": telegraph(true); if tm <= 0: tint.a = 0; aim = to_p().normalized(); go("dash", 0.7)
		"dash":
			if move(aim * 215 * dt): tm = 0
			if tm <= 0: go("rest", 1.2)
		"rest", "stun": modulate.a = 1; if tm <= 0: go("idle", 0.4)

# Augenranke: zielt, dann ein Strahl. Nur mit offenem Auge verwundbar
func _ai_eye(_dt: float) -> void:
	match st:
		"idle": if sees() and tm <= 0: aim = to_p().normalized(); go("wind", 1.0)
		"wind":
			if tm > 0.3: aim = aim.slerp((to_p() + Vector2(0, -2)).normalized(), 0.05)
			if tm <= 0: go("beam", 0.4); Sfx.play("charge"); line = 0
		"beam":
			var c := position + Vector2(0, -16)
			for i in range(2, 40):
				var q := c + aim * i * 5
				if world.blocked(Vector2i((q / 16).floor()), 3): break
				line = i * 5
				if not struck and world.player.hurt_rect().has_point(q): struck = true; world.player.take_hit(int(d.damage), position, {"magic": true})
			if tm <= 0: line = 0; go("rest", 1.6)
		"rest", "stun": if tm <= 0: go("idle", randf_range(0.8, 1.5))

# Splitterling: vier kreisende Scherben schützen den Kern, bis er sie geworfen hat
func _ai_shard(dt: float) -> void:
	z = 7 + sin(anim * 2.4) * 3
	match st:
		"idle":
			if sees():
				move((to_p().normalized() * (1.0 if to_p().length() > 70 else -0.7) + to_p().normalized().orthogonal() * side * 0.7) * d.speed * dt)
				if tm <= 0: go("wind", 0.4)
			else: _roam(dt)
		"wind":
			telegraph(true)
			if tm <= 0: tint.a = 0; shards -= 1; Sfx.play("spit"); world.shoot("shadow", position + Vector2(0, -9), to_p().normalized() * 120, int(d.damage), false); go("idle" if shards > 0 else "dizzy", 0.8 if shards > 0 else 2.6)
		"dizzy", "stun": if tm <= 0: shards = 4; world.fx("ring", position); go("idle", 1.0)
		"rest": if tm <= 0: go("idle", 0.5)

# Wache: geht ihren Weg, sieht nur nach vorn. Von hinten lässt sie sich außer Gefecht setzen
func _ai_sentry(dt: float) -> void:
	if st == "stun":
		seen = 0
		if tm <= 0: go("idle", 0.5)
		return
	var g: Vector2 = pts[pi] if pts.size() > 0 else home
	if position.distance_to(g) > 2: face = four(g - position, face); position = position.move_toward(g, d.speed * dt); st = "chase"; tm = 1.4
	else:
		st = "idle"
		if tm <= 0: pi = (pi + 1) % maxi(1, pts.size()); tm = 1.4
	if _spies(): seen += dt * (2.0 if to_p().length() < 34 else 1.0)
	else: seen = maxf(0, seen - dt)
	if seen > 0.45: seen = 0; world.story.caught()
func _spies() -> bool:
	var v := to_p()
	if v.length() > 74 or world.player.shade > 0 or world.player.hidden_t > 0 or v.length() > 9 and v.normalized().dot(face) < 0.8: return false
	for i in range(1, int(v.length() / 8)): if world.blocked(Vector2i(((position + v.normalized() * i * 8 + Vector2(0, -5)) / 16).floor()), 0): return false
	return true

func _touch() -> void:
	if d.ai in ["nest", "spore", "eye", "sentry", "puppe"] or d.ai == "thief" or d.ai == "bomber" and z > 14 or st in ["fade", "gone", "dizzy"]: return
	super()

func guards(from: Vector2) -> bool:
	match d.ai:
		"roll": return st == "spin"
		"ram": return st in ["wind", "dash", "idle"] and face.dot((from - position).normalized()) > 0.4
		"snail": return st == "rest"
		"eye": return st == "rest" or st == "idle"
		"shard": return st != "dizzy" and st != "stun"
	return super(from)

func take(dmg: int, from: Vector2, kb: float, how: String) -> String:
	if d.ai == "mare" and st in ["fade", "gone"]: return ""
	if d.ai == "sentry":
		if inv > 0 or st == "stun": return ""
		inv = 0.3
		if face.dot((from - position).normalized()) > 0.35 and how != "sleep": world.story.caught(); return "block"
		go("stun", 14.0); Sfx.play("hit"); world.fx("spark", position + Vector2(0, -10)); return "hit"
	if d.ai == "ram" and how in ["bomb", "hammer"] and st != "dizzy": go("dizzy", 2.4)
	var r := super(dmg, from, kb, how)
	if r == "hit" and alive:
		if d.ai == "snail" and how != "frost": go("rest", 1.1)
		if d.ai in ["nest", "spore", "eye", "puppe"]: knock = Vector2.ZERO
	return r

func blocked_by_shield() -> void: if d.ai == "ram" and st == "dash": go("dizzy", 2.4)

func _visual() -> void:
	var a := anim
	match d.ai:
		"roll": spr.frame = 2 if st in ["spin", "wind"] else (3 if st == "dizzy" else int(a * 6) % 2); spr.flip_h = st == "spin" and int(a * 14) % 4 in [1, 2]; spr.flip_v = st == "spin" and int(a * 14) % 4 in [2, 3]
		"ram", "snail": spr.frame = 3 if st in ["dizzy", "stun"] or d.ai == "snail" and st == "rest" else (2 if st in ["wind", "dash"] else int(a * 7) % 2)
		"wasp", "wisp", "bomber", "puff", "gust", "spark", "shard": spr.frame = 2 if st in ["wind", "dash", "blow", "dizzy"] else int(a * (18 if d.ai == "wasp" else 6)) % 2
		"nest": spr.frame = int(a * 3) % 2
		"puppe": spr.rotation = sin(a * 30) * 0.2 if inv > 0 else 0.0
		"spore", "cactus": spr.frame = 2 if st in ["wind", "puff"] else (0 if st == "idle" else 1)
		"toad": spr.frame = 1 if st == "hop" else (2 if st in ["wind", "lash"] else 0)
		"boar", "slide", "mare", "thief": spr.frame = 2 if st in ["wind", "rest", "dizzy"] else int(a * (13 if st in ["dash", "flee"] else 7)) % 2; if d.ai == "slide" and st == "dash": spr.frame = 3
		"thrower": spr.frame = {"wind": 2, "wurf": 3, "greif": 4}.get(st, int(a * 6) % 2)
		"eye": spr.frame = 1 if st in ["wind", "beam"] else (2 if st == "rest" else 0)
		_: super(); if d.ai == "sentry": queue_redraw()
	if d.ai != "sentry":
		var fx := aim.x if st in ["dash", "spin", "lash", "hop"] else to_p().x
		if absf(fx) > 1 or st in ["dash", "hop"] and absf(fx) > 0.05: spr.scale.x = signf(fx)
		if d.has("small"): spr.scale = Vector2(signf(spr.scale.x), 1) * 0.7
	if d.ai in ["toad", "eye", "shard", "sentry"] or was_dizzy or st in ["dizzy", "stun"]: queue_redraw()

func _draw() -> void:
	super()
	draw_set_transform(Vector2.ZERO)
	match d.ai:
		"toad": if line > 2: draw_line(Vector2(0, -6), aim * line + Vector2(0, -5), Color("701830"), 4); draw_line(Vector2(0, -6), aim * line + Vector2(0, -5), Color("f07890"), 2); draw_circle(aim * line + Vector2(0, -5), 3, Color("f07890"))
		"eye":
			var c := Vector2(0, -16)
			if st == "wind": draw_line(c, c + aim * 180, Color(1, 0.3, 0.5, 0.25 + 0.25 * sin(anim * 30)), 1)
			if st == "beam": for w in [[8, "50206c"], [5, "d04898"], [2, "fff0ff"]]: draw_line(c, c + aim * line, Color(w[1]), w[0])
		"shard":
			for i in shards:
				var q := Vector2(cos(anim * 3 + i * TAU / 4) * 14, -9 - z + sin(anim * 3 + i * TAU / 4) * 7)
				draw_colored_polygon(PackedVector2Array([q + Vector2(0, -5), q + Vector2(3, 0), q + Vector2(0, 5), q + Vector2(-3, 0)]), Color("b070f0")); draw_line(q + Vector2(0, -4), q + Vector2(-2, 0), Color("f0d8ff"))
		"sentry":
			if st != "stun":
				var pl := PackedVector2Array([Vector2(0, -4)])
				for i in 9: pl.append(Vector2(0, -4) + Vector2.from_angle(face.angle() + lerpf(-0.62, 0.62, i / 8.0)) * 74)
				draw_colored_polygon(pl, Color(1, 0.35 if seen > 0 else 0.85, 0.3, 0.3 if seen > 0 else 0.2))
			else: for i in 3: draw_string(UiBase.font, Vector2(4 + i * 5, -30 - i * 5 - fmod(anim * 4, 3)), "z", HORIZONTAL_ALIGNMENT_LEFT, -1, 10, Color.WHITE)
