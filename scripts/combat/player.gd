class_name Player extends Actor
## Kael. Zustandsautomat: MOVE, ATTACK, BLOCK, DODGE, HURT, GET, DEAD.
enum S { MOVE, ATTACK, BLOCK, DODGE, HURT, GET, DEAD, HOOK, HAMMER, PET, KLETTERN, FAHREN }
const SPEED := 86.0
const ACCEL := 1100.0
const DODGE_TIME := 0.27
const DODGE_INV := [0.02, 0.22]     # Unverwundbar nur in diesem Fenster
const INV_AFTER_HIT := 1.0
var state := S.MOVE
var t := 0.0                         # Zeit im aktuellen Zustand
var vel := Vector2.ZERO
var inv := 0.0
var charge := 0.0
var halte := 0.0                      # Seite, auf der die Klinge beim Aufladen steht: 0 Anfang, 1 Ende des Hiebs
var mode := "slash"                  # slash, charged, spin
var struck := []                     # pro Hieb nur ein Treffer je Ziel
var buffer := 0.0
var walk := 0.0
var rennt := false             # Ausweichen gehalten: Kael rennt
var dodge_dir := Vector2.ZERO
var dodge_cd := 0.0
var item_cd := 0.0
var push_t := 0.0
var blade: Sprite2D
var geraet: Sprite2D          # Bogen und Hammer in der Hand
var bogen_t := 0.0
var halter: Node2D            # staucht den Schweif in die Draufsicht
var sichel: Sprite2D
var faust: Sprite2D            # Finger liegen über dem Griff
var vorstoss := 0.0           # der Körper geht mit dem Hieb nach vorn (nur Bild)
var wirk_t := 0.0                    # streckt beim Zaubern die Hand aus
var trail: Node2D
const BLADES := ["sword", "iron_sword", "steel_sword", "star_sword", "moon_blade", "star_blade", "broken_blade", "sun_blade"]      # Reihenfolge der Bilder
const COLS := 31                   # Spalten im Kael-Blatt, siehe gen_figuren.py
const SW0 := -1.9                  # Hiebwinkel: hinten
const SW1 := 1.45                  # Hiebwinkel: vorn
var combo := 0                     # abwechselnd von links und von rechts
var slash_t := 9.0                 # Zeit seit dem Hieb, Schweif klingt nach
var bump := 0.0                    # Schild federt nach einem Block
var rip := 0.0
## Perfekter Block: Schild im letzten Moment gehoben. Betäubt den Angreifer, wirft Geschosse zurück und macht den nächsten Hieb doppelt stark.
const FENSTER := [0.26, 0.18, 0.14]      # leicht, normal, schwer
var schild_aus := 9.0          # Zeit seit dem letzten Senken, gegen Dauertippen
var frisch := false
var perfekt := false           # gilt für den Treffer, der gerade geprüft wird
var konter := 0.0              # so lange ist der Konterschlag bereit
var konter_hieb := false
var geblockt := 0              # gewöhnliche Blocks bis zum Hinweis
var wucht := 0                 # Treffer mit dem Eisenschwert
var funken_t := 0.0
var hidden_t := 0.0                # Rauch: Gegner sehen Kael nicht
var lamp_l: PointLight2D
var hold_t := 0.0
var worn: Sprite2D
var got_icon := ""
var safe := Vector2.ZERO           # letzter fester Boden
const GLIDE := 0.24                # Zusatzzeit des Windmantels
var gl := 0.0
var soak := 0.0                    # gesammelte Schutzwirkung
var chill := 0.0
var hook := Vector2.ZERO           # Hakenspitze
var hook_st := ""                  # out, back, pull
var hook_len := 0.0
var land := Vector2.ZERO
var heal_t := 0.0
var shade := 0.0                   # Restzeit der Schattengestalt

func _init() -> void:
	kind = 0
	make_sprite("kael", COLS, 3)
	smooth = true
	blade = Sprite2D.new()
	blade.texture = Game.tex("sprites/blade")
	blade.vframes = BLADES.size()
	blade.centered = false
	blade.offset = Vector2(-3.5, -3.5)
	blade.visible = false
	halter = Node2D.new(); halter.scale = Vector2(1, 0.86); halter.z_index = 1; add_child(halter)
	sichel = Sprite2D.new(); sichel.texture = Game.tex("sprites/hieb"); sichel.hframes = 6; sichel.vframes = 3; sichel.visible = false; halter.add_child(sichel)
	for q in [halter, sichel]: q.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	faust = Sprite2D.new(); faust.texture = Game.tex("sprites/faust"); faust.visible = false; faust.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF; add_child(faust)
	geraet = Enemy.waffe_neu(15); geraet.visible = false; add_child(geraet)
	add_child(blade)
	worn = Sprite2D.new()       # Schild: auf dem Rücken, beim Blocken vor dem Körper
	worn.texture = Game.tex("sprites/worn"); worn.hframes = 10; worn.vframes = 5; worn.centered = false
	worn.offset = Vector2(-16, -31)
	add_child(worn)
	trail = Node2D.new()
	trail.draw.connect(_draw_trail)
	add_child(trail)
	for c in [blade, worn, trail]: c.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF

func w() -> Dictionary: return Game.weapons.get(Game.s.weapon, {})
func has(k: String) -> bool: return Game.s.inv.has(k)
func charge_need() -> float: return w().get("charge", 9.0)
func set_state(n: S) -> void: state = n; t = 0.0

func tick(dt: float) -> void:
	t += dt
	inv = maxf(0, inv - dt)
	buffer = maxf(0, buffer - dt)
	dodge_cd = maxf(0, dodge_cd - dt)
	item_cd = maxf(0, item_cd - dt)
	if not _stiefel(dt): Game.s.mp = minf(Game.s.max_mp, Game.s.mp + dt * (0.6 + Game.gear("mp")) * Game.s.max_mp / 20.0)
	Game.tick_buffs(dt)
	chill = maxf(0, chill - dt)
	hidden_t = maxf(0, hidden_t - dt)
	konter = maxf(0, konter - dt); funken_t = maxf(0, funken_t - dt)
	if state != S.BLOCK: schild_aus += dt
	_lamp()
	shade = maxf(0, shade - dt)
	_ground()
	if Game.gear("regen") > 0:
		heal_t += dt * Game.gear("regen")
		if heal_t >= 1: heal_t = 0; Game.heal(1)
	if state in [S.MOVE, S.BLOCK, S.ATTACK]:       # Wind und Laufbänder schieben
		var wv: Vector2 = world.wind_at(position)
		if wv != Vector2.ZERO: move(wv * dt)
	if Controls.just("attack"): buffer = 0.14
	if Controls.just("cycle"): Game.cycle_item(); Sfx.play("ui")
	hold_t = hold_t + dt if Controls.held("cycle") else 0.0      # gedrückt halten: Schnellwahl
	if hold_t > 0.35 and state == S.MOVE: hold_t = -99; world.quick.emit()
	match state:
		S.MOVE: _move(dt)
		S.ATTACK: _attack(dt)
		S.BLOCK: _block(dt)
		S.DODGE: _dodge(dt)
		S.HOOK: _hook(dt)
		S.HAMMER: _hammer()
		S.HURT: if t > 0.2: set_state(S.MOVE)
		S.PET: vel = Vector2.ZERO; if t > 1.0: set_state(S.MOVE)
		S.KLETTERN: _klettern(dt)
		S.FAHREN: vel = Vector2.ZERO; if world.lore == null or world.lore.fahrt.is_empty(): set_state(S.MOVE)
		S.GET: if t > 1.1: got_icon = ""; set_state(S.MOVE); if world.foes().any(func(e): return e.position.distance_to(position) < 70): inv = maxf(inv, 0.6)      # kurzer Schutz, wenn jemand daneben steht
	base_tick(dt)
	_visual()

