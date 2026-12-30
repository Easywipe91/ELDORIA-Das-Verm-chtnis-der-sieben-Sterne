class_name Dialog extends UiBase
## Dialogfenster mit Porträt und Schreibeffekt.
signal finished(actions: Array)
var npc := ""
var lines := []
var acts := []
var i := 0
var shown := 0.0
var open := false

func face_of(n: String) -> Rect2: var f: Array = Game.npcs[n].get("face", [4.5, 0, 23, 21.8]); return Rect2(f[0], f[1], f[2], f[3])

func start(n: String, l: Array, a: Array) -> void:
	npc = n; lines = l; acts = a; i = 0; shown = 0; open = true
	visible = true
	if l.is_empty(): _end()
	elif npc.begins_with("dog"): Sfx.play("wuff")

func _end() -> void: open = false; visible = false; finished.emit(acts)

func tick(dt: float) -> void:
	var full := Game.t(lines[i]).length()
	var b := int(shown)
	shown = minf(full, shown + dt * 48)
	var gap := 5 if npc != "" else 4      # eine Silbe alle paar Buchstaben, bei Leer- und Satzzeichen Pause
	if int(shown) / gap != b / gap and int(shown) < full and Game.t(lines[i])[int(shown)].to_lower() != Game.t(lines[i])[int(shown)].to_upper(): Sfx.voice(npc)
	if Controls.ok() or Controls.just("dodge"):
		if shown < full: shown = full
		else:
			i += 1; shown = 0
			if i >= lines.size(): _end(); return
			Sfx.play("blatt", 0.1)
	queue_redraw()

func _draw() -> void:
	if not open or i >= lines.size(): return
	var x := 16.0
	panel(Rect2(8, 124, 304, 50))
	if npc != "":
		var dog := npc.begins_with("dog")
		panel(Rect2(12, 128, 42, 42))
		var tx := Game.tex("sprites/" + ("dog" if dog else Game.npcs[npc].look))
		draw_texture_rect_region(tx, Rect2(16, 134, 32, 22) if dog else Rect2(14, 131, 38, 36), Rect2(0, 0, 16, 11) if dog else face_of(npc))
		x = 60
		text(Vector2(x, 136), Game.t("n_" + npc), GOLD)
	if Game.set_.bigtext:       # große Schrift: Kasten nach oben vergrößern
		panel(Rect2(8, 74, 304, 100))
		if npc != "": text(Vector2(18, 92), Game.t("n_" + npc), GOLD, 19)
		var yb := 112.0 if npc != "" else 98.0
		for l in wrapt(Game.t(lines[i]), 284, 19): text(Vector2(18, yb), l, INK, 19); yb += 17
		if shown >= Game.t(lines[i]).length(): glyph(Vector2(298 - width(Controls.glyph("interact")), 160), "interact")
		return
	var left := int(shown)
	var y := 147.0 if npc != "" else 141.0
	for l in wrapt(Game.t(lines[i]), 300 - x):
		text(Vector2(x, y), l.substr(0, left))
		left = maxi(0, left - l.length() - 1)
		y += 11
	if shown >= Game.t(lines[i]).length(): glyph(Vector2(298 - width(Controls.glyph("interact")), 160 + (int(Time.get_ticks_msec() / 300.0) % 2)), "interact")
