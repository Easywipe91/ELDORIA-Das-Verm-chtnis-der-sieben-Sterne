class_name Fishing extends UiBase
## Angeln: auf den Biss warten, dann die Taste halten und loslassen, um den Fisch im grünen Feld zu halten.
signal finished(success: bool)
var open := false
var st := "wait"
var t := 0.0
var bite := 1.5
var fish := 0.5
var goal := 0.5
var bar := 0.5
var vel := 0.0
var prog := 0.3

func start() -> void: open = true; visible = true; st = "wait"; t = 0; bite = randf_range(1.0, 2.8) * (0.5 if Game.count("gold_rod") > 0 else 1.0) * (0.6 if Game.raining else 1.0); prog = 0.35; bar = 0.5; fish = 0.5; vel = 0; Sfx.play("splash")
func _end(ok_: bool) -> void: open = false; visible = false; finished.emit(ok_)

func tick(dt: float) -> void:
	t += dt
	queue_redraw()
	if Controls.back(): _end(false); return
	match st:
		"wait":
			if Controls.just("interact"): _end(false); Sfx.play("no"); return      # zu früh
			if t > bite: st = "bite"; t = 0; Sfx.play("charge", 0); Controls.rumble(0.5, 0.2, 0.2)
		"bite":
			if Controls.just("interact"): st = "reel"; t = 0
			elif t > 0.9: Sfx.play("no"); _end(false)
		"reel":
			vel += (1.9 if Controls.held("interact") else -1.6) * dt
			bar += vel * dt
			if bar < 0 or bar > 1: bar = clampf(bar, 0, 1); vel = 0
			if fmod(t, 0.8) < dt: goal = randf_range(0.1, 0.9)
			fish = move_toward(fish, goal, dt * 0.42)
			prog += (0.3 if absf(bar - fish) < 0.17 else -0.2) * dt
			if prog >= 1: Sfx.jingle("j_item"); _end(true)
			elif prog <= 0: Sfx.play("no"); _end(false)

func _draw() -> void:
	if not open: return
	panel(Rect2(96, 34, 128, 26)); center(50, Game.t("fish_" + st), GOLD if st != "wait" else INK)
	if st == "bite": text(Vector2(156, 84), "!", Color("ff7060"), 38)
	if st != "reel": return
	panel(Rect2(228, 40, 34, 108))
	draw_rect(Rect2(234, 46, 12, 96), Color("20406c"))
	draw_rect(Rect2(234, 46 + (1 - bar) * 96 - 16, 12, 32).intersection(Rect2(234, 46, 12, 96)), Color("58c868"))
	icon(Vector2(233, 46 + (1 - fish) * 96 - 7), "fish", 0.85)
	draw_rect(Rect2(251, 46, 5, 96), Color("0c0a18")); draw_rect(Rect2(251, 142 - 96 * prog, 5, 96 * prog), GOLD)
	glyph(Vector2(240, 151), "interact")
