class_name Prop extends Node2D
## Ruhende Weltobjekte: Truhe, Schild, Schrein, NPC, Block, Platte, Kristall, Tür, Riss, Gras, Deko.
var world
var type := ""
var key := ""
var args := []
var tile := Vector2i.ZERO
var spr: Sprite2D
var solid := true
var on := false            # offen / gedrückt / leuchtend
var hidden_ := false       # noch nicht erschienen (Truhen mit Bedingung)
var anim := randf() * 5
var face := Vector2.DOWN
var slide := Vector2.ZERO
var home := Vector2i.ZERO
var path: Array[Vector2i] = []     # NPC-Spaziergang
var wait := randf_range(3, 9)
var steps := 0.0
var sh: Sprite2D
var pulse := 0.0

func _init(t: String, tl: Vector2i, k := "", a := []) -> void:
	type = t; tile = tl; key = k; args = a; home = tl
	position = Vector2(tl) * 16 + Vector2(8, 16)

func make(tex: String, hf := 1, vf := 1, off := Vector2.ZERO) -> void:
	if Game.is_figure(tex): hf = Game.FIG; vf = 3
	spr = Sprite2D.new()
	spr.texture = Game.tex("sprites/" + tex)
	spr.hframes = hf; spr.vframes = vf
	spr.centered = false
	spr.offset = Vector2(-spr.texture.get_width() / hf / 2, -spr.texture.get_height() / vf + 1) + off
	add_child(spr)

