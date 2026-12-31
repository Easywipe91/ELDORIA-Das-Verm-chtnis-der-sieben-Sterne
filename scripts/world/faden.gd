class_name Faden extends Node2D
## Miras roter Faden: schemenhaft, blitzt ab und zu auf und zeigt, wohin die Geschichte führt.
## Auch in Szenen einsetzbar (Befehl "faden" zwischen zwei Figuren oder Orten).
const CORE := Color(1.0, 0.32, 0.34)
var world: World
var pts := PackedVector2Array()
var t := 0.0                  # Zeit seit dem Aufblitzen
var len_ := 3.6               # Dauer
var pause := 5.0              # bis zum nächsten Mal
var still := 0.0              # wie lange Kael schon steht
var a: Variant = null         # in Szenen: Anfang und Ende (Puppe oder Punkt)
var b: Variant = null
var stark := 1.0
var tot := 0.0

static var _mat: CanvasItemMaterial
func _init(w: World) -> void:
	world = w; z_index = 3; t = len_
	if _mat == null: _mat = CanvasItemMaterial.new(); _mat.light_mode = CanvasItemMaterial.LIGHT_MODE_UNSHADED
	material = _mat

func _at(v: Variant) -> Vector2: return (v.position + Vector2(0, -11)) if v is Node2D else v

## Zwischen zwei Punkten oder Figuren spannen
func spann(von: Variant, bis: Variant, dauer := 3.0, s := 1.4) -> void: a = von; b = bis; t = 0; len_ = dauer; stark = s

func tick(dt: float) -> void:
	t += dt; tot += dt
	if a != null:
		if t >= len_ or a is Node2D and not is_instance_valid(a) or b is Node2D and not is_instance_valid(b): a = null; b = null; pts = PackedVector2Array(); queue_redraw(); return
		var p := _at(a); var q := _at(b); pts = PackedVector2Array(); var n := maxi(6, int(p.distance_to(q) / 5))
		for i in n + 1: var u := float(i) / n; pts.append(p.lerp(q, u) + Vector2(0, sin(u * PI) * minf(16, p.distance_to(q) * 0.12)))
		queue_redraw(); return
	if not world.cine and Controls.just("guide"): frag()
	if t < len_: queue_redraw(); return
	if not pts.is_empty(): pts = PackedVector2Array(); queue_redraw()
	if world.cine or int(Game.set_.thread) != 1: return
	pause -= dt
	still = still + dt if world.player.vel.length() < 5 else 0.0
	if pause > 0 and not (still > 2.5 and pause < 6): return
	pause = 11.0; still = -6.0
	zeig()

## Auf Knopfdruck: Ziel nennen und den Faden zeigen
func frag() -> void:
	if int(Game.set_.thread) == 0 or not Game.flag("pro_done") or world.arena: return
	var g := Game.goal()
	if g.is_empty(): return
	world.goal.emit(g.t); Sfx.play("magic"); pause = 11.0
	zeig()

## Weg zum Ziel der Geschichte suchen und aufblitzen lassen
func zeig() -> void:
	if not Game.flag("pro_done") or world.arena or world.m.has("doors") and not world.m.has("home") or world.story.busy(): return
	if world.m.has("lost") and not Game.flag(world.m.lost.flag): return      # im Nebel muss man die Fäden selbst suchen
	var z = ziel()
	if z == null: return
	var way := world.route(world.player.position, z)
	if way.size() == 1 and not world._line_ok(world.player.position, z) and way[0].distance_to(world.player.position) > 60: return      # kein begehbarer Weg
	var roh := PackedVector2Array([world.player.position + Vector2(0, -4)]); var l := 0.0
	for p in way:
		var c := roh[-1]; var d := c.distance_to(p)
		if l + d > 190: roh.append(c.lerp(p, (190 - l) / d)); break
		roh.append(p + Vector2(0, -3)); l += d
	pts = glatt(roh); t = 0; len_ = 4.2; stark = 1.75

static func glatt(r: PackedVector2Array) -> PackedVector2Array:
	var o := PackedVector2Array()
	for i in r.size() - 1:
		var p0 := r[maxi(0, i - 1)]; var p3 := r[mini(r.size() - 1, i + 2)]; var n := maxi(2, int(r[i].distance_to(r[i + 1]) / 5))
		for k in n: o.append(r[i].cubic_interpolate(r[i + 1], p0, p3, float(k) / n))
	o.append(r[-1]); return o

## Ort auf dieser Karte, zu dem es als Nächstes geht, oder null
func ziel() -> Variant:
	var g := Game.goal()
	if g.is_empty() or g.get("map", "") == "": return null
	if g.map != world.id: return _ausgang(g.map)
	var p: PackedStringArray = str(g.get("do", "")).split(":")
	match p[0]:
		"talk", "talks":
			for k in p[1].split(","): for q in world.props: if q.type == "npc" and q.key == k and (p[0] == "talk" or not Game.flag(k)): return q.position + Vector2(0, 6)
		"clue", "clues":
			for k in p[1].split(","): for q in world.props: if q.type == "clue" and q.key == k: return q.position + Vector2(0, 6)
		"area", "tempel": var v := p[1].split(","); return Cine.at(float(v[0]), float(v[1]))
		"tuer": return _ausgang(p[1])
	return null

