class_name Shot extends Actor
## Projektile: arrow, light, orb, seed.
const FR := {"arrow": 0, "light": 1, "orb": 2, "seed": 3, "fire": 4, "frost": 5, "time": 6, "water": 7, "ember": 8, "sand": 9, "bolt": 10, "gust": 11, "shadow": 12, "soul": 13}
const MAGIC := ["orb", "time"]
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
	make_sprite("proj", 14)
	spr.centered = true
	spr.offset = Vector2.ZERO
	spr.frame = FR[i]
	if i == "time": hw = 4; spr.scale = Vector2(1.5, 1.5)
	if i in ["arrow", "light", "frost"]: spr.rotation = vel.angle()

## Zeitkugeln lassen sich mit dem Schwert zurückschlagen.
func reflect() -> bool:
	if id != "time" or mine: return false
	mine = true
	life = 2.6
	var b = world.boss
	v = ((b.eye() + Vector2(0, 7) - position) if b else -v).normalized() * 190
	Sfx.play("block")
	world.fx("spark", position - Vector2(0, z))
	return true

func rect() -> Rect2: return Rect2(position.x - 3, position.y - z - 3, 6, 6)

func tick(dt: float) -> void:
	life -= dt
	if id in ["orb", "time", "seed"]: spr.rotation += dt * 6
	if id == "shadow" and mine:      # sucht den nächsten Gegner
		var best = null
		for e in world.foes(): if best == null or e.position.distance_to(position) < best.position.distance_to(position): best = e
		if best: v = v.move_toward((best.hurt_rect().get_center() + Vector2(0, 7) - position).normalized() * v.length(), 1000 * dt).normalized() * v.length()
	if id == "frost": world.freeze_water(Vector2i(floori(position.x / 16), floori((position.y - 1) / 16)))
	if id in ["fire", "frost"]: spr.scale = Vector2.ONE * (1 + 0.15 * sin(life * 40))
	if move(v * dt) or life <= 0 or not world.bounds().grow(8).has_point(position):
		if mine: world.light_hit(rect(), id)
		world.fx("spark", position - Vector2(0, z))
		queue_free()
		return
	spr.position.y = -z
	if id == "gust":      # Windstoß bläst feindliche Geschosse weg
		for q in world.ents.get_children(): if q is Shot and not q.mine and q.rect().grow(6).intersects(rect()): world.fx("spark", q.position); q.queue_free()
	if mine:
		if world.light_hit(rect(), id): queue_free(); return
		for e in world.foes():
			if e.hurt_rect().grow(2).intersects(rect()):
				if e.take(dmg, position, 260 if id == "gust" else 90, id) != "": queue_free(); return
	elif rect().intersects(world.player.hurt_rect()):
		var r: String = world.player.take_hit(dmg, position, {"block": true, "magic": id in MAGIC, "shot": true})
		if r == "block" and float(Game.items[Game.s.shield].stats.get("mirror", 0)) > 0: mine = true; v = -v * 1.4; dmg += 2; life = 2   # Spiegelschild
		elif r != "": queue_free()