func _ready() -> void:
	match type:
		"chest":
			make("chest", 2)
			on = Game.flag("chest_" + key)
			spr.frame = int(on)
			if args.size() > 2 and not on: hidden_ = true; solid = false; visible = false
		"sign": make("sign")
		"lager": make("lagerkiste", 2)
		"andenken":
			make("andenken_regal"); _andenken()
		"shrine": make("shrine", 2); world.light(position + Vector2(0, -26), Color(0.6, 0.85, 1), 0.7, self)
		"npc":
			if key.begins_with("dog"): make("dog", 2)
			elif not Game.is_figure(Game.npcs[key].look): make(Game.npcs[key].look)
			else: make(Game.npcs[key].look, 4, 3)
		"block": make("block", 1, 1, Vector2(0, 0))
		"plate": make("plate", 2); solid = false; position.y -= 0.5; z_index = -1
		"crystal": make("crystal", 2, 3); spr.frame_coords = Vector2i(0, ["moon", "sun", "star"].find(key))
		"crack": make("crack", 2); spr.frame = 1 if world.indoor else 0
		"iceblock": make("iceblock")
		"peg", "post", "cactus", "target": make(type)
		"cave": make(key); world.light(position + Vector2(0, -12), Color(0.7, 0.75, 1), 0.5, self)
		"vault": make("vault", 2); on = Game.flag("chest_" + key); spr.frame = int(on)
		"lens": make("lens")
		"prism": make("prism", 2); on = Game.flag("solved_" + world.id) ; spr.frame = int(key)
		"goal": make("goal", 2)
		"moon": make("moonstone", 2)
		"moonwall": make("moonwall", 4); solid = false; z_index = -1
		"glass": make("glass")
		"uhr": solid = false; z_index = -1; position.y -= 8; spr = Sprite2D.new(); add_child(spr); spr.texture = Game.tex("sprites/plate"); spr.visible = false
		"hebel": make(args[0], int(Game.sheets.get(args[0], 2))); if args[0] in ["bluete", "seelenspiegel"]: world.light(position + Vector2(0, -14), Color(0.6, 1, 0.7) if args[0] == "bluete" else Color(0.75, 0.7, 1), 0.7, self)
		"mirror": make("mirror"); world.light(position + Vector2(0, -20), Color(0.6, 0.8, 1), 0.7, self)
		"altar": make("altar", 2); on = Game.flag(key); spr.frame = int(on)
		"dig": make("dig", 2); solid = false; z_index = -1; on = Game.flag(key); spr.frame = int(on); visible = Game.flag("pick_map" + key.substr(3))
		"core": make("core", 3); world.light(position + Vector2(0, -22), Color(1, 0.6, 0.8), 0.32, self)
		"veil": make("veil", 3)
		"ship": make("ship"); solid = false
		"leiter": make(key)
		"wagen": make("lore")
		"deco":
			make(key, int(args[1]) if args.size() > 1 else 1); solid = int(args[0]) == 1
			if int(args[0]) == 2: z_index = -1
			if key in ["blumen0", "blumen1", "krokus", "nachtblume", "sprossen"]: spr.scale.x = -1 if (tile.x + tile.y) % 2 else 1
			if key == "nachtblume": world.light(position + Vector2(0, -6), Color(0.5, 0.8, 1), 0.5, self)
			if key == "rauch": spr.modulate.a = 0.55; spr.z_index = 1; spr.position = Vector2(0, -14)
			if key == "falter": spr.z_index = 1
			if key == "esse": world.light(position + Vector2(0, -16), Color(1, 0.55, 0.22), 1.35, self)
			if key == "sternesse": world.light(position + Vector2(0, -16), Color(0.45, 0.65, 1), 1.35, self)
			if key == "kessel2": world.light(position + Vector2(0, -20), Color(0.8, 0.45, 1), 0.8, self)
			if key == "kristalle": world.light(position + Vector2(0, -12), Color(0.7, 0.7, 1), 0.6, self)
			if key == "kessel": world.light(position + Vector2(0, -20), Color(0.55, 1, 0.45), 0.8, self)
			if key in ["campfire", "stove", "lantern", "candle", "wreath"]: world.light(position + Vector2(0, -10), Color(1, 0.7, 0.36), 1.0, self)
		"clue":
			if args[0] != "": make(args[0], int(Game.sheets.get(args[0], 1)))
			else: solid = false
			if args[0] in ["thread", "track", "note_p", "feather", "crate_open"]: solid = false; z_index = -1
			if args[0] in ["lantern", "bell", "songstone", "seedlight"]: world.light(position + Vector2(0, -12), Color(1, 0.8, 0.5) if args[0] == "lantern" else Color(0.6, 0.9, 1), 0.6, self)
		"raft": make("raft"); position.y += 4; z_index = -1
		"button": make("button", 2); solid = false; z_index = -1
		"portal": make("portal", 3); world.light(position + Vector2(0, -16), Color(0.7, 0.85, 1), 0.8, self)
		"barrier": make(args[0], 3 if args[0] == "veil" else 1)
		"fish": make("fishspot", 2); z_index = -1
		"pick": make("icons", Game.icons.size()); spr.frame = Game.icons[args[0]]; solid = false
		"brazier": make("brazier"); var f := Sprite2D.new(); f.texture = Game.tex("sprites/flame"); f.hframes = 4; f.position = Vector2(0, -20); f.name = "f"; f.visible = false; add_child(f)
		"grass": make("grass", 2); solid = false
		"tree":
			var tr: Array = world.m.get("trees", ["tree0", "tree1"])
			make(tr[(tile.x * 7 + tile.y * 13) % tr.size()])
		"house": make(key, 1, 1, Vector2(32, 34)); solid = false; position.y += 0
		"fence":
			make("zaun", 16); var nb := 0; var dr := [Vector2i(-1, 0), Vector2i(1, 0), Vector2i(0, -1), Vector2i(0, 1)]; for i in 4: if world.tile_at(tile + dr[i]) == "F": nb += 1 << i
			spr.frame = nb
		"bush", "barrel": make(type)
		"lamp":
			var sh: bool = world.m.get("lamp", "") == "shroom"
			make("shroom" if sh else "lamp")
			if sh: world.light(position + Vector2(0, -12), Color(0.4, 0.9, 1), 0.7, self)
			else: world.light(position + Vector2(0, -24), Color(1, 0.8, 0.5), 0.9, self, true)
		"torch":
			make("torch"); solid = false; position.y -= 2
			var f := Sprite2D.new()
			f.texture = Game.tex("sprites/flame"); f.hframes = 4; f.position = Vector2(0, -13); f.name = "f"
			add_child(f)
			world.light(position + Vector2(0, -8), Color(1, 0.72, 0.4), 1.0, self)
	if type == "house": position.y = (tile.y + 3) * 16; spr.offset.y = -spr.texture.get_height() + 2
	if World.fancy and not world.indoor and type in ["tree", "bush", "grass"]: spr.material = World.wind({"tree": 1.5, "bush": 0.7, "grass": 1.6}[type])
	if World.fancy and type in ["tree", "house", "lamp", "fence", "barrel", "bush", "sign", "shrine", "npc", "chest", "lager", "grass", "cave", "vault"] and not hidden_: sh = world.cast(spr, position)