## Laterne und Sternenfackel vergrößern Kaels Lichtkreis.
func _lamp() -> void:
	var on: bool = Game.s.lamp and has("lantern")
	if on and lamp_l == null: lamp_l = world.light(position + Vector2(0, -10), Color(1, 0.8, 0.5), 0.9, self); lamp_l.texture_scale = 1.5 if World.fancy else 0.9; lamp_l.color = Color(1, 0.8, 0.5)
	if lamp_l: lamp_l.enabled = on; lamp_l.energy = (0.95 if world.indoor else 1.0 * clampf(world.dark, 0.05, 1)) * (World.RESERVE if World.fancy else 1.0) * clampf(1 - world.licht_da(position) * 0.9, 0.2, 1)

## Gezeitenstiefel tragen, solange Magie da ist: zum Betreten braucht es etwas Vorrat, unterwegs zehrt jeder Schritt
const NASS_MP := 2.0
var gewarnt := false
func auf_wasser() -> bool: return world.tile_at(Vector2i(floori(position.x / 16), floori((position.y - 3) / 16))) == "~"
func traegt() -> bool: return Game.count("tide_boots") > 0 and (Game.s.mp >= 1.5 or Game.s.mp > 0 and auf_wasser())
func _stiefel(dt: float) -> bool:
	if Game.count("tide_boots") == 0 or state == S.DEAD or world.story and not world.story.ride.is_empty() or not auf_wasser() or world.ice.has(Vector2i(floori(position.x / 16), floori((position.y - 3) / 16))): gewarnt = false; return false
	Game.s.mp = maxf(0, Game.s.mp - NASS_MP * dt)
	if Game.s.mp < 5 and not gewarnt: gewarnt = true; Sfx.play("no"); Game.toast.emit(Game.t("boots_leer"))
	return true

func _steer(dt: float, speed: float) -> Vector2:
	var v := Controls.vec()
	speed *= (1 + Game.gear("spd")) * (0.6 if chill > 0 else 1.0) * (0.55 if world.tile_at(Vector2i(floori(position.x / 16), floori((position.y - 3) / 16))) == "s" else 1.0)
	vel = vel.move_toward(v * speed, ACCEL * (0.2 if world.on_ice(position) and not has("frost_boots") else 1.0) * dt)
	if vel != Vector2.ZERO:
		var blocked := move(vel * dt)
		if blocked and v != Vector2.ZERO: _assist(v, dt)
		walk += vel.length() * dt; Game.s.stat["walk"] = float(Game.s.stat.get("walk", 0)) + vel.length() * dt
		if fmod(walk, 26) < vel.length() * dt: Sfx.play("step_" + world.ground(position), 0.08)
	if world.ice.is_empty() and has("tide_boots") and state != S.DEAD and world.ground(position) == "wasser":      # Gezeitenstiefel tragen übers Wasser: Ringe unter den Füßen
		rip -= dt * (2.4 if vel != Vector2.ZERO else 1.0)
		if rip <= 0: rip = 0.42; world.fx("ripple", position + Vector2(0, -1)); if vel != Vector2.ZERO: for i in 2: world.fx("drop", position + Vector2(randf_range(-5, 5), -2))
	return v

## Hilft um Ecken und in Türen, wie bei klassischen Adventures.
func _assist(v: Vector2, dt: float) -> void:
	if v.x != 0 and v.y != 0: return
	# Nur helfen, wenn der Weg vor der Körpermitte frei ist. Sonst rutscht Kael um Schiebeblöcke herum.
	var m := position + Vector2(0, -4) + v.sign() * 9
	if not world.free_at(m + Vector2(0.5, 1), 0.4, 2, 0): return
	for o in [6, 10]:
		for sgn in [-1, 1]:
			var side: Vector2 = Vector2(v.y, v.x).abs() * o * sgn
			if world.free_at(position + side + v.sign() * 3, hw, bh, 0) and world.free_at(position + side * 0.5, hw, bh, 0):
				move(side.normalized() * SPEED * 0.7 * dt)
				return

## Blick in acht Richtungen. Beim Loslassen von zwei Tasten kommt oft kurz nur noch eine an: dann bleibt die Schräge stehen.
var schraeg_t := 0.0
func _dreh(v: Vector2, dt: float) -> void:
	var n := acht(v, face)
	schraeg_t = schraeg_t + dt if n != face and face.x * face.y != 0 and n.dot(face) > 0.6 else 0.0
	if schraeg_t == 0.0 or schraeg_t > 0.06: face = n; schraeg_t = 0.0

func _move(dt: float) -> void:
	var charging := charge > 0.0
	rennt = Controls.held("dodge") and not charging and not Controls.held("aim") and world.push_t <= 0.0 and Controls.vec().length() > 0.5
	var v := _steer(dt, SPEED * (1 + 0.08 * Game.segen("tempo")) * (0.62 if charging else (1.4 if rennt else 1.0)))
	if v != Vector2.ZERO and not charging and not Controls.held("aim"): _dreh(v, dt)
	world.try_push(self, v, dt)
	var full: bool = not w().is_empty() and charge >= charge_need()
	if charging and not Controls.held("attack"):
		charge = 0
		if full: _swing("charged")
		return
	if charging:
		var before := charge
		charge += dt * (1 + 0.35 * Game.segen("zorn"))
		halte = maxf(0, halte - dt / 0.24)      # hebt das Schwert nach dem Hieb hoch und lädt oben auf
		if before < charge_need() and charge >= charge_need(): Sfx.play("charge", 0); world.fx("spark", position + Vector2(0, -12))
	if Controls.just("dodge"):
		if full and Game.count("spin_scroll") > 0: charge = 0; _swing("spin"); return
		if dodge_cd <= 0: _start_dodge(v); return
	if buffer > 0 and not w().is_empty() and not charging: buffer = 0; _swing("slash"); return
	if Controls.held("shield") and Game.s.shield != "": charge = 0; frisch = schild_aus > 0.3; schild_aus = 0; set_state(S.BLOCK); return
	if Controls.just("item"): _use_item()
	if Controls.just("interact"): world.interact()

