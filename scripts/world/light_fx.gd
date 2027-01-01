class_name LightFx extends Node2D
## Muster: Sonnenstrahlen, Mondlicht und Nachbearbeitung (Farbe, Glühen, Wolken, Vignette).
const POST := """shader_type canvas_item;
uniform sampler2D scr : hint_screen_texture, filter_linear, repeat_disable;
uniform vec2 cam; uniform vec2 view = vec2(320.0,180.0); uniform float t; uniform float cloud; uniform float night; uniform float cave; uniform float heat;
// Zufallswerte aus einem festen Bild: Rechenformeln liefern je Grafikkarte leicht andere Werte und damit harte Kanten
uniform sampler2D zufall : filter_nearest, repeat_enable;
uniform float reserve = 0.7; uniform vec3 tief = vec3(1.0); uniform vec3 hoch = vec3(1.0); uniform float satt = 1.0; uniform float kontrast = 0.2; uniform vec3 dunst = vec3(0.8); uniform float dunst_a; uniform float rand = 0.35; uniform vec3 rand_f = vec3(0.0); uniform float glut = 0.2;
float h(vec2 p){ return texelFetch(zufall, ivec2(p) & ivec2(63), 0).r; }
float n(vec2 p){ vec2 i=floor(p), f=fract(p); f=f*f*(3.0-2.0*f); return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y); }
float fbm(vec2 p){ return n(p)*0.5+n(p*2.03+vec2(17.0,5.0))*0.27+n(p*4.1+vec2(3.0,29.0))*0.15+n(p*8.3)*0.08; }
vec3 hol(vec2 uv){ return texture(scr,uv).rgb/reserve; }
void fragment(){
	vec2 uv=SCREEN_UV; vec2 wp=uv*view+cam;
	uv+=vec2(n(vec2(wp.x/9.0,wp.y/5.0-t*3.0))-0.5,n(vec2(wp.x/7.0+40.0,wp.y/6.0-t*2.6))-0.5)*heat*2.2;      // Hitzeflimmern
	vec3 c=hol(uv); vec3 b=vec3(0.0); float w=0.0;
	for(int i=0;i<20;i++){ float a=float(i)*2.399; float r=1.5+float(i)*0.62; vec3 s=hol(uv+vec2(cos(a),sin(a))*r/view);
		float k=1.0-float(i)/24.0; b+=s*smoothstep(0.68,1.25,max(s.r,max(s.g,s.b)))*k; w+=k; }
	c+=b/w*glut;
	float cl=n(wp/85.0+vec2(t*0.05,t*0.02))*0.65+n(wp/38.0+vec2(t*0.08,0.0))*0.35;
	c*=mix(1.0,mix(0.76,1.05,smoothstep(0.36,0.58,cl)),cloud);
	// Tone Mapping: bis 0.8 unverändert, darüber weich auslaufend, Farbton bleibt erhalten
	float m=max(c.r,max(c.g,c.b)); float mk=m<0.8?m:0.8+0.209*(1.0-exp(-(m-0.8)/0.2)); vec3 e=mix(c,vec3(0.8)+0.209*(1.0-exp(-(c-0.8)/0.2)),step(0.8,c));
	c=mix(e,c*mk/max(m,0.001),0.5);
	// Nebelschwaden aus Rauschen
	float d=fbm(wp/vec2(74.0,40.0)+vec2(t*0.055,t*0.012)+fbm(wp/60.0-vec2(t*0.03,0.0))*1.4);
	c=mix(c,dunst,smoothstep(0.38,0.78,d)*dunst_a);
	// Color Grading: eigene Farbe für Tiefen und Lichter
	float l=dot(c,vec3(0.3,0.59,0.11));
	c=mix(vec3(l),c,satt);
	c*=mix(tief,hoch,smoothstep(0.08,0.72,l));
	c=mix(c,c*c*(3.0-2.0*c),kontrast);
	vec2 v=uv-0.5; float q=dot(v,v); c=mix(c,rand_f,clamp(q*rand*1.6,0.0,1.0));
	c+=(h(floor(SCREEN_UV/SCREEN_PIXEL_SIZE))-0.5)/255.0;
	COLOR=vec4(c,1.0);
}"""
var world
var post: ColorRect
var rays: Node2D
var t := 0.0

