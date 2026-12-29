class_name Player extends Actor
## Kael. Zustandsautomat: MOVE, ATTACK, BLOCK, DODGE, HURT, GET, DEAD.
enum S { MOVE, ATTACK, BLOCK, DODGE, HURT, GET, DEAD, HOOK, HAMMER }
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
var mode := "slash"                  # slash, charged, spin
var struck := []                     # pro Hieb nur ein Treffer je Ziel
var buffer := 0.0
var walk := 0.0
var dodge_dir := Vector2.ZERO
var dodge_cd := 0.0
var item_cd := 0.0
var push_t := 0.0
var blade: Sprite2D
var shield_spr: Sprite2D
var trail: Node2D
const BLADES := ["sword", "iron_sword", "steel_sword", "star_sword", "moon_blade", "star_blade"]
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
	make_sprite("kael", 4, 3)
	blade = Sprite2D.new()
	blade.texture = Game.tex("sprites/blade")
	blade.vframes = BLADES.size()
	blade.centered = false
	blade.offset = Vector2(-3, -4)
	blade.visible = false
	add_child(blade)
	shield_spr = Sprite2D.new()
	shield_spr.texture = Game.tex("sprites/icons")
	shield_spr.hframes = Game.icons.size()
	shield_spr.scale = Vector2(0.75, 0.75)
	shield_spr.visible = false
	add_child(shield_spr)
	worn = Sprite2D.new()       # Schild, sichtbar getragen
	worn.texture = Game.tex("sprites/worn"); worn.hframes = 3; worn.vframes = 3; worn.centered = false
	worn.offset = Vector2(-11, -27)
	add_child(worn)
	trail = Node2D.new()
	trail.draw.connect(_draw_trail)
	add_child(trail)

func w() -> Dictionary: return Game.weapons.get(Game.s.weapon, {})
func set_state(n: S) -> void: state = n; t = 0.0

func tick(dt: float) -> void:
	t += dt
	inv = maxf(0, inv - dt)
	buffer = maxf(0, buffer - dt)
	dodge_cd = maxf(0, dodge_cd - dt)
	item_cd = maxf(0, item_cd - dt)
	Game.s.mp = minf(Game.s.max_mp, Game.s.mp + dt * (0.6 + Game.gear("mp")))
	Game.tick_buffs(dt)
	chill = maxf(0, chill - dt)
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
	match state:
		S.MOVE: _move(dt)
		S.ATTACK: _attack(dt)
		S.BLOCK: _block(dt)
		S.DODGE: _dodge(dt)
		S.HOOK: _hook(dt)
		S.HAMMER: _hammer()
		S.HURT: if t > 0.2: set_state(S.MOVE)
		S.GET: if t > 1.1: got_icon = ""; set_state(S.MOVE)
	base_tick(dt)
	_visual()

func _steer(dt: float, speed: float) -> Vector2:
	var v := Controls.vec()
	speed *= (1 + Game.gear("spd")) * (0.6 if chill > 0 else 1.0) * (0.55 if world.tile_at(Vector2i(floori(position.x / 16), floori((position.y - 3) / 16))) == "s" else 1.0)
	vel = vel.move_toward(v * speed, ACCEL * (0.2 if world.on_ice(position) else 1.0) * dt)
	if vel != Vector2.ZERO:
		var blocked := move(vel * dt)
		if blocked and v != Vector2.ZERO: _assist(v, dt)
		walk += vel.length() * dt
		if fmod(walk, 26) < vel.length() * dt: Sfx.play("step", 0.2)
	return v

## Hilft um Ecken und in Türen, wie bei klassischen Adventures.
func _assist(v: Vector2, dt: float) -> void:
	if v.x != 0 and v.y != 0: return
	# Nur helfen, wenn der Weg vor der Körpermitte frei ist. Sonst rutscht Kael um Schiebeblöcke herum.
	var m := position + Vector2(0, -4) + v.sign() * 9
	if world.blocked(Vector2i(floori(m.x / 16), floori(m.y / 16)), 0): return
	for o in [6, 10]:
		for sgn in [-1, 1]:
			var side: Vector2 = Vector2(v.y, v.x).abs() * o * sgn
			if world.free_at(position + side + v.sign() * 3, hw, bh, 0) and world.free_at(position + side * 0.5, hw, bh, 0):
				move(side.normalized() * SPEED * 0.7 * dt)
				return

