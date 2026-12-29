class_name LightFx extends Node2D
## Muster: Sonnenstrahlen, Mondlicht und Nachbearbeitung (Farbe, Glühen, Wolken, Vignette).
const POST := """shader_type canvas_item;
uniform sampler2D scr : hint_screen_texture, filter_linear, repeat_disable;
uniform vec2 cam; uniform vec2 view = vec2(320.0,180.0); uniform float t; uniform float cloud; uniform float night; uniform float cave; uniform float heat;
// Zufallswerte aus einem festen Bild: Rechenformeln liefern je Grafikkarte leicht andere Werte und damit harte Kanten
uniform sampler2D zufall : filter_nearest, repeat_enable;
float h(vec2 p){ return texelFetch(zufall, ivec2(p) & ivec2(63), 0).r; }
float n(vec2 p){ vec2 i=floor(p), f=fract(p); f=f*f*(3.0-2.0*f); return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y); }
void fragment(){
	vec2 uv=SCREEN_UV; uv.x+=sin(uv.y*60.0+t*5.0)*heat; vec3 c=texture(scr,uv).rgb; vec3 b=vec3(0.0); float w=0.0;
	for(int i=0;i<20;i++){ float a=float(i)*2.399; float r=1.5+float(i)*0.55; vec3 s=texture(scr,uv+vec2(cos(a),sin(a))*r/view).rgb;
		float k=1.0-float(i)/24.0; b+=s*smoothstep(0.62,1.0,max(s.r,max(s.g,s.b)))*k; w+=k; }
	c+=b/w*mix(0.14,0.3,max(night,cave));
	vec2 wp=floor(uv*view)+cam;
	float cl=n(wp/85.0+vec2(t*0.05,t*0.02))*0.65+n(wp/38.0+vec2(t*0.08,0.0))*0.35;
	c*=mix(1.0,mix(0.76,1.05,smoothstep(0.36,0.58,cl)),cloud);
	float l=dot(c,vec3(0.3,0.59,0.11));
	c=mix(vec3(l),c,1.03);
	c=mix(c*vec3(0.92,0.96,1.08),c*vec3(1.05,1.01,0.94),smoothstep(0.15,0.7,l));
	c=mix(c,c*c*(3.0-2.0*c),0.2);
	vec2 v=uv-0.5; c*=1.0-dot(v,v)*mix(0.35,0.95,max(night*0.7,cave));
	COLOR=vec4(c,1.0);
}"""
var world
var post: ColorRect
var rays: Node2D
var t := 0.0

func _init() -> void:
	z_index = 15
	rays = Node2D.new()
	rays.material = CanvasItemMaterial.new()
	rays.material.blend_mode = CanvasItemMaterial.BLEND_MODE_ADD
	rays.draw.connect(_rays)
	add_child(rays)
	var l := CanvasLayer.new()
	l.layer = 1
	add_child(l)
	post = ColorRect.new()
	post.size = Vector2(320, 180)
	var sh := Shader.new()
	sh.code = POST
	var sm := ShaderMaterial.new()
	sm.shader = sh
	post.material = sm
	var im := Image.create(64, 64, false, Image.FORMAT_L8)
	var rn := RandomNumberGenerator.new(); rn.seed = 7
	for y in 64: for x in 64: im.set_pixel(x, y, Color.from_hsv(0, 0, rn.randf()))
	sm.set_shader_parameter("zufall", ImageTexture.create_from_image(im))
	l.add_child(post)

func tick(dt: float) -> void:
	t += dt
	var m: ShaderMaterial = post.material
	var cave := 1.0 if world.indoor else 0.0
	post.size = Game.view
	m.set_shader_parameter("view", Game.view)
	m.set_shader_parameter("cam", Game.px(world.cam))
	m.set_shader_parameter("t", t)
	m.set_shader_parameter("night", world.dark)
	m.set_shader_parameter("cave", cave)
	m.set_shader_parameter("heat", 0.0011 if world.m.get("heat", false) and Game.set_.flash else 0.0)
	m.set_shader_parameter("cloud", (1.0 - cave) * (1.0 - world.dark))
	rays.queue_redraw()

func beam(x: float, y0: float, w0: float, x1: float, y1: float, w1: float, c: Color, a: float) -> void:
	for i in 3: # weicher Rand durch drei Lagen
		var k := 1.0 - i * 0.28
		var top := Color(c, a * 0.4)
		var bot := Color(c, 0)
		rays.draw_polygon([Vector2(x - w0 * k, y0), Vector2(x + w0 * k, y0), Vector2(x1 + w1 * k, y1), Vector2(x1 - w1 * k, y1)], [top, top, bot, bot])

func _rays() -> void:
	if world.indoor:
		beam(150, 0, 16, 160, 128, 46, Color(world.m.get("beam", "8cb8ff")), 0.17 + 0.02 * sin(t))
		return
	var d: float = 1.0 - world.dark
	if d < 0.1: return
	var s := 0.55 if world.theme == "forest" else 0.3
	for i in 5 + int(Game.view.x - 320) / 90:
		var x: float = fposmod(i * 97.0 - world.cam.x * 0.8, Game.view.x + 160) - 60 + world.cam.x
		beam(x, world.cam.y - 10, 5 + i % 3 * 5, x + 95, world.cam.y + 175, 16 + i % 2 * 12, Color(1, 0.93, 0.68), s * d * (0.3 + 0.12 * sin(t * 0.5 + i * 2)))