## Nur einmal je Spielstart anlegen: Ein neuer Shader müsste bei jedem Kartenwechsel neu übersetzt werden, das hält das Spiel an.
static var _sh: Shader
static var _zufall: ImageTexture
static var _licht: CanvasItemMaterial
static func rauschen() -> ImageTexture:
	if _zufall == null:
		var im := Image.create(64, 64, false, Image.FORMAT_L8); var rn := RandomNumberGenerator.new(); rn.seed = 7
		for y in 64: for x in 64: im.set_pixel(x, y, Color.from_hsv(0, 0, rn.randf()))
		_zufall = ImageTexture.create_from_image(im)
	return _zufall

func _init() -> void:
	z_index = 15
	if _sh == null: _sh = Shader.new(); _sh.code = POST; _licht = CanvasItemMaterial.new(); _licht.blend_mode = CanvasItemMaterial.BLEND_MODE_ADD
	rays = Node2D.new()
	rays.material = _licht
	rays.draw.connect(_rays)
	add_child(rays)
	var l := CanvasLayer.new()
	l.layer = 1
	add_child(l)
	post = ColorRect.new()
	post.size = Vector2(320, 180)
	var sm := ShaderMaterial.new()
	sm.shader = _sh
	post.material = sm
	sm.set_shader_parameter("zufall", rauschen())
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
	_stimmung(dt, m)
	rays.queue_redraw()

# --- Farbstimmung ---------------------------------------------------------------------------
## je Landschaft: Tiefen, Lichter, Sättigung, Kontrast, Dunstfarbe, Dunstmenge, Randabdunklung, Randfarbe, Glühen
const LOOKS := {
	"": [Color(0.94, 0.97, 1.06), Color(1.05, 1.01, 0.94), 1.05, 0.22, Color(0.85, 0.9, 0.95), 0.0, 0.38, Color(0.02, 0.02, 0.06), 0.2],
	"village": [Color(0.95, 0.96, 1.08), Color(1.08, 1.02, 0.91), 1.1, 0.24, Color(0.95, 0.92, 0.8), 0.05, 0.36, Color(0.04, 0.02, 0.05), 0.24],
	"forest": [Color(0.84, 1.0, 1.04), Color(1.08, 1.06, 0.84), 1.08, 0.3, Color(0.72, 0.84, 0.7), 0.17, 0.5, Color(0.0, 0.05, 0.05), 0.26],
	"snow": [Color(0.8, 0.93, 1.2), Color(1.02, 1.04, 1.08), 0.92, 0.26, Color(0.86, 0.93, 1.0), 0.17, 0.4, Color(0.05, 0.1, 0.22), 0.26],
	"lake": [Color(0.8, 1.0, 1.14), Color(1.02, 1.04, 0.97), 1.1, 0.24, Color(0.78, 0.92, 0.95), 0.09, 0.4, Color(0.0, 0.05, 0.12), 0.26],
	"ash": [Color(1.12, 0.84, 0.86), Color(1.12, 0.98, 0.82), 1.05, 0.36, Color(0.5, 0.26, 0.2), 0.22, 0.62, Color(0.1, 0.0, 0.0), 0.4],
	"desert": [Color(1.1, 0.92, 0.88), Color(1.14, 1.06, 0.88), 1.08, 0.26, Color(1.0, 0.86, 0.6), 0.11, 0.42, Color(0.16, 0.06, 0.0), 0.3],
	"sky": [Color(0.88, 0.96, 1.18), Color(1.06, 1.03, 0.99), 1.1, 0.18, Color(1.0, 1.0, 1.0), 0.15, 0.24, Color(0.1, 0.16, 0.36), 0.34],
	"mystic": [Color(0.88, 0.9, 1.24), Color(0.98, 1.08, 1.06), 1.08, 0.3, Color(0.42, 0.56, 0.74), 0.26, 0.6, Color(0.04, 0.0, 0.12), 0.42],
	"coast": [Color(0.9, 0.98, 1.12), Color(1.1, 1.03, 0.9), 1.12, 0.22, Color(0.96, 0.96, 0.92), 0.05, 0.34, Color(0.0, 0.04, 0.1), 0.26],
	"void": [Color(0.94, 0.84, 1.16), Color(1.02, 0.96, 1.06), 0.66, 0.4, Color(0.3, 0.2, 0.42), 0.3, 0.8, Color(0.03, 0.0, 0.07), 0.4],
	"temple": [Color(0.84, 0.92, 1.16), Color(1.1, 1.01, 0.88), 1.02, 0.34, Color(0.36, 0.44, 0.58), 0.13, 0.9, Color(0.0, 0.0, 0.03), 0.36],
	"home": [Color(1.02, 0.94, 0.92), Color(1.1, 1.02, 0.86), 1.06, 0.24, Color(1.0, 0.85, 0.6), 0.0, 0.7, Color(0.06, 0.02, 0.0), 0.3]}