## Die Stücke im Regal, oben vier, unten drei. Mit allen sieben leuchtet es.
const FACH := [Vector2(-15.5, -21), Vector2(-5.2, -21), Vector2(5.2, -21), Vector2(15.5, -21), Vector2(-11, -3), Vector2(0, -3), Vector2(11, -3)]
func _andenken() -> void:
	for i in 7:
		var n := "a%d" % i
		if has_node(n) or not Game.flag("an_" + Game.ANDENKEN[i]): continue
		var q := Sprite2D.new(); q.name = n; q.texture = Game.tex("sprites/andenken"); q.hframes = 7; q.frame = i; q.centered = false; q.offset = Vector2(-q.texture.get_width() / 14.0, -q.texture.get_height() + 1); q.position = FACH[i]; add_child(q)
	if Game.flag("an_alle") and not has_node("l"): var l: PointLight2D = world.light(position + Vector2(0, -22), Color(1, 0.85, 0.55), 0.8, self); l.name = "l"

## Glitzern auf Dingen, die es noch zu untersuchen gibt
func _draw() -> void:
	if type == "uhr":      # Zifferblatt im Boden, der Zeiger gleitet zur eingestellten Stunde
		var s := Vector2(1, 0.72); draw_set_transform(Vector2(-8, -3), 0, s); draw_circle(Vector2.ZERO, 39, Color("2a1c10")); draw_circle(Vector2.ZERO, 37.5, Color("d8a840")); draw_circle(Vector2.ZERO, 32.5, Color("5a3c1c")); draw_circle(Vector2.ZERO, 31.5, Color("c4bca4"))
		for i in 12: var v := Vector2.from_angle(i * TAU / 12); draw_line(v * (24 if i % 3 == 0 else 27.5), v * 30, Color("3c3450"), 3.0 if i % 3 == 0 else 1.4)
		draw_line(Vector2.ZERO, Vector2.from_angle(zeiger) * 25, Color("241c38"), 4.4); draw_line(Vector2.ZERO, Vector2.from_angle(zeiger) * 23.5, Color("4858a8"), 2.4); draw_line(Vector2.ZERO, Vector2.from_angle(anim * 0.6) * 15, Color("a83848"), 1.4)
		draw_circle(Vector2.ZERO, 4, Color("241c38")); draw_circle(Vector2.ZERO, 2.8, Color("f0c040")); return
	if type == "barrel" and not world.indoor: draw_set_transform(Vector2(0, -2), 0, Vector2(1, 0.42)); draw_circle(Vector2.ZERO, 7.4, Color(0.08, 0.08, 0.2, 0.16)); draw_circle(Vector2.ZERO, 6.4, Color(0.08, 0.08, 0.2, 0.3)); return
	if type != "clue" or Game.flag(key) or args.size() < 4: return
	var u := fmod(anim, 1.6)
	if u > 0.7: return
	var c := Vector2(sin(floorf(anim / 1.6) * 7.0) * 5, -8 - absf(cos(floorf(anim / 1.6) * 3.0)) * 8)
	var r := sin(u / 0.7 * PI) * 5
	draw_line(c - Vector2(r, 0), c + Vector2(r, 0), Color(1, 0.97, 0.7), 1); draw_line(c - Vector2(0, r), c + Vector2(0, r), Color(1, 0.97, 0.7), 1)

