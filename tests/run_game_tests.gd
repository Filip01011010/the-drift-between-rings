extends SceneTree
## Game-specific Godot 4.7.2 + Live Native Rust GDExtension End-to-End Test for The Drift Between Rings.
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

		# Test Silent Lore Quest: Blackout Calibration Tram 01 -> Landfall Plot Twist!
		runtime.discover_lore("outer_hull_placard")
		runtime.set_time_slot("dusk_calibration")
		var ship := ModShipSystems.new()
		root.add_child(ship)
		var tram_rep: Dictionary = ship.kill_sunlamp("sunlamp_3", "breaker_wrench")
		var trigs: Array = tram_rep.get("silent_triggers", [])
		if trigs.size() != 1 or trigs[0].get("mode") != "Intentional":
			failures.append("Expected Intentional Silent Trigger 'Blackout Calibration: Tram 01', got: %s" % str(trigs))
		if not ("twist_braking_pact" in tram_rep.get("revealed_twists", [])):
			failures.append("Expected Plot Twist 'twist_braking_pact' to fire")
		ship.queue_free()

		# Verify Save/Load roundtrip through live Rust engine
		var saved: String = runtime.export_save_json()
		if saved.length() < 20 or not runtime.import_save_json(saved):
			failures.append("Save/Load JSON roundtrip failed")

		inst.queue_free()

	if failures.is_empty():
		print("[The Drift Between Rings | Godot 4.7.2 + LIVE RUST] ALL TESTS PASSED!")
		quit(0)
	else:
		for f in failures:
			push_error("[The Drift Between Rings TEST FAIL] %s" % f)
		quit(1)
