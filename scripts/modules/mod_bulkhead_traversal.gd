class_name ModBulkheadTraversal
extends ChronicleModule
## Tier-3 Pluggable Mechanics Module (`Mod_Bulkhead_Traversal`).
## Dispatches multi-mode inter-ring travel across Ouroboros-9's 6 transportation networks.

func _init() -> void:
	module_id = "Mod_Bulkhead_Traversal"


func travel_via_mode(destination_id: String, mode_id: String, transit_item: String = "") -> Dictionary:
	var runtime := _get_runtime()
	if runtime == null:
		return {"ok": false, "error": "ChronicleRuntime unavailable"}
	var move_report: Dictionary = runtime.call(&"move_to", destination_id)
	var action_report: Dictionary = emit_semantic_action("TRANSIT_TRAVEL", mode_id + ":" + destination_id, transit_item)
	var merged_logs: Array = []
	merged_logs.append_array(move_report.get("logs", []))
	merged_logs.append_array(action_report.get("logs", []))
	return {
		"ok": true,
		"destination": destination_id,
		"mode": mode_id,
		"logs": merged_logs,
		"silent_triggers": move_report.get("silent_triggers", []) + action_report.get("silent_triggers", []),
		"revealed_twists": move_report.get("revealed_twists", []) + action_report.get("revealed_twists", []),
	}