## Standfläche in Weltkoordinaten: Breite aus dem unteren Rand des Bildes gemessen, Tiefe je Art.
const DEEP := {"bett": 27, "bett2": 27, "bett3": 27, "tisch": 17, "boot": 14, "muehle": 22, "wrack": 20, "moosbart": 14, "zelt": 16, "zelt2": 16, "zelt3": 16, "stove": 14, "esse": 14, "waffenstand": 9, "kraeuter": 2, "kohle": 11, "luke": 14, "leiter": 6, "theke_schmied": 13, "theke_kraut": 13, "theke_laden": 13, "theke_gewuerz": 13, "theke_stern": 13, "theke_magie": 13, "theke_hafen": 13, "auslage": 13, "sternesse": 14, "karren": 13, "heu": 13, "campfire": 11}
const WHOLE := ["block", "crack", "iceblock", "peg", "veil", "housedoor", "raft", "fence", "cave", "barrier", "fish", "npc_"]
static var foot := {}      # Bild -> [links, rechts]
var _box := Rect2()
func box() -> Rect2:
	if type == "npc": return Rect2(position.x - 6, position.y - 10, 12, 9)
	if type in ["block", "wagen"]: return Rect2(Vector2(tile) * 16, Vector2(16, 16))
	if _box.size.x > 0: return _box
	var base := Vector2(tile) * 16
	_box = Rect2(base, Vector2(16, 16))
	if spr == null or type in WHOLE or not solid and type != "clue": return _box
	var k: String = spr.texture.get_meta("base", spr.texture.resource_path)
	if foot.is_empty(): for q in Game.foot: foot["res://assets/sprites/%s.png" % q] = Game.foot[q]      # vorab gemessen (tests: --fuss)
	if not foot.has(k):
		var im: Image = (load(spr.texture.get_meta("base")) if spr.texture.has_meta("base") else spr.texture).get_image(); if im.is_compressed(): im.decompress()
		var w := im.get_width() / spr.hframes; var h := im.get_height() / spr.vframes; var y1 := -1; var l := w; var r := 0
		for y in range(h - 1, -1, -1):
			if y1 >= 0 and y < y1 - 5: break
			for x in w: if im.get_pixel(x, y).a > 0.5: y1 = maxi(y1, y); l = mini(l, x); r = maxi(r, x + 1)
		foot[k] = [l - w / 2, r - w / 2]
	var f: Array = foot[k]
	var a := minf(f[0], -4); var b := maxf(f[1], 4)
	if type == "tree": a = clampf(a, -7, -5); b = clampf(b, 5, 7)
	var d: float = DEEP.get(key if type == "deco" else type, 10 if type != "tree" else 12)
	_box = Rect2(base.x + 8 + a, base.y + 16 - d, b - a, d)
	return _box

const LOOK := ["bett", "bett2", "bett3", "tisch", "regal", "regal2", "stove", "topf", "pflanze", "webstuhl", "amboss", "esse", "kohle", "waffenstand", "ruestung", "schleifstein", "loeschfass", "kessel", "sternesse", "kessel2", "auslage", "gewuerzsack", "kristalle", "anker", "schatzkiste", "netz", "saecke", "kiste", "stuhl", "leiter", "banner", "statue", "statue2", "grab", "obelisk", "scheuche", "schneemann", "schaedel", "fernrohr", "karren", "heu", "boot", "zelt", "zelt2", "zelt3", "wrack", "campfire", "netz", "koralle", "leuchtpilz", "muehle", "candle"]
func can_look() -> bool: return solid and (type == "deco" and key in LOOK or type in ["barrel", "cactus"])
func look_text() -> String:
	var k := (key if type == "deco" else type).trim_suffix("2").trim_suffix("3")
	return "look_%s%s" % [k, "_b" if (tile.x * 3 + tile.y) % 2 == 1 and Game.lang.has("look_%s_b" % k) else ""]
func breakable() -> bool: return solid and (type == "barrel" or type == "deco" and key in ["kiste", "topf"])

func light_up(v: bool) -> void:
	on = v
	get_node("f").visible = v
	if v and not has_node("l"): var l: PointLight2D = world.light(position + Vector2(0, -18), Color(1, 0.65, 0.35), 1.1, self); l.name = "l"
	if has_node("l"): get_node("l").enabled = v

func can_talk() -> bool: return type in ["lager", "andenken", "clue", "raft", "wagen", "core", "portal", "barrier", "fish", "sign", "shrine", "npc", "housedoor", "crystal"] or type in ["cave", "prism", "moon", "glass", "mirror", "altar", "leiter", "hebel"] or type == "dig" and visible and not on or (type in ["chest", "vault"] and not on and not hidden_)

