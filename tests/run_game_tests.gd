extends SceneTree
## Comprehensive 16-Part Godot 4.7.2 + Live Native Rust GDExtension End-to-End Test Suite
## for The Drift Between Rings (Expanded Edition).
## Run with: godot --headless --path . -s res://tests/run_game_tests.gd

func _init() -> void:
	call_deferred("_run")


func _run() -> void:
	var failures: Array[String] = []
	var scene: PackedScene = load("res://scenes/main.tscn")
	if scene == null:
		failures.append("Failed to load res://scenes/main.tscn")
	else:
		var inst: Node = scene.instantiate()
		root.add_child(inst)
		await process_frame

		var runtime := root.get_node_or_null("ChronicleRuntime")
		if runtime == null or not runtime.is_native_rust_active():
			failures.append("Native Rust GDExtension (ChronicleWorldNode) must be active!")
		if runtime.active_world_id != "the_drift_between_rings":
			failures.append("Expected world_id 'the_drift_between_rings', got '%s'" % runtime.active_world_id)

		var sync: WorldStateSync = inst.state_sync
		var transit: TransportSystem = inst.transport_system
		var inv: InventorySystem = inst.inventory_system
		var hud: GameHUD = inst.game_hud

		# 1. Verify full expanded cartridge counts
		if sync.get_all_locations().size() != 16:
			failures.append("Expected 16 locations, got %d" % sync.get_all_locations().size())
		if sync.items_by_id.size() != 48:
			failures.append("Expected 48 interactive items, got %d" % sync.items_by_id.size())
		if sync.recipes_by_id.size() != 14:
			failures.append("Expected 14 crafting recipes, got %d" % sync.recipes_by_id.size())
		if sync.transport_modes_by_id.size() != 6:
			failures.append("Expected 6 transportation modes, got %d" % sync.transport_modes_by_id.size())

		# 2. Verify Founder Tram 01 is LOCKED before hidden lore trigger
		if bool(transit.get_mode_status("founder_tram_01").get("unlocked", true)):
			failures.append("Founder Tram 01 should be locked before silent_founder_tram triggers")

		# 3. Interactive Item Inspection -> discovers outer_hull_placard lore clue
		var insp := inv.inspect_item("breaker_wrench")
		if not bool(insp.get("ok", false)) or not ("outer_hull_placard" in sync.get_discovered_lore()):
			failures.append("Inspecting breaker_wrench should discover lore 'outer_hull_placard'")

		# 4. Hidden Lore Silent Quest #1 (Intentional): Blackout Calibration Tram 01 -> Plot Twist #1
		runtime.set_time_slot("dusk_calibration")
		var tram_rep: Dictionary = inv.use_item_on_target("breaker_wrench", "sunlamp_3", "KILL_SUNLAMP").get("report", {})
		var trigs: Array = tram_rep.get("silent_triggers", [])
		if trigs.size() != 1 or trigs[0].get("mode") != "Intentional":
			failures.append("Expected Intentional Silent Trigger 'Blackout Calibration: Tram 01', got: %s" % str(trigs))
		if not ("twist_braking_pact" in tram_rep.get("revealed_twists", [])):
			failures.append("Expected Plot Twist 'twist_braking_pact' to fire")

		# 5. Founder Tram 01 unlocks and transports player to Fusion Spine
		if not bool(transit.get_mode_status("founder_tram_01").get("unlocked", false)):
			failures.append("Founder Tram 01 should unlock immediately after silent_founder_tram")
		var travel_rep := transit.travel_to("fusion_spine_monastery", "founder_tram_01")
		if not bool(travel_rep.get("ok", false)) or sync.get_current_location() != "fusion_spine_monastery":
			failures.append("Expected Founder Tram 01 to move player to fusion_spine_monastery")

		# 6. Dynamic NPC Daily Schedule + Multi-Topic World-Evolving Branching Dialogue
		var npcs_at_dusk: Array = runtime.get_scheduled_npcs_for_location("fusion_spine_monastery")
		for n in npcs_at_dusk:
			if str(n.get("id", "")) == "preceptor_orin":
				failures.append("Preceptor Orin should be secretly at outer_hull_catwalk during dusk_calibration")
		runtime.set_time_slot("sun_cycle_on")
		var dlg_start: Variant = runtime.start_dialogue("orin_spine_audience")
		if typeof(dlg_start) != TYPE_DICTIONARY or str(dlg_start.get("node_id", "")) != "open":
			failures.append("Failed to start orin_spine_audience branching dialogue")
		var dlg_step: Dictionary = runtime.choose_dialogue_option("mention_braking")
		var next_node: Variant = dlg_step.get("dialogue", null)
		if typeof(next_node) != TYPE_DICTIONARY or str(next_node.get("node_id", "")) != "dusk_reply":
			failures.append("Expected branching dialogue to advance to 'dusk_reply'")
		runtime.choose_dialogue_option("leave_thoughtful")
		# Verify world-evolving post-Tram 01 dialogue unlocked for Preceptor Orin!
		var post_tram_dlg: Variant = runtime.start_dialogue("orin_post_tram_reflection")
		if typeof(post_tram_dlg) != TYPE_DICTIONARY or str(post_tram_dlg.get("node_id", "")) != "open":
			failures.append("Expected world-evolving dialogue 'orin_post_tram_reflection' to unlock after Tram 01")
		runtime.choose_dialogue_option("propose_accord")

		# 7. World-Changing Choice -> Delayed World Ripple + State-of-the-World Crisis Quest
		transit.travel_to("agrarian_valley_ring", "founder_tram_01")
		runtime.choose_storylet("valve_pressure_crisis", "divert_to_valley")
		sync.refresh()
		if int(sync.get_world_var("reactor_heat", 0)) < 65:
			failures.append("Expected divert_to_valley to push reactor_heat >= 65")
		var avail_ids: Array[String] = []
		for st in runtime.available_storylets():
			avail_ids.append(str(st.get("id", "")))
		if not ("world_crisis_spine_meltdown" in avail_ids):
			failures.append("Expected world-state crisis 'world_crisis_spine_meltdown' to unlock")
		var water_before_ripple := int(sync.get_world_var("agrarian_water_pressure", 0))
		runtime.advance_day()
		sync.refresh()
		if int(sync.get_world_var("agrarian_water_pressure", 0)) >= water_before_ripple:
			failures.append("Expected 1-day delayed reactor_overheat_ripple to lower agrarian_water_pressure")

		# 8. Hidden Lore Silent Quest #2 (Accidental Mode): Conservatory Bloom
		transit.travel_to("shattered_conservatory", "bulkhead_footway")
		sync.mutate_state_and_sync(func(st: Dictionary) -> bool:
			var arr: Array = st.get("inventory", [])
			for it in [
				"sunlamp_prism_lens",
				"bronze_mill_clapper",
				"valve_torque_key",
				"refined_coolant_vial",
				"micrometeor_alloy_ingot",
				"quartz_lens_blank",
				"thermal_ceramic_coil",
				"earth_music_cylinder",
				"radio_beacon_transponder",
				"cryo_defrost_key",
			]:
				if not (it in arr):
					arr.append(it)
			st["inventory"] = arr
			return true
		)
		runtime.set_time_slot("sun_cycle_on")
		var bloom_trigs: Array = inv.use_item_on_target("sunlamp_prism_lens", "conservatory_skylight", "ALIGN_PRISM").get("report", {}).get("silent_triggers", [])
		if bloom_trigs.size() != 1 or bloom_trigs[0].get("mode") != "Accidental":
			failures.append("Expected Accidental Silent Trigger 'The Forgotten Conservatory Bloom'")

		# 9. Ordered 2-Step Cross-Location Hidden Lore Quest #13: The Sunken Mill Bell -> Plot Twist #7!
		runtime.discover_lore("mill_bell_ballad")
		transit.travel_to("terrace_aqueducts", "bulkhead_footway")
		runtime.set_time_slot("mid_shift")
		inv.use_item_on_target("bronze_mill_clapper", "aqueduct_mill_bell", "RING_MILL_BELL")
		transit.travel_to("sunken_granary", "bulkhead_footway")
		var mill_rep: Dictionary = inv.use_item_on_target("valve_torque_key", "granary_floodgate", "REROUTE_VALVE").get("report", {})
		var mill_trigs: Array = mill_rep.get("silent_triggers", [])
		if mill_trigs.size() != 1 or mill_trigs[0].get("mode") != "Intentional":
			failures.append("Expected 2-step Intentional Silent Trigger 'The Sunken Mill Bell', got: %s" % str(mill_trigs))
		if not ("twist_rebel_floodgate" in mill_rep.get("revealed_twists", [])):
			failures.append("Expected Plot Twist #7 'twist_rebel_floodgate' to fire after Sunken Mill Bell")

		# 10. Hidden Lore Quest #14: Lullaby of the Six Hundred (Stabilize 599 Cryo Pods) + Pod #07 Awakening
		transit.travel_to("cryo_reliquary", "bulkhead_footway")
		runtime.discover_lore("cryo_thermal_chart")
		runtime.set_time_slot("night_dim")
		var cryo_rep: Dictionary = inv.use_item_on_target("refined_coolant_vial", "cryo_manifold_b", "STABILIZE_CRYO").get("report", {})
		if cryo_rep.get("silent_triggers", []).size() != 1 or not bool(sync.get_world_var("cryo_chorus_stabilized", false)):
			failures.append("Expected Silent Trigger #14 'Lullaby of the Six Hundred' to stabilize cryo pods")
		runtime.set_time_slot("dusk_calibration")
		inv.use_item_on_target("cryo_defrost_key", "cryo_pod_07", "DEFROST_CRYO")
		if not bool(sync.get_world_var("cryo_saint_awake", false)):
			failures.append("Expected Dr. Elena Vance (Pod #07) to awaken")

		# 11. Workbench Crafting of Ariadne Orbital Docking Prism at Star-Glass Observatory
		transit.travel_to("star_glass_observatory", "bulkhead_footway")
		var craft_prism := inv.craft_recipe("craft_docking_prism")
		if not bool(craft_prism.get("ok", false)) or not sync.has_item("orbital_docking_prism"):
			failures.append("Expected workbench crafting of orbital_docking_prism at star_glass_observatory")

		# 12. Calling Down to Thalassa (#11) + Locking Ariadne Landing Corridor (#16) -> Plot Twist #8!
		transit.travel_to("outer_hull_catwalk", "zerog_magnetic_tether")
		runtime.set_time_slot("sun_cycle_on")
		inv.use_item_on_target("radio_beacon_transponder", "hull_comm_mast", "BROADCAST_BEACON")
		if not bool(sync.get_world_var("thalassa_signal_confirmed", false)):
			failures.append("Expected thalassa_signal_confirmed == true after beacon ping")
		transit.travel_to("thruster_bell_array", "zerog_magnetic_tether")
		var laser_rep: Dictionary = inv.use_item_on_target("orbital_docking_prism", "bell4_optical_mount", "ALIGN_DOCK_LASER").get("report", {})
		if not bool(sync.get_world_var("orbital_corridor_locked", false)):
			failures.append("Expected orbital_corridor_locked == true after aligning docking prism")
		if not ("twist_ariadne_lineage" in laser_rep.get("revealed_twists", [])):
			failures.append("Expected Plot Twist #8 'twist_ariadne_lineage' to fire")

		# 13. Hidden Lore Quest #15: Songs of Old Earth on Command Spindle Alpha
		transit.travel_to("command_spindle_bridge", "founder_tram_01")
		runtime.discover_lore("lunar_farewell_sleeve")
		runtime.set_time_slot("night_dim")
		inv.use_item_on_target("earth_music_cylinder", "spindle_pa_console", "PLAY_EARTH_MUSIC")
		if not bool(sync.get_world_var("earth_songs_broadcast", false)):
			failures.append("Expected earth_songs_broadcast == true after playing 2194 cylinder")

		# 14. NPC Gifting
		var gift_before := int(sync.get_npc_stats("dr_elena_vance").get("trust", 0))
		var gift_res := inv.gift_item_to_npc("earth_music_cylinder", "dr_elena_vance")
		if not bool(gift_res.get("ok", false)) or int(sync.get_npc_stats("dr_elena_vance").get("trust", 0)) <= gift_before:
			failures.append("Expected NPC gifting to boost Dr. Elena Vance's trust")

		# 15. Verify Expanded World Dashboard HUD Tab + Procedural Audio Node
		hud.open_tab("world")
		hud.open_tab("lore")
		hud.open_tab("npcs")
		if inst.ambient_audio == null:
			failures.append("Expected RingAmbientAudio node to be initialized on GameMain")

		# 16. Save/Load JSON roundtrip through live Rust engine
		var saved: String = runtime.export_save_json()
		if saved.length() < 200 or not runtime.import_save_json(saved):
			failures.append("Save/Load JSON roundtrip failed")

		inst.queue_free()

	if failures.is_empty():
		print("[The Drift Between Rings | Godot 4.7.2 + LIVE RUST] ALL 16 EXPANDED END-TO-END SYSTEM TESTS PASSED!")
		quit(0)
	else:
		for f in failures:
			push_error("[The Drift Between Rings TEST FAIL] %s" % f)
		quit(1)
