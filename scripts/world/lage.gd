class_name Lage extends RefCounted
## Räume, die sich verändern: Ein Tempel hat einen Zustand (Wasserstand, Uhrzeit, Windrichtung, Welt der Lebenden oder Toten …).
## Er steht in Game.s.dz[Schlüssel]. data/lagen.json hält je Raum die Kacheln für andere Zustände als 0, das Bild heißt <raum>__<zustand>.

static func key(w: World) -> String: return w.m.get("dz", "")
static func wert(k: String) -> int: return int(Game.s.get("dz", {}).get(k, 0))
static func jetzt(w: World) -> int:
	if key(w) == "t" and Game.flag("boss_dorngar"): return 2      # Dorngar ist besiegt: Alle Wurzeln tragen zugleich
	return int(Game.flag(w.m.wandel)) if w.m.has("wandel") else wert(key(w)) if key(w) != "" else 0
static func raum(id: String, z: int) -> String: return "%s__%d" % [id, z] if Game.lagen.get(id, {}).has(str(z)) else id
static func bild(w: World) -> String: return raum(w.id, jetzt(w))
static func kacheln(w: World) -> Array: return Game.lagen.get(w.id, {}).get(str(jetzt(w)), w.m.tiles)

## Zustand umschalten: Boden und Wasser wechseln im Raum weich, alles andere richtet sich danach
static func stelle(w: World, k: String, z: int) -> void:
	if not Game.s.has("dz"): Game.s["dz"] = {}
	Game.s.dz[k] = z; Game.flag_n += 1
	if k == "v":      # andere Welt: ganzer Raum neu, Kael bleibt stehen, wo er steht
		w.player.vel = Vector2.ZERO; w.leave.emit(w.id, w.player.position, w.player.face); return
	if key(w) == k:
		var alt: Sprite2D = w.boden; var neu := Game.tex("maps/" + bild(w))
		if alt.texture != neu:
			var q := alt.duplicate(); q.z_index = alt.z_index; w.add_child(q); w.move_child(q, alt.get_index() + 1)
			alt.texture = neu; w.weg_blenden(q, 0.9)
			if w.water: w.weg_blenden(w.water, 0.9); w.water = null
			w.wasser_setzen(0.9)
		w.tiles = kacheln(w); w.shake(5)
		for t in w.ice.keys(): if w.tile_at(t) != "~": w.ice[t][1].queue_free(); w.ice.erase(t)
		for e in w.foes(): if not w.free_at(e.position, 5, 7, e.kind): e.position = w.near_free(e.position)
		if not w.free_at(w.player.position, 5, 7, 0) or w.tile_at(Vector2i(((w.player.position - Vector2(0, 3)) / 16).floor())) in ["g", "l", "~"]: w.player.position = w.near_free(w.player.position)
		w.player.safe = w.player.position
	tauchen(w); w.update_gates(); hebel(w)
	if w.lore: w.lore.queue_redraw()

## Was unter Wasser liegt, ist weder zu sehen noch zu greifen
static func tauchen(w: World) -> void:
	if key(w) == "": return
	for p in w.props:
		if not p.type in ["chest", "sign", "plate", "clue", "hebel", "brazier", "button"] or p.hidden_: continue
		var u: bool = w.tile_at(p.tile) in ["~", "g"] and p.type != "crystal"
		if u and p.visible: p.visible = false; p.set_meta("nass", 1); w.solids.erase(p.tile)
		elif not u and p.has_meta("nass"): p.remove_meta("nass"); p.visible = true; if p.solid: w.solids[p.tile] = p

static func hebel(w: World) -> void:
	for p in w.props: if p.type == "hebel": p.spr.frame = wert(p.args[1]) % p.spr.hframes if int(p.args[4] if p.args.size() > 4 else 0) == 0 else int(wert(p.args[1]) != 0)

## Hebel, Blüte, Wetterfahne …: args = [Bild, Schlüssel, [[Zustand, Bedingung], …], Text wenn nichts geht]
static func ziehe(w: World, p: Prop) -> void:
	if w.age < float(p.get_meta("t", -1.0)): return
	var st: Array = p.args[2]; var i := 0
	for j in st.size(): if int(st[j][0]) == wert(p.args[1]): i = j
	for n in range(1, st.size()):
		var q: Array = st[(i + n) % st.size()]
		if q[1] == "" or Game.check(q[1]):
			p.set_meta("t", w.age + 0.9)
			Sfx.play("push"); Sfx.play({"w": "splash", "c": "charge", "s": "door", "v": "magic", "t": "grass"}.get(p.args[1], "door"), 0); w.fx("ring", p.position + Vector2(0, -8))
			stelle(w, p.args[1], int(q[0])); return
	Sfx.play("no"); w.talk.emit("", [p.args[3]], [])
