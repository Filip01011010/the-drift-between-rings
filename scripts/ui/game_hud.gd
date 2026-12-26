class_name GameHUD
extends Control
## Interactive Mobile-First Drawer HUD for The Drift Between Rings.
## Supports Zone interactables, multi-topic NPC branching dialogues & gifting, Quests/Storylets,
## 6-Mode Transit Network, 48 Interactive Items & 14 Crafting Recipes, 113-Node Lore Codex,
## and live 5-Faction / 16-Zone World Evolution Dashboard.

signal refresh_requested()
signal log_message(bbcode_text: String)

var state_sync: WorldStateSync
var transport_sys: TransportSystem
var inventory_sys: InventorySystem
var hazard_mod: ModHazardSurvival

var equipped_item_id: String = "breaker_wrench"
var active_tab: String = "zone"
var active_dialogue_npc: String = ""
var active_dialogue_node: Dictionary = {}

var _telemetry_label: Label
var _tab_bar: HBoxContainer
var _content_box: VBoxContainer
var _scroll: ScrollContainer


func _rt() -> Node:
	if is_inside_tree():
		return get_node_or_null("/root/ChronicleRuntime")
	var loop := Engine.get_main_loop()
	if loop is SceneTree:
		return (loop as SceneTree).root.get_node_or_null("ChronicleRuntime")
	return null


func setup(
	sync_ref: WorldStateSync,
	transport_ref: TransportSystem,
	inv_ref: InventorySystem,
	hazard_ref: ModHazardSurvival
) -> void:
	state_sync = sync_ref
	transport_sys = transport_ref
	inventory_sys = inv_ref
	hazard_mod = hazard_ref
	_build_ui_layout()


func _build_ui_layout() -> void:
	name = "InteractiveDrawerHUD"
	set_anchors_preset(Control.PRESET_FULL_RECT)
	mouse_filter = Control.MOUSE_FILTER_IGNORE

	var tel_panel := PanelContainer.new()
	tel_panel.anchor_left = 0.0
	tel_panel.anchor_right = 1.0
	tel_panel.offset_left = 16.0
	tel_panel.offset_top = 56.0
	tel_panel.offset_right = -16.0
	tel_panel.offset_bottom = 92.0
	add_child(tel_panel)

	_telemetry_label = Label.new()
	_telemetry_label.text = "Telemetry initializing..."
	_telemetry_label.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	tel_panel.add_child(_telemetry_label)

	var drawer := PanelContainer.new()
	drawer.anchor_left = 0.0
	drawer.anchor_top = 0.0
	drawer.anchor_bottom = 1.0
	drawer.offset_left = 16.0
	drawer.offset_top = 100.0
	drawer.offset_right = 490.0
	drawer.offset_bottom = -70.0
	add_child(drawer)

	var vbox := VBoxContainer.new()
	vbox.add_theme_constant_override("separation", 8)
	drawer.add_child(vbox)

	_tab_bar = HBoxContainer.new()
	_tab_bar.add_theme_constant_override("separation", 3)
	vbox.add_child(_tab_bar)

	var tabs := [
		["zone", "Zone"],
		["npcs", "NPCs"],
		["quests", "Quests"],
		["transit", "Transit"],
		["items", "Items"],
		["lore", "Codex"],
		["world", "World"],
	]
	for t in tabs:
		var btn := Button.new()
		btn.text = t[1]
		btn.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		var tab_id: String = t[0]
		btn.pressed.connect(func():
			active_tab = tab_id
			active_dialogue_node = {}
			render()
		)
		_tab_bar.add_child(btn)

	_scroll = ScrollContainer.new()
	_scroll.size_flags_vertical = Control.SIZE_EXPAND_FILL
	vbox.add_child(_scroll)

	_content_box = VBoxContainer.new()
	_content_box.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_content_box.add_theme_constant_override("separation", 6)
	_scroll.add_child(_content_box)


func open_tab(tab_id: String) -> void:
	active_tab = tab_id
	render()


func open_npc_interaction(npc_id: String, specific_tree_id: String = "") -> void:
	active_tab = "npcs"
	active_dialogue_npc = npc_id
	var rt := _rt()
	if rt == null:
		render()
		return
	if not specific_tree_id.is_empty():
		var started: Variant = rt.call(&"start_dialogue", specific_tree_id)
		if typeof(started) == TYPE_DICTIONARY and not started.is_empty():
			active_dialogue_node = started
		else:
			log_message.emit("[color=orange]That topic requires different world conditions or lore.[/color]")
	else:
		var dlgs := state_sync.get_dialogues_for_npc(npc_id)
		for d in dlgs:
			var started: Variant = rt.call(&"start_dialogue", str(d.get("id", "")))
			if typeof(started) == TYPE_DICTIONARY and not started.is_empty():
				active_dialogue_node = started
				break
	render()