func _swing(m: String) -> void:
	mode = m
	struck = []
	combo = combo + 1 if slash_t < 0.35 else 0
	slash_t = 0
	konter_hieb = konter > 0; konter = 0
	if konter_hieb: Sfx.play("charge", 0)
	set_state(S.ATTACK)
	Sfx.play("swing" if m == "slash" else "spin")
	if m != "slash":
		var ab: Fx = world.fx("poof", position + Vector2(0, -2)); ab.scale = Vector2(0.6, 0.6); ab.modulate = Color(1, 1, 1, 0.5); world.shake(1.5); Controls.rumble(0.3, 0.5, 0.12)
		inv = maxf(inv, 0.18)
	if m == "spin": Game.stat("spin")
	if m == "charged" and Game.s.weapon == "sun_blade": world.shoot("sarrow", position + Vector2(0, -7) + face * 10, face * 230, damage(), true)

func swing_time() -> float: return 0.7 if mode == "spin" else 0.44 if mode == "charged" else w().time * (1.25 if mode == "charged" else 1.0)
func active() -> Array: return [0.03, 0.56] if mode == "spin" else [0.03, 0.29] if mode == "charged" else (w().active if mode == "slash" else [w().active[0] * 1.25, w().active[1] * 1.25])
## Fortschritt des Hiebs 0..1. Treffer und Klingenbild benutzen denselben Wert.
func swing_k() -> float: return clampf((t - active()[0]) / (active()[1] - active()[0]), 0, 1)
func is_active() -> bool: return state == S.ATTACK and t >= active()[0] and t <= active()[1]

func hit_rect() -> Rect2:
	var c := position + Vector2(0, -8)
	var r: float = w().reach + (4.0 if has("long") else 0.0) + (w().charge_reach if mode == "charged" else 0.0)
	if mode != "slash":     # Drehung trifft rundherum, der Wirbel etwas weiter
		var q: float = r + (10 if mode == "spin" else 5)
		return Rect2(c - Vector2(q, q), Vector2(q, q) * 2)
	var wd: float = w().width + (6.0 if mode == "charged" else 0.0)
	var m := c + face * (5 + r / 2.0)
	if face.x * face.y != 0:      # schräg: Quadrat mit gleicher Fläche
		var q := sqrt((r + 4) * wd * 1.5)
		return Rect2(m - Vector2(q, q) / 2, Vector2(q, q))
	var sz := Vector2(r + 4, wd * 1.5) if face.x != 0 else Vector2(wd * 1.5, r + 4)
	return Rect2(m - sz / 2, sz)

func damage() -> int: return (2 if konter_hieb else 1) * int(roundf((1 + 0.2 * Game.segen("kraft")) * (w().damage + Game.gear("atk") + (2 if has("whet1") else 0)) * (1.0 if mode == "slash" else w().charge_mult if mode == "charged" else w().spin_mult)))

func _attack(dt: float) -> void:
	if mode == "spin":          # der Wirbel läuft mit und trifft je Umdrehung einmal
		vel = vel.move_toward(Controls.vec() * SPEED * 0.75, ACCEL * dt)
		if t > 0.3 and t - dt <= 0.3: struck = []; Sfx.play("spin")
	else: vel = vel.move_toward(Vector2.ZERO, ACCEL * 0.8 * dt)
	if vel != Vector2.ZERO: move(vel * dt)
	if is_active(): world.strike(hit_rect(), damage(), position, w().knock * (1.3 if mode != "slash" or konter_hieb else 1.0), mode, struck)
	if t >= swing_time() + w().recover:
		halte = 1.0 - float(combo % 2) if mode == "slash" else 0.0      # dort, wo der Hieb geendet hat
		set_state(S.MOVE)
		charge = 0.001 if Controls.held("attack") and mode == "slash" and buffer <= 0 else 0.0
	elif Controls.just("dodge") and t > active()[1] and dodge_cd <= 0: _start_dodge(Controls.vec())

func _block(dt: float) -> void:
	var v := _steer(dt, 38)
	if v != Vector2.ZERO and not Controls.held("aim"): _dreh(v, dt)     # mitdrehen, sonst zeigt der Schild ins Leere
	if not Controls.held("shield"): set_state(S.MOVE)
	elif Controls.just("dodge") and dodge_cd <= 0: _start_dodge(Controls.vec())
	elif buffer > 0 and not w().is_empty(): buffer = 0; _swing("slash")

func _start_dodge(v: Vector2) -> void:
	dodge_dir = v.normalized() if v != Vector2.ZERO else face
	charge = 0
	gl = GLIDE
	if has("light_cloak"):       # Lichtmantel blendet Gegner in der Nähe
		world.fx("ring", position)
		for e in world.foes(): if e.position.distance_to(position) < 34: e.take(3, position, 120, "light")
	set_state(S.DODGE)
	Sfx.play("dodge")

func _dodge(dt: float) -> void:
	var w_: Vector2 = world.wind_at(position)
	var glide: bool = Game.count("wind_cloak") > 0 and Controls.held("dodge") and t > 0.05
	if glide and t < 0.5: t = minf(t, DODGE_TIME * 0.99) if gl > 0 else t; gl -= dt * (0.55 if w_.dot(dodge_dir) > 20 else 1.0)      # Rückenwind trägt weiter
	z = sin(clampf(1 - gl / GLIDE, 0, 1) * PI) * 9 if gl < GLIDE else 0.0
	move((dodge_dir * lerpf(230, 150 if glide else 110, t / DODGE_TIME) + (w_ if glide else Vector2.ZERO)) * dt)
	vel = dodge_dir * SPEED * 0.6
	if int(t * 60) % 4 == 0: world.ghost(self)
	if t >= DODGE_TIME: z = 0; dodge_cd = 0.12; set_state(S.MOVE)

