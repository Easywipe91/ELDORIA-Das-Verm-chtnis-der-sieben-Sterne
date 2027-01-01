class_name Waechter extends Actor
## Steinerner Wächter: Rührt sich nur, solange Kael ihn nicht ansieht. Auf einer Platte rastet er ein.
var start := Vector2.ZERO
var fest := false
var weg: Array = []
var weg_t := 0.0
var wach := false
var ruhe := 0.8
func setup(p: Vector2) -> void:
	kind = 1; hw = 5; bh = 6; shadow = 9; make_sprite("waechter", 2); position = p; start = p
func gesehen() -> bool:
	var d: Vector2 = position - world.player.position
	return d.length() < 6 or world.player.face.normalized().dot(d.normalized()) > 0.5
func tick(dt: float) -> void:
	base_tick(dt); knock = Vector2.ZERO
	var p: Player = world.player
	var d := p.position - position
	ruhe = maxf(0, ruhe - dt)
	var geht: bool = not fest and ruhe <= 0 and d.length() < 190 and not gesehen() and not p.state in [Player.S.DEAD, Player.S.GET, Player.S.KLETTERN]
	if geht != wach: wach = geht; spr.frame = int(geht or fest); if geht: Sfx.play("push", 0.1)
	if not geht: return
	if d.length() < 13:
		p.take_hit(2, position); ruhe = 1.6; return
	weg_t -= dt
	if weg_t <= 0: weg_t = 0.35; weg = world.route(position, p.position)
	while weg.size() > 1 and position.distance_to(weg[0]) < 4: weg.pop_front()
	var z: Vector2 = weg[0] if not weg.is_empty() and d.length() > 22 else p.position
	move((z - position).normalized() * 47 * dt)
	for q in world.props: if q.type == "plate" and not q.on and position.distance_to(q.position + Vector2(0, -2)) < 8:
		fest = true; position = q.position + Vector2(0, -1); spr.frame = 1; q.on = true; q.spr.frame = 1; Sfx.play("ok"); world.shake(3); world.fx("ring", position); return