func render() -> void:
	if state_sync == null or _content_box == null:
		return
	state_sync.refresh()
	_update_telemetry_bar()

	for child in _content_box.get_children():
		child.queue_free()

	match active_tab:
		"zone":
			_render_zone_tab()
		"npcs":
			_render_npcs_tab()
		"quests":
			_render_quests_tab()
		"transit":
			_render_transit_tab()
		"items":
			_render_items_tab()
		"lore":
			_render_lore_tab()
		"world":
			_render_world_tab()


func _update_telemetry_bar() -> void:
	var loc_id := state_sync.get_current_location()
	var loc_def := state_sync.get_location_def(loc_id)
	var vis := state_sync.get_zone_visuals(loc_id)
	var wv := state_sync.get_world_vars()
	var hazards := hazard_mod.get_active_hazards(wv)
	var hazard_str := " | " + hazards[0] if not hazards.is_empty() else ""
	_telemetry_label.text = "%s (%s) | Act %d [%s] | W:%d H:%d Hull:%d Air:%d Morale:%d Brake:%d%%%s" % [
		str(loc_def.get("name", loc_id)),
		str(vis.get("gravity", "")),
		int(wv.get("story_act", 1)),
		str(wv.get("world_era", "drifting")).to_upper(),
		int(wv.get("agrarian_water_pressure", 55)),
		int(wv.get("reactor_heat", 40)),
		int(wv.get("hull_integrity", 78)),
		int(wv.get("air_recycler_purity", 72)),
		int(wv.get("ring_morale_index", 50)),
		int(wv.get("braking_progress", 28)),
		hazard_str,
	]


func _render_zone_tab() -> void:
	var loc_id := state_sync.get_current_location()
	var loc_def := state_sync.get_location_def(loc_id)
	_add_header(str(loc_def.get("name", loc_id)))
	_add_body(str(loc_def.get("description", "")))
	_add_body("Equipped Tool/Item: %s (change in Items tab)" % equipped_item_id.replace("_", " ").capitalize())

	_add_header("Local Ship Systems & Lore Clues")
	for entry in state_sync.get_zone_interactables(loc_id):
		var kind := str(entry.get("kind", "lore"))
		var btn := Button.new()
		btn.alignment = HORIZONTAL_ALIGNMENT_LEFT
		if kind == "system":
			var verb := str(entry.get("verb", ""))
			var target_id := str(entry.get("id", ""))
			var def_item := str(entry.get("default_item", equipped_item_id))
			var use_item := equipped_item_id if state_sync.has_item(equipped_item_id) else def_item
			btn.text = "[SYSTEM] %s (Use: %s)" % [str(entry.get("label", target_id)), use_item.replace("_", " ").capitalize()]
			btn.pressed.connect(func():
				var res := inventory_sys.use_item_on_target(use_item, target_id, verb)
				if not bool(res.get("ok", false)):
					log_message.emit("[color=orange]%s[/color]" % str(res.get("error", "Cannot use item.")))
				refresh_requested.emit()
			)
		else:
			var lore_id := str(entry.get("lore_id", ""))
			var already := lore_id in state_sync.get_discovered_lore()
			btn.text = "[LORE%s] Inspect: %s" % [" - READ" if already else "", str(entry.get("label", lore_id))]
			btn.pressed.connect(func():
				var rt := _rt()
				if rt != null:
					rt.call(&"discover_lore", lore_id)
				var node := state_sync.get_lore_def(lore_id)
				log_message.emit("[b]Lore Discovered: %s[/b]\n[i]\"%s\"[/i]" % [
					str(node.get("title", lore_id)),
					str(node.get("excerpt", "")),
				])
				refresh_requested.emit()
			)
		_content_box.add_child(btn)
		if not str(entry.get("hint", "")).is_empty():
			_add_body("   Hint: %s" % str(entry.get("hint", "")))