func _use_item() -> void:
	var id: String = Game.s.item
	if id == "" or item_cd > 0: return
	match Game.items[id].use:
		"bow":
			var b: Dictionary = Game.weapons.lightbow
			if Game.s.mp < b.mana: Sfx.play("no"); Game.toast.emit(Game.t("no_magic")); return
			Game.s.mp -= b.mana
			item_cd = 0.32
			Sfx.play("bow")
			bogen_t = 0.26; geraet.frame = 15
			world.shoot("light", position + Vector2(0, -7) + face * 8, face * b.speed, int(b.damage), true)
		"cast":
			var sp: Dictionary = Game.weapons[id]
			var co := Game.spell_cost(id)
			if Game.s.mp < co: Sfx.play("no"); Game.toast.emit(Game.t("no_magic")); return
			Game.s.mp -= co
			item_cd = 0.4; wirk_t = 0.24
			if id in ["fire", "frost"]: world.einschlag(id, position + Vector2(0, -12) + face * 10, 0.45)
			if id == "ray": world.ray(position + Vector2(0, -7) + face * 8, face); return
			if id == "chrono": world.slow_t = sp.time; Sfx.play("charge", 0); world.fx("uhr", position); world.einschlag("time", position + Vector2(0, -10))
			else: Sfx.play("feuer" if id.begins_with("fire") else "magic"); world.shoot(id, position + Vector2(0, -7) + face * 8, face * sp.speed, Game.spell_damage(id), true)
		"shade":
			if Game.s.mp < 4: Sfx.play("no"); Game.toast.emit(Game.t("no_magic")); return
			Game.s.mp -= 4; item_cd = 0.4; shade = 3.2; Sfx.play("magic"); world.einschlag("shadow", position + Vector2(0, -10), 1.2)
		"hook":
			vel = Vector2.ZERO; hook = position + Vector2(0, -7) + face * 6; hook_st = "out"; hook_len = 0
			set_state(S.HOOK); Sfx.play("arrow"); world.fx("spark", hook)
		"hammer": vel = Vector2.ZERO; struck = []; set_state(S.HAMMER)
		"bomb":
			if Game.take("bomb"): item_cd = 0.4; world.drop_bomb(position + face * 12)
		"lantern":
			item_cd = 0.3
			if not world.light_hit(Rect2(position + Vector2(-5, -14) + face * 12, Vector2(10, 12)), "fire"): Game.s.lamp = not Game.s.lamp; Sfx.play("ok")
		_:
			var u: PackedStringArray = Game.items[id].use.split(":")
			if u[0] == "throw":
				if Game.take(id): item_cd = 0.28; Sfx.play("arrow"); world.shoot(u[1], position + Vector2(0, -7) + face * 8, face * Game.weapons[u[1]].speed, int(Game.weapons[u[1]].damage), true)
				return
			if u[0] == "shot": _shoot_bow(id, u[1]); return
			if Game.use_item(id): Sfx.play("heal"); item_cd = 0.3; world.fx("spark", position + Vector2(0, -12))
			else: Sfx.play("no")

## Bogen: der gewählte oder, bei Spezialpfeilen, der beste vorhandene
func _shoot_bow(id: String, shot: String) -> void:
	var bw: String = "star_bow" if has("star_bow") else "lightbow"
	if not has(bw): Sfx.play("no"); Game.toast.emit(Game.t("no_bow")); return
	if not Game.take(id if id.begins_with("arrow") else "arrow"): Sfx.play("no"); Game.toast.emit(Game.t("no_arrows")); return
	var bd: Dictionary = Game.weapons[bw]
	item_cd = bd.cd; Sfx.play("bow")
	bogen_t = 0.26; geraet.frame = 16 if bw == "star_bow" else 15
	world.shoot(shot, position + Vector2(0, -7) + face * 8, face * bd.speed, int(bd.damage), true)

## Greifhaken: zieht Kael zu Pfosten und Truhen, Gegner werden betäubt, Funde geholt.
func _hook(dt: float) -> void:
	match hook_st:
		"out":
			for i in 3:
				hook += face * 330 * dt / 3; hook_len += 330 * dt / 3
				var r: String = world.hook_hit(hook)
				if r == "pull":
					hook_st = "pull"; Sfx.play("block")
					land = hook - face * 15 + Vector2(0, 7)
					break
				if r == "stop" or hook_len > 125: hook_st = "back"; if r == "stop": Sfx.play("ui")
				if hook_st == "back": break
		"back":
			var h := position + Vector2(0, -7)
			hook = hook.move_toward(h, 420 * dt)
			if hook.distance_to(h) < 8: set_state(S.MOVE)
		"pull":
			position = position.move_toward(land, 250 * dt)
			if position.distance_to(land) < 1 or t > 1.6: position = world.near_free(land); set_state(S.MOVE); vel = Vector2.ZERO

## Leitern: Sprosse für Sprosse hinauf (1) oder durch die Luke hinunter (-1), drüben oben heraus (2) oder unten an (-2).
var leiter: Prop
var steig := 0
var schatten_ := 0.0
var sprosse := 0.0                 # wie viele Sprossen schon geschafft sind
var oben := Vector2.ZERO           # hier steht Kael nach dem Klettern
static var von_leiter := false     # die nächste Karte beginnt auf der Leiter
var puppe: Array[Sprite2D] = []    # Kael und sein Schild, an der Lukenkante abgeschnitten
const TAKT := 0.19
func klettern(p: Prop) -> void:
	leiter = p; steig = 1 if p.key == "leiter" else -1; sprosse = 0; vel = Vector2.ZERO; charge = 0; face = Vector2.UP; set_state(S.KLETTERN)
func ankommen(p: Prop) -> void:
	leiter = p; steig = -2 if p.key == "leiter" else 2; sprosse = 0; oben = position; vel = Vector2.ZERO; face = Vector2.UP; set_state(S.KLETTERN)
	position = _fuss(); z = 28.0 * (1 if steig < 0 else -1); spr.position.y = -z; reset_physics_interpolation(); _visual()
func _fuss() -> Vector2: return Vector2(leiter.position.x, leiter.position.y + (2.0 if leiter.key == "leiter" else 0.5))
func _klettern(dt: float) -> void:
	if not is_instance_valid(leiter): z = 0; set_state(S.MOVE); return
	var vor := 0.2 if absi(steig) == 1 else 0.16
	if t < vor:
		if absi(steig) == 1: position = position.move_toward(_fuss(), 160 * dt)
		return
	var alt := int(sprosse); sprosse = minf(4.0, (t - vor) / TAKT)
	if int(sprosse) != alt: Sfx.play("step_holz")
	var hub_ := 7.0 * (floorf(sprosse) + smoothstep(0.1, 0.9, sprosse - floorf(sprosse)))
	z = {1: hub_, -1: -hub_, 2: hub_ - 28.0, -2: 28.0 - hub_}[steig]
	if sprosse >= 4.0:
		if absi(steig) == 2:
			z = 0; face = Vector2.DOWN; position = position.move_toward(oben, 110 * dt)
			if position.distance_to(oben) < 0.5 or t > 1.6: position = oben; safe = oben; set_state(S.MOVE)
		elif leiter.args.size() > 0: var ziel: String = leiter.args[0]; leiter.args = []; von_leiter = true; world.talk.emit("", [], ["goto:" + ziel])
	if t > 2.4: z = 0; von_leiter = false; set_state(S.MOVE)      # Sicherheitsnetz, falls kein Wechsel kommt
