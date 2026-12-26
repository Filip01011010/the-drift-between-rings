class_name RingAmbientAudio
extends Node
## Zero-Asset Procedural Ambient Soundscape Synthesizer for Ouroboros-9.
## Uses Godot's AudioStreamGenerator to produce subtle, non-intrusive per-ring drones
## (warm pastoral breeze in Ring I, harmonic plasma hum in Ring II, starlight sub-drone in Ring III,
## crystalline chord in Founder Core) that shift tension with reactor heat & braking progress.

var is_muted: bool = false
var current_ring_theme: String = "valley"
var tension_level: float = 0.0

var _player: AudioStreamPlayer
var _playback: AudioStreamGeneratorPlayback
var _phase_a: float = 0.0
var _phase_b: float = 0.0
var _sample_rate: float = 22050.0


func _ready() -> void:
	# Skip audio hardware initialization in headless CI/test environments cleanly
	if DisplayServer.get_name() == "headless":
		return
	_player = AudioStreamPlayer.new()
	var gen := AudioStreamGenerator.new()
	gen.mix_rate = _sample_rate
	gen.buffer_length = 0.25
	_player.stream = gen
	_player.volume_db = -18.0
	add_child(_player)
	_player.play()
	_playback = _player.get_stream_playback() as AudioStreamGeneratorPlayback


func set_zone_soundscape(theme: String, reactor_heat: int, braking_progress: int) -> void:
	current_ring_theme = theme
	var heat_t := clampf(float(reactor_heat - 45) / 40.0, 0.0, 1.0)
	var brake_t := clampf(float(braking_progress - 30) / 70.0, 0.0, 1.0)
	tension_level = maxf(heat_t, brake_t * 0.65)


func toggle_mute() -> bool:
	is_muted = not is_muted
	if _player != null:
		_player.stream_paused = is_muted
	return is_muted


func _process(_delta: float) -> void:
	if _playback == null or is_muted:
		return
	var base_hz := 110.0
	var fifth_hz := 165.0
	match current_ring_theme:
		"valley", "aqueduct", "conservatory", "granary":
			base_hz = 130.81  # C3 warm pastoral drone
			fifth_hz = 196.00 # G3
		"spine", "scriptorium", "ossuary", "cryo":
			base_hz = 98.00   # G2 reactor choir resonance
			fifth_hz = 146.83 # D3
		"hull", "bazaar", "observatory", "thruster":
			base_hz = 73.42   # D2 deep vacuum sub-bass
			fifth_hz = 110.00 # A2
		"tram", "bridge", "junction", "cistern":
			base_hz = 146.83  # D3 Founder crystal chord
			fifth_hz = 220.00 # A3

	# Subtle detune/pulse when thermal load or braking tension rises
	var detune := 1.0 + tension_level * 0.045
	var frames := _playback.get_frames_available()
	var inc_a := base_hz / _sample_rate
	var inc_b := (fifth_hz * detune) / _sample_rate
	for _i in range(frames):
		var s := sin(_phase_a * TAU) * 0.18 + sin(_phase_b * TAU) * 0.10
		_playback.push_frame(Vector2(s, s))
		_phase_a = fmod(_phase_a + inc_a, 1.0)
		_phase_b = fmod(_phase_b + inc_b, 1.0)