static func wege(k: String) -> Array:      # [Zielkarte, Art, Ort]
	var m: Dictionary = Game.maps[k]; var o := []
	for d in m.get("exits", {}): if m.exits[d][0] != k: o.append([m.exits[d][0], "exit", d])
	for d in m.get("doors", {}): o.append([m.doors[d][0], "door", d])
	for q in m.get("warp", {}): var p: PackedStringArray = q.split(","); o.append([m.warp[q][0], "feld", Vector2(int(p[0]), int(p[1]))])
	for q in m.get("inside", {}): var p: PackedStringArray = q.split(","); if Game.check(m.inside[q][1]): o.append([m.inside[q][0], "feld", Vector2(int(p[0]), int(p[1]) + 1)])
	for e in m.ent: if e[0] == "leiter": o.append([e[4].split(":")[0], "feld", Vector2(e[2], e[3] + 1)])
	for e in m.ent: if e[0] == "portal" and Game.check(e[4]): o.append([m.portals[e[1]][0], "feld", Vector2(e[2], e[3] + 1)])
	return o

func _ausgang(want: String) -> Variant:
	var from := {world.id: []}; var q := [world.id]
	while not q.is_empty() and not from.has(want):
		var c: String = q.pop_front()
		for l in wege(c): if not from.has(l[0]) and Game.maps.has(l[0]): from[l[0]] = [c, l]; q.append(l[0])
	if not from.has(want): return null
	var n := want
	while from[n][0] != world.id: n = from[n][0]
	var w: Array = from[n][1]
	if w[1] == "feld": return Cine.at(w[2].x, w[2].y)
	if w[1] == "door": return {"n": Vector2(160, 18), "s": Vector2(160, 170), "w": Vector2(8, 94), "e": Vector2(312, 94)}[w[2]]
	var best = null; var bd := 1e9; var sz := world.size
	for good in [":", ".,="]:
		for i in (sz.y if w[2] in ["w", "e"] else sz.x):
			var c := Vector2i(0 if w[2] == "w" else sz.x - 1, i) if w[2] in ["w", "e"] else Vector2i(i, 0 if w[2] == "n" else sz.y - 1)
			var p := Vector2(c) * 16 + Vector2(8, 11)
			if world.tile_at(c) in good and p.distance_to(world.player.position) < bd: bd = p.distance_to(world.player.position); best = p
		if best != null: return best
	return null

func _draw() -> void:
	if world.age < 0.3: draw_polyline_colors(PackedVector2Array([Vector2.ZERO, Vector2(9, 4), Vector2(20, 0)]), PackedColorArray([Color(1, 1, 1, 0.004), Color(1, 1, 1, 0.004), Color(1, 1, 1, 0.004)]), 2.0, true)
	if pts.size() < 3: return
	var n := pts.size(); var u := t / len_
	var kopf := minf(1, t / minf(1.1, len_ * 0.4)) * 1.15             # wächst von Kael weg
	var zart := minf(1, t * 5) * clampf((1 - u) * 3.2, 0, 1)
	var fl := 0.72 + 0.28 * sin(tot * 23) * sin(tot * 7.3)              # Flackern
	if t < 0.12: fl = 1.5                                                    # Aufblitzen
	var w := PackedVector2Array(); var c1 := PackedColorArray(); var c2 := PackedColorArray(); var c3 := PackedColorArray()
	for i in n:
		var s := float(i) / (n - 1)
		var d := (pts[mini(i + 1, n - 1)] - pts[maxi(i - 1, 0)]).normalized().orthogonal()
		w.append(pts[i] + d * (sin(i * 0.55 - tot * 3.1) * 1.7 + sin(i * 0.21 + tot * 1.7) * 1.3) * sin(minf(s * 6, 1) * PI / 2))
		var k := clampf((kopf - s) * 9, 0, 1) * zart * fl * (1 - s * 0.65 if a == null else 1.0) * stark
		var puls := pow(maxf(0, 1 - absf(fmod(tot * 0.75, 1.3) - s) * 7), 2)      # Licht läuft den Faden entlang
		k *= 0.5 + puls * 0.9
		c1.append(Color(0.9, 0.05, 0.12, minf(1, k) * 0.13)); c2.append(Color(0.85, 0.06, 0.14, minf(1, k) * 0.45)); c3.append(Color(1, 0.3 + puls * 0.45, 0.3 + puls * 0.4, minf(1, k * 1.15)))
	draw_polyline_colors(w, c1, 5.5, true); draw_polyline_colors(w, c2, 1.9, true); draw_polyline_colors(w, c3, 0.7, true)