## Solange Kael klettert, zeichnet ihn eine Puppe: In der Luke verschwindet er von unten her hinter der Kante
func _puppe() -> void:
	var an: bool = state == S.KLETTERN and is_instance_valid(leiter) and not (absi(steig) == 2 and sprosse >= 4.0)
	if not an:
		if not puppe.is_empty(): for q in puppe: q.queue_free()
		if not puppe.is_empty(): puppe = []; spr.visible = true; z_index = 0; shadow = schatten_; queue_redraw()
		return
	if puppe.is_empty(): schatten_ = shadow; shadow = 0; z_index = 1; queue_redraw()
	if puppe.is_empty(): for q in [spr, worn]:
		var n := Sprite2D.new(); n.centered = false; n.region_enabled = true; n.material = q.material; n.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF; add_child(n); puppe.append(n)
	var kante := leiter.position.y - position.y - 5.0 if leiter.key == "luke" and absf(z) > 0.01 else 99.0
	for i in 2:
		var q: Sprite2D = [spr, worn][i]; var n := puppe[i]
		var c := Vector2(q.texture.get_width() / float(q.hframes), q.texture.get_height() / float(q.vframes))
		n.visible = q.visible or i == 0; n.show_behind_parent = q.show_behind_parent; n.texture = q.texture; n.scale = q.scale; n.offset = q.offset; n.position = q.position
		n.region_rect = Rect2(Vector2(q.frame_coords) * c, Vector2(c.x, clampf(kante - q.position.y - q.offset.y, 0.0, c.y)))
	spr.visible = false; worn.visible = false

func _hammer() -> void:
	if t >= 0.26 and struck.is_empty():
		struck = [1]
		world.quake(position + face * 16)
	if t >= 0.5: item_cd = 0.15; set_state(S.MOVE)

func airborne() -> bool: return state == S.HOOK and hook_st == "pull" or state == S.DODGE and Game.count("wind_cloak") > 0

func invulnerable() -> bool:
	return inv > 0 or state in [S.DEAD, S.GET, S.KLETTERN, S.FAHREN] or (state == S.HOOK and hook_st == "pull") or (state == S.DODGE and t >= DODGE_INV[0] and (t <= DODGE_INV[1] or has("light_cloak")))

## opts: block (Schild hilft), magic (nur Eisenschild hilft). Rückgabe "", "hit" oder "block".
func take_hit(dmg: int, from: Vector2, opts := {}) -> String:
	if invulnerable() or shade > 0 and opts.get("shot", false): return ""
	var d := position - from
	d = d.normalized() if d.length() > 0.1 else -face
	if state == S.BLOCK and opts.get("block", true) and face.dot(-d) > 0.05 and (not opts.get("magic", false) or int(Game.items[Game.s.shield].stats.get("magic", 0)) > 0):
		perfekt = frisch and t < FENSTER[int(Game.s.diff)] + 0.06 * Game.segen("schild")
		if perfekt: return _perfekt(from, opts)
		geblockt += 1
		if geblockt == 4 and not Game.flag("tip_block"): Game.set_flag("tip_block"); Game.toast.emit(Game.t("tip_block"))
		Sfx.play("block")
		var sg: Dictionary = Game.items[Game.s.shield].stats
		knock = d * 90 * (1 - float(sg.get("stab", 0)))
		if sg.has("star"): Game.s.mp = minf(Game.s.max_mp, Game.s.mp + 2)
		Game.stat("block"); bump = 0.14
		inv = 0.15
		world.fx("spark", position + face * 9 + Vector2(0, -8))
		Controls.rumble(0.2, 0, 0.08)
		return "block"
	var df := int(Game.s.diff)
	var n := maxi(1, int(dmg * 0.5)) if df == 0 else (dmg if df == 1 else int(ceilf(dmg * 1.5)))
	if opts.get("el", "") in ["fire", "ember", "frost"] and (Game.gear("warm") > 0 or Game.items.get(Game.s.shield, {}).get("stats", {}).has("star")): soak += 0.4   # Elementarschutz
	world.touched = true
	soak += n * minf(0.75, Game.gear("def") + 0.15 * Game.segen("panzer"))      # Rüstung schluckt jeden x-ten halben Treffer
	if soak >= 1: n -= 1; soak -= 1
	if opts.get("cold", false) and Game.gear("warm") <= 0 and not has("frost_boots"): chill = 2.0
	Game.s.hp = maxi(0, int(Game.s.hp) - n)
	if not Protokoll.aus(): Protokoll.treffer(n, _wer(from, opts))
	charge = 0
	knock = d * 190
	vel = Vector2.ZERO
	inv = INV_AFTER_HIT * (1.4 if df == 0 else 1.0)
	flash = 0.1
	Sfx.play("hurt")
	Controls.rumble(0.4, 0.7, 0.2)
	world.shake(3)
	world.freeze = 0.06
	set_state(S.HURT)
	if world.turm: world.turm.getroffen(from)
	if Game.s.hp <= 0 and Game.take("revive"):
		Game.s.hp = maxi(2, int(Game.s.max_hp) / 2); inv = 3.0; Sfx.jingle("j_secret"); Game.toast.emit(Game.t("revived"))
		for i in 8: world.fx("spark", position + Vector2.from_angle(i * TAU / 8) * 18)
		return "hit"
	if Game.gear("time") > 0 and Game.s.hp > 0: world.slow_t = maxf(world.slow_t, 1.5)
	if Game.s.hp <= 0: set_state(S.DEAD); world.player_died()
	return "hit"

## Name des Angreifers fürs Spielprotokoll
func _wer(from: Vector2, opts: Dictionary) -> String:
	var best := 26.0; var wer := "Geschoss" if opts.get("shot", false) else "Falle " + String(opts.get("el", ""))
	for e in world.foes(): if e is Enemy and e.position.distance_to(from) < best: best = e.position.distance_to(from); wer = e.id + ("/" + e.elite if e.elite != "" else "")
	return (world.boss.id + " (Fernangriff)" if best == 26.0 and is_instance_valid(world.boss) else wer.strip_edges())
func _perfekt(from: Vector2, opts: Dictionary) -> String:
	Protokoll.paraden += 1
	knock = Vector2.ZERO; bump = 0.2; inv = 0.22; konter = 1.8; frisch = false; geblockt = 0
	Sfx.play("block"); Sfx.play("save", 0); world.freeze = 0.09; world.shake(3); Controls.rumble(0.5, 0.6, 0.14); Game.stat("parry"); Game.stat("block")
	if Game.items[Game.s.shield].stats.has("star"): Game.s.mp = minf(Game.s.max_mp, Game.s.mp + 4)
	var ort := position + face * 11 + Vector2(0, -9)
	world.fx("ring", position + face * 8); world.einschlag("lorb", ort, 0.9, Color(1.2, 1.1, 0.7))
	for i in 5: world.fx("spark", ort + Vector2.from_angle(i * TAU / 5) * 9)
	if not opts.get("shot", false): for e in world.foes(): if e is Enemy and e.position.distance_to(from) < 4: e.pariert(position)
	return "block"