func _render_npcs_tab() -> void:
	var rt := _rt()
	if not active_dialogue_node.is_empty():
		var speaker_id := str(active_dialogue_node.get("speaker_npc", active_dialogue_npc))
		var speaker_def := state_sync.get_npc_def(speaker_id)
		_add_header("Dialogue: %s" % str(speaker_def.get("name", speaker_id)))
		_add_body("\"%s\"" % str(active_dialogue_node.get("text", "")))
		for opt in active_dialogue_node.get("options", []):
			var opt_id := str(opt.get("id", ""))
			var btn := Button.new()
			btn.alignment = HORIZONTAL_ALIGNMENT_LEFT
			btn.text = "> " + str(opt.get("label", opt_id))
			btn.pressed.connect(func():
				if rt != null:
					var res: Dictionary = rt.call(&"choose_dialogue_option", opt_id)
					var next_dlg: Variant = res.get("dialogue", null)
					if typeof(next_dlg) == TYPE_DICTIONARY and not next_dlg.is_empty():
						active_dialogue_node = next_dlg
					else:
						active_dialogue_node = {}
				refresh_requested.emit()
			)
			_content_box.add_child(btn)
		var back_btn := Button.new()
		back_btn.text = "End Conversation"
		back_btn.pressed.connect(func():
			active_dialogue_node = {}
			render()
		)
		_content_box.add_child(back_btn)
		return

	var loc_id := state_sync.get_current_location()
	var slot := str(rt.get(&"current_time_slot")) if rt != null else ""
	var npcs: Array = rt.call(&"get_scheduled_npcs_for_location", loc_id) if rt != null else []
	_add_header("NPCs Present (%s)" % slot)
	if npcs.is_empty():
		_add_body("No one is scheduled at this deck during %s. Advance time or check the World tab to see where NPCs are." % slot)
		return

	for npc in npcs:
		var npc_id := str(npc.get("id", ""))
		var stats: Dictionary = state_sync.get_npc_stats(npc_id)
		var npc_def := state_sync.get_npc_def(npc_id)
		_add_header("%s — %s" % [str(npc.get("name", npc_id)), str(npc.get("role", ""))])
		_add_body(str(npc_def.get("bio", "")))
		_add_body("Solidarity:%d | Trust:%d | Tech:%d | Fear:%d | Loyalty:%d" % [
			int(stats.get("solidarity", 0)),
			int(stats.get("trust", 0)),
			int(stats.get("tech_literacy", 0)),
			int(stats.get("fear", 0)),
			int(stats.get("loyalty", 0)),
		])

		# Show every available dialogue topic for this NPC (including world-evolving follow-ups!)
		var dlgs := state_sync.get_dialogues_for_npc(npc_id)
		for d in dlgs:
			var d_id := str(d.get("id", ""))
			var d_title := str(d.get("title", "Talk"))
			var t_btn := Button.new()
			t_btn.alignment = HORIZONTAL_ALIGNMENT_LEFT
			t_btn.text = "Talk: %s" % d_title
			t_btn.pressed.connect(func(): open_npc_interaction(npc_id, d_id))
			_content_box.add_child(t_btn)

		var gift_btn := Button.new()
		gift_btn.text = "Gift Equipped: %s" % equipped_item_id.replace("_", " ").capitalize()
		gift_btn.disabled = not state_sync.has_item(equipped_item_id)
		gift_btn.pressed.connect(func():
			var res := inventory_sys.gift_item_to_npc(equipped_item_id, npc_id)
			if bool(res.get("ok", false)):
				log_message.emit("[color=lightgreen]Gifted %s to %s (%s %+d)[/color]" % [
					equipped_item_id.replace("_", " ").capitalize(),
					str(npc.get("name", npc_id)),
					str(res.get("axis", "trust")),
					int(res.get("delta", 0)),
				])
			refresh_requested.emit()
		)
		_content_box.add_child(gift_btn)


func _render_quests_tab() -> void:
	var rt := _rt()
	var fired := state_sync.get_fired_silent_triggers()
	var twists := state_sync.get_triggered_twists()
	var cp: Dictionary = rt.get(&"cartridge_preview") if rt != null else {}
	var total_trigs: int = cp.get("silent_triggers", []).size()
	var total_twists: int = cp.get("plot_twists", []).size()

	_add_header("Story & World Progression")
	_add_body("Hidden Lore Protocols Awakened: %d / %d | Dormant Plot Twists Revealed: %d / %d" % [
		fired.size(), total_trigs, twists.size(), total_twists
	])

	var storylets: Array = rt.call(&"available_storylets") if rt != null else []
	_add_header("Available Quests, Crises & Expeditions (%d)" % storylets.size())
	if storylets.is_empty():
		_add_body("Explore zones, build NPC social status, inspect lore clues, or advance time to unlock new storylets.")
	for st in storylets:
		var st_id := str(st.get("id", ""))
		_add_header(str(st.get("title", st_id)))
		_add_body(str(st.get("prompt", "")))
		for choice in st.get("choices", []):
			var ch_id := str(choice.get("id", ""))
			var btn := Button.new()
			btn.alignment = HORIZONTAL_ALIGNMENT_LEFT
			btn.text = "> " + str(choice.get("label", ch_id))
			btn.pressed.connect(func():
				if rt != null:
					rt.call(&"choose_storylet", st_id, ch_id)
				refresh_requested.emit()
			)
			_content_box.add_child(btn)

	var quests := state_sync.get_quests()
	if not quests.is_empty():
		_add_header("Quest Journal")
		for q_id in quests.keys():
			_add_body("• %s: [%s]" % [str(q_id).replace("_", " ").capitalize(), str(quests[q_id]).to_upper()])


