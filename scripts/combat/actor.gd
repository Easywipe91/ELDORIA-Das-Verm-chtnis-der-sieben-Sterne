class_name Actor extends Node2D
## Basis aller Kämpfer: Kollision, Rückstoß, Treffer-Aufleuchten, Schatten.
const SH := "shader_type canvas_item; uniform vec4 tint = vec4(1.0,1.0,1.0,0.0); void fragment(){ vec4 c=texture(TEXTURE,UV)*COLOR; COLOR=vec4(mix(c.rgb,tint.rgb,tint.a),c.a);} "
static var _shader: Shader
var world                        # World
var hw := 5.0                    # halbe Breite der Kollisionsbox
var bh := 7.0                    # Höhe der Kollisionsbox über den Füßen
var kind := 1                    # 0 Spieler, 1 Gegner, 2 fliegend, 3 Projektil
var knock := Vector2.ZERO
var face := Vector2.DOWN
var z := 0.0                     # Höhe über dem Boden
var spr: Sprite2D
var flash := 0.0
var tint := Color(1, 1, 1, 0)
var shadow := 6.0
var cast_: Sprite2D

var last_pos := Vector2.INF
var smooth := false              # neue Figuren: Bild 0 Stand, 1-8 Laufzyklus

func walk_frame(dist: float) -> int: return 1 + int(dist / 6.0) % 8 if smooth else int(dist / 9.0) % 4

func make_sprite(tex: String, hf: int, vf := 1) -> void:
	smooth = Game.is_figure(tex)
	if smooth: hf = Game.FIG; vf = 3
	if _shader == null: _shader = Shader.new(); _shader.code = SH
	spr = Sprite2D.new()
	spr.texture = Game.tex("sprites/" + tex)
	spr.hframes = hf
	spr.vframes = vf
	spr.centered = false
	spr.offset = Vector2(-spr.texture.get_width() / hf / 2, 1 - spr.texture.get_height() / vf)
	spr.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF   # sonst verzerrt sich die Figur beim Umdrehen
	spr.material = ShaderMaterial.new()
	spr.material.shader = _shader
	add_child(spr)

func _draw() -> void:
	if shadow <= 0: return
	var r := shadow * clampf(1.0 - z * 0.02, 0.5, 1.0)
	draw_set_transform(Vector2(0, -1), 0, Vector2(1, 0.42))
	draw_circle(Vector2.ZERO, r, Color(0.05, 0.03, 0.12, 0.42))

func base_tick(dt: float) -> void:
	if last_pos.distance_to(position) > 22: reset_physics_interpolation()   # Teleport: nicht dazwischen zeichnen
	last_pos = position
	flash = maxf(0, flash - dt)
	if knock.length() > 4:
		move(knock * dt)
		knock *= pow(0.0012, dt)
	else: knock = Vector2.ZERO
	if spr:
		spr.position.y = -z if Game.set_.smooth else -roundf(z)
		spr.material.set_shader_parameter("tint", Color(1, 1, 1, 0.85) if flash > 0 else tint)

## Achsengetrennte Bewegung, damit man an Wänden entlanggleitet.
func move(d: Vector2) -> bool:
	var hit := false
	var n := int(ceilf(maxf(absf(d.x), absf(d.y)) / 4.0))
	for i in n:
		var st := d / n
		if st.x != 0:
			if world.free_at(position + Vector2(st.x, 0), hw, bh, kind): position.x += st.x
			else: hit = true
		if st.y != 0:
			if world.free_at(position + Vector2(0, st.y), hw, bh, kind): position.y += st.y
			else: hit = true
	return hit

func _exit_tree() -> void:
	if is_instance_valid(cast_) and not cast_.is_queued_for_deletion(): cast_.queue_free()

func dir_row() -> int: return 1 if face.y < 0 else (0 if face.y > 0 else 2)
func hurt_rect() -> Rect2: return Rect2(position.x - hw, position.y - 14 - z, hw * 2, 14)
## Eine von acht Richtungen. Achsen sind exakt, Schrägen haben die Länge 1. Hält die alte Richtung etwas länger fest, damit das Bild an der Grenze nicht flackert.
static func acht(v: Vector2, keep := Vector2.ZERO) -> Vector2:
	if v == Vector2.ZERO: return keep if keep != Vector2.ZERO else Vector2.DOWN
	if keep != Vector2.ZERO and absf(keep.angle_to(v)) < PI / 8 + 0.12: return keep
	var i := posmod(roundi(v.angle() / (PI / 4)), 8)
	return [Vector2(1, 0), Vector2(1, 1).normalized(), Vector2(0, 1), Vector2(-1, 1).normalized(), Vector2(-1, 0), Vector2(-1, -1).normalized(), Vector2(0, -1), Vector2(1, -1).normalized()][i]
static func four(v: Vector2, keep := Vector2.ZERO) -> Vector2:
	if v == Vector2.ZERO: return keep if keep != Vector2.ZERO else Vector2.DOWN
	if keep != Vector2.ZERO and absf(absf(v.x) - absf(v.y)) < 0.25 and keep.dot(v) > 0.3: return keep
	return Vector2(signf(v.x), 0) if absf(v.x) > absf(v.y) else Vector2(0, signf(v.y))