## Eigene Wirkung jeder Klinge, nach einem Treffer mit Schaden
func getroffen(e: Actor, how: String) -> void:
	if not how in ["slash", "charged", "spin"]: return
	if konter_hieb: world.einschlag("lorb", e.hurt_rect().get_center(), 1.1); world.shake(3)
	if Game.segen("funken") and funken_t <= 0: funken_t = 0.22; world.funken(e, 1 + 2 * Game.segen("funken"))
	if Game.segen("frost") and e is Enemy and e.alive and not e.is_mini() and randf() < 0.12 * Game.segen("frost"): e.inv = 0; e.take(1, position, 0, "frost")
	match Game.s.weapon:
		"iron_sword":      # Wucht: jeder dritte Treffer betäubt
			wucht += 1
			if wucht % 3 == 0 and e is Enemy and not e.is_mini() and e.alive: e.go("stun", 0.9); Sfx.play("block"); world.fx("ring", e.position)
		"star_sword":      # Funken springen auf die Nachbarn über, auf nasse weiter und stärker
			if funken_t <= 0: funken_t = 0.22; world.funken(e, 2)
		"sun_blade": if e is Enemy: e.brennt = 3.0
		"star_blade":      # saugt Sternenlicht
			Game.s.mp = minf(Game.s.max_mp, Game.s.mp + (1.0 if how == "slash" else 2.5)); world.fx("licht", e.hurt_rect().get_center())
			if not e.alive and randf() < 0.14: Game.heal(1)

## Merkt festen Boden. Taut Eis unter Kael, geht es dorthin zurück.
func _ground() -> void:
	var tl := Vector2i(floori(position.x / 16), floori((position.y - 3) / 16))
	if airborne() or state in [S.KLETTERN, S.FAHREN] or world.story and not world.story.ride.is_empty(): return
	if state == S.MOVE and not world.free_at(position, hw, bh, 0): position = world.unstick(position)
	var c: String = world.tile_at(tl)
	if not c in ["~", "l", "g", "v"]: safe = position
	elif c == "v" and shade > 0: return
	elif c == "g" and world.m.has("unten") and state != S.DEAD: world.fallen(); return
	elif (c != "~" or not world.ice.has(tl) and not traegt()) and state != S.DEAD:
		world.fx("ring", position)
		Sfx.play("dodge")
		position = safe
		inv = 0
		take_hit(1, position + Vector2(0, 8), {"block": false})

func hold_up(id: String) -> void: got_icon = id; face = Vector2.DOWN; vel = Vector2.ZERO; set_state(S.GET); queue_redraw()

## Hieb fürs Auge: ausholen, durchziehen, nachschwingen. Winkel der Klinge zur Blickrichtung; jeder zweite Hieb läuft als Rückhand.
const AUS := -2.2
## Handpunkte (x, Höhe) je Blick (vorn, hinten, Seite, schräg vorn, schräg hinten) und Pose, dieselben Werte wie HAND in tools/stil2/rig.py und HQ in schraeg.py
const HAND := [[[6.4, 14.2], [7.8, 10.6], [1.8, 5.4], [-3.4, 6.0], [-4.8, 8.6], [0.6, 6.2], [0.3, 4.6], [6.4, 14.6], [-4.8, 7.8]],
	[[-6.6, 9.6], [-7.8, 12.4], [-1.6, 18.6], [4.8, 17.0], [6.0, 11.8], [-0.6, 18.0], [-0.4, 16.8], [-6.6, 15.4], [6.0, 11.0]],
	[[-5.6, 13.6], [5.4, 18.2], [10.6, 11.4], [9.8, 8.8], [8.0, 7.2], [9.4, 12.4], [9.6, 7.6], [-4.6, 15.2], [7.2, 7.8]],
	[[-6.2, 14.0], [4.2, 12.2], [6.6, 9.8], [1.0, 6.4], [-5.6, 8.2], [5.2, 10.6], [5.4, 7.0], [-6.2, 14.8], [-5.4, 7.8]],
	[[-7.2, 11.2], [-4.8, 17.2], [5.6, 17.4], [8.0, 13.8], [7.8, 10.2], [5.6, 16.8], [7.4, 13.6], [-6.4, 15.2], [7.6, 10.4]]]
const POSEN := [[-2.2, -1.3, -0.05, 0.95, 1.9], [-2.2, -1.3, -0.05, 0.95, 1.9], [-2.2, -1.3, -0.2, 0.35, 0.7], [-2.2, -1.2, -0.05, 0.95, 1.9], [-2.2, -1.3, -0.05, 0.45, 1.15]]      # Klingenwinkel der gezeichneten Posen (kael*_hieb.png, rig.py hieb)
## Ansicht zu einer Richtung: 0 vorn, 1 hinten, 2 Seite, 3 schräg vorn, 4 schräg hinten
static func blick(v: Vector2) -> int:
	if v.x * v.y != 0: return 3 if v.y > 0 else 4
	return 1 if v.y < 0 else (0 if v.y > 0 else 2)
## Beim Aufladen hält er das Schwert hoch: Klingenwinkel je Ansicht
const AUF := [-2.5, -0.65, -1.95, -2.53, -1.41]
func _auf() -> float: return AUF[blick(face)]
func hieb_k() -> float:
	var ab: float = active()[0]
	var bis: float = active()[1] * 0.85
	return 1.0 - pow(1.0 - clampf((t - ab) / (bis - ab), 0, 1), 2.2)
## Von der Seite endet der Hieb vorn unten, die Klinge zeigt schräg nach vorn und kreuzt nie die Beine
func _durch() -> float: return POSEN[blick(face)][4]
func klinge() -> float:
	var m := -1.0 if face.x < 0 else 1.0
	if state == S.ATTACK and mode != "slash":      # Sprungdrehung, der Wirbel macht zwei; endet mit dem Schlag nach vorn
		var von := lerpf(_auf(), _durch(), halte)
		var um := (TAU * (2 if mode == "spin" else 1) + 0.25) * (1.0 if halte < 0.5 else -1.0)
		var e := clampf((t - 0.05) / (active()[1] - 0.09), 0, 1)
		return face.angle() + lerpf(von, um, e * e * (3 - 2 * e)) * m
	if state == S.ATTACK:
		var k := hieb_k()
		return face.angle() + (lerpf(_durch(), AUS, k) if combo % 2 == 1 else lerpf(AUS, _durch(), k)) * m
	return face.angle() + lerpf(_auf(), _durch(), smoothstep(0.0, 1.0, halte)) * m
var hub := 0.0                # Sprunghöhe beim aufgeladenen Schlag
var gelandet := false

