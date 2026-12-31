class_name Turm extends Node2D
## Endloser Sternenturm: Stockwerk für Stockwerk zufällige Räume, Gegner und Bedingungen. Alle drei Stockwerke ein Segen,
## alle fünf ein Wächter, alle zehn ein Boss. Der Lauf steht in Game.s.turm und übersteht Speichern und Laden.
const PALS := ["forest", "chrono", "water", "forge", "pyramid", "storm", "soul", "fort"]
const LEUTE := {"forest": ["wolf", "skeleton", "archer", "guard", "kaefer", "sporling", "igel", "slime"], "chrono": ["iceslime", "snowwolf", "golem", "frostmage", "clockman", "kobold", "walross"], "water": ["crab", "jelly", "pirate", "raider", "puffer", "kroete"],
	"forge": ["emberslime", "firebat", "keiler", "firemage", "aschekraehe", "funke", "glutkroete"], "pyramid": ["scorpion", "scarab", "mummy", "bandit", "kaktusling", "keiler"], "storm": ["cloudslime", "harpy", "spirit", "windmage", "skyguard", "gewitter", "wolkenschaf"],
	"soul": ["shadowwolf", "ghost", "mushling", "wraith", "soulknight", "irrlicht", "nachtmahr"], "fort": ["shadeguard", "shademage", "augenranke", "splitterling", "shadowwolf", "soulknight"]}
const WAECHTER := ["mini", "warden", "crabking", "forger", "scorpking", "thunderbird", "eater"]
const SEGEN := {"kraft": "sun_blade", "tempo": "boots", "zorn": "spin_scroll", "schild": "mirror_shield", "magie": "mana_flask", "blut": "heart_piece", "muenz": "coin", "dorn": "ring_str", "frost": "frost", "funken": "star_sword", "panzer": "star_robe", "trank": "potion_l"}
const REGELN := ["wind", "dornen", "eile", "gier", "meute"]
const LUKE := Vector2i(4, 9)
var world: World
var stand: Dictionary
var teil := 0                  # 0 Ruhe vor dem Kampf, 1 Kampf, 2 geschafft, 3 gefallen
var t := 0.0
var welle := 0
var regel := ""
var uhr := 0.0
var an := 0.0
var wahl := []                 # angebotene Segen [Prop, Name]
var hinweis := ""
var bossraum := false

static func laeuft() -> bool: return Game.s.has("turm")
static func neu(w: World) -> Turm:
	var v := Turm.new(); v.world = w; v.stand = Game.s.turm; v.z_index = 20; v.bossraum = w.replay != ""; v.material = CanvasItemMaterial.new(); v.material.light_mode = CanvasItemMaterial.LIGHT_MODE_UNSHADED; w.over.add_child(v)
	if v.bossraum: v._bosswerte.call()
	else:
		v.regel = v.stand.get("regel", ""); v._prop("turm_raus", LUKE, "luke")
	return v
func n() -> int: return int(stand.etage)
func _prop(k: String, c: Vector2i, bild: String) -> Prop:
	var q := Prop.new("clue", c, k, [bild, "!flag:nie", []]); world.add_prop(q); return q

# --- Lauf beginnen, weitergehen, beenden
static func start() -> Array:
	Game.s.erase("turm_sieg")
	Game.s["turm"] = {"etage": 0, "segen": {}, "t": 0.0, "kills": 0, "bosse": [], "regel": "", "raum": "", "gold": 0}
	Game.s.hp = Game.s.max_hp; Game.s.mp = float(Game.s.max_mp)
	return weiter()
## Nächstes Stockwerk auswürfeln: [Karte, Bossname]
static func weiter() -> Array:
	var s: Dictionary = Game.s.turm; s.etage = int(s.etage) + 1; var e := int(s.etage)
	if e % 10 == 0:
		var da := Game.enemies.keys().filter(func(k): return Game.enemies[k].ai == "boss" and not k in s.bosse)
		if da.is_empty(): s.bosse = []; da = Game.enemies.keys().filter(func(k): return Game.enemies[k].ai == "boss")
		if e == 10: da = da.filter(func(k): return not k in ["morvath", "vaelkor", "astraios"])
		var b: String = da.pick_random(); s.bosse.append(b)
		for k in Game.maps: for x in Game.maps[k].ent: if x[0] == "boss" and x[1] == b: return [k, b]
	var pal: String = PALS[((e - 1) / 3) % PALS.size()]; var r := ""
	for i in 9:
		r = "turm_%s%d" % [pal, randi_range(1, 3)]
		if r != s.raum: break
	s.raum = r; s.regel = REGELN.pick_random() if e > 3 and e % 5 != 0 and randf() < minf(0.75, 0.35 + e * 0.015) else ""
	return [r, ""]
