class_name UiBase extends Node2D
## Zeichenhilfen für alle Oberflächen.
const INK := Color("f4ecd8")
const DIM := Color("9a90ac")
const GOLD := Color("f8d060")
const RAR := [Color("d8d4e4"), Color("7cc4ff"), Color("ffc850")]
static var font: FontFile      # eigene Schrift, Größe 10
static var big: FontFile       # Titel, Raster 19

func _init() -> void:
	if font == null:
		font = load("res://assets/fonts/eldoria.fnt")
		big = load("res://assets/fonts/Jersey10-Regular.ttf")
		big.antialiasing = TextServer.FONT_ANTIALIASING_NONE
		big.hinting = TextServer.HINTING_NONE
		big.subpixel_positioning = TextServer.SUBPIXEL_POSITIONING_DISABLED

func text(p: Vector2, s: String, c := INK, sz := 10, al := HORIZONTAL_ALIGNMENT_LEFT, w := -1.0) -> void:
	var f := font if sz <= 10 else big
	draw_string(f, (p + Vector2(1, 1)).round(), s, al, w, sz, Color(0.05, 0.03, 0.1, 0.8 * c.a))
	draw_string(f, p.round(), s, al, w, sz, c)

func full() -> Rect2: return Rect2(-position, Game.view)
func center(y: float, s: String, c := INK, sz := 10) -> void: text(Vector2(0, y), s, c, sz, HORIZONTAL_ALIGNMENT_CENTER, 320)
func width(s: String, sz := 10) -> float: return (font if sz <= 10 else big).get_string_size(s, HORIZONTAL_ALIGNMENT_LEFT, -1, sz).x

func wrapt(s: String, w: float, sz := 10) -> PackedStringArray:
	var out := PackedStringArray()
	var l := ""
	for x in s.split(" "):
		if l != "" and width(l + " " + x, sz) > w: out.append(l); l = x
		else: l = x if l == "" else l + " " + x
	out.append(l)
	return out

func panel(r: Rect2, a := 0.94) -> void:
	r = Rect2(r.position.round(), r.size.round())
	draw_rect(r, Color(0.05, 0.03, 0.1, a))
	draw_rect(r.grow(-1), Color("6a5030"))
	draw_rect(Rect2(r.position + Vector2(1, 1), Vector2(r.size.x - 2, 1)), Color("e0b860"))
	draw_rect(r.grow(-2), Color("2a2140", 1.0))
	draw_rect(r.grow(-3), Color("1c1732"))
	for c in [r.position, Vector2(r.end.x - 3, r.position.y), Vector2(r.position.x, r.end.y - 3), r.end - Vector2(3, 3)]: draw_rect(Rect2(c, Vector2(3, 3)), GOLD)

func icon(p: Vector2, id: String, sc := 1.0, c := Color.WHITE) -> void:
	draw_texture_rect_region(Game.tex("sprites/icons"), Rect2(p.round(), Vector2(16, 16) * sc), Rect2(int(Game.icons[id]) * 16, 0, 16, 16), c)

## Tastensymbol, passend zum zuletzt benutzten Gerät. Rückgabe: Breite.
func glyph(p: Vector2, act: String, force := -1) -> float:
	return glyph_text(p, Controls.glyph(act, force))

func glyph_text(p: Vector2, s: String) -> float:
	p = p.round()
	if s.begins_with("{"):
		draw_circle(p + Vector2(5, 5), 5.5, Color("0c0a18")); draw_circle(p + Vector2(5, 5), 4.5, Color("4a4668"))
		var c := p + Vector2(5, 5)
		match s[1]:
			"x": draw_line(c - Vector2(2, 2), c + Vector2(2, 2), Color("90b8ff")); draw_line(c + Vector2(-2, 2), c + Vector2(2, -2), Color("90b8ff"))
			"o": draw_arc(c, 2.5, 0, TAU, 12, Color("ff8080"))
			"s": draw_rect(Rect2(c - Vector2(2, 2), Vector2(4, 4)), Color("ff9ce0"), false)
			"t": draw_polyline([c + Vector2(0, -3), c + Vector2(3, 2), c + Vector2(-3, 2), c + Vector2(0, -3)], Color("70e8b0"))
		return 11
	var w := maxf(11, width(s) + 6)
	draw_rect(Rect2(p, Vector2(w, 13)), Color("0c0a18")); draw_rect(Rect2(p + Vector2(1, 1), Vector2(w - 2, 9)), Color("e4e0f0")); draw_rect(Rect2(p + Vector2(1, 10), Vector2(w - 2, 2)), Color("8880a8"))
	draw_string(font, p + Vector2(ceilf((w - width(s)) / 2), 9), s, HORIZONTAL_ALIGNMENT_LEFT, -1, 10, Color("201830"))
	return w + 1

func hint(x: float, y: float, list: Array) -> void:
	for h in list: x += glyph(Vector2(x, y), h[0]) + 2; text(Vector2(x, y + 9), Game.t(h[1]), DIM); x += width(Game.t(h[1])) + 7
