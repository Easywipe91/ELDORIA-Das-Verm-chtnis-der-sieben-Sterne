extends Node
## Eingabe: Tastatur und Controller, Hot-Plug, Neubelegung, Symbole.
## Joypad-Kürzel: "b2" = Taste 2, "a5+" = Achse 5 positiv.
const DEF := {
	"up": [[KEY_W, KEY_UP], ["a1-", "b11"]], "down": [[KEY_S, KEY_DOWN], ["a1+", "b12"]],
	"left": [[KEY_A, KEY_LEFT], ["a0-", "b13"]], "right": [[KEY_D, KEY_RIGHT], ["a0+", "b14"]],
	"attack": [[KEY_SPACE], ["b2", "a5+"]], "interact": [[KEY_E], ["b0"]], "dodge": [[KEY_SHIFT], ["b1"]],
	"item": [[KEY_Q], ["b3"]], "cycle": [[KEY_R], ["b9"]], "shield": [[KEY_F], ["b10"]], "aim": [[KEY_CTRL], ["a4+"]],
	"inventory": [[KEY_I], ["b8"]], "map": [[KEY_M], ["b4", "b20"]], "pause": [[KEY_ESCAPE], ["b6"]], "guide": [[KEY_H], ["b7"]]}
const REBIND := ["up", "down", "left", "right", "attack", "interact", "dodge", "item", "cycle", "shield", "aim", "inventory", "map", "pause", "guide"]
var bot := {}                # Testeingaben: {aktion: true}
var use_bot := false
var pad := false             # zuletzt benutztes Gerät
var pad_kind := "xbox"
var device := 0
var _now := {}
var _prev := {}
var _queued := {}
var _rep := 0.0
var _rep_dir := Vector2i.ZERO
var nav := Vector2i.ZERO
var capture := ""            # wartet auf neue Belegung
signal captured

func _ready() -> void:
	apply()
	Input.joy_connection_changed.connect(func(d, on):
		if on: device = d; _kind(d)
		elif d == device: pad = false; clear())
	for d in Input.get_connected_joypads(): device = d; _kind(d); pad = true

func _kind(d: int) -> void:
	var n := Input.get_joy_name(d).to_lower()
	pad_kind = "xbox"
	for w in ["ps3", "ps4", "ps5", "dualsense", "dualshock", "sony", "playstation"]: if w in n: pad_kind = "ps"
	for w in ["nintendo", "switch", "joy-con"]: if w in n: pad_kind = "nin"

func binds(a: String) -> Array:
	return Game.set_.binds.get(a, DEF[a])

func apply() -> void:
	for a in DEF:
		if InputMap.has_action(a): InputMap.erase_action(a)
		InputMap.add_action(a, Game.set_.deadzone * 0.1)
		var b := binds(a)
		for k in b[0]:
			var e := InputEventKey.new()
			e.physical_keycode = int(k) as Key
			InputMap.action_add_event(a, e)
		for j in b[1]: InputMap.action_add_event(a, _joy(j))

func _joy(c: String) -> InputEvent:
	if c[0] == "b":
		var e := InputEventJoypadButton.new()
		e.button_index = int(c.substr(1)) as JoyButton
		e.device = -1
		return e
	var m := InputEventJoypadMotion.new()
	m.axis = int(c[1]) as JoyAxis
	m.axis_value = 1.0 if c[2] == "+" else -1.0
	m.device = -1
	return m

func _input(e: InputEvent) -> void:
	if e is InputEventKey or e is InputEventMouseButton: pad = false
	elif e is InputEventJoypadButton or (e is InputEventJoypadMotion and absf(e.axis_value) > 0.5):
		if e.device != device or not pad: device = e.device; _kind(device)
		pad = true
	if capture != "":
		_capture(e)
		return
	for a in DEF:
		if e.is_action_pressed(a): _queued[a] = true
	if e is InputEventKey and e.pressed and not e.echo:
		if e.keycode in [KEY_ENTER, KEY_KP_ENTER]: _queued["ok"] = true
		if e.keycode in [KEY_ESCAPE, KEY_BACKSPACE]: _queued["back"] = true