static func ende() -> String:      # Ergebnis merken, Kael ist wieder heil
	var s: Dictionary = Game.s.turm; var e := maxi(0, int(s.etage) - 1); var b: Dictionary = Game.s.get("turm_best", {"e": 0, "t": 0.0}); var rek := e > int(b.e) or e == int(b.e) and e > 0 and float(s.t) < float(b.t)
	if rek: Game.s["turm_best"] = {"e": e, "t": snappedf(float(s.t), 0.1)}
	Game.s.erase("turm"); Game.s.hp = Game.s.max_hp; Game.s.mp = float(Game.s.max_mp); Game.stat("turm")
	return "%s %d   %s %s   %s %d%s" % [Game.t("turm_geschafft"), e, Game.t("turm_zeit"), Game.time_text2(float(s.t)), Game.t("turm_gegner"), int(s.kills), "   " + Game.t("turm_rekord") if rek else ""]
static func bestwert() -> String:
	var b: Dictionary = Game.s.get("turm_best", {})
	return Game.t("turm_nie") if b.is_empty() else "%s: %s %d  (%s)" % [Game.t("turm_best"), Game.t("turm_etage"), int(b.e), Game.time_text2(float(b.t))]

# --- Kampf
func leben(x: Enemy) -> int:      # im Turm zählt das Stockwerk, nicht die Heimat des Gegners
	var a: Array = LEUTE[PALS[((n() - 1) / 3) % PALS.size()]].map(func(k): return Game.enemies[k].hp); a.sort()
	var m_: float = clampf(float(Game.enemies[x.id].hp) / float(a[a.size() / 2]), 0.6, 1.7)
	return maxi(3, int((16 + n() * 2.6 + n() * n() * 0.03) * m_ * [0.75, 1.0, 1.3][int(Game.s.diff)]))
func _bosswerte() -> void:
	var b = world.boss
	if b is Boss: b.max_hp = int((170 + n() * 9) * [0.75, 1.0, 1.25][int(Game.s.diff)]); b.hp = b.max_hp
func _gegner(id: String) -> void:
	var p := Vector2.ZERO
	for i in 40:
		p = Vector2(randi_range(2, 17) * 16 + 8, randi_range(2, 7) * 16 + 14)
		if p.distance_to(world.player.position) > 78 and world.free_at(p, 8, 9, 1) and not world.foes().any(func(q): return q.position.distance_to(p) < 22): break
	p = world.near_free(p)
	var e := world.spawn(id, p); e.d = e.d.duplicate(); e.d.sight = 400; e.set_meta("turm", 1); e.inv = 0.6
	if e.is_mini(): e.hp = int((95 + n() * 7) * [0.75, 1.0, 1.25][int(Game.s.diff)])
	else: e.hp = leben(e)
	e.max_hp = e.hp; e.d.damage = int(e.d.damage) + int(n() >= 16) + int(n() >= 36)
	if e.d.has("speed"): e.d.speed *= minf(1.3, 1 + n() * 0.01)
	if not e.is_mini() and n() > 2 and (regel == "meute" and not world.foes().any(func(q): return q is Enemy and q.elite != "") or randf() < minf(0.35, 0.03 + n() * 0.009)): e.veredeln(Enemy.ELITE.keys().pick_random())
	world.fx("poof", p + Vector2(0, -8))
