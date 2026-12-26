class_name InventorySystem
extends Node
## Interactive Item System: Inspection (lore discovery), Physical World Usage (semantic actions),
## NPC Gifting (multi-axis social changes + ripples), and Cross-Ring Workbench Crafting.

var state_sync: WorldStateSync
var ship_systems: ModShipSystems
var zerog_tether: ModZeroGTether
var hazard_survival: ModHazardSurvival


func _rt() -> Node:
	if is_inside_tree():
		return get_node_or_null("/root/ChronicleRuntime")
	var loop := Engine.get_main_loop()
	if loop is SceneTree:
		return (loop as SceneTree).root.get_node_or_null("ChronicleRuntime")
	return null


func setup(
	sync_ref: WorldStateSync,
	ship_ref: ModShipSystems,
	tether_ref: ModZeroGTether,
	hazard_ref: ModHazardSurvival
) -> void:
	state_sync = sync_ref
	ship_systems = ship_ref
	zerog_tether = tether_ref
	hazard_survival = hazard_ref


func get_owned_item_defs() -> Array[Dictionary]:
	var result: Array[Dictionary] = []
	for item_id in state_sync.get_inventory():
		var def: Dictionary = state_sync.items_by_id.get(str(item_id), {
			"id": str(item_id),
			"name": str(item_id).replace("_", " ").capitalize(),
			"category": "misc",
			"description": "Recovered artifact aboard Ouroboros-9.",
		})
		result.append(def)
	return result


func inspect_item(item_id: String) -> Dictionary:
	var def: Dictionary = state_sync.items_by_id.get(item_id, {})
	if def.is_empty():
		return {"ok": false, "text": "Unknown item."}
	var lore_id := str(def.get("inspect_lore_id", ""))
	var lore_report: Dictionary = {}
	var rt := _rt()
	if not lore_id.is_empty() and rt != null:
		lore_report = rt.call(&"discover_lore", lore_id)
		state_sync.refresh()
	return {
		"ok": true,
		"item": def,
		"lore_id": lore_id,
		"report": lore_report,
		"text": "%s: %s" % [def.get("name", item_id), def.get("description", "")],
	}


func use_item_on_target(item_id: String, target_id: String, verb_override: String = "") -> Dictionary:
	if not state_sync.has_item(item_id):
		return {"ok": false, "error": "You do not carry '%s'." % item_id}
	var def: Dictionary = state_sync.items_by_id.get(item_id, {})
	var verb := verb_override if not verb_override.is_empty() else str(def.get("action_verb", ""))
	if verb.is_empty():
		return {"ok": false, "error": "%s cannot be used directly on a physical target." % def.get("name", item_id)}

	var rep: Dictionary = {}
	match verb:
		"KILL_SUNLAMP":
			rep = ship_systems.kill_sunlamp(target_id, item_id)
		"REROUTE_VALVE":
			rep = ship_systems.reroute_valve(target_id, item_id)
		"ALIGN_PRISM":
			rep = ship_systems.align_prism(target_id, item_id)
		"TUNE_RELAY":
			rep = ship_systems.tune_relay(target_id, item_id)
		"DEFROST_CRYO":
			rep = ship_systems.defrost_cryo_pod(target_id, item_id)
		"STABILIZE_CRYO":
			rep = ship_systems.stabilize_cryo(target_id, item_id)
		"SPLICE_BLACKBOX":
			rep = ship_systems.splice_blackbox(target_id, item_id)
		"DAMPEN_THRUSTER":
			rep = ship_systems.dampen_thruster(target_id, item_id)
		"UNLOCK_VAULT":
			rep = ship_systems.unlock_vault(target_id, item_id)
		"RING_MILL_BELL":
			rep = ship_systems.ring_mill_bell(target_id, item_id)
		"PLAY_EARTH_MUSIC":
			rep = ship_systems.play_earth_music(target_id, item_id)
		"OVERRIDE_BRIDGE":
			rep = ship_systems.override_bridge(target_id, item_id)
		"TETHER_SALVAGE":
			rep = zerog_tether.tether_salvage(target_id, item_id)
		"CHART_PARALLAX":
			rep = zerog_tether.chart_parallax(target_id, item_id)
		"IGNITE_SKIFF":
			rep = zerog_tether.ignite_skiff(target_id, item_id)
		"BROADCAST_BEACON":
			rep = zerog_tether.broadcast_beacon(target_id, item_id)
		"ALIGN_DOCK_LASER":
			rep = zerog_tether.align_dock_laser(target_id, item_id)
		"STABILIZE_HAZARD":
			rep = hazard_survival.stabilize_hazard(target_id, item_id)
		_:
			var rt := _rt()
			if rt != null:
				rep = rt.call(&"emit_action", verb, target_id, item_id)

	state_sync.refresh()
	return {"ok": true, "report": rep}


