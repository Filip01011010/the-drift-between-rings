class_name WorldStateSync
extends Node
## Synchronizes live Rust `ChronicleEngine` state (via `export_save_json` / `import_save_json`)
## with the auxiliary `items_and_transport.json` catalog so all 3D zones, UI drawers,
## inventory, crafting, gifting, and transportation modes read 100% authoritative state.

const AUX_PATH := "res://world/items_and_transport.json"

var catalog: Dictionary = {}
var items_by_id: Dictionary = {}
var recipes_by_id: Dictionary = {}
var transport_modes_by_id: Dictionary = {}
var zone_interactables: Dictionary = {}
var zone_visuals: Dictionary = {}

var _state_cache: Dictionary = {}


func _rt() -> Node:
	if is_inside_tree():
		return get_node_or_null("/root/ChronicleRuntime")
	var loop := Engine.get_main_loop()
	if loop is SceneTree:
		return (loop as SceneTree).root.get_node_or_null("ChronicleRuntime")
	return null


func _ready() -> void:
	load_catalog()


func load_catalog() -> void:
	var f := FileAccess.open(AUX_PATH, FileAccess.READ)
	if f == null:
		push_error("[WorldStateSync] Missing catalog: %s" % AUX_PATH)
		return
	var parsed: Variant = JSON.parse_string(f.get_as_text())
	if typeof(parsed) != TYPE_DICTIONARY:
		push_error("[WorldStateSync] Invalid JSON in %s" % AUX_PATH)
		return
	catalog = parsed
	items_by_id.clear()
	for it in catalog.get("items", []):
		items_by_id[str(it.get("id", ""))] = it
	recipes_by_id.clear()
	for rec in catalog.get("crafting_recipes", []):
		recipes_by_id[str(rec.get("id", ""))] = rec
	transport_modes_by_id.clear()
	for tm in catalog.get("transport_modes", []):
		transport_modes_by_id[str(tm.get("id", ""))] = tm
	zone_interactables = catalog.get("zone_interactables", {})
	zone_visuals = catalog.get("zone_visuals", {})


func refresh() -> Dictionary:
	var rt := _rt()
	if rt == null:
		return _state_cache
	var raw: String = str(rt.call(&"export_save_json"))
	var parsed: Variant = JSON.parse_string(raw)
	if typeof(parsed) == TYPE_DICTIONARY and not parsed.is_empty():
		_state_cache = parsed
	return _state_cache


func get_state() -> Dictionary:
	if _state_cache.is_empty():
		refresh()
	return _state_cache


func get_world_vars() -> Dictionary:
	return get_state().get("world_vars", {})


func get_world_var(var_id: String, fallback: Variant = null) -> Variant:
	var wv := get_world_vars()
	return wv.get(var_id, fallback)


func get_current_location() -> String:
	var loc := str(get_state().get("current_location", ""))
	if loc.is_empty():
		var rt := _rt()
		if rt != null:
			var m: Dictionary = rt.get(&"manifest")
			return str(m.get("starting_location", "agrarian_valley_ring"))
		return "agrarian_valley_ring"
	return loc


func get_inventory() -> Array:
	return get_state().get("inventory", [])


func has_item(item_id: String) -> bool:
	return item_id in get_inventory()


func get_discovered_lore() -> Array:
	return get_state().get("discovered_lore", [])


func get_fired_silent_triggers() -> Array:
	return get_state().get("fired_silent_triggers", [])


func get_triggered_twists() -> Array:
	return get_state().get("triggered_twists", [])


func get_quests() -> Dictionary:
	return get_state().get("quests", {})


func get_journal() -> Array:
	return get_state().get("journal", [])


func get_npc_stats(npc_id: String) -> Dictionary:
	var all_stats: Dictionary = get_state().get("npc_stats", {})
	return all_stats.get(npc_id, {})


func get_location_def(loc_id: String) -> Dictionary:
	for loc in get_all_locations():
		if str(loc.get("id", "")) == loc_id:
			return loc
	return {}


func get_all_locations() -> Array:
	var rt := _rt()
	if rt == null:
		return []
	var m: Dictionary = rt.get(&"manifest")
	return m.get("locations", [])


func get_npc_def(npc_id: String) -> Dictionary:
	var rt := _rt()
	if rt == null:
		return {}
	var cp: Dictionary = rt.get(&"cartridge_preview")
	var social: Dictionary = cp.get("social", {})
	for npc in social.get("npcs", []):
		if str(npc.get("id", "")) == npc_id:
			return npc
	return {}


func get_lore_def(lore_id: String) -> Dictionary:
	var rt := _rt()
	if rt == null:
		return {}
	var cp: Dictionary = rt.get(&"cartridge_preview")
	var lore_block: Dictionary = cp.get("lore", {})
	for node in lore_block.get("nodes", []):
		if str(node.get("id", "")) == lore_id:
			return node
	return {}


func get_lore_edges_for(lore_id: String) -> Array:
	var result: Array = []
	var rt := _rt()
	if rt == null:
		return result
	var cp: Dictionary = rt.get(&"cartridge_preview")
	var lore_block: Dictionary = cp.get("lore", {})
	for edge in lore_block.get("edges", []):
		if str(edge.get("from", "")) == lore_id or str(edge.get("to", "")) == lore_id:
			result.append(edge)
	return result


func get_dialogues_for_npc(npc_id: String) -> Array:
	var result: Array = []
	var rt := _rt()
	if rt == null:
		return result
	var cp: Dictionary = rt.get(&"cartridge_preview")
	for dlg in cp.get("dialogues", []):
		if str(dlg.get("npc_id", "")) == npc_id:
			result.append(dlg)
	return result


func get_zone_interactables(loc_id: String) -> Array:
	return zone_interactables.get(loc_id, [])


func get_zone_visuals(loc_id: String) -> Dictionary:
	return zone_visuals.get(loc_id, {})


func mutate_state_and_sync(mutator: Callable) -> bool:
	var rt := _rt()
	if rt == null:
		return false
	var st := refresh()
	if st.is_empty():
		return false
	var modified: bool = bool(mutator.call(st))
	if not modified:
		return false
	var ok := bool(rt.call(&"import_save_json", JSON.stringify(st)))
	if ok:
		refresh()
	return ok