func _render_transit_tab() -> void:
	_add_header("Ouroboros-9 Transportation Network (6 Modes)")
	var routes := transport_sys.get_reachable_routes()
	for mode in routes:
		var unlocked := bool(mode.get("unlocked", false))
		var dests: Array = mode.get("destinations", [])
		_add_header("[%s] %s — %s" % [
			str(mode.get("icon", "GO")),
			str(mode.get("name", "")),
			"ONLINE" if unlocked else str(mode.get("status_reason", "LOCKED")),
		])
		_add_body(str(mode.get("description", "")))
		if unlocked and not dests.is_empty():
			var mode_id := str(mode.get("mode_id", ""))
			for dest_id in dests:
				var loc_def := state_sync.get_location_def(str(dest_id))
				var btn := Button.new()
				btn.alignment = HORIZONTAL_ALIGNMENT_LEFT
				btn.text = "Travel -> %s" % str(loc_def.get("name", dest_id))
				btn.pressed.connect(func():
					var res := transport_sys.travel_to(str(dest_id), mode_id)
					if not bool(res.get("ok", false)):
						log_message.emit("[color=orange]%s[/color]" % str(res.get("error", "Transit blocked.")))
					refresh_requested.emit()
				)
				_content_box.add_child(btn)
		elif unlocked:
			_add_body("   (No terminal for this mode at your current deck.)")


func _render_items_tab() -> void:
	_add_header("Interactive Inventory (%d Carried)" % state_sync.get_inventory().size())
	for item_def in inventory_sys.get_owned_item_defs():
		var item_id := str(item_def.get("id", ""))
		var is_eq := item_id == equipped_item_id
		_add_body("• %s [%s]%s — %s" % [
			str(item_def.get("name", item_id)),
			str(item_def.get("category", "item")).to_upper(),
			" (EQUIPPED)" if is_eq else "",
			str(item_def.get("description", "")),
		])
		var row := HBoxContainer.new()
		var eq_btn := Button.new()
		eq_btn.text = "Equipped" if is_eq else "Equip"
		eq_btn.disabled = is_eq
		eq_btn.pressed.connect(func():
			equipped_item_id = item_id
			render()
		)
		row.add_child(eq_btn)

		var insp_btn := Button.new()
		insp_btn.text = "Inspect for Lore"
		insp_btn.pressed.connect(func():
			var res := inventory_sys.inspect_item(item_id)
			log_message.emit("[b]Inspected %s:[/b] %s" % [str(item_def.get("name", item_id)), str(res.get("text", ""))])
			refresh_requested.emit()
		)
		row.add_child(insp_btn)
		_content_box.add_child(row)

	_add_header("Ring Workbench Crafting (%d Recipes)" % state_sync.catalog.get("crafting_recipes", []).size())
	for rec in inventory_sys.get_available_recipes():
		var rec_id := str(rec.get("id", ""))
		var can := bool(rec.get("can_craft", false))
		var btn := Button.new()
		btn.alignment = HORIZONTAL_ALIGNMENT_LEFT
		btn.disabled = not can
		btn.text = "Craft: %s (Needs: %s)" % [
			str(rec.get("name", rec_id)),
			", ".join(rec.get("ingredients", [])),
		]
		btn.pressed.connect(func():
			var res := inventory_sys.craft_recipe(rec_id)
			if bool(res.get("ok", false)):
				log_message.emit("[color=cyan]Crafted %s![/color]" % str(res.get("output_item", "")))
			refresh_requested.emit()
		)
		_content_box.add_child(btn)