func _welle() -> void:
	welle += 1; Sfx.play("roar" if n() % 5 == 0 else "growl")
	var a: Array = LEUTE[PALS[((n() - 1) / 3) % PALS.size()]]
	if n() % 5 == 0:
		_gegner(WAECHTER[(n() / 5 + n() / 10) % WAECHTER.size()]); world.arena = true; Sfx.music("boss2")
		return
	for i in mini(8, 4 + n() / 5) * (10 if welle == 1 else 6) / 10 + (2 if regel == "gier" and welle == 1 else 0) - (1 if int(Game.s.diff) == 0 else 0): _gegner(a.pick_random())
func wellen() -> int: return 1 if n() % 5 == 0 else (2 if n() > 6 else 1)

## Ein Gegner fällt. true: übliche Beute und Kartenmerker entfallen.
func besiegt(e) -> bool:
	stand.kills = int(stand.kills) + 1; Game.s.kills = int(Game.s.kills)
	if Game.segen("blut") and randf() < 0.12 * Game.segen("blut"): Game.heal(1); world.fx("liebe", world.player.position + Vector2(0, -16))
	if e is Boss:
		world.arena = false; world.boss = null; world.gale = Vector2.ZERO; world.clear_shots(); Sfx.jingle("j_victory"); _geschafft(); return true
	for i in randi_range(0, 2) * (1 + Game.segen("muenz")) * (2 if regel == "gier" else 1): world.drop("coin", e.position)
	if randf() < 0.16: world.drop("heart", e.position)
	if e.elite != "":
		Game.stat("elite"); Sfx.jingle("j_secret"); world.drop("heart", e.position); for i in 5: world.drop("coin", e.position)
	if e.is_mini(): world.arena = false; world.boss = null; world.gale = Vector2.ZERO; for i in 3: world.drop("heart", e.position)
	return true

func _geschafft() -> void:
	teil = 2; t = 0; world.gale = Vector2.ZERO; world.clear_shots()
	var lohn := (6 + n() * 2) * (1 + Game.segen("muenz")) * (2 if regel == "gier" or regel == "eile" and uhr > 0 else 1) * (5 if n() % 10 == 0 else 1)
	Game.s.coins = int(Game.s.coins) + lohn; stand.gold = int(stand.gold) + lohn; Game.toast.emit("%s %d: +%d" % [Game.t("turm_etage"), n(), lohn])
	if n() % 5 == 0: Game.heal(maxi(4, int(Game.s.max_hp) / 2))
	Sfx.jingle("j_secret")
	if n() % 3 == 0 or n() % 10 == 0: _segen_zeigen()
	else: _tor()
func _segen_zeigen() -> void:
	var a := SEGEN.keys().filter(func(k): return k != "trank" or int(Game.s.hp) < int(Game.s.max_hp)); a.shuffle()
	var i := 0
	for x in [5, 10, 15]:
		var c := _frei(Vector2i(x, 5)); var q := _prop("turm_segen", c, "altar"); wahl.append([q, a[i]]); world.fx("poof", q.position + Vector2(0, -10)); world.light(q.position + Vector2(0, -22), Color(1, 0.85, 0.5), 0.7, q); i += 1
	Game.toast.emit(Game.t("turm_waehle"))
## Freies Feld nahe c, das Kael zu Fuß erreicht und vor dem er stehen kann
func _frei(c: Vector2i) -> Vector2i:
	var los := Vector2i(((world.near_free(world.player.position) - Vector2(0, 3)) / 16).floor()); var da := {los: 1}; var offen: Array[Vector2i] = [los]
	while not offen.is_empty():
		var f: Vector2i = offen.pop_back()
		for d in [Vector2i.UP, Vector2i.DOWN, Vector2i.LEFT, Vector2i.RIGHT]: if not da.has(f + d) and not world.blocked(f + d, 1): da[f + d] = 1; offen.append(f + d)
	for r in 12: for y in range(-r, r + 1): for x in range(-r, r + 1):
		var q := c + Vector2i(x, y)
		if maxi(absi(x), absi(y)) == r and da.has(q) and da.has(q + Vector2i.DOWN) and q.y > 1 and q.y < world.size.y - 2 and not world.solids.has(q) and not world.solids.has(q + Vector2i.DOWN) and not world.solids.has(q + Vector2i.UP) and (Vector2(q) * 16 + Vector2(8, 12)).distance_to(world.player.position) > 14: return q
	return c