func _capture(e: InputEvent) -> void:
	if e is InputEventKey and e.pressed and not e.echo: rebind(capture, 0, e.physical_keycode)
	elif e is InputEventJoypadButton and e.pressed: rebind(capture, 1, "b%d" % e.button_index)
	elif e is InputEventJoypadMotion and absf(e.axis_value) > 0.7: rebind(capture, 1, "a%d%s" % [e.axis, "+" if e.axis_value > 0 else "-"])
	else: return
	capture = ""
	clear()
	captured.emit()

## Doppelbelegung wird getauscht, damit keine Aktion ohne Taste bleibt.
func rebind(a: String, i: int, code) -> void:
	var mine: Array = binds(a).duplicate(true)
	var old = mine[i][0]
	for o in DEF:
		if o == a: continue
		var b: Array = binds(o).duplicate(true)
		for n in b[i].size():
			if b[i][n] == code or (i == 0 and int(b[i][n]) == int(code)): b[i][n] = old; Game.set_.binds[o] = b
	mine[i][0] = code
	Game.set_.binds[a] = mine
	apply()
	Game.save_settings()

func reset() -> void: Game.set_.binds = {}; apply(); Game.save_settings()
func clear() -> void: _now = {}; _prev = {}; _queued = {}

func poll(dt: float) -> void:
	_prev = _now
	_now = {}
	for a in DEF: _now[a] = bot.has(a) if use_bot else (Input.is_action_pressed(a) or _queued.has(a))
	if not use_bot:
		for a in ["ok", "back"]: _now[a] = _queued.has(a)
	_queued = {}
	var d := Vector2i(int(held("right")) - int(held("left")), int(held("down")) - int(held("up")))
	nav = Vector2i.ZERO
	if d != _rep_dir: _rep_dir = d; _rep = 0.35; nav = d
	elif d != Vector2i.ZERO:
		_rep -= dt
		if _rep <= 0: _rep = 0.11; nav = d

func held(a: String) -> bool: return _now.get(a, false)
func just(a: String) -> bool: return _now.get(a, false) and not _prev.get(a, false)
func ok() -> bool: return just("interact") or just("ok") or (just("attack") and not pad)
func back() -> bool: return just("dodge") or just("back") or just("pause")

func vec() -> Vector2:
	if use_bot: return Vector2(int(held("right")) - int(held("left")), int(held("down")) - int(held("up"))).limit_length()
	var v := Input.get_vector("left", "right", "up", "down")
	return v.normalized() if v.length() > 1.0 - 0.08 * int(Game.set_.sens) else v

func rumble(weak: float, strong: float, t: float) -> void:
	if pad and Game.set_.vibration and not use_bot: Input.start_joy_vibration(device, weak, strong, t)

func glyph(a: String, force_pad := -1) -> String:
	if (pad if force_pad < 0 else force_pad == 1): return pad_name(binds(a)[1][0])
	var k := int(binds(a)[0][0])
	if DisplayServer.get_name() != "headless": k = DisplayServer.keyboard_get_keycode_from_physical(k as Key)
	return {KEY_SPACE: "Space", KEY_ESCAPE: "Esc", KEY_CTRL: "Ctrl", KEY_ENTER: "Enter"}.get(k, OS.get_keycode_string(k as Key))

func pad_name(c: String) -> String:
	var x := {"b0": "A", "b1": "B", "b2": "X", "b3": "Y", "b4": "Back", "b6": "Start", "b7": "LS", "b8": "RS", "b9": "LB", "b10": "RB", "a4+": "LT", "a5+": "RT", "b11": "D-Up", "b12": "D-Down", "b13": "D-Left", "b14": "D-Right", "a0-": "L-", "a0+": "L+", "a1-": "L^", "a1+": "Lv"}
	if pad_kind == "ps": x.merge({"b0": "{x}", "b1": "{o}", "b2": "{s}", "b3": "{t}", "b4": "Create", "b6": "Options", "b9": "L1", "b10": "R1", "a4+": "L2", "a5+": "R2", "b7": "L3", "b8": "R3", "b20": "Pad"}, true)
	if pad_kind == "nin": x.merge({"b0": "B", "b1": "A", "b2": "Y", "b3": "X", "b4": "-", "b6": "+", "b9": "L", "b10": "R", "a4+": "ZL", "a5+": "ZR"}, true)
	return x.get(c, c)
