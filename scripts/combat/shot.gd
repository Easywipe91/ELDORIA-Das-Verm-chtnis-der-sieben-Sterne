class_name Shot extends Actor
## Projektile: arrow, light, orb, seed.
const FR := {"arrow": 0, "light": 1, "orb": 2, "seed": 3}
var id := ""
var v := Vector2.ZERO
var dmg := 1
var mine := false
var life := 2.6

func _init(i: String, p: Vector2, vel: Vector2, dm: int, own: bool) -> void:
	id = i; v = vel; dmg = dm; mine = own
	kind = 3; hw = 2; bh = 4; shadow = 0
	position = p + Vector2(0, 7)
	z = 7
	make_sprite("proj", 4)
	spr.centered = true
	spr.offset = Vector2.ZERO
	spr.frame = FR[i]
	if i in ["arrow", "light"]: spr.rotation = vel.angle()

func rect() -> Rect2: return Rect2(position.x - 3, position.y - z - 3, 6, 6)

func tick(dt: float) -> void:
	life -= dt
	if id == "orb": spr.rotation += dt * 6
	if move(v * dt) or life <= 0 or not world.bounds().grow(8).has_point(position):
		if id == "light": world.light_hit(rect())
		world.fx("spark", position - Vector2(0, z))
		queue_free()
		return
	spr.position.y = -z
	if mine:
		if world.light_hit(rect()): queue_free(); return
		for e in world.foes():
			if e.hurt_rect().grow(2).intersects(rect()):
				if e.take(dmg, position, 90, "light") != "": queue_free(); return
	elif rect().intersects(world.player.hurt_rect()):
		var r: String = world.player.take_hit(dmg, position, {"block": true, "magic": id == "orb"})
		if r != "": queue_free()
