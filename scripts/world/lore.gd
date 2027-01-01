class_name Lore extends Node2D
## Grubenlore: fährt auf Schienen über den Abgrund. Die Weiche (Lage-Zustand) entscheidet wohin, Kisten auf dem Gleis muss Kael rechtzeitig zerschlagen.
var world
var gleise: Dictionary            # Zustand -> Punkte
var key := ""
var wagen: Prop
var kisten := {}                  # Punkt -> Sprite2D
var fahrt: PackedVector2Array = []
var hin := true
var linie := 0                    # Gleis, auf dem der Wagen steht
var s := 0.0
var standort := Vector2i(-1, -1)
var v := 0.0
var schlag := 0.0
const TEMPO := 118.0
func setup(w, e: Array) -> void:
	world = w; gleise = e[4]; key = e[5]; z_index = -2; w.add_child(self)
	linie = Lage.wert(key)
	for k in gleise:      # Kael kommt durch eine Tür auf der anderen Seite: Die Lore wartet dort, wo er sie stehen ließ
		var b := bahn(int(k)); var ende := b[b.size() - 1]
		if world.player.position.distance_to(ende) < minf(70, world.player.position.distance_to(b[0])): linie = int(k); standort = Vector2i((ende / 16).floor())
	for k in e[6]:
		if Game.flag("lore_%s_%d_%d" % [w.id, k[0], k[1]]): continue
		var b := Sprite2D.new(); b.texture = Game.tex("sprites/barrel"); b.centered = false; b.offset = Vector2(-b.texture.get_width() / 2.0, 2 - b.texture.get_height()); b.position = pkt(k); w.ents.add_child(b); kisten[Vector2i(k[0], k[1])] = b
func pkt(a) -> Vector2: return Vector2(a[0] * 16 + 8, a[1] * 16 + 12)
func bahn(k: int) -> PackedVector2Array:
	var r := PackedVector2Array(); for a in gleise[str(k)]: r.append(pkt(a))
	return r
func _draw() -> void:
	for k in gleise:
		var an: bool = int(k) == Lage.wert(key); var b := bahn(int(k))
		for i in b.size() - 1:
			var d := (b[i + 1] - b[i]).normalized(); var n := d.orthogonal(); var l := b[i].distance_to(b[i + 1])
			for q in range(0, int(l), 7): draw_line(b[i] + d * q - n * 7.5, b[i] + d * q + n * 7.5, Color("2c1c14"), 3.4); draw_line(b[i] + d * q - n * 7, b[i] + d * q + n * 7, Color("b47c48") if an else Color("6c5040"), 2.4)
		for i in b.size() - 1:
			var d := (b[i + 1] - b[i]).normalized(); var n := d.orthogonal() * 4.5
			for g in [-1, 1]: draw_line(b[i] + n * g - d * 4, b[i + 1] + n * g + d * 4, Color("1c1c28"), 3.0); draw_line(b[i] + n * g - d * 4, b[i + 1] + n * g + d * 4, Color("f0f4ff") if an else Color("7c8294"), 1.6)
## Einsteigen: am Anfang entscheidet die Weiche, drüben geht es auf demselben Gleis zurück
func los(p: Prop) -> void:
	if not fahrt.is_empty(): return
	wagen = p
	if p.position.distance_to(bahn(0)[0]) < 20: linie = Lage.wert(key); hin = true
	else: hin = false
	fahrt = bahn(linie); if not hin: fahrt.reverse()
	s = 0; v = 20; schlag = 0; world.solids.erase(p.tile)
	world.player.vel = Vector2.ZERO; world.player.set_state(Player.S.FAHREN); Sfx.play("door"); world.fx("poof", p.position)
func laenge() -> float:
	var l := 0.0; for i in fahrt.size() - 1: l += fahrt[i].distance_to(fahrt[i + 1])
	return l
func ort(q: float) -> Vector2:
	for i in fahrt.size() - 1:
		var l := fahrt[i].distance_to(fahrt[i + 1])
		if q <= l: return fahrt[i].lerp(fahrt[i + 1], q / l)
		q -= l
	return fahrt[fahrt.size() - 1]
func tick(dt: float) -> void:
	if fahrt.is_empty(): return
	var p: Player = world.player
	schlag = maxf(0, schlag - dt)
	if Controls.just("attack") and schlag <= 0: schlag = 0.5; Sfx.play("swing")
	v = move_toward(v, TEMPO, 190 * dt); s += v * dt
	var q := ort(s); var d := ort(s + 2) - q; if d != Vector2.ZERO: p.face = Actor.four(d)
	wagen.position = q + Vector2(0, 2); p.position = q + Vector2(0, 1)
	if fmod(s, 14) < v * dt: Sfx.play("ok", 0.2); world.fx("spark", q)
	for k in kisten.keys():
		var b: Sprite2D = kisten[k]; var a := b.position.distance_to(q)
		if a < 38 and schlag > 0.12 and (b.position - q).dot(d) > 0:
			Game.set_flag("lore_%s_%d_%d" % [world.id, k.x, k.y]); world.fx("poof", b.position); Sfx.play("bruch"); world.shake(3); b.queue_free(); kisten.erase(k)
		elif a < 13 and (b.position - q).dot(d) > 0:      # verpasst: zurück zum Anfang
			Sfx.play("hurt"); world.shake(6); p.flash = 0.2; Game.s.hp = maxi(1, Game.s.hp - 1); var r := laenge() - s; fahrt.reverse(); hin = not hin; s = r; v = 10; return
	if s >= laenge(): _halt((fahrt[fahrt.size() - 1] - fahrt[fahrt.size() - 2]).normalized())
func _halt(d: Vector2) -> void:
	var p: Player = world.player
	var e := fahrt[fahrt.size() - 1]
	wagen.position = e + Vector2(0, 2); wagen.tile = Vector2i((e / 16).floor()); world.solids[wagen.tile] = wagen; fahrt = []
	var z: Vector2 = e + d.normalized() * 18 if d != Vector2.ZERO else e
	p.position = z if world.free_at(z, 5, 7, 0) and world.tile_at(Vector2i(((z - Vector2(0, 3)) / 16).floor())) == "." else world.near_free(e)
	p.safe = p.position; p.z = 0; p.set_state(Player.S.MOVE); Sfx.play("door"); world.shake(2); queue_redraw()
