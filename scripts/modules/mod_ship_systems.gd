class_name ModShipSystems
extends ChronicleModule
## Tier-3 Pluggable Mechanics Module (`Mod_Ship_Systems`).

func _init() -> void:
	module_id = "Mod_Ship_Systems"

func kill_sunlamp(lamp_id: String, tool_item: String) -> Dictionary:
	return emit_semantic_action("KILL_SUNLAMP", lamp_id, tool_item)

func reroute_valve(conduit_id: String, tool_item: String) -> Dictionary:
	return emit_semantic_action("REROUTE_VALVE", conduit_id, tool_item)
