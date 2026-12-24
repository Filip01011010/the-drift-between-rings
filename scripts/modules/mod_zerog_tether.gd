class_name ModZeroGTether
extends ChronicleModule
## Tier-3 Pluggable Mechanics Module (`Mod_ZeroG_Tether`).

func _init() -> void:
	module_id = "Mod_ZeroG_Tether"

func tether_salvage(hull_node: String, tether_item: String) -> Dictionary:
	return emit_semantic_action("TETHER_SALVAGE", hull_node, tether_item)
