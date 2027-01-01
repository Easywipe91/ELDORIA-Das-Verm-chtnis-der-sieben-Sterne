class_name Cine extends Node
## Gespielte Szene: arbeitet eine Befehlsliste aus data/scenes.json ab. Kael und Begleiter werden solange durch Puppen vertreten.
var world: World
var id := ""
var cmd := []
var i := 0
var t := 0.0
var puppets := {}             # Name -> Puppet
var cam = null                # Kameraziel oder null = Kael
var cam_to = null
var cam_sp := 60.0
var follow := ""
var black := 0.0
var black_to := 0.0
var black_sp := 1.0
var white := 0.0
var mode := ""                # worauf gewartet wird
var over := false
var hidden := []
var age := 0.0                # für die Filmbalken
var star := -1.0              # fallender Stern
var herzen := false          # Herzleiste in der Szene zeigen
var heil := -1.0              # Herzen füllen sich einzeln: Zeit bis zum nächsten
var suppe: Rast.Suppe

static func at(x: float, y: float) -> Vector2: return Vector2(x * 16 + 8, y * 16 + 14)

func start(w: World, i_: String, liste := []) -> void:
	world = w; id = i_; cmd = liste if not liste.is_empty() else Game.scenes[i_].cmd
	world.player.vel = Vector2.ZERO; world.player.charge = 0
	if world.player.state != Player.S.DEAD: world.player.set_state(Player.S.MOVE); world.player.visible = true
	cam = world.cam + Game.view / 2 - Vector2(0, 24)
	for e in world.foes(): if e.visible: e.visible = false; hidden.append(e)      # Gegner stehen nicht im Bild

func who(n: String) -> Puppet:
	if puppets.has(n): return puppets[n]
	var p: Puppet = null
	if n == "kael": p = Puppet.new(Game.kael()); p.position = world.player.position; p.face = Actor.four(world.player.face); world.player.visible = false
	elif world.mate and world.mate.id == n: p = Puppet.new(n); p.position = world.mate.position; p.face = world.mate.face; world.mate.visible = false
	else:
		for q in world.props: if q.type == "npc" and q.key == n: p = Puppet.new("dog" if n.begins_with("dog") else Game.npcs[n].look); p.position = q.position + Vector2(0, -2); p.face = q.face; q.visible = false; p.src = q; break
	if p == null: p = Puppet.new("kael"); push_error("Szene %s kennt %s nicht" % [id, n])
	return put(n, p)

func put(n: String, p: Puppet) -> Puppet:
	p.world = world; puppets[n] = p; world.ents.add_child(p); p.reset_physics_interpolation(); return p

func spot(a) -> Vector2: return who(a).position + Vector2(0, -8) if a is String else at(a[0], a[1])

func fades(dt: float) -> void:
	white = maxf(0, white - dt * 1.4); age += dt
	if star >= 0: star += dt
	black = move_toward(black, black_to, dt / black_sp)

func tick(dt: float) -> void:
	t = maxf(0, t - dt)
	if follow != "" and puppets.has(follow): cam_to = puppets[follow].position + Vector2(0, -10)
	if cam_to != null: cam = cam.move_toward(cam_to, cam_sp * dt * (1.0 if follow == "" else 3.0))
	match mode:
		"wait": if t > 0: return
		"walk": if puppets.values().any(func(p): return p.going): return
		"cam": if cam != cam_to and cam.distance_to(_limit(cam_to)) > 1 and t > 0: return
		"fade": if black != black_to: return
		"heilen": if not _heile(dt): return
	mode = ""
	while mode == "" and not over:
		if i >= cmd.size(): finish(); return
		var c: Array = cmd[i]; i += 1
		_do(c, false)

## Ein Herz nach dem anderen, danach die Magie. Fertig, wenn alles voll ist.
func _heile(dt: float) -> bool:
	heil -= dt
	if suppe: suppe.voll = move_toward(suppe.voll, 0.0, dt * 0.3)
	if heil > 0: return false
	if Game.s.hp < Game.s.max_hp:
		Game.s.hp = mini(Game.s.hp + 2 - int(Game.s.hp) % 2, Game.s.max_hp); Sfx.play("pickup"); heil = 0.3 if Game.s.max_hp <= 20 else 0.2
		world.fx("spark", spot("kael") + Vector2(randf_range(-7, 7), -14))
		if Game.s.hp >= Game.s.max_hp: Sfx.play("heal"); heil = 0.7
		return false
	if Game.s.mp < Game.s.max_mp: Game.s.mp = minf(Game.s.max_mp, Game.s.mp + dt * maxf(12.0, Game.s.max_mp)); return false
	return true

func _limit(p: Vector2) -> Vector2:
	var b := Vector2(world.size) * 16; var h := Game.view / 2
	return Vector2(clampf(p.x, minf(h.x, b.x / 2), maxf(b.x - h.x, b.x / 2)), clampf(p.y, minf(h.y, b.y / 2), maxf(b.y - h.y, b.y / 2)))

