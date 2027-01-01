class_name Weather extends Node2D
## Regen, Gewitter, Nebel, Schnee- und Sandsturm, dazu Blätter, Glühwürmchen und Staub.
## Einfluss: Fische beißen bei Regen schneller, Gegner sehen bei Nebel und Sturm schlechter.
var kind := ""
var amt := {"rain": 0.0, "storm": 0.0, "fog": 0.0, "sand": 0.0, "blizzard": 0.0}
var bolt := 5.0
var flash := 0.0
var world
var rain := 0.0
var t := 0.0
var pts := []

func _init() -> void:
	z_index = 20
	var mt := CanvasItemMaterial.new(); mt.light_mode = CanvasItemMaterial.LIGHT_MODE_UNSHADED; material = mt      # Nebel liegt vor Kael: Von Lampen angestrahlt würde er alles weiß überdecken
	for i in 110: pts.append(Vector3(randf() * 720, randf() * 360, randf()))

func tick(dt: float) -> void:
	t += dt
	kind = "" if world.indoor else world.m.get("weather", Game.weather(world.theme)) if Game.force_weather == "-" else Game.force_weather
	for k in amt: amt[k] = move_toward(amt[k], 1.0 if k == kind else 0.0, dt * (0.3 if t > 0.5 else 99))
	rain = maxf(amt.rain, amt.storm)
	Game.raining = kind in ["rain", "storm"]
	world.dim = 0.65 if kind in ["fog", "sand", "blizzard"] else 1.0
	flash = maxf(0, flash - dt * 3)
	if kind == "storm":
		bolt -= dt
		if bolt <= 0: bolt = randf_range(6, 13); flash = 1.0; Sfx.play("donner", 0.15)
	var hl := Color.WHITE.lerp(Color(0.4, 0.46, 0.8), world.dark); modulate = Color(hl.r, hl.g, hl.b) * (World.RESERVE if World.fancy else 1.0); modulate.a = 1.0      # dunkelt mit der Nacht ab, wird aber nicht angestrahlt
	queue_redraw()

