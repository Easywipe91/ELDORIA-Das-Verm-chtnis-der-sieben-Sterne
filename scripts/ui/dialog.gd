class_name Dialog extends UiBase
## Dialogfenster mit Porträt und Schreibeffekt.
signal finished(actions: Array)
var npc := ""
var lines := []
var acts := []
var i := 0
var shown := 0.0
var open := false

func start(n: String, l: Array, a: Array) -> void:
	npc = n; lines = l; acts = a; i = 0; shown = 0; open = true
	visible = true
	if l.is_empty(): _end()

func _end() -> void: open = false; visible = false; finished.emit(acts)

func tick(dt: float) -> void:
	var full := Game.t(lines[i]).length()
	var b := int(shown)
	shown = minf(full, shown + dt * 48)
	if int(shown) / 3 != b / 3 and npc != "": Sfx.play("step", 0.3)
	if Controls.ok() or Controls.just("dodge"):
		if shown < full: shown = full
		else:
			i += 1; shown = 0
			if i >= lines.size(): _end(); return
	queue_redraw()

func _draw() -> void:
	if not open or i >= lines.size(): return
	var x := 16.0
	panel(Rect2(8, 124, 304, 50))
	if npc != "":
		var dog := npc.begins_with("dog")
		panel(Rect2(12, 128, 42, 42))
		var tx := Game.tex("sprites/" + ("dog" if dog else Game.npcs[npc].look))
		draw_texture_rect_region(tx, Rect2(16, 134, 32, 22) if dog else Rect2(17, 131, 32, 36), Rect2(0, 0, 16, 11) if dog else Rect2(0, 1, 16, 18))
		x = 60
		text(Vector2(x, 136), Game.t("n_" + npc), GOLD)
	var left := int(shown)
	var y := 147.0 if npc != "" else 141.0
	for l in wrapt(Game.t(lines[i]), 300 - x):
		text(Vector2(x, y), l.substr(0, left))
		left = maxi(0, left - l.length() - 1)
		y += 11
	if shown >= Game.t(lines[i]).length(): glyph(Vector2(298 - width(Controls.glyph("interact")), 160 + (int(Time.get_ticks_msec() / 300.0) % 2)), "interact")
