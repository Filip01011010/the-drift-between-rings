class_name ModZeroGTether
extends ChronicleModule
## Tier-3 Pluggable Mechanics Module (`Mod_ZeroG_Tether`).
## Handles Outer Hull zero-G salvage, parallax astrogation, skiff ignition, radio beacons, and optical docking.

func _init() -> void:
	module_id = "Mod_ZeroG_Tether"


func tether_salvage(hull_node: String, tether_item: String = "magnetic_tether") -> Dictionary:
	return emit_semantic_action("TETHER_SALVAGE", hull_node, tether_item)


func chart_parallax(aperture_id: String, chart_item: String = "vesper_star_chart") -> Dictionary:
	return emit_semantic_action("CHART_PARALLAX", aperture_id, chart_item)


func ignite_skiff(bay_id: String, cell_item: String = "skiff_ignition_cell") -> Dictionary:
	return emit_semantic_action("IGNITE_SKIFF", bay_id, cell_item)


func broadcast_beacon(mast_id: String, transponder_item: String = "radio_beacon_transponder") -> Dictionary:
	return emit_semantic_action("BROADCAST_BEACON", mast_id, transponder_item)


func align_dock_laser(mount_id: String, prism_item: String = "orbital_docking_prism") -> Dictionary:
	return emit_semantic_action("ALIGN_DOCK_LASER", mount_id, prism_item)
