extends Node
## Musik mit Überblendung, Umgebung und Effekte auf getrennten Bussen.
var _players: Array[AudioStreamPlayer] = []
var _music: AudioStreamPlayer
var _old: AudioStreamPlayer
var _amb: AudioStreamPlayer
var _cur := ""
var _cur_amb := ""
var _cache := {}
var _i := 0

func _ready() -> void:
	for b in ["Music", "Sfx", "Amb"]:
		AudioServer.add_bus()
		AudioServer.set_bus_name(AudioServer.bus_count - 1, b)
	for i in 12:
		var p := AudioStreamPlayer.new()
		p.bus = "Sfx"
		add_child(p)
		_players.append(p)
	_music = _mk("Music"); _old = _mk("Music"); _amb = _mk("Amb")
	volumes()

func _mk(b: String) -> AudioStreamPlayer:
	var p := AudioStreamPlayer.new()
	p.bus = b
	add_child(p)
	return p

func volumes() -> void:
	for x in [["Music", Game.set_.music], ["Sfx", Game.set_.sfx], ["Amb", Game.set_.amb]]:
		var i := AudioServer.get_bus_index(x[0])
		AudioServer.set_bus_volume_db(i, linear_to_db(pow(x[1] / 10.0, 1.5) * 0.8 + 0.0001))

func _get_s(n: String) -> AudioStream:
	if not _cache.has(n):
		var p := "res://assets/audio/%s.wav" % n
		_cache[n] = load(p if ResourceLoader.exists(p) else "res://assets/audio/%s.ogg" % n)
	return _cache[n]

func play(n: String, vary := 0.06) -> void:
	_i = (_i + 1) % _players.size()
	var p := _players[_i]
	p.stream = _get_s(n)
	p.pitch_scale = randf_range(1 - vary, 1 + vary)
	p.play()

func tone(semi: int) -> void:
	play("glocke", 0); _players[_i].pitch_scale = pow(2.0, semi / 12.0)

func jingle(n: String) -> void:
	play(n, 0)
	_music.volume_db = -22
	create_tween().tween_property(_music, "volume_db", 0.0, 1.0).set_delay(1.6)

func music(n: String) -> void:
	if n == _cur: return
	_cur = n
	var x := _old
	_old = _music
	_music = x
	create_tween().tween_property(_old, "volume_db", -50.0, 0.7)
	if n == "": _music.stop(); return
	var st := _get_s(n)
	if st is AudioStreamOggVorbis: st.loop = true
	_music.stream = st
	_music.volume_db = -30
	_music.play()
	create_tween().tween_property(_music, "volume_db", 0.0, 0.7)

func ambience(n: String) -> void:
	if n == _cur_amb: return
	_cur_amb = n
	if n == "": _amb.stop(); return
	var st := _get_s(n)
	if st is AudioStreamOggVorbis: st.loop = true
	_amb.stream = st
	_amb.play()