func tick(dt: float) -> void:
	if fort: return
	anim += dt
	match type:
		"shrine": spr.frame = int(anim * 2) % 2
		"andenken": _andenken()
		"lager": pulse = maxf(0, pulse - dt); spr.frame = int(pulse > 0)
		"uhr": zeiger = lerp_angle(zeiger, [PI / 2, 0.0, PI, -PI / 2][Lage.jetzt(world) % 4], minf(1, dt * 4)); queue_redraw()
		"grass": if brand >= 0: _brennen(dt)
		"plate": spr.modulate = Color.WHITE if on else Color.WHITE * (1.15 + 0.3 * sin(anim * 3)); spr.modulate.a = 1
		"veil": spr.frame = int(anim * 5) % 3; spr.modulate.a = 0.75 + 0.2 * sin(anim * 2)
		"ship": spr.position.y = roundf(sin(anim * 1.3) * 1.5)
		"core": spr.frame = int(anim * 3) % 3; spr.position.y = roundf(sin(anim * 1.6) * 2)
		"portal": spr.frame = int(anim * 6) % 3
		"fish": spr.frame = int(anim * 2) % 2
		"pick":
			spr.position.y = -2 + sin(anim * 3) * 1.5
			if world.player.position.distance_to(position) < 14 and Game.room_for(args[0], int(args[1])):
				Game.give(args[0], int(args[1])); Game.set_flag("pick_" + key)
				Sfx.jingle("j_item"); world.player.hold_up(args[0])
				Game.toast.emit("%s: %s" % [Game.t("got"), Game.t("i_" + args[0])])
				world.props.erase(self); queue_free()
		"clue":
			pulse = maxf(0, pulse - dt)
			if spr and spr.hframes > 1: spr.frame = int(Game.flag(key)) if spr.hframes == 2 else int(anim * 6) % spr.hframes
			modulate = Color.WHITE * (1 + pulse); modulate.a = 1
			if not Game.flag(key) and args.size() > 3: queue_redraw()
		"deco":
			if spr.hframes > 1: spr.frame = int(anim * (3.5 if key in ["rauch", "windrad"] else 7)) % spr.hframes
			if key == "falter": spr.position = Vector2(sin(anim * 0.7 + tile.x) * 26 + sin(anim * 1.9) * 7, cos(anim * 0.9 + tile.y) * 12 - 4 + sin(anim * 5) * 2)
			elif key in ["segelboot", "seerose"]: spr.position.y = roundf(sin(anim * 1.4 + tile.x) * 1.4) * (0.5 if key == "seerose" else 1.0)
		"raft": spr.position.y = roundf(sin(anim * 2))
		"torch", "brazier": get_node("f").frame = int(anim * 9) % 4
		"npc":
			if key.begins_with("dog"): spr.frame = int(anim * 4) % 2
			elif spr.vframes == 1: pass
			elif Game.npcs[key].has("frozen") and Game.all_true(Game.npcs[key].frozen): spr.frame_coords = Vector2i(int(home.x) % 3 * 2, 0); modulate = Color(0.55, 0.8, 1.15)
			else:
				modulate = Color.WHITE
				var p: Vector2 = world.player.position - position
				face = Actor.four(p) if p.length() < 40 else Vector2.DOWN
				if _stroll(dt, p.length()): return
				spr.frame_coords = Vector2i(22 if fmod(anim, 3.7) < 0.13 else (21 if fmod(anim, 1.7) < 0.75 else 0), 1 if face.y < 0 else (0 if face.y > 0 else 2))
				spr.scale.x = -1 if face.x < 0 else 1
		"block": if slide != Vector2.ZERO:
			var s := slide.limit_length(40 * dt)
			slide -= s
			position += s
		"tree": # Baum vor dem Spieler wird durchsichtig
			_see_through(dt, 0.25)
		"house": _see_through(dt, 0.45)

var versuche := 0
## Gras brennt: springt auf Nachbarn über, versengt jeden, der darin steht. Bei Regen zischt es nur.
var brand := -1.0
func entzuenden() -> void:
	if on or brand >= 0: return
	if world.regnet(): world.fx("poof", position + Vector2(0, -6)); return
	brand = 0.0; Sfx.play("feuer"); var f := Sprite2D.new(); f.texture = Game.tex("sprites/flame"); f.hframes = 4; f.position = Vector2(0, -8); f.name = "f"; f.scale = Vector2(1.3, 1.3); add_child(f)
	world.light(position + Vector2(0, -8), Color(1, 0.6, 0.25), 0.8, self).name = "l"