func _move(dt: float) -> void:
	var charging := charge > 0.0
	var v := _steer(dt, SPEED * (0.62 if charging else 1.0))
	if v != Vector2.ZERO and not charging and not Controls.held("aim"): face = four(v, face)
	world.try_push(self, v, dt)
	var full: bool = not w().is_empty() and charge >= w().get("charge", 1.0)
	if charging and not Controls.held("attack"):
		charge = 0
		if full: _swing("charged")
		return
	if charging:
		var before := charge
		charge += dt
		if before < w().charge and charge >= w().charge: Sfx.play("charge", 0); world.fx("spark", position + Vector2(0, -12))
	if Controls.just("dodge"):
		if full and Game.count("spin_scroll") > 0: charge = 0; _swing("spin"); return
		if dodge_cd <= 0: _start_dodge(v); return
	if buffer > 0 and not w().is_empty() and not charging: buffer = 0; _swing("slash"); return
	if Controls.held("shield") and Game.s.shield != "": charge = 0; set_state(S.BLOCK); return
	if Controls.just("item"): _use_item()
	if Controls.just("interact"): world.interact()

func _swing(m: String) -> void:
	mode = m
	struck = []
	set_state(S.ATTACK)
	Sfx.play("spin" if m == "spin" else "swing")

func swing_time() -> float: return 0.42 if mode == "spin" else w().time * (1.25 if mode == "charged" else 1.0)
func active() -> Array: return [0.04, 0.36] if mode == "spin" else (w().active if mode == "slash" else [w().active[0] * 1.25, w().active[1] * 1.25])
## Fortschritt des Hiebs 0..1. Treffer und Klingenbild benutzen denselben Wert.
func swing_k() -> float: return clampf((t - active()[0]) / (active()[1] - active()[0]), 0, 1)
func is_active() -> bool: return state == S.ATTACK and t >= active()[0] and t <= active()[1]

func hit_rect() -> Rect2:
	var c := position + Vector2(0, -8)
	var r: float = w().reach + (w().charge_reach if mode == "charged" else 0.0)
	if mode == "spin": return Rect2(c - Vector2(r + 8, r + 8), Vector2(r + 8, r + 8) * 2)
	var wd: float = w().width + (6.0 if mode == "charged" else 0.0)
	var m := c + face * (5 + r / 2.0)
	var sz := Vector2(r + 4, wd * 1.5) if face.x != 0 else Vector2(wd * 1.5, r + 4)
	return Rect2(m - sz / 2, sz)

func damage() -> int: return int(roundf((w().damage + Game.gear("atk")) * (1.0 if mode == "slash" else w().charge_mult if mode == "charged" else w().spin_mult)))

func _attack(dt: float) -> void:
	vel = vel.move_toward(Vector2.ZERO, ACCEL * 0.8 * dt)
	if vel != Vector2.ZERO: move(vel * dt)
	if is_active(): world.strike(hit_rect(), damage(), position, w().knock * (1.3 if mode != "slash" else 1.0), mode, struck)
	if t >= swing_time() + w().recover:
		set_state(S.MOVE)
		charge = 0.001 if Controls.held("attack") and mode == "slash" and buffer <= 0 else 0.0
	elif Controls.just("dodge") and t > active()[1] and dodge_cd <= 0: _start_dodge(Controls.vec())

func _block(dt: float) -> void:
	_steer(dt, 38)
	if not Controls.held("shield"): set_state(S.MOVE)
	elif Controls.just("dodge") and dodge_cd <= 0: _start_dodge(Controls.vec())
	elif buffer > 0 and not w().is_empty(): buffer = 0; _swing("slash")

func _start_dodge(v: Vector2) -> void:
	dodge_dir = v.normalized() if v != Vector2.ZERO else face
	charge = 0
	gl = GLIDE
	set_state(S.DODGE)
	Sfx.play("dodge")

func _dodge(dt: float) -> void:
	var glide: bool = Game.count("wind_cloak") > 0 and Controls.held("dodge") and t > 0.05
	if glide and t < 0.5: t = minf(t, DODGE_TIME * 0.99) if gl > 0 else t; gl -= dt
	z = sin(clampf(1 - gl / GLIDE, 0, 1) * PI) * 9 if gl < GLIDE else 0.0
	move(dodge_dir * lerpf(230, 150 if glide else 110, t / DODGE_TIME) * dt)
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
			world.shoot("light", position + Vector2(0, -7) + face * 8, face * b.speed, int(b.damage), true)
		"cast":
			var sp: Dictionary = Game.weapons[id]
			if Game.s.mp < sp.mana: Sfx.play("no"); Game.toast.emit(Game.t("no_magic")); return
			Game.s.mp -= sp.mana
			item_cd = 0.4
			if id == "nova": world.nova(position); return
			if id == "chrono": world.slow_t = sp.time; Sfx.play("charge", 0); world.fx("ring", position)
			else: Sfx.play("magic"); world.shoot(id, position + Vector2(0, -7) + face * 8, face * sp.speed, int(sp.damage), true)
		"shade":
			if Game.s.mp < 4: Sfx.play("no"); Game.toast.emit(Game.t("no_magic")); return
			Game.s.mp -= 4; item_cd = 0.4; shade = 3.2; Sfx.play("magic"); world.fx("poof", position + Vector2(0, -10))
		"hook":
			vel = Vector2.ZERO; hook = position + Vector2(0, -7) + face * 6; hook_st = "out"; hook_len = 0
			set_state(S.HOOK); Sfx.play("arrow"); world.fx("spark", hook)
		"hammer": vel = Vector2.ZERO; struck = []; set_state(S.HAMMER)
		"bomb":
			if Game.take("bomb"): item_cd = 0.4; world.drop_bomb(position + face * 12)
		_:
			if Game.use_item(id): Sfx.play("heal"); item_cd = 0.3; world.fx("spark", position + Vector2(0, -12))
			else: Sfx.play("no")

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