## Gezeichnete Pose, die dem Klingenwinkel am nächsten kommt
func _pose(kl: float) -> int:
	var wk := wrapf((kl - face.angle()) * (-1.0 if face.x < 0 else 1.0), -PI, PI)
	var f := 0
	var posen: Array = POSEN[blick(face)]
	for i in 5: if absf(posen[i] - wk) < absf(posen[f] - wk): f = i
	return f

func _visual() -> void:
	bump = maxf(0, bump - 1.0 / 60)
	slash_t += 1.0 / 60
	var moving := vel.length() > 8
	var dr := face
	var f := 0
	var lean := 0.0
	match state:
		S.MOVE when world.push_t > 0.06: f = 23 + int(t * 9) % 8; lean = float(int(t * 7) % 2)      # stemmt sich gegen den Block
		S.MOVE: f = 1 + int(walk / (10.0 if rennt else 7.6)) % 8 if moving else (7 + int(halte > 0.5) if charge > 0.0 and not w().is_empty() else (22 if fmod(t, 3.4) > 3.28 else (21 if fmod(t, 1.5) > 0.75 else 0)))
		S.ATTACK:
			var kl := klinge()
			if mode != "slash":
				var ende: float = active()[1] - 0.04
				if t < 0.05: f = 7 + int(halte > 0.5)
				elif t < ende: f = 5; dr = acht(Vector2.from_angle(kl))
				else: f = 6
				hub = sin(clampf((t - 0.05) / (ende - 0.05), 0, 1) * PI) * (9.0 if mode == "charged" else 4.0)
				vorstoss = lerpf(-1.5, 3.0, clampf((t - 0.05) / (ende - 0.05), 0, 1)) * clampf((swing_time() + 0.04 - t) / 0.1, 0, 1)
				if t >= ende and not gelandet:
					gelandet = true
					var sp: Vector2 = position + face * (w().reach + 14.0)
					world.einschlag("lorb", sp + Vector2(0, -3), 0.8); world.fx("ring", sp); world.shake(4.0); Sfx.play("bruch")
					for i in [-1.0, 1.0]:      # Staub spritzt links und rechts weg
						var st: Fx = world.fx("poof", position + face * 5 + (face.orthogonal() * 15 * i))
						st.scale = Vector2(0.6, 0.6); st.modulate = Color(1, 1, 1, 0.6)
			else:
				f = _pose(kl)
				vorstoss = -1.5 if t < active()[0] else lerpf(-1.5, 4.0, hieb_k()) * clampf((swing_time() + w().recover - t) / 0.08, 0, 1)
		S.BLOCK: f = 23 + posmod(int(walk / 4.0) * (-1 if vel.dot(face) < -1 else 1), 8) if vel.length() > 8 else 14      # rückwärts laufen die Beine rückwärts
		S.DODGE: f = 3 if gl < GLIDE - 0.03 and has("wind_cloak") else 17 + int(t / DODGE_TIME * 4) % 4
		S.HURT: f = 16
		S.KLETTERN: f = 0 if z == 0 or face == Vector2.DOWN else 12
		S.PET: f = 14; lean = float(int(t * 6) % 2)      # beugt sich vor und streicht übers Fell
		S.GET: f = 15
		S.HOOK: f = 11
		S.HAMMER: f = 9 + roundi(clampf(t / 0.26, 0, 1) * 2.57)
	bogen_t = maxf(0, bogen_t - 1.0 / 60)
	wirk_t = maxf(0, wirk_t - 1.0 / 60)
	var zielt := (bogen_t > 0 or wirk_t > 0) and state == S.MOVE
	if zielt: f = 11
	spr.position.x = face.x * lean; spr.position.y += face.y * lean
	if state != S.ATTACK: hub = 0.0; vorstoss = move_toward(vorstoss, 0.0, 0.5); gelandet = false
	var hiebbild: bool = state == S.ATTACK or state == S.MOVE and not zielt and (not moving or halte > 0.02) and charge > 0.0 and not w().is_empty() and world.push_t <= 0.06
	spr.position += face * vorstoss; spr.position.y -= hub
	var trag := state == S.MOVE and not zielt and moving and charge > 0.0 and not w().is_empty()      # Klinge erhoben: eigene Laufbilder
	var lauf: bool = state == S.MOVE and not zielt and moving and rennt and not trag and world.push_t <= 0.06
	if hiebbild and state == S.MOVE: f = 7 if halte <= 0.02 else (8 if halte > 0.9 else _pose(klinge()))
	var row := blick(dr)
	var look := Game.tex("sprites/" + Game.kael() + ("_schraeg" if row > 2 else "_hieb" if hiebbild else "_laden" if trag else "_rennen" if lauf else ""))
	if spr.texture != look:
		for q in [spr, cast_]: if is_instance_valid(q): q.frame = 0; q.texture = look; q.vframes = 2 if row > 2 else 3; q.hframes = 64 if row > 2 else 9 if hiebbild else 16 if trag else 8 if lauf else Game.FIG
	if row > 2: spr.frame_coords = Vector2i(55 + f if hiebbild else (30 + f + (16 if halte > 0.5 else 0) if trag else 38 + f if lauf else f), row - 3)      # alles in einem Blatt, siehe tools/stil2/schraeg.py
	else: spr.frame_coords = Vector2i(f if hiebbild else (f - 1 + (8 if trag and halte > 0.5 else 0) if trag or lauf else f), row)
	spr.scale.x = -1 if dr.x < 0 or state == S.KLETTERN and f == 12 and int(sprosse) % 2 else 1
	spr.rotation = (PI / 2 if state == S.DEAD else 0.0)
	visible = state in [S.DEAD, S.HURT, S.ATTACK, S.KLETTERN] or inv <= 0 or fmod(inv, 0.12) < 0.08
	# Schild
	var blk := state == S.BLOCK
	worn.visible = Game.s.shield != "" and not state in [S.DODGE, S.DEAD]
	worn.frame_coords = Vector2i((row + (3 if blk else 0)) if row < 3 else (row + 3 + (2 if blk else 0)), {"shield": 0, "mirror_shield": 2, "steel_shield": 3, "star_shield": 4}.get(Game.s.shield, 1))
	worn.scale.x = spr.scale.x
	worn.show_behind_parent = row in [1, 4] if blk else row in [0, 3] or row == 2 and not "_cape" in Game.kael()
	var auf := 0.0      # Schild wippt mit dem Oberkörper
	if f in range(1, 9): auf = ([0.0, 1.0, 0.0, -1.0] if lauf else [0.0, 0.5, 0.0, -0.5])[(f - 1) % 4]
	elif f > 22: auf = -0.5 if ((f - 23) % 4 != 0 if row >= 2 else (f - 23) % 4 == 2) else 0.0
	worn.position = (-dr * bump * 22 if blk else Vector2(dr.x * 0.5 if lauf else 0.0, -z)) + Vector2(0, auf - hub) + face * vorstoss
	var full: bool = not w().is_empty() and charge >= charge_need()
	tint = Color(1, 0.88, 0.4, 0.5 if fmod(konter, 0.2) < 0.1 else 0.2) if konter > 0 else Color(0.6, 0.85, 1, 0.45 if fmod(charge, 0.16) < 0.08 else 0.1) if full else (Color(0.5, 0.8, 1, 0.4) if chill > 0 else Color(1, 1, 1, 0))
	# Klinge sitzt in der Hand: gleiche Bahn wie der gezeichnete Arm
	geraet.visible = zielt and bogen_t > 0 or state == S.HAMMER
	if geraet.visible:
		var sg := -1.0 if face.x < 0 else 1.0
		var ga := face.angle() + (-0.225 if zielt else lerpf(-1.9, 0.25, clampf(t / 0.26, 0, 1))) * sg
		if state == S.HAMMER: geraet.frame = 17
		geraet.position = Vector2(cos(ga) * 8.4, -13 + sin(ga) * 6.6); geraet.rotation = face.angle() if zielt else ga
		geraet.show_behind_parent = sin(ga) < -0.15 if dr.y != 0 else sin(ga) < -0.6
	_puppe()
	blade.visible = state == S.ATTACK or charge > 0.0 and state == S.MOVE and not w().is_empty()
	if blade.visible:
		blade.frame = maxi(0, BLADES.find(Game.s.weapon))
		var a := klinge()
		if state == S.MOVE: a += (0.16 * minf(1, charge / 0.25) * lerpf(-1.0, 1.0, halte) + sin(charge * 55) * 0.05 * minf(1, charge / charge_need())) * (-1.0 if face.x < 0 else 1.0)      # holt nach und zittert vor Kraft
		blade.rotation = a
		var pose: int = f if hiebbild else 7 + int(halte > 0.5)
		var hd: Array = HAND[row][pose]
		blade.position = Vector2(hd[0] * spr.scale.x, -hd[1] - hub) + face * vorstoss
		blade.show_behind_parent = row == 1 and pose in [1, 2, 3, 5, 6] or row == 4 and pose in [1, 2, 3, 4, 5, 6, 8]
		faust.position = blade.position; faust.rotation = blade.rotation; faust.show_behind_parent = blade.show_behind_parent
		if row == 2: worn.show_behind_parent = true      # Schwertarm liegt vor dem Schild
		blade.modulate = Color(2.0, 1.7, 0.8) if konter_hieb and state == S.ATTACK else Color(1.5, 1.7, 2.0) if full or mode != "slash" and state == S.ATTACK else Color.WHITE
	modulate = Color(0.55, 0.4, 0.9, 0.5 if shade > 0.7 or fmod(shade, 0.16) < 0.08 else 0.8) if shade > 0 else (Color(0.75, 0.75, 0.8, 0.55) if hidden_t > 0 else Color.WHITE)
	trail.queue_redraw()
	if got_icon != "" or state == S.GET: queue_redraw()
	faust.visible = blade.visible
	_schweif()

