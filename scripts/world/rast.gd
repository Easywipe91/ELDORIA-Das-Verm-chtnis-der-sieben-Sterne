class_name Rast
## Rast bei Leuten oder zu Hause: baut die Befehle für eine kurze gespielte Szene (Cine).
## Tags gibt es eine Suppe am Tisch, nachts ein Bett bis zum Morgen.
const ORT := {      # Wirt -> [Haus, Tisch, Herd, Bett oder leer]
	"hilda": ["h_wint_3", [10, 5], [6, 3], [3, 5]], "greta": ["h_hain_1", [15, 6], [16, 3], []], "samira": ["h_oase_19", [10, 5], [6, 3], [3, 5]],
	"mira_z": ["haus0", [9, 5], [12, 3], [3, 5]], "": ["haus0", [9, 5], [12, 3], [3, 5]]}

static func befehle(wirt: String, nacht: bool) -> Array:
	var o: Array = ORT[wirt]; var tx: float = o[1][0]; var ty: float = o[1][1]; var c := []
	if wirt == "" or nacht and not o[3].is_empty():
		var bx: float = o[3][0]; var by: float = o[3][1]
		c = [["bed", "kael", bx, by], ["cam", bx + 3, by, 900], ["wait", 0.7], ["heilen"], ["wait", 0.5], ["fade", 1, 0.9], ["faded"], ["clock", 8.0], ["wait", 0.5], ["fade", 0, 1.1], ["faded"],
			["emote", "kael", "!"], ["unbed", "kael", bx + 1.7, by - 0.1], ["face", "kael", "s"], ["wait", 0.4]]
		if wirt != "": c += [["add", wirt, Game.npcs[wirt].look, bx + 4.5, by + 1, "w"], ["face", "kael", wirt], ["say", wirt, "rast_morgen"]]
	else:
		c = [["add", wirt, Game.npcs[wirt].look, o[2][0] + 0.5, o[2][1] + 1.2, "n"], ["cam", tx, ty, 900], ["walk", "kael", tx, ty - 1], ["face", "kael", "s"], ["wait", 0.3],
			["emote", wirt, "♥"], ["walk", wirt, tx + 2, ty], ["face", wirt, "w"], ["suppe", tx, ty], ["sfx", "pickup"], ["wait", 0.5], ["essen", "kael", true], ["heilen"], ["essen", "kael", false], ["emote", "kael", "♥"], ["wait", 0.3], ["say", wirt, "rast_" + wirt]]
	return c + [["fade", 1, 0.6], ["faded"], ["act", "heim"]]

## Dampfender Teller auf dem Tisch
class Suppe extends Node2D:
	var t := 0.0
	var voll := 1.0
	func _process(dt: float) -> void: t += dt; queue_redraw()
	func _draw() -> void:
		draw_set_transform(Vector2.ZERO, 0, Vector2(1, 0.5))
		draw_circle(Vector2(0, 2), 6.0, Color("2c1c18")); draw_circle(Vector2(0, 1), 5.2, Color("e8dcc8")); draw_circle(Vector2(0, 0), 4.2, Color("b8a48c")); draw_circle(Vector2.ZERO, 3.9 * (0.45 + 0.55 * voll), Color("e08830")); draw_circle(Vector2(-1, -0.8), 1.2 * voll, Color("ffd070"))
		draw_set_transform(Vector2.ZERO)
		for i in 3:
			var p := PackedVector2Array(); var u := fmod(t * 0.55 + i / 3.0, 1.0)
			for k in 6: p.append(Vector2((i - 1) * 2.4 + sin(t * 2.4 + k * 0.9 + i * 2) * 1.1, -3 - u * 9 - k * 1.5))
			draw_polyline(p, Color(1, 1, 1, sin(u * PI) * 0.5), 1.0)
