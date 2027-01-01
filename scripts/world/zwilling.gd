class_name Zwilling extends Actor
## Spiegelbild im Kristall: geht gegengleich mit, stößt aber an seine eigenen Wände. So lassen sich beide gegeneinander verschieben.
var achse := 160.0
var vor := Vector2.ZERO
var worn: Sprite2D
func setup(p: Player) -> void:
	kind = 0; hw = p.hw; bh = p.bh; shadow = 5; modulate = Color(0.9, 1.3, 1.7, 0.9); p.world.light(Vector2(0, -12), Color(0.55, 0.85, 1), 0.9, self)
	make_sprite("kael", Game.FIG, 3); worn = Sprite2D.new(); worn.centered = false; add_child(worn)
	vor = p.position; position = Vector2(achse * 2 - p.position.x, p.position.y)
func tick(dt: float) -> void:
	var p: Player = world.player
	var d := p.position - vor; vor = p.position
	if d.length() > 20: position = Vector2(achse * 2 - p.position.x, p.position.y)
	else:      # Drückt Kael gegen eine Wand, läuft das Spiegelbild trotzdem weiter: So verschieben sich die beiden
		if p.state == Player.S.MOVE and Controls.vec() != Vector2.ZERO: d = p.vel * dt
		if d != Vector2.ZERO: move(Vector2(-d.x, d.y))
	base_tick(dt)
	spr.texture = p.spr.texture; spr.hframes = p.spr.hframes; spr.vframes = p.spr.vframes; spr.frame = p.spr.frame; spr.offset = p.spr.offset; spr.scale.x = -p.spr.scale.x
	worn.visible = p.worn.visible; worn.texture = p.worn.texture; worn.hframes = p.worn.hframes; worn.vframes = p.worn.vframes; worn.frame = p.worn.frame; worn.offset = p.worn.offset
	worn.scale = p.worn.scale * Vector2(-1, 1); worn.position = p.worn.position * Vector2(-1, 1); worn.show_behind_parent = p.worn.show_behind_parent
	visible = absf(position.x - p.position.x) > 9 or absf(position.y - p.position.y) > 9