var ist := []
func _mische(a: Array, b: Array, k: float) -> Array: return range(a.size()).map(func(i): return a[i].lerp(b[i], k) if a[i] is Color else lerpf(a[i], b[i], k))
func _stimmung(dt: float, m: ShaderMaterial) -> void:
	var z: Array = LOOKS.get("home" if world.m.has("home") else world.theme, LOOKS[""])
	if world.indoor and world.m.has("dark") and not world.m.has("home"):      # jeder Tempel färbt seine Tiefen nach dem eigenen Stein
		var f := Color(world.stein()); var g := (f.r + f.g + f.b) / 3.0
		z = _mische(z, [Color(f.r / g, f.g / g, f.b / g), z[1], z[2], z[3], f, z[5], z[6], z[7], z[8]], 0.45)
	var dn: float = world.dark if not world.indoor else 0.0
	if dn > 0: z = _mische(z, [Color(0.74, 0.86, 1.3), Color(1.06, 1.0, 0.96), 0.9, 0.3, Color(0.2, 0.28, 0.46), 0.15, 0.8, Color(0.0, 0.01, 0.08), 0.28], dn * 0.8)
	if world.weather and world.weather.rain > 0: z = _mische(z, [Color(0.84, 0.94, 1.08), Color(0.92, 0.97, 1.02), 0.72, 0.2, Color(0.55, 0.62, 0.7), 0.24, 0.55, Color(0.03, 0.05, 0.1), 0.2], world.weather.rain * 0.7)
	if world.weather and world.weather.amt.fog > 0: z = _mische(z, [z[0], z[1], 0.82, 0.16, Color(0.8, 0.86, 0.93).lerp(Color(0.34, 0.41, 0.58), dn), 0.62, z[6], z[7], z[8] * 0.6], world.weather.amt.fog)
	if world.arena and world.boss: z = _mische(z, [z[0] * Color(1.08, 0.94, 0.98), z[1] * Color(1.06, 0.99, 0.94), z[2] + 0.12, 0.5, z[4], z[5], z[6] + 0.35, Color(0.12, 0.0, 0.02), z[8] + 0.12], 0.8)
	var hp := float(Game.s.hp) / maxf(1, Game.s.max_hp)
	if hp <= 0.25: z = _mische(z, [Color(1.12, 0.86, 0.9), Color(1.04, 0.92, 0.9), 0.4, 0.42, z[4], z[5], 1.5 + 0.25 * sin(t * 5), Color(0.3, 0.0, 0.02), z[8]], 0.8)
	ist = z if ist.is_empty() else _mische(ist, z, 1.0 - exp(-dt * 2.2))
	var nn := ["tief", "hoch", "satt", "kontrast", "dunst", "dunst_a", "rand", "rand_f", "glut"]
	for i in nn.size(): m.set_shader_parameter(nn[i], Vector3(ist[i].r, ist[i].g, ist[i].b) if ist[i] is Color else ist[i])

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
