class_name ModShipSystems
extends ChronicleModule
## Tier-3 Pluggable Mechanics Module (`Mod_Ship_Systems`).
## Emits semantic ship-engineering actions directly into the Rust World-Graph Core.

func _init() -> void:
	module_id = "Mod_Ship_Systems"


func kill_sunlamp(lamp_id: String, tool_item: String = "breaker_wrench") -> Dictionary:
	return emit_semantic_action("KILL_SUNLAMP", lamp_id, tool_item)


func reroute_valve(conduit_id: String, tool_item: String = "valve_torque_key") -> Dictionary:
	return emit_semantic_action("REROUTE_VALVE", conduit_id, tool_item)


func align_prism(skylight_id: String, prism_item: String = "sunlamp_prism_lens") -> Dictionary:
	return emit_semantic_action("ALIGN_PRISM", skylight_id, prism_item)


func tune_relay(relay_id: String, fork_item: String = "harmonic_tuning_fork") -> Dictionary:
	return emit_semantic_action("TUNE_RELAY", relay_id, fork_item)


func defrost_cryo_pod(pod_id: String, key_item: String = "cryo_defrost_key") -> Dictionary:
	return emit_semantic_action("DEFROST_CRYO", pod_id, key_item)


func stabilize_cryo(manifold_id: String, coolant_item: String = "refined_coolant_vial") -> Dictionary:
	return emit_semantic_action("STABILIZE_CRYO", manifold_id, coolant_item)


func splice_blackbox(port_id: String, splicer_item: String = "insulated_splicer") -> Dictionary:
	return emit_semantic_action("SPLICE_BLACKBOX", port_id, splicer_item)


func dampen_thruster(bell_id: String, regulator_item: String = "coolant_shunt_regulator") -> Dictionary:
	return emit_semantic_action("DAMPEN_THRUSTER", bell_id, regulator_item)


func unlock_vault(panel_id: String, key_item: String = "broken_chronometer") -> Dictionary:
	return emit_semantic_action("UNLOCK_VAULT", panel_id, key_item)


func ring_mill_bell(bell_id: String, clapper_item: String = "bronze_mill_clapper") -> Dictionary:
	return emit_semantic_action("RING_MILL_BELL", bell_id, clapper_item)


func play_earth_music(console_id: String, cylinder_item: String = "earth_music_cylinder") -> Dictionary:
	return emit_semantic_action("PLAY_EARTH_MUSIC", console_id, cylinder_item)


func override_bridge(console_id: String, core_item: String = "helmsman_voice_core") -> Dictionary:
	return emit_semantic_action("OVERRIDE_BRIDGE", console_id, core_item)