func _hammer() -> void:
	if t >= 0.26 and struck.is_empty():
		struck = [1]
		world.quake(position + face * 16)
	if t >= 0.5: item_cd = 0.15; set_state(S.MOVE)

func airborne() -> bool: return state == S.HOOK and hook_st == "pull" or state == S.DODGE and Game.count("wind_cloak") > 0

func invulnerable() -> bool:
	return inv > 0 or state in [S.DEAD, S.GET] or (state == S.HOOK and hook_st == "pull") or (state == S.DODGE and t >= DODGE_INV[0] and t <= DODGE_INV[1])

## opts: block (Schild hilft), magic (nur Eisenschild hilft). Rückgabe "", "hit" oder "block".
func take_hit(dmg: int, from: Vector2, opts := {}) -> String:
	if invulnerable() or shade > 0 and opts.get("shot", false): return ""
	var d := position - from
	d = d.normalized() if d.length() > 0.1 else -face
	if state == S.BLOCK and opts.get("block", true) and face.dot(-d) > 0.45 and (not opts.get("magic", false) or int(Game.items[Game.s.shield].stats.get("magic", 0)) > 0):
		Sfx.play("block")
		knock = d * 90
		inv = 0.15
		world.fx("spark", position + face * 9 + Vector2(0, -8))
		Controls.rumble(0.2, 0, 0.08)
		return "block"
	var df := int(Game.s.diff)
	var n := maxi(1, int(dmg * 0.5)) if df == 0 else (dmg if df == 1 else int(ceilf(dmg * 1.5)))
	soak += n * minf(0.6, Game.gear("def"))      # Rüstung schluckt jeden x-ten halben Treffer
	if soak >= 1: n -= 1; soak -= 1
	if opts.get("cold", false) and Game.gear("warm") <= 0: chill = 2.0
	Game.s.hp = maxi(0, int(Game.s.hp) - n)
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
	if Game.s.hp <= 0: set_state(S.DEAD); world.player_died()
	return "hit"

## Merkt festen Boden. Taut Eis unter Kael, geht es dorthin zurück.
func _ground() -> void:
	var tl := Vector2i(floori(position.x / 16), floori((position.y - 3) / 16))
	if airborne(): return
	if state == S.MOVE and not world.free_at(position, hw, bh, 0): position = world.unstick(position)
	var c: String = world.tile_at(tl)
	if not c in ["~", "l", "g", "v"]: safe = position
	elif c == "v" and shade > 0: return
	elif (c != "~" or not world.ice.has(tl) and Game.count("tide_boots") == 0) and state != S.DEAD:
		world.fx("ring", position)
		Sfx.play("dodge")
		position = safe
		inv = 0
		take_hit(1, position + Vector2(0, 8), {"block": false})

func hold_up(id: String) -> void: got_icon = id; face = Vector2.DOWN; vel = Vector2.ZERO; set_state(S.GET); queue_redraw()

