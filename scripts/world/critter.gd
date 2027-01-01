class_name Critter extends Actor
## Zahmes Tier: grast, läuft vor Kael weg, bleibt im Gatter. Hühner und Katzen streunen nur herum.
var id := ""
var safe := false
var base_y := 0.0
var home := Vector2.ZERO
var tm := randf() * 2
var dir := Vector2.ZERO
var an := randf() * 3
var happy := 0.0            # wird gerade gestreichelt oder freut sich noch
var fond := 0.0             # zutraulich: läuft Kael eine Weile nach
var dash := 0.0             # in die Enge getrieben: bricht Richtung Gatter aus
const SHEETS := {"sheep": [4, 7], "hen": [3, 4], "cat": [5, 6], "goat": [4, 7], "frog": [3, 4], "camel": [3, 9], "duck": [3, 4], "dachs": [3, 9]}

func _init(i: String) -> void:
	id = i; kind = 1; hw = 5; bh = 6
	make_sprite(i, SHEETS[i][0]); base_y = spr.offset.y; shadow = SHEETS[i][1]

# --- Enten schwimmen und watscheln: Wasser und freies Land sind für sie gleich gut
var nass := false
var welle := 0.0
func _wasser(tl: Vector2i) -> bool: return world.tile_at(tl) == "~" and not world.ice.has(tl) and not world.solids.has(tl)
func move(d: Vector2) -> bool:
	if id != "duck": return super(d)
	var hit := false
	for st in [Vector2(d.x, 0), Vector2(0, d.y)]:
		if st == Vector2.ZERO: continue
		if _frei(position + st) or not _frei(position): position += st      # steht sie schon fest, darf sie heraus
		else: hit = true
	return hit
func _frei(q: Vector2) -> bool:
	for x in [q.x - hw, q.x + hw - 0.01]: for y in [q.y - bh, q.y - 0.01]:
		var tl := Vector2i(floori(x / 16), floori(y / 16))
		if not _wasser(tl) and world.blocked(tl, 1): return false
	return true
func _schwimmen(dt: float, moving: bool) -> void:
	var n := _wasser(Vector2i(floori(position.x / 16), floori((position.y - 3) / 16)))
	if n != nass:      # im Wasser: Füße weg, kein Schatten
		nass = n; var g := spr.texture.get_size(); spr.region_enabled = nass; spr.region_rect = Rect2(0, 0, g.x, g.y - 4); shadow = 0.0 if nass else float(SHEETS[id][1]); queue_redraw()
		if is_instance_valid(cast_): cast_.visible = not nass
	if not nass: spr.offset.y = base_y; return
	spr.offset.y = base_y + 2 + roundf(sin(an * 2.2) * 0.6); spr.frame = 2 if fmod(an, 9) > 8.2 and not moving else 0
	welle -= dt
	if welle <= 0: welle = 0.5 if moving else 2.2; world.fx("ripple", position + Vector2(0, -2))

## Bereit zum Streicheln? Schafe, die noch gehütet werden müssen, haben gerade keine Ruhe dafür.
func can_pet() -> bool: return happy <= 0 and not (world.m.has("herd") and id in ["sheep", "goat"] and not safe and Game.flag("m_hirt"))
func pet() -> void:
	happy = 1.7; fond = 14.0; dir = Vector2.ZERO
	if absf(world.player.position.x - position.x) > 2: spr.scale.x = signf(world.player.position.x - position.x)

func tick(dt: float) -> void:
	base_tick(dt)
	fond = maxf(0, fond - dt)
	if happy > 0:      # hält still, wippt vor Freude
		happy -= dt; an += dt; tm = 0.6; spr.frame = 0; spr.offset.y = -roundf(absf(sin(an * 9)) * 1.4) + base_y
		spr.scale.y = 1.0
		if happy <= 0: spr.offset.y = base_y
		return
	tm -= dt; an += dt
	var p = position - world.player.position
	var herd: bool = world.m.has("herd") and id in ["sheep", "goat"]
	var sp := 14.0
	var gate = Vector2(world.m.herd.gate[0], world.m.herd.gate[1]) * 16 + Vector2(8, 8) if herd else Vector2.ZERO
	if herd and not safe and position.distance_to(gate) < 50 and (position.y > gate.y + 2 or absf(position.x - gate.x) < 14) and Game.flag("m_hirt"):      # sieht das Heu und läuft von selbst hinein
		var q: Vector2 = gate if position.y > gate.y + 3 else gate - Vector2(0, 40)
		dir = (q - position).normalized(); sp = 46.0; tm = 0.3; home = position
	elif herd and dash > 0: dash -= dt; dir = (gate - position).normalized(); sp = 58.0; home = position
	elif herd and not safe and p.length() < 44: dir = p.normalized(); sp = 62.0; tm = 0.25; home = position
	elif not herd and fond > 0 and id in ["cat", "hen", "duck", "goat", "sheep", "dachs"]:      # zutraulich: kommt mit
		dir = -p.normalized() if p.length() > 26 else Vector2.ZERO; sp = 58.0; home = position; tm = 0.4
	elif not herd and p.length() < 13 and id in ["hen", "duck", "frog"] and world.player.vel.length() > 40 and world.player.vel.dot(p) > 0: dir = p.normalized(); sp = 50.0; tm = 0.4
	elif tm <= 0:
		tm = randf_range(0.8, 2.6); dir = Vector2.ZERO if randf() < 0.6 else Vector2.from_angle(randf() * TAU)
		if position.distance_to(home) > (20.0 if safe else 60.0): dir = (home - position).normalized()
	var was := position
	if dir != Vector2.ZERO:
		if move(dir * sp * dt):
			if herd and not safe and sp > 50 and dash <= 0: dash = 1.1
			elif position.distance_to(was) < 0.05: dir = dir.rotated(1.2)
	if safe and not world.story.inside(world.m.herd.pen, position): position = was; dir = -dir
	if safe and home.distance_to(position) > 20: home = position
	var moving := position.distance_to(was) > 0.05
	spr.frame = 1 + int(an * (9 if sp > 30 else 5)) % (4 if id == "cat" else 2) if moving else (3 if id in ["sheep", "goat"] and fmod(an, 4) > 2 else 0)
	if id == "duck": _schwimmen(dt, moving)
	if absf(dir.x) > 0.1: spr.scale.x = signf(dir.x)
