extends Node3D
## Standalone Entry Scene Controller for The Drift Between Rings.
## Orchestrates the Rust 5-Layer World-Graph Core, 4 Tier-3 Mechanics Modules,
## 6 Transportation Modes, Interactive Items/Crafting, World-Reactive 3D Zones,
## Procedural Ring Ambient Audio, and the Mobile-First Interactive Drawer HUD.

const WORLD_PATH := "res://world/world.json"

@onready var title_label: Label = $HUD/TopBar/TitleLabel
@onready var status_label: Label = $HUD/TopBar/StatusLabel
@onready var log_box: RichTextLabel = $HUD/LogPanel/LogText
@onready var patron_button: Button = $HUD/BottomBar/PatronButton

var state_sync: WorldStateSync
var ship_systems: ModShipSystems
var zerog_tether: ModZeroGTether
var bulkhead_traversal: ModBulkheadTraversal
var hazard_survival: ModHazardSurvival
var transport_system: TransportSystem
var inventory_system: InventorySystem
var zone_builder: RingZoneBuilder
var ambient_audio: RingAmbientAudio
var game_hud: GameHUD


func _ready() -> void:
	_initialize_subsystems()

	ChronicleRuntime.world_loaded.connect(_on_world_loaded)
	ChronicleRuntime.action_reported.connect(_on_action_reported)
	ChronicleRuntime.silent_lore_awakened.connect(_on_silent_lore_awakened)
	ChronicleRuntime.plot_twist_revealed.connect(_on_plot_twist_revealed)
	ChronicleRuntime.time_changed.connect(_on_time_changed)
	EthicalMonetization.patron_status_changed.connect(_update_patron_button)

	$HUD/BottomBar/NextSlotButton.pressed.connect(func():
		ChronicleRuntime.advance_time_slot()
		_refresh_all()
	)
	$HUD/BottomBar/NextDayButton.pressed.connect(func():
		ChronicleRuntime.advance_day()
		_refresh_all()
	)
	patron_button.pressed.connect(func(): EthicalMonetization.purchase_remove_ads_forever())

	_add_utility_buttons()
	_update_patron_button(EthicalMonetization.is_patron)
	ChronicleRuntime.load_world_file(WORLD_PATH)


func _initialize_subsystems() -> void:
	state_sync = WorldStateSync.new()
	add_child(state_sync)

	ship_systems = ModShipSystems.new()
	add_child(ship_systems)

	zerog_tether = ModZeroGTether.new()
	add_child(zerog_tether)

	bulkhead_traversal = ModBulkheadTraversal.new()
	add_child(bulkhead_traversal)

	hazard_survival = ModHazardSurvival.new()
	add_child(hazard_survival)

	transport_system = TransportSystem.new()
	transport_system.setup(state_sync, bulkhead_traversal)
	add_child(transport_system)

	inventory_system = InventorySystem.new()
	inventory_system.setup(state_sync, ship_systems, zerog_tether, hazard_survival)
	add_child(inventory_system)

	ambient_audio = RingAmbientAudio.new()
	add_child(ambient_audio)

	zone_builder = RingZoneBuilder.new()
	zone_builder.setup(
		state_sync,
		$Environment/WorldEnvironment,
		$Environment/SunLight,
		$Environment/GroundIsland,
		$Environment/WaterPlane
	)
	zone_builder.prop_interacted.connect(_on_3d_prop_interacted)
	add_child(zone_builder)

	game_hud = GameHUD.new()
	game_hud.setup(state_sync, transport_system, inventory_system, hazard_survival)
	game_hud.refresh_requested.connect(_refresh_all)
	game_hud.log_message.connect(func(msg: String): log_box.append_text("%s\n" % msg))
	$HUD.add_child(game_hud)


func _add_utility_buttons() -> void:
	var bar: HBoxContainer = $HUD/BottomBar
	var save_btn := Button.new()
	save_btn.text = "Quick Save"
	save_btn.pressed.connect(func():
		ChronicleRuntime.autosave()
		log_box.append_text("[color=cyan][Saved][/color] World-Graph state persisted to disk.\n")
	)
	bar.add_child(save_btn)

	var load_btn := Button.new()
	load_btn.text = "Quick Load"
	load_btn.pressed.connect(func():
		if FileAccess.file_exists(ChronicleRuntime.SAVE_PATH):
			var f := FileAccess.open(ChronicleRuntime.SAVE_PATH, FileAccess.READ)
			if f != null and ChronicleRuntime.import_save_json(f.get_as_text()):
				log_box.append_text("[color=cyan][Loaded][/color] Restored saved Ouroboros-9 timeline.\n")
				_refresh_all()
	)
	bar.add_child(load_btn)

	var audio_btn := Button.new()
	audio_btn.text = "Audio: ON"
	audio_btn.pressed.connect(func():
		var muted := ambient_audio.toggle_mute()
		audio_btn.text = "Audio: OFF" if muted else "Audio: ON"
	)
	bar.add_child(audio_btn)


