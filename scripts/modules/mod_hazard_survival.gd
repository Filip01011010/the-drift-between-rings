class_name ModHazardSurvival
extends ChronicleModule
## Tier-3 Pluggable Mechanics Module (`Mod_Hazard_Survival`).
## Evaluates live life-support hazards (drought, thermal load, hull integrity, air purity)
## and emits semantic stabilization actions.

func _init() -> void:
	module_id = "Mod_Hazard_Survival"


func stabilize_hazard(target_id: String, tool_item: String = "") -> Dictionary:
	return emit_semantic_action("STABILIZE_HAZARD", target_id, tool_item)


func get_active_hazards(world_vars: Dictionary) -> Array[String]:
	var warnings: Array[String] = []
	var water := int(world_vars.get("agrarian_water_pressure", 55))
	var heat := int(world_vars.get("reactor_heat", 40))
	var hull := int(world_vars.get("hull_integrity", 78))
	var air := int(world_vars.get("air_recycler_purity", 72))

	if water <= 35:
		warnings.append("DROUGHT ALERT: Valley Irrigation Pressure critical (%d PSI)" % water)
	if water < 20:
		warnings.append("DROP-SHAFT LOCKOUT: Counterweight lifts stalled below 20 PSI")
	if heat >= 65:
		warnings.append("THERMAL ALERT: Fusion Spine load critical (%d%%)" % heat)
	if hull <= 55:
		warnings.append("HULL ALERT: Outer Whipple shield integrity low (%d%%)" % hull)
	if air <= 50:
		warnings.append("AIR ALERT: Atmospheric scrubber purity degraded (%d%%)" % air)
	return warnings