func _draw_trail() -> void:
	if state == S.HOOK:
		var o := Vector2(0, -8) + face * 5
		var e := hook - position
		for i in int(o.distance_to(e) / 4): trail.draw_rect(Rect2((o + (e - o).normalized() * i * 4).round() - Vector2(1, 1), Vector2(2, 2)), Color("b0b8c8") if i % 2 else Color("60687c"))
		trail.draw_circle(e, 3, Color("303848")); trail.draw_circle(e, 2, Color("d8e0ec"))
	if charge > 0.12 and state == S.MOVE and not w().is_empty():      # Licht sammelt sich um die Klinge
		var u := clampf(charge / charge_need(), 0, 1)
		var tip: Vector2 = blade.position + Vector2.from_angle(blade.rotation) * (w().reach * 0.6 + 2)
		for i in 7:
			var q := fmod(charge * 1.6 + i / 7.0, 1.0)
			var o := Vector2.from_angle(i * 2.4 + charge * 3) * (1 - q) * 20
			trail.draw_rect(Rect2(tip + o - Vector2(0.75, 0.75), Vector2(1.5, 1.5)), Color(0.75, 0.93, 1, q * (0.4 + 0.6 * u)))
		trail.draw_circle(tip, 2 + 4 * u + sin(charge * 22) * u, Color(0.6, 0.88, 1, 0.16 + 0.2 * u))
		if u >= 1: trail.draw_circle(tip, 2.2 + sin(charge * 30), Color(1, 1, 1, 0.9))
	if got_icon != "": trail.draw_texture_rect_region(Game.tex("sprites/icons"), Rect2(-8, -42, 16, 16), Rect2(Game.icons[got_icon] * 16, 0, 16, 16))

## Schweif aus hieb.png (tools/stil2/schweif.py): der Kopf der Sichel sitzt immer an der Klinge
const KOPF := [[-0.591, 0.91, 1.7, 1.7, 1.7], [0.041, -1.46, -2.25, -2.25, -2.25], [-1.642, -0.042, 1.658, 3.342, 3.342, 3.342]]
func _schweif() -> void:
	sichel.visible = false
	if state != S.ATTACK or w().is_empty(): return
	var m := -1.0 if face.x < 0 else 1.0
	var zeile := 2; var b := -1
	if mode == "slash":
		zeile = combo % 2
		var k := hieb_k()
		if k <= 0.04: return
		b = 0 if k < 0.55 else 1 if k < 0.88 else 2 if t < active()[1] * 0.85 + 0.02 else 3 if t < active()[1] * 0.85 + 0.055 else 4
		if t > active()[1] * 0.85 + 0.1: return
	else:
		var e := clampf((t - 0.05) / (active()[1] - 0.09), 0, 1)
		if e <= 0.08: return
		if halte > 0.5: m = -m
		b = 0 if e < 0.28 else 1 if e < 0.45 else 2 if e < 0.7 else 3
		if t > active()[1] - 0.02: b = 4
		if t > active()[1] + 0.03: b = 5
		if t > active()[1] + 0.08: return
	sichel.visible = true
	sichel.frame_coords = Vector2i(b, zeile)
	var r: float = w().reach + (4.0 if has("long") else 0.0) + 13 + (w().charge_reach if mode != "slash" else 0.0)
	sichel.scale = Vector2(1, m) * r / 30.0
	var spitze: Vector2 = blade.position + Vector2.from_angle(blade.rotation) * (w().reach + 6.0) - halter.position      # der Kopf der Sichel zeigt zur Schwertspitze
	sichel.rotation = Vector2(spitze.x, spitze.y / 0.86).angle() - KOPF[zeile][b] * m
	sichel.modulate = {"sun_blade": Color(1.15, 0.92, 0.5), "star_blade": Color(1.1, 1.0, 0.68), "star_sword": Color(1.0, 0.85, 1.12)}.get(Game.s.weapon, Color.WHITE)
	halter.position = Vector2(0, -13 - hub) + face * vorstoss
