class_name Andenken
## Mira räumt nach jedem Tempel ein Andenken ins Regal zu Hause. Die Szene wird aus den noch offenen Stücken gebaut.
static func bereit(w) -> bool: return w.id == "haus0" and w.cine == null and Game.flag("pro_done") and not Game.andenken_offen().is_empty()

static func befehle() -> Array:
	var neu: Array = Game.andenken_offen(); var erst: bool = not Game.ANDENKEN.any(func(b): return Game.flag("an_" + b))
	var c := [["add", "mira_z", Game.npcs["mira_z"].look, 11.4, 4.2, "w"], ["walk", "kael", 5.7, 7.6], ["walk", "kael", 5.7, 4.2], ["walk", "kael", 6.9, 3.5], ["face", "kael", "mira_z"], ["emote", "mira_z", "♥"]]
	if erst: c += [["say", "mira_z", "an_start"]]
	c += [["walk", "mira_z", 10.9, 3.4], ["face", "mira_z", "w"]]
	for b in neu:
		var o: Vector2 = Prop.FACH[Game.ANDENKEN.find(b)]
		c += [["wait", 0.3], ["fx", "spark", [9 + o.x / 16, 2 + o.y / 16]], ["sfx", "pickup"], ["act", "flag:an_" + b], ["wait", 0.5], ["say", "mira_z", "an_" + b]]
	if Game.ANDENKEN.all(func(b): return Game.flag("boss_" + b)) and not Game.flag("an_alle"):
		c += [["wait", 0.5], ["jingle", "j_secret"], ["white"], ["act", "flag:an_alle"], ["fx", "ring", [9, 2]], ["wait", 0.9], ["say", "mira_z", "an_alle1", "an_alle2"], ["emote", "kael", "♥"], ["act", "herz"], ["jingle", "j_item"], ["wait", 0.4]]
	return c + [["face", "kael", "s"], ["wait", 0.2]]