func _draw() -> void:
	var c: Vector2 = world.cam
	var vw := Game.view.x + 10
	var vh := Game.view.y + 10
	var n := int(46 * Game.view.x / 320.0)
	if rain > 0:
		for p in pts.slice(0, n):
			var x := fposmod(p.x - t * 60 - c.x * 0.9, vw)
			var y := fposmod(p.y + t * (230 + p.z * 60) - c.y * 0.9, vh)
			draw_line(Vector2(x, y), Vector2(x - 2, y + 7), Color(0.75, 0.85, 1, 0.6 * rain), 1)
	if amt.storm > 0: draw_rect(Rect2(Vector2.ZERO, Game.view), Color(0.05, 0.06, 0.2, 0.1 * amt.storm))
	if flash > 0 and Game.set_.flash: draw_rect(Rect2(Vector2.ZERO, Game.view), Color(0.85, 0.9, 1, 0.35 * flash))
	if amt.fog > 0 and not World.fancy:      # mit Lichteffekten macht light_fx die Schwaden. Ziehende Nebelbänke; die Mitte bleibt klarer
		for i in 14:
			var q := Vector2(fposmod(pts[i].x * 1.3 + t * (5 + i % 4 * 3) - c.x * 0.6, vw + 160) - 80, fposmod(pts[i].y - c.y * 0.6, vh + 80) - 40)
			for w in 3: draw_set_transform(q, 0, Vector2(1, 0.45)); draw_circle(Vector2.ZERO, 90 - w * 24, Color(0.82, 0.87, 0.95, 0.1 * amt.fog))
		draw_set_transform(Vector2.ZERO)
	if amt.sand > 0:
		draw_rect(Rect2(Vector2.ZERO, Game.view), Color(0.85, 0.62, 0.3, 0.2 * amt.sand))
		for i in pts.size():
			var p: Vector3 = pts[i]
			var q := Vector2(fposmod(p.x + t * (210 + p.z * 140) - c.x, vw), fposmod(p.y + sin(t * 2 + i) * 8 - c.y, vh))
			draw_line(q, q - Vector2(9 + p.z * 8, 1), Color(1, 0.88, 0.62, 0.4 * amt.sand), 1)
	if amt.blizzard > 0:
		draw_rect(Rect2(Vector2.ZERO, Game.view), Color(0.85, 0.92, 1, 0.14 * amt.blizzard))
		for i in pts.size():
			var p: Vector3 = pts[i]
			var q := Vector2(fposmod(p.x - t * (150 + p.z * 90) - c.x, vw), fposmod(p.y + t * (60 + p.z * 40) - c.y, vh))
			draw_line(q, q + Vector2(5, -2), Color(1, 1, 1, 0.6 * amt.blizzard), 1)
	if world.theme == "snow":
		for i in n:
			var p: Vector3 = pts[i]
			var q := Vector2(fposmod(p.x + sin(t + i) * 9 - t * (14 + p.z * 22) - c.x, vw), fposmod(p.y + t * (26 + p.z * 34) - c.y, vh))
			draw_rect(Rect2(q.round(), Vector2.ONE * (1 + int(p.z > 0.6))), Color(1, 1, 1, 0.55 + p.z * 0.4))
		return
	# Asche, Sand, Wolkenfetzen und sichtbarer Wind
	if world.theme in ["ash", "desert"] and not world.indoor:
		var col := Color(1, 0.6, 0.3, 0.8) if world.theme == "ash" else Color(0.95, 0.85, 0.6, 0.55)
		for i in n:
			var p: Vector3 = pts[i]
			var q := Vector2(fposmod(p.x + t * (10 if world.theme == "ash" else 70 + p.z * 60) + sin(t + i) * 6 - c.x, vw), fposmod(p.y - t * (14 + p.z * 16 if world.theme == "ash" else -6.0) - c.y, vh))
			draw_rect(Rect2(q.round(), Vector2(1 if world.theme == "ash" else 3, 1)), col if i % 3 else Color(0.35, 0.3, 0.35, 0.6))
		return
	for z in world.m.get("wind", []) + world.m.get("winde", {}).get(str(Lage.jetzt(world)), []) + ([[0, 0, world.size.x, world.size.y, world.gale.x, world.gale.y]] if world.gale != Vector2.ZERO else []):
		var d := Vector2(z[4], z[5])
		for i in int(z[2] * z[3] / 5.0) + 3:
			var p: Vector3 = pts[i % pts.size()]
			var o := Vector2(fposmod(p.x * 3.7 + d.x * t * 2.2, z[2] * 16), fposmod(p.y * 5.3 + d.y * t * 2.2, z[3] * 16)) + Vector2(z[0], z[1]) * 16 - c.round()
			draw_line(o, o + d.normalized() * (7 + p.z * 6), Color(1, 1, 1, 0.4), 1)
	for i in n / 3:
		var p: Vector3 = pts[i]
		var q := Vector2(fposmod(p.x + sin(t * 0.7 + i) * 14 + t * (4 if world.theme != "forest" else 11) - c.x, vw), fposmod(p.y + cos(t * 0.5 + i * 2) * 9 + (t * 9 if world.theme == "forest" and not Game.is_night() else 0.0) - c.y, vh))
		if world.indoor: draw_rect(Rect2(q.round(), Vector2.ONE), Color(0.8, 0.9, 1, 0.3 + 0.2 * sin(t + i)))
		elif Game.is_night() or world.theme in ["mystic", "void"]:
			var a := maxf(0, sin(t * 1.6 + i * 1.7))
			draw_circle(q.round(), 3, Color(0.8, 1, 0.4, a * 0.18) if world.theme != "void" else Color(1, 0.3, 0.6, a * 0.2)); draw_rect(Rect2(q.round(), Vector2.ONE), Color(2, 2, 1, a))
		elif world.theme == "forest" and i % 2 == 0: draw_rect(Rect2(q.round(), Vector2(2, 1 + int(sin(t * 5 + i) > 0))), Color(0.7, 0.8, 0.35, 0.9))