func _render_lore_tab() -> void:
	var rt := _rt()
	var cp: Dictionary = rt.get(&"cartridge_preview") if rt != null else {}
	var total_lore: int = cp.get("lore", {}).get("nodes", []).size()
	var discovered := state_sync.get_discovered_lore()
	_add_header("Canonical Lore Codex (%d / %d Discovered)" % [discovered.size(), total_lore])
	for lore_id in discovered:
		var node := state_sync.get_lore_def(str(lore_id))
		_add_header("%s [%s]" % [str(node.get("title", lore_id)), str(node.get("kind", "lore")).to_upper()])
		_add_body(str(node.get("summary", "")))
		if not str(node.get("excerpt", "")).is_empty():
			_add_body("   \"%s\"" % str(node.get("excerpt", "")))
		var edges := state_sync.get_lore_edges_for(str(lore_id))
		for e in edges:
			if str(e.get("from", "")) == str(lore_id):
				_add_body("   -> [%s] %s" % [str(e.get("kind", "")), str(e.get("note", ""))])


func _render_world_tab() -> void:
	var rt := _rt()
	var wv := state_sync.get_world_vars()
	var slot := str(rt.get(&"current_time_slot")) if rt != null else "sun_cycle_on"
	var cp: Dictionary = rt.get(&"cartridge_preview") if rt != null else {}

	_add_header("Ouroboros-9 World Evolution & Milestones")
	_add_body("Era: %s | Act: %d | Days to Capture: %d | Harvest Yield: %d | Morale: %d" % [
		str(wv.get("world_era", "drifting")).to_upper(),
		int(wv.get("story_act", 1)),
		int(wv.get("days_to_orbital_capture", 42)),
		int(wv.get("valley_harvest_yield", 60)),
		int(wv.get("ring_morale_index", 50)),
	])
	var milestones := [
		["founder_tram_unlocked", "Founder Tram 01 Online"],
		["skiff_moth_unlocked", "EVA Skiff Moth-04 Operational"],
		["barge_routes_open", "Aqueduct Cargo Barges Open"],
		["conservatory_bloomed", "Conservatory Blooming"],
		["helmsman_awake", "Vesper-0 Helmsman Awake"],
		["cryo_saint_awake", "Dr. Elena Vance Awakened"],
		["cryo_chorus_stabilized", "599 Cryo Sleepers Stabilized"],
		["schism_truth_public", "Year 340 Cover-Up Public"],
		["thruster_4_stabilized", "Thruster Bell 4 Stabilized"],
		["thalassa_signal_confirmed", "Thalassa-IV Radio Contact"],
		["orbital_corridor_locked", "Ariadne Laser Corridor Locked"],
		["earth_songs_broadcast", "2194 Earth Songs Broadcast"],
		["ring_treaty_signed", "Three-Ring Accord Ratified"],
	]
	for ms in milestones:
		var on := bool(wv.get(ms[0], false))
		_add_body("  [%s] %s" % ["DONE" if on else "----", ms[1]])

	_add_header("5-Faction Standing Overview")
	var npcs_all: Array = cp.get("social", {}).get("npcs", [])
	for fac in cp.get("manifest", {}).get("factions", []):
		var fid := str(fac.get("id", ""))
		var count := 0
		var sum_sol := 0
		var sum_trust := 0
		for n in npcs_all:
			if str(n.get("faction_id", "")) == fid:
				var st := state_sync.get_npc_stats(str(n.get("id", "")))
				sum_sol += int(st.get("solidarity", 0))
				sum_trust += int(st.get("trust", 0))
				count += 1
		if count > 0:
			_add_body("• %s (%d NPCs) — Avg Solidarity:%d | Avg Trust:%d" % [
				str(fac.get("name", fid)), count, int(sum_sol / count), int(sum_trust / count)
			])

	_add_header("Live 16-Zone NPC Schedule Directory (%s)" % slot)
	for loc in state_sync.get_all_locations():
		var lid := str(loc.get("id", ""))
		var here_names: Array[String] = []
		for n in npcs_all:
			var sched: Dictionary = n.get("schedule", {})
			var active_loc := str(sched.get(slot, n.get("location_id", "")))
			if active_loc == lid:
				here_names.append(str(n.get("name", "")))
		if not here_names.is_empty():
			_add_body("• %s: %s" % [str(loc.get("name", lid)), ", ".join(here_names)])


func _add_header(text: String) -> void:
	var lbl := Label.new()
	lbl.text = text
	lbl.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	lbl.add_theme_color_override("font_color", Color(0.98, 0.86, 0.48))
	_content_box.add_child(lbl)


func _add_body(text: String) -> void:
	var lbl := Label.new()
	lbl.text = text
	lbl.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	lbl.add_theme_color_override("font_color", Color(0.88, 0.92, 0.96))
	_content_box.add_child(lbl)