func _tor() -> void:
	var c := _frei(Vector2i(10, 3) if not bossraum else Vector2i(10, 6)); var q := _prop("turm_hoch", c, "portal"); world.fx("ring", q.position); world.light(q.position + Vector2(0, -16), Color(0.7, 0.85, 1), 0.9, q); Sfx.play("magic")

func rede(p: Prop) -> void:
	match p.key:
		"turm_segen":
			for w in wahl: if w[0] == p:
				var k: String = w[1]
				if k == "trank": Game.heal(99); Game.s.mp = float(Game.s.max_mp)
				else: stand.segen[k] = int(stand.segen.get(k, 0)) + 1
				Sfx.jingle("j_item"); world.fx("licht", p.position + Vector2(0, -20)); Game.toast.emit(Game.t("sg_" + k))
			for w in wahl: var q: Prop = w[0]; world.fx("poof", q.position + Vector2(0, -10)); world.solids.erase(q.tile); world.props.erase(q); q.queue_free()
			wahl.clear(); hinweis = ""; world.player.set_state(Player.S.MOVE); _tor()
		"turm_hoch": Sfx.play("magic"); world.talk.emit("", [], ["turm:hoch"])
		"turm_raus": world.talk.emit("", [], ["turm:frage"])

func tick(dt: float) -> void:
	t += dt; an += dt; queue_redraw()
	var p := world.player
	if teil < 2: stand.t = float(stand.t) + dt
	if Game.segen("magie") and teil == 1: Game.s.mp = minf(Game.s.max_mp, float(Game.s.mp) + 0.7 * Game.segen("magie") * dt)
	match teil:
		0:
			if bossraum: teil = 1
			elif t > (0.9 if regel == "" else 1.7): teil = 1; uhr = 14.0 + n() * 0.5 + 8.0 * wellen(); _welle()
		1:
			if bossraum: return
			_regel(dt, p)
			if not world.foes().any(func(q): return q.has_meta("turm") or q.elite != "" or q is Enemy):
				if welle < wellen(): _welle()
				else: _geschafft()
		2:
			hinweis = ""
			for w in wahl: if w[0].position.distance_to(p.position + p.face * 8) < 22: hinweis = w[1]
		3: if t > 1.5: teil = 4; world.talk.emit("", [], ["turm:aus"])
func _regel(dt: float, p: Player) -> void:
	uhr = maxf(0, uhr - dt)
	match regel:
		"wind": world.gale = Vector2.from_angle(floorf(an / 4.0) * 2.1) * (30.0 if fmod(an, 4.0) > 0.8 else 0.0)
		"dornen": if fmod(an, 2.4) < dt: world.thorn(p.position + p.vel * 0.25, 0.75); world.thorn(Vector2(randf_range(30, 290), randf_range(40, 150)), 0.75)
func gefallen() -> void: teil = 3; t = 0; world.arena = false; Sfx.jingle("j_over")
func getroffen(von: Vector2) -> void:      # Segen der Dornen
	var k := Game.segen("dorn")
	if k == 0: return
	world.fx("ring", world.player.position)
	for e in world.foes(): if e is Enemy and e.position.distance_to(world.player.position) < 46: e.take(5 * k + n() / 2, world.player.position, 140, "dorn")

func _draw() -> void:
	for w in wahl:
		if not is_instance_valid(w[0]): continue
		var q: Vector2 = w[0].position + Vector2(0, -30 + sin(an * 2.5 + w[0].tile.x) * 1.6); var nah: bool = hinweis == w[1]
		draw_circle(q, 11 if nah else 9, Color(1, 0.9, 0.5, 0.28 if nah else 0.15))
		for i in 6: var v := Vector2.from_angle(an + i * TAU / 6); draw_line(q + v * 9, q + v * (12 + (2.0 if nah else 0.0)), Color(1, 0.92, 0.6, 0.7), 1)
		var tx := Game.tex("sprites/icons"); var b := tx.get_width() / float(Game.icons.size()); draw_texture_rect_region(tx, Rect2(q - Vector2(8, 8), Vector2(16, 16)), Rect2(Game.icons[SEGEN[w[1]]] * b, 0, b, tx.get_height()))