func _brennen(dt: float) -> void:
	var alt := brand; brand += dt
	get_node("f").frame = int(brand * 10) % 4
	if alt < 0.35 and brand >= 0.35: for q in world.props: if q.type == "grass" and absi(q.tile.x - tile.x) + absi(q.tile.y - tile.y) == 1 and randf() < 0.85: q.entzuenden()
	if fmod(brand, 0.45) < dt:
		for e in world.foes(): if e is Enemy and e.kind != 2 and e.position.distance_to(position) < 12: e.take(2, position, 30, "fire")
		if world.player.position.distance_to(position) < 9: world.player.take_hit(1, position, {"block": false, "el": "fire"})
	if brand > 1.5: brand = -1; on = true; spr.frame = 1; spr.modulate = Color(0.45, 0.38, 0.36); get_node("f").queue_free(); get_node("l").queue_free()

var zeiger := PI / 2
var fort := false
## Verschwindet durch die Tür oder kommt heraus
func geht() -> void:
	if world.solids.get(tile) == self: world.solids.erase(tile)
	world.props.erase(self); solid = false; fort = true
	var tw := create_tween(); tw.tween_property(spr, "modulate:a", 0.0, 0.35); tw.tween_callback(queue_free)
	if is_instance_valid(sh): var ts := create_tween(); ts.tween_property(sh, "modulate:a", 0.0, 0.3)
	if not world.indoor and position.distance_to(world.player.position) < 150: Sfx.play("door")
func weg_sofort() -> void:
	fort = true; solid = false; visible = false
	if is_instance_valid(sh): sh.queue_free()
	queue_free()
func kommt() -> void: spr.modulate.a = 0.0; create_tween().tween_property(spr, "modulate:a", 1.0, 0.4)

## Bäume und Häuser werden durchsichtig, sobald sie Kael, Gegner, Leute, Truhen oder Fundstücke verdecken.
var hides := false
var look := randi() % 6
func _see_through(dt: float, to: float) -> void:
	look += 1
	if look % 6 == 0:      # reicht zehnmal je Sekunde
		hides = false
		var r := Rect2(position + spr.offset + spr.position, Vector2(spr.texture.get_size())).grow_individual(-9 if type == "house" else -2, -4, -9 if type == "house" else -2, 0)
		if r.intersects(Rect2(world.cam - Vector2(20, 20), Game.view + Vector2(40, 40))):
			for w in world.watched: if w.y < position.y - 3 and r.intersects(Rect2(w - Vector2(6, 15), Vector2(12, 14))): hides = true; break
	if modulate.a != (to if hides else 1.0): modulate.a = move_toward(modulate.a, to if hides else 1.0, dt * 4)

## Tagesablauf: tagsüber kleine Runden um den eigenen Platz, nachts vor der nächsten Haustür.
func _stroll(dt: float, near: float) -> bool:
	if world.indoor or world.cine or not Game.npcs[key].has("walk"): return false
	if near < 34 and path.is_empty() or world.talking == self: wait = maxf(wait, 2); return false
	if path.is_empty():
		wait -= dt
		if wait > 0: return false
		wait = randf_range(5, 14)
		var goal := home
		if Game.schlaeft(key):
			goal = world.door_near(home)
			wait = randf_range(1, 4)
			if tile == goal or versuche > 2 and not Rect2(world.cam, Game.view).grow(20).has_point(position): geht(); return true      # drinnen
			versuche += 1
		else:
			for i in 8:
				var q: Vector2i = home + Vector2i(randi_range(-3, 3), randi_range(-2, 2))
				if not world.blocked(q, 1): goal = q; break
		if goal != tile: path = world.npc_path(tile, goal)
		return false
	var n := path[0]
	var ptl := Vector2i((world.player.position / 16).floor())
	if world.solids.get(n, self) != self or ptl == n or near < 16:
		wait = 2; path.clear(); return false
	world.solids[n] = self
	var to := Vector2(n) * 16 + Vector2(8, 16)
	var d := to - position
	position = position.move_toward(to, 26 * dt); steps += 26 * dt
	face = Actor.four(d, face)
	if position.distance_to(to) < 0.5:
		if world.solids.get(tile) == self: world.solids.erase(tile)
		tile = n; world.solids[tile] = self; path.pop_front()
	spr.frame_coords = Vector2i(1 + int(steps / 6.0) % 8, 1 if face.y < 0 else (0 if face.y > 0 else 2)); spr.scale.x = -1 if face.x < 0 else 1
	if sh: sh.position = position + Vector2(0, -2); sh.frame = spr.frame
	return true

func appear() -> void:
	if not hidden_: return
	hidden_ = false; solid = true; visible = true
	world.fx("poof", position + Vector2(0, -8))