func gift_item_to_npc(item_id: String, npc_id: String) -> Dictionary:
	if not state_sync.has_item(item_id):
		return {"ok": false, "error": "Item not in inventory."}
	var def: Dictionary = state_sync.items_by_id.get(item_id, {})
	var affinities: Dictionary = def.get("gift_affinities", {})
	var effect: Dictionary = affinities.get(npc_id, {"axis": "trust", "delta": 5})
	var axis := str(effect.get("axis", "trust"))
	var delta := int(effect.get("delta", 5))
	var consume := str(def.get("category", "")) == "trade_good"

	var ok := state_sync.mutate_state_and_sync(func(st: Dictionary) -> bool:
		var npc_stats: Dictionary = st.get("npc_stats", {})
		if not npc_stats.has(npc_id):
			return false
		var cur_npc: Dictionary = npc_stats[npc_id]
		var prev := int(cur_npc.get(axis, 0))
		cur_npc[axis] = clampi(prev + delta, -100, 100)
		npc_stats[npc_id] = cur_npc
		st["npc_stats"] = npc_stats
		if consume:
			var inv: Array = st.get("inventory", [])
			inv.erase(item_id)
			st["inventory"] = inv
		var journal: Array = st.get("journal", [])
		journal.append("Gifted %s to %s (%s %+d)." % [def.get("name", item_id), npc_id, axis, delta])
		st["journal"] = journal
		return true
	)

	var rt := _rt()
	var rep: Dictionary = rt.call(&"emit_action", "GIFT_ITEM", npc_id, item_id) if rt != null else {}
	state_sync.refresh()
	return {
		"ok": ok,
		"axis": axis,
		"delta": delta,
		"consumed": consume,
		"report": rep,
	}


func get_available_recipes() -> Array[Dictionary]:
	var loc := state_sync.get_current_location()
	var results: Array[Dictionary] = []
	for rec in state_sync.catalog.get("crafting_recipes", []):
		var benches: Array = rec.get("workbench_locations", [])
		var at_bench := benches.is_empty() or (loc in benches)
		var can_craft := at_bench
		for ing in rec.get("ingredients", []):
			if not state_sync.has_item(str(ing)):
				can_craft = false
				break
		var entry: Dictionary = rec.duplicate(true)
		entry["at_bench"] = at_bench
		entry["can_craft"] = can_craft
		results.append(entry)
	return results


func craft_recipe(recipe_id: String) -> Dictionary:
	var rec: Dictionary = state_sync.recipes_by_id.get(recipe_id, {})
	if rec.is_empty():
		return {"ok": false, "error": "Unknown recipe."}
	var loc := state_sync.get_current_location()
	var benches: Array = rec.get("workbench_locations", [])
	if not benches.is_empty() and not (loc in benches):
		return {"ok": false, "error": "Requires workbench at: %s" % ", ".join(benches)}

	for ing in rec.get("ingredients", []):
		if not state_sync.has_item(str(ing)):
			return {"ok": false, "error": "Missing ingredient: %s" % str(ing)}

	var output_item := str(rec.get("output_item", ""))
	var keep_tools: Array = rec.get("keep_tools", [])
	var ok := state_sync.mutate_state_and_sync(func(st: Dictionary) -> bool:
		var inv: Array = st.get("inventory", [])
		for ing in rec.get("ingredients", []):
			if not (str(ing) in keep_tools):
				inv.erase(str(ing))
		if not (output_item in inv):
			inv.append(output_item)
		st["inventory"] = inv
		var journal: Array = st.get("journal", [])
		journal.append("Crafted %s at %s." % [output_item.replace("_", " ").capitalize(), loc])
		st["journal"] = journal
		return true
	)
	var rt := _rt()
	var rep: Dictionary = rt.call(&"emit_action", "CRAFT_ITEM", output_item, recipe_id) if rt != null else {}
	state_sync.refresh()
	return {"ok": ok, "output_item": output_item, "report": rep}