func _on_world_loaded(world_id: String, manifest: Dictionary) -> void:
	title_label.text = "%s — %s" % [manifest.get("title", world_id), manifest.get("era", "")]
	var mode := "Native Rust GDExtension" if ChronicleRuntime.is_native_rust_active() else "Preview"
	log_box.clear()
	log_box.append_text("[b]%s[/b] (%s)\n[b]Modules:[/b] %s\n[i]Tap 3D props, NPCs, or Drawer tabs to explore Ouroboros-9.[/i]\n" % [
		manifest.get("title", world_id),
		mode,
		", ".join(manifest.get("enabled_modules", [])),
	])
	_refresh_all()


func _on_time_changed(_day: int, _slot: String) -> void:
	_refresh_all()


func _on_action_reported(report: Dictionary) -> void:
	for line in report.get("logs", []):
		log_box.append_text("%s\n" % str(line))


func _on_silent_lore_awakened(trigger: Dictionary) -> void:
	log_box.append_text("\n[color=gold][b]*** HIDDEN LORE QUEST AWAKENED (%s): %s ***[/b]\n%s[/color]\n" % [
		str(trigger.get("mode", "Intentional")),
		str(trigger.get("title", "")),
		str(trigger.get("narration", "")),
	])


func _on_plot_twist_revealed(twist_id: String) -> void:
	log_box.append_text("\n[color=violet][b]*** PLOT TWIST REVEALED: %s ***[/b][/color]\n" % twist_id.replace("_", " ").capitalize())


func _on_3d_prop_interacted(meta: Dictionary) -> void:
	var kind := str(meta.get("interact_type", ""))
	match kind:
		"npc":
			game_hud.open_npc_interaction(str(meta.get("npc_id", "")))
		"transit":
			game_hud.open_tab("transit")
		"lore":
			var lore_id := str(meta.get("lore_id", ""))
			ChronicleRuntime.discover_lore(lore_id)
			var node := state_sync.get_lore_def(lore_id)
			log_box.append_text("[b]Inspected %s:[/b] [i]\"%s\"[/i]\n" % [
				str(node.get("title", lore_id)),
				str(node.get("excerpt", "")),
			])
			_refresh_all()
		"system":
			var target_id := str(meta.get("id", ""))
			var verb := str(meta.get("verb", ""))
			var use_item := game_hud.equipped_item_id if state_sync.has_item(game_hud.equipped_item_id) else str(meta.get("default_item", ""))
			var res := inventory_system.use_item_on_target(use_item, target_id, verb)
			if not bool(res.get("ok", false)):
				log_box.append_text("[color=orange]%s[/color]\n" % str(res.get("error", "Equip the right tool in Items.")))
			_refresh_all()


func _refresh_all() -> void:
	if state_sync == null or zone_builder == null or game_hud == null:
		return
	state_sync.refresh()
	var loc := state_sync.get_current_location()
	var npcs := ChronicleRuntime.get_scheduled_npcs_for_location(loc)
	var loc_def := state_sync.get_location_def(loc)
	var vis := state_sync.get_zone_visuals(loc)
	var wv := state_sync.get_world_vars()

	status_label.text = "Day %d | %s | %s | NPCs Here: %d" % [
		ChronicleRuntime.current_day,
		ChronicleRuntime.current_time_slot,
		str(loc_def.get("name", loc)),
		npcs.size(),
	]
	if ambient_audio != null:
		ambient_audio.set_zone_soundscape(
			str(vis.get("theme", "valley")),
			int(wv.get("reactor_heat", 40)),
			int(wv.get("braking_progress", 28))
		)
	zone_builder.rebuild_zone(loc, ChronicleRuntime.current_time_slot, npcs)
	game_hud.render()


func _update_patron_button(is_patron: bool) -> void:
	patron_button.text = "Patron Active (Zero Ads)" if is_patron else "Remove Ads Forever ($1.99)"
	patron_button.disabled = is_patron