func _visual() -> void:
	var f := walk_frame(walk) if vel.length() > 8 and state in [S.MOVE, S.BLOCK] else 0
	if state == S.ATTACK or state == S.HAMMER or state == S.HOOK: f = 7 if smooth else 1
	if state == S.DODGE: f = walk_frame(t * 170) if smooth else int(t * 16) % 2 * 2 + 1
	var look := Game.tex("sprites/" + Game.kael())
	if spr.texture != look: spr.texture = look; if is_instance_valid(cast_): cast_.texture = look
	spr.frame_coords = Vector2i(f, dir_row())
	worn.visible = Game.s.shield != "" and not state in [S.BLOCK, S.DODGE, S.DEAD, S.GET]
	worn.frame_coords = Vector2i(dir_row(), {"shield": 0, "mirror_shield": 2}.get(Game.s.shield, 1))
	worn.scale.x = -1 if face.x < 0 else 1
	worn.position.y = -1 if f in [2, 3, 6, 7] else 0
	spr.scale.x = -1 if face.x < 0 else 1
	spr.scale.y = 0.8 if state == S.DODGE else 1.0
	spr.rotation = (PI / 2 if state == S.DEAD else 0.0)
	visible = state == S.DEAD or inv <= 0 or state == S.HURT or fmod(inv, 0.12) < 0.08
	var full: bool = not w().is_empty() and charge >= w().get("charge", 9.0)
	tint = Color(0.6, 0.85, 1, 0.45 if fmod(charge, 0.16) < 0.08 else 0.1) if full else (Color(0.5, 0.8, 1, 0.4) if chill > 0 else Color(1, 1, 1, 0))
	# Klinge
	blade.visible = state == S.ATTACK or charge > 0.12
	if blade.visible:
		blade.frame = maxi(0, BLADES.find(Game.s.weapon))
		var a := face.angle()
		if state == S.ATTACK: a += TAU * swing_k() - 0.6 if mode == "spin" else lerpf(-1.35, 1.25, swing_k()) * (-1.0 if face.x < 0 else 1.0)
		blade.rotation = a
		blade.position = Vector2(0, -8) + Vector2.from_angle(a) * 5
		blade.z_index = 0
		blade.show_behind_parent = sin(a) < -0.35
	shield_spr.visible = state == S.BLOCK
	if state == S.BLOCK:
		shield_spr.frame = Game.icons[Game.s.shield]
		shield_spr.position = Vector2(0, -8) + face * Vector2(7, 4)
		shield_spr.show_behind_parent = face.y < 0
	modulate = Color(0.55, 0.4, 0.9, 0.5 if shade > 0.7 or fmod(shade, 0.16) < 0.08 else 0.8) if shade > 0 else Color.WHITE
	trail.queue_redraw()
	if got_icon != "" or state == S.GET: queue_redraw()

func _draw_trail() -> void:
	if state == S.HOOK:
		var o := Vector2(0, -8) + face * 5
		var e := hook - position
		for i in int(o.distance_to(e) / 4): trail.draw_rect(Rect2((o + (e - o).normalized() * i * 4).round() - Vector2(1, 1), Vector2(2, 2)), Color("b0b8c8") if i % 2 else Color("60687c"))
		trail.draw_circle(e, 3, Color("303848")); trail.draw_circle(e, 2, Color("d8e0ec"))
	if state == S.HAMMER:
		var a := face.angle() + lerpf(-1.9, 0.25, clampf(t / 0.26, 0, 1)) * (-1.0 if face.x < 0 else 1.0)
		var h := Vector2(0, -9)
		var tip := h + Vector2.from_angle(a) * 17
		trail.draw_line(h, tip, Color("2c1c18"), 4); trail.draw_line(h, tip, Color("a87040"), 2)
		var n := Vector2.from_angle(a + PI / 2)
		trail.draw_line(tip - n * 7, tip + n * 7, Color("20202c"), 9); trail.draw_line(tip - n * 6, tip + n * 6, Color("8c94a8"), 7); trail.draw_line(tip - n * 6 - Vector2.from_angle(a) * 2, tip + n * 6 - Vector2.from_angle(a) * 2, Color("d0d8e4"), 2)
	if got_icon != "": trail.draw_texture_rect_region(Game.tex("sprites/icons"), Rect2(-8, -42, 16, 16), Rect2(Game.icons[got_icon] * 16, 0, 16, 16))
	if not is_active(): return
	var k := swing_k()
	var s := -1.0 if face.x < 0 else 1.0
	var a0 := face.angle() + (-0.6 if mode == "spin" else -1.35 * s)
	var a1 := face.angle() + (TAU * k - 0.6 if mode == "spin" else lerpf(-1.35, 1.25, k) * s)
	if mode == "spin": a0 = maxf(a0, a1 - 2.6)
	var r: float = w().reach + 7 + (w().charge_reach if mode == "charged" else 0.0)
	var col := Color(1, 1, 1) if mode == "slash" else Color(0.55, 0.85, 1)
	for i in 10:
		var u := i / 10.0
		var b := lerpf(a0, a1, u)
		var c := lerpf(a0, a1, u + 0.12)
		trail.draw_line(Vector2(0, -8) + Vector2.from_angle(b) * r, Vector2(0, -8) + Vector2.from_angle(c) * r, Color(col, u * 0.85), 1 + 3 * u)