func _do(c: Array, fast: bool) -> void:
	match c[0]:
		"say": if not fast: mode = "talk"; world.talk.emit(c[1], c.slice(2), [])
		"add":
			for q in world.props: if q.type == "npc" and q.key == c[1]: q.visible = false; hidden.append(q)      # steht schon hier: nicht doppelt zeigen
			var p := Puppet.new(c[2]); p.position = at(c[3], c[4]); p.face = Puppet.DIR[c[5] if c.size() > 5 else "s"]; put(c[1], p)
		"walk", "run", "go":      # go: läuft los, die Szene geht weiter
			var p := who(c[1])
			if fast: p.position = at(c[2], c[3])
			else: p.go(at(c[2], c[3]), 95.0 if c[0] == "run" else (c[4] if c.size() > 4 else 48.0)); mode = "walk" if c[0] != "go" else ""
		"join": if not fast: mode = "walk"
		"face": var p := who(c[1]); p.face = Puppet.DIR[c[2]] if Puppet.DIR.has(c[2]) else Actor.four(who(c[2]).position - p.position)
		"pose": who(c[1]).pose = int(c[2])
		"fling":      # wird weggeschleudert, überschlägt sich und bleibt liegen
			var p := who(c[1])
			if fast: p.position = at(c[2], c[3]); p.lie(true)
			else: p.fling(at(c[2], c[3])); mode = "walk"
		"lie": who(c[1]).lie(bool(c[2]))
		"bed": var p := who(c[1]); p.position = at(c[2], c[3]); p.bed(true)
		"unbed":
			var p := who(c[1]); p.bed(false)
			if fast: p.position = at(c[2], c[3])
			else: p.aufstehen(at(c[2], c[3])); mode = "walk"
		"faden":
			var pt := func(v): return who(v) if v is String else at(v[0], v[1]) + Vector2(0, -11)
			if not fast: world.faden.spann(pt.call(c[1]), pt.call(c[2]), c[3] if c.size() > 3 else 3.0, c[4] if c.size() > 4 else 1.5)
		"jump": who(c[1]).jump()
		"emote": var p := who(c[1]); p.emote = c[2]; p.emote_t = 1.4; Sfx.play("ui"); if not fast: mode = "wait"; t = 0.7
		"del":
			var p := who(c[1])
			if c.size() < 3: world.fx("poof", p.position + Vector2(0, -8))
			p.visible = false; p.gone = true
		"cam":
			if fast: return
			follow = ""; cam_sp = c[3] if c.size() > 3 else 70.0
			if c[1] is String: follow = c[1]; who(c[1]); cam_to = puppets[c[1]].position + Vector2(0, -10)
			else: cam_to = at(c[1], c[2])
			cam_to = _limit(cam_to)
			if follow == "": mode = "cam"; t = 6.0
		"wait": if not fast: mode = "wait"; t = c[1]
		"fx": if not fast: world.fx(c[1], spot(c[2]))
		"sfx": if not fast: Sfx.play(c[1])
		"jingle": if not fast: Sfx.jingle(c[1])
		"music": Sfx.music(c[1])
		"shake": if not fast: world.shake(c[1])
		"white": if not fast and Game.set_.flash: white = 1.0
		"star": if not fast: star = 0.0; Sfx.play("charge", 0)
		"heilen":
			if fast: Game.act("heal")
			else: mode = "heilen"; heil = 0.6; t = 0.0; herzen = true
		"suppe":
			for q in world.props: if q.type == "deco" and q.key == "tisch" and q.spr: q.spr.texture = Game.tex("sprites/tisch_leer")      # abgeräumt, damit die Suppe Platz hat
			if not fast: suppe = Rast.Suppe.new(); suppe.position = at(c[1], c[2]) + Vector2(0, -22); suppe.z_index = 1; world.ents.add_child(suppe)
		"essen": who(c[1]).isst = bool(c[2])
		"clock": Game.s.clock = float(c[1])
		"fade": black_to = c[1]; black_sp = maxf(0.05, c[2] if c.size() > 2 else 0.7); if fast: black = black_to
		"faded": if not fast: mode = "fade"
		"act": world.talk.emit("", [], c.slice(1))
		_: push_error("Szene %s: unbekannter Befehl %s" % [id, c[0]])

func skip() -> void:
	if over: return
	mode = ""
	while i < cmd.size() and not over: var c: Array = cmd[i]; i += 1; _do(c, true)
	finish()

func finish() -> void:
	if over: return
	over = true
	if not id in ["rast", "andenken"]: Game.set_flag("sc_" + id)
	if suppe: suppe.queue_free()
	var old := world.cam; var dunkel := black > 0.97
	world.dark_left.emit(black)      # Schwarz bleibt stehen, bis der Kartenwechsel oder das Aufblenden übernimmt
	if puppets.has("kael"):
		var p: Puppet = puppets.kael
		world.player.position = p.position if world.free_at(p.position, 5, 7, 1) or not world.story.ride.is_empty() else world.near_free(p.position)
		world.player.face = p.face; world.player.visible = true
	if world.mate: if puppets.has(world.mate.id): world.mate.position = puppets[world.mate.id].position; world.mate.trail.clear(); world.mate.visible = true
	for n in puppets:
		var p: Puppet = puppets[n]; var q = p.src if is_instance_valid(p.src) else null
		if q: q.visible = true
		if dunkel or n == "kael" or p.gone or world.mate and n == world.mate.id or q and q.position.distance_to(p.position) < 5: p.queue_free()
		else:
			world.blend_out(p)
			if q: world.blend_in(q)
	for e in hidden: if is_instance_valid(e): e.visible = true
	world.cine = null
	if not dunkel: world.glide_from(old)
	world.luft()
	world.refresh_npcs()
	world.reset_physics_interpolation()
	var after: Array = Game.scenes.get(id, {}).get("after", [])
	if not after.is_empty(): world.talk.emit("", [], after)
	queue_free()
