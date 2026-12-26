class_name TransportSystem
extends Node
## Manages Ouroboros-9's 6 Lore-Grounded Transportation Modes:
## 1. Bulkhead Footways & Airlock Ladders (adjacent decks)
## 2. Gravity Drop-Shafts (hydraulic counterweight lifts; locks < 20 PSI unless bypassed)
## 3. Aqueduct Cargo Barges (Ring I & Cisterns waterborne loop)
## 4. Zero-G Magnetic Tether Lines (Ring III outer-hull zip network)
## 5. Founder Maintenance Tram 01 (maglev unlocked via silent_founder_tram)
## 6. EVA Attitude Skiff "Moth-04" (micro-thruster tug unlocked via silent_skiff_moth_launch)

var state_sync: WorldStateSync
var traversal_module: ModBulkheadTraversal


func setup(sync_ref: WorldStateSync, mod_ref: ModBulkheadTraversal) -> void:
	state_sync = sync_ref
	traversal_module = mod_ref


func get_mode_status(mode_id: String) -> Dictionary:
	var mode: Dictionary = state_sync.transport_modes_by_id.get(mode_id, {})
	if mode.is_empty():
		return {"unlocked": false, "reason": "Unknown transport mode"}

	var wv := state_sync.get_world_vars()
	var req_wv: Variant = mode.get("requires_world_var", null)
	if typeof(req_wv) == TYPE_DICTIONARY:
		var var_name := str(req_wv.get("var", ""))
		var want_val: Variant = req_wv.get("value", true)
		if wv.get(var_name, false) != want_val:
			return {
				"unlocked": false,
				"reason": "Locked (%s required)" % var_name.replace("_", " ").capitalize(),
			}

	var req_item: Variant = mode.get("requires_item", null)
	if typeof(req_item) == TYPE_STRING and not str(req_item).is_empty():
		if not state_sync.has_item(str(req_item)):
			return {
				"unlocked": false,
				"reason": "Requires item: %s" % str(req_item).replace("_", " ").capitalize(),
			}

	var req_min: Variant = mode.get("requires_min_var", null)
	if typeof(req_min) == TYPE_DICTIONARY:
		var min_var := str(req_min.get("var", ""))
		var min_val := int(req_min.get("min", 0))
		var bypass_item := str(req_min.get("bypass_item", ""))
		var current_val := int(wv.get(min_var, 0))
		if current_val < min_val:
			if bypass_item.is_empty() or not state_sync.has_item(bypass_item):
				return {
					"unlocked": false,
					"reason": "Halted: %s below %d (current: %d)" % [min_var.replace("_", " "), min_val, current_val],
				}

	return {"unlocked": true, "reason": "Operational"}


func get_reachable_routes() -> Array[Dictionary]:
	var current_loc := state_sync.get_current_location()
	var current_def := state_sync.get_location_def(current_loc)
	var adjacent: Array = current_def.get("connected_to", [])
	var routes: Array[Dictionary] = []

	for mode in state_sync.catalog.get("transport_modes", []):
		var mode_id := str(mode.get("id", ""))
		var status := get_mode_status(mode_id)
		var destinations: Array = []

		if str(mode.get("routes", "")) == "adjacent":
			for dest in adjacent:
				if str(dest) == "founder_tram_station" and not bool(state_sync.get_world_var("founder_tram_unlocked", false)):
					continue
				if str(dest) == "command_spindle_bridge" and not bool(state_sync.get_world_var("bridge_unlocked", false)) and not bool(state_sync.get_world_var("founder_tram_unlocked", false)):
					continue
				destinations.append(str(dest))
		else:
			var hubs: Array = mode.get("hubs", [])
			if current_loc in hubs:
				for h in hubs:
					if str(h) != current_loc:
						destinations.append(str(h))

		routes.append({
			"mode_id": mode_id,
			"name": str(mode.get("name", mode_id)),
			"icon": str(mode.get("icon", "GO")),
			"description": str(mode.get("description", "")),
			"unlocked": bool(status.get("unlocked", false)),
			"status_reason": str(status.get("reason", "")),
			"destinations": destinations,
		})
	return routes


func travel_to(destination_id: String, mode_id: String) -> Dictionary:
	var status := get_mode_status(mode_id)
	if not bool(status.get("unlocked", false)):
		return {"ok": false, "error": str(status.get("reason", "Mode locked"))}

	var mode: Dictionary = state_sync.transport_modes_by_id.get(mode_id, {})
	var item_used := str(mode.get("requires_item", ""))
	if item_used.is_empty():
		if mode_id == "founder_tram_01" and state_sync.has_item("tram_01_master_fob"):
			item_used = "tram_01_master_fob"
		elif mode_id == "aqueduct_cargo_barge" and state_sync.has_item("barge_guild_seal"):
			item_used = "barge_guild_seal"
		elif state_sync.has_item("bulkhead_override_key"):
			item_used = "bulkhead_override_key"

	var report := traversal_module.travel_via_mode(destination_id, mode_id, item_used)
	state_sync.refresh()
	return report
