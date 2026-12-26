class_name RingZoneBuilder
extends Node3D
## Dynamically builds and animates bespoke stylized 3D architecture for all 16 Ouroboros-9 zones.
## Reflects live Rust World-State variables (water pressure, reactor heat, braking progress,
## Tram 01 bulkhead, Conservatory bloom, Cryo Pod #07, Moth-04 skiff, Ariadne laser corridor,
## and scheduled NPCs) directly in 3D landmarks, lighting, and animated props.

signal prop_interacted(meta: Dictionary)

var world_env_node: WorldEnvironment
var sun_light_node: DirectionalLight3D
var ground_mesh_node: MeshInstance3D
var water_plane_node: MeshInstance3D

var _dynamic_root: Node3D
var _state_sync: WorldStateSync
var _spin_nodes: Array[Node3D] = []
var _pulse_materials: Array[StandardMaterial3D] = []
var _shudder_nodes: Array[Node3D] = []
var _shudder_origins: Array[Vector3] = []
var _anim_time: float = 0.0


func setup(
	sync_ref: WorldStateSync,
	env_node: WorldEnvironment,
	sun_node: DirectionalLight3D,
	ground_node: MeshInstance3D,
	water_node: MeshInstance3D
) -> void:
	_state_sync = sync_ref
	world_env_node = env_node
	sun_light_node = sun_node
	ground_mesh_node = ground_node
	water_plane_node = water_node

	_dynamic_root = Node3D.new()
	_dynamic_root.name = "DynamicZoneProps"
	add_child(_dynamic_root)


func _process(delta: float) -> void:
	_anim_time += delta
	for n in _spin_nodes:
		if is_instance_valid(n):
			n.rotate_y(delta * 0.45)
	for mat in _pulse_materials:
		if is_instance_valid(mat):
			mat.emission_energy_multiplier = 1.3 + sin(_anim_time * 4.5) * 0.65
	for i in range(_shudder_nodes.size()):
		var sn := _shudder_nodes[i]
		if is_instance_valid(sn):
			var orig := _shudder_origins[i]
			sn.position = orig + Vector3(sin(_anim_time * 32.0) * 0.08, cos(_anim_time * 27.0) * 0.04, 0.0)


func rebuild_zone(location_id: String, time_slot: String, scheduled_npcs: Array) -> void:
	if _dynamic_root == null or _state_sync == null:
		return
	_spin_nodes.clear()
	_pulse_materials.clear()
	_shudder_nodes.clear()
	_shudder_origins.clear()

	for child in _dynamic_root.get_children():
		child.queue_free()

	var visuals: Dictionary = _state_sync.get_zone_visuals(location_id)
	var wv: Dictionary = _state_sync.get_world_vars()

	_apply_atmosphere_and_ground(visuals, time_slot, wv)
	_build_ring_architecture(location_id, visuals, wv)
	_spawn_zone_interactables(location_id, wv)
	_spawn_scheduled_npcs(scheduled_npcs)
	_spawn_transit_terminal(location_id, wv)


func _apply_atmosphere_and_ground(visuals: Dictionary, time_slot: String, wv: Dictionary) -> void:
	var time_mult := 1.0
	var time_tint := Color(1.0, 1.0, 1.0)
	match time_slot:
		"sun_cycle_on":
			time_mult = 1.15
			time_tint = Color(1.0, 0.98, 0.90)
		"mid_shift":
			time_mult = 1.0
			time_tint = Color(0.95, 0.98, 1.0)
		"dusk_calibration":
			time_mult = 0.72
			time_tint = Color(1.0, 0.68, 0.42)
		"night_dim":
			time_mult = 0.42
			time_tint = Color(0.55, 0.68, 1.0)

	var sky_arr: Array = visuals.get("sky", [0.07, 0.09, 0.16])
	var sky_col := Color(float(sky_arr[0]), float(sky_arr[1]), float(sky_arr[2])) * time_mult
	if world_env_node != null and world_env_node.environment != null:
		world_env_node.environment.background_color = sky_col
		world_env_node.environment.ambient_light_energy = clampf(0.55 * time_mult, 0.22, 0.85)

	var sun_arr: Array = visuals.get("sun", [0.84, 0.94, 1.0])
	if sun_light_node != null:
		sun_light_node.light_color = Color(float(sun_arr[0]), float(sun_arr[1]), float(sun_arr[2])) * time_tint
		sun_light_node.light_energy = clampf(1.1 * time_mult, 0.35, 1.4)

	var g_arr: Array = visuals.get("ground", [0.52, 0.56, 0.58])
	var rim_arr: Array = visuals.get("rim", [0.70, 0.90, 1.0])
	if ground_mesh_node != null and ground_mesh_node.material_override is ShaderMaterial:
		var sm := ground_mesh_node.material_override as ShaderMaterial
		sm.set_shader_parameter(&"albedo_color", Color(float(g_arr[0]), float(g_arr[1]), float(g_arr[2])))
		sm.set_shader_parameter(&"rim_color", Color(float(rim_arr[0]), float(rim_arr[1]), float(rim_arr[2])))

	if water_plane_node != null:
		var has_water := bool(visuals.get("has_water", false))
		water_plane_node.visible = has_water
		if has_water:
			var pressure := float(wv.get("agrarian_water_pressure", 55))
			var water_y := lerpf(-0.92, -0.18, clampf(pressure / 100.0, 0.0, 1.0))
			water_plane_node.position.y = water_y


func _build_ring_architecture(_location_id: String, visuals: Dictionary, wv: Dictionary) -> void:
	var theme := str(visuals.get("theme", "valley"))
	var heat := int(wv.get("reactor_heat", 40))
	var tram_open := bool(wv.get("founder_tram_unlocked", false))
	var bloomed := bool(wv.get("conservatory_bloomed", false))
	var skiff_ready := bool(wv.get("skiff_moth_unlocked", false))
	var braking := float(wv.get("braking_progress", 28))
	var thruster_ok := bool(wv.get("thruster_4_stabilized", false))
	var corridor_lit := bool(wv.get("orbital_corridor_locked", false))
	var cryo_saved := bool(wv.get("cryo_chorus_stabilized", false))
	var cryo_awake := bool(wv.get("cryo_saint_awake", false))

	# Overhead O'Neill habitat structural ribs curving above the deck
	var arch_col := Color(0.55, 0.62, 0.50)
	if theme in ["spine", "scriptorium", "ossuary", "cryo"]:
		arch_col = Color(0.68, 0.74, 0.82)
	elif theme in ["hull", "bazaar", "observatory", "thruster"]:
		arch_col = Color(0.45, 0.36, 0.32)
	elif theme in ["tram", "bridge"]:
		arch_col = Color(0.90, 0.93, 0.96)

	for i in range(-1, 2):
		var pillar := _make_static_box(Vector3(0.65, 6.8, 0.65), Vector3(float(i) * 8.5, 3.4, -8.8), arch_col)
		_dynamic_root.add_child(pillar)
	_dynamic_root.add_child(_make_static_box(Vector3(18.0, 0.55, 0.75), Vector3(0.0, 6.8, -8.8), arch_col))

	match theme:
		"valley":
			# Terraced barley steps
			for step in range(3):
				_dynamic_root.add_child(_make_static_box(
					Vector3(12.0 - float(step) * 1.8, 0.35, 1.4),
					Vector3(0.0, 0.18 + float(step) * 0.32, -6.2 - float(step) * 0.7),
					Color(0.58, 0.64, 0.28)
				))
			# Granary Wall & Founder Tram 01 Bulkhead Doors (physically part open!)
			var door_offset := 2.4 if tram_open else 0.05
			var door_color := Color(0.92, 0.95, 0.98) if tram_open else Color(0.52, 0.44, 0.30)
			_dynamic_root.add_child(_make_static_box(Vector3(2.2, 3.4, 0.5), Vector3(-1.1 - door_offset, 1.7, -8.2), door_color))
			_dynamic_root.add_child(_make_static_box(Vector3(2.2, 3.4, 0.5), Vector3(1.1 + door_offset, 1.7, -8.2), door_color))
			if tram_open:
				_dynamic_root.add_child(_make_static_box(Vector3(2.6, 2.2, 4.2), Vector3(0.0, 1.1, -10.0), Color(0.94, 0.98, 1.0), Color(0.35, 0.85, 1.0)))
			# Overhead Sunlamp #3 Beacon
			var lamp_em := Color(0.15, 0.15, 0.18) if tram_open else Color(1.0, 0.88, 0.45)
			_dynamic_root.add_child(_make_static_sphere(0.75, Vector3(4.5, 5.2, -3.5), Color(1.0, 0.95, 0.72), lamp_em))

		"aqueduct":
			# Rotating bronze waterwheel & stone canal quay
			var wheel := _make_static_cylinder(2.2, 0.5, Vector3(-6.2, 2.0, -5.5), Color(0.62, 0.46, 0.24))
			wheel.rotation_degrees.z = 90.0
			_dynamic_root.add_child(wheel)
			_spin_nodes.append(wheel)
			_dynamic_root.add_child(_make_static_box(Vector3(10.0, 0.6, 1.6), Vector3(0.0, 0.3, -6.5), Color(0.48, 0.50, 0.46)))

		"conservatory":
			# Geodesic glass ribs + Earth flora beds turning lush emerald when bloomed
			var bed_col := Color(0.18, 0.68, 0.34) if bloomed else Color(0.66, 0.76, 0.82)
			var bed_em := Color(0.12, 0.45, 0.22) if bloomed else Color.BLACK
			for bx in [-4.5, 0.0, 4.5]:
				_dynamic_root.add_child(_make_static_box(Vector3(3.0, 0.6, 2.2), Vector3(bx, 0.3, -2.5), bed_col, bed_em))
				if bloomed:
					_dynamic_root.add_child(_make_static_cylinder(0.22, 1.8, Vector3(bx, 1.2, -2.5), Color(0.42, 0.28, 0.18)))
					_dynamic_root.add_child(_make_static_sphere(1.25, Vector3(bx, 2.3, -2.5), Color(0.22, 0.78, 0.36), Color(0.08, 0.34, 0.16)))

		"granary":
			# Heavy steel hull ribs & Year 610 hidden vault arch
			var vault_open := bool(wv.get("floodgate_vault_opened", false))
			var v_em := Color(0.95, 0.78, 0.30) if vault_open else Color.BLACK
			_dynamic_root.add_child(_make_static_box(Vector3(3.4, 3.0, 0.6), Vector3(0.0, 1.5, -7.8), Color(0.40, 0.34, 0.26), v_em))
			for cx in [-4.5, 4.5]:
				_dynamic_root.add_child(_make_static_box(Vector3(1.6, 1.2, 1.6), Vector3(cx, 0.6, -5.5), Color(0.56, 0.44, 0.28)))

		"junction":
			# Vertical Gravity Drop-Shaft Counterweight Elevator Cage
			var shaft_ok := int(wv.get("agrarian_water_pressure", 55)) >= 20
			var cage_em := Color(0.32, 0.88, 0.65) if shaft_ok else Color(0.95, 0.25, 0.18)
			_dynamic_root.add_child(_make_static_box(Vector3(2.8, 3.6, 2.8), Vector3(0.0, 1.8, -7.2), Color(0.46, 0.48, 0.52), cage_em))
			_dynamic_root.add_child(_make_static_cylinder(0.18, 9.0, Vector3(-1.4, 4.5, -7.2), Color(0.75, 0.78, 0.82)))
			_dynamic_root.add_child(_make_static_cylinder(0.18, 9.0, Vector3(1.4, 4.5, -7.2), Color(0.75, 0.78, 0.82)))

		"cistern":
			# Colossal Hydro-Ballast acoustic pressure tanks
			for tx in [-5.2, 0.0, 5.2]:
				_dynamic_root.add_child(_make_static_cylinder(1.5, 6.2, Vector3(tx, 3.1, -6.8), Color(0.28, 0.42, 0.52), Color(0.14, 0.52, 0.78)))

		"tram":
			# Sterile white 22nd-century Founder Tram 01 maglev coach & glowing rails
			_dynamic_root.add_child(_make_static_box(Vector3(16.0, 0.25, 0.35), Vector3(0.0, 0.12, -6.2), Color(0.40, 0.90, 1.0), Color(0.25, 0.80, 1.0)))
			_dynamic_root.add_child(_make_static_box(Vector3(16.0, 0.25, 0.35), Vector3(0.0, 0.12, -4.4), Color(0.40, 0.90, 1.0), Color(0.25, 0.80, 1.0)))
			_dynamic_root.add_child(_make_static_box(Vector3(7.5, 2.5, 2.2), Vector3(0.0, 1.5, -5.3), Color(0.94, 0.96, 0.98), Color(0.25, 0.75, 0.95)))

		"spine", "scriptorium", "ossuary", "cryo":
			# Fusion Spine Plasma Conduits pulsing crimson if reactor_heat >= 65
			var conduit_em := Color(1.0, 0.22, 0.16) if heat >= 65 else Color(0.22, 0.78, 1.0)
			for cx in [-6.0, 6.0]:
				var cyl := _make_static_cylinder(0.55, 8.0, Vector3(cx, 4.0, -5.5), Color(0.78, 0.84, 0.90), conduit_em, heat >= 65)
				_dynamic_root.add_child(cyl)
			if theme == "scriptorium":
				for bx in [-3.2, 3.2]:
					_dynamic_root.add_child(_make_static_box(Vector3(2.2, 4.2, 0.8), Vector3(bx, 2.1, -6.8), Color(0.48, 0.36, 0.22), Color(0.85, 0.65, 0.22)))
			elif theme == "cryo":
				# Gallery of frosted stasis pods!
				for px in [-5.0, -2.5, 0.0, 2.5, 5.0]:
					var is_pod7 := is_zero_approx(px)
					var pod_em := Color(0.22, 0.88, 1.0) if cryo_saved else (Color(0.20, 0.95, 0.55) if (is_pod7 and cryo_awake) else (Color(1.0, 0.68, 0.15) if is_pod7 else Color(0.25, 0.65, 0.92)))
					_dynamic_root.add_child(_make_static_cylinder(0.62, 2.6, Vector3(px, 1.3, -6.6), Color(0.74, 0.86, 0.95), pod_em, is_pod7 and not cryo_awake))

		"hull", "bazaar", "observatory", "thruster", "bridge":
			# THALASSA-IV: Blue-green habitable ocean moon visibly grows larger & rotates as braking progresses!
			var planet_scale := lerpf(2.5, 9.8, clampf(braking / 100.0, 0.0, 1.0))
			var thalassa := _make_static_sphere(
				planet_scale,
				Vector3(0.0, 9.5, -28.0),
				Color(0.18, 0.68, 0.74),
				Color(0.14, 0.52, 0.66)
			)
			_dynamic_root.add_child(thalassa)
			_spin_nodes.append(thalassa)

			if theme == "bazaar":
				var skiff_em := Color(0.25, 0.95, 0.65) if skiff_ready else Color(0.15, 0.15, 0.18)
				_dynamic_root.add_child(_make_static_box(Vector3(3.2, 1.4, 4.6), Vector3(0.0, 1.6, -7.2), Color(0.84, 0.56, 0.24), skiff_em))
			elif theme == "observatory":
				var ring := _make_static_cylinder(3.2, 0.35, Vector3(0.0, 3.8, -6.5), Color(0.45, 0.78, 0.95), Color(0.22, 0.68, 0.92))
				_dynamic_root.add_child(ring)
				_spin_nodes.append(ring)
			elif theme == "thruster":
				var bell_em := Color(0.28, 0.72, 1.0) if thruster_ok else Color(1.0, 0.36, 0.12)
				var bell := _make_static_sphere(2.3, Vector3(0.0, 3.0, -8.5), Color(0.35, 0.32, 0.34), bell_em, not thruster_ok)
				_dynamic_root.add_child(bell)
				if not thruster_ok:
					_shudder_nodes.append(bell)
					_shudder_origins.append(bell.position)
				if corridor_lit:
					# Emerald Ariadne laser guide-beam shooting toward Thalassa-IV!
					var beam := _make_static_cylinder(0.16, 26.0, Vector3(4.2, 6.2, -16.0), Color(0.18, 1.0, 0.52), Color(0.15, 1.0, 0.48))
					beam.rotation_degrees.x = 72.0
					_dynamic_root.add_child(beam)
			elif theme == "bridge":
				# Holographic spinning globe of Thalassa-IV at the center of Command Spindle Alpha!
				var holo := _make_static_sphere(1.3, Vector3(0.0, 2.4, -6.4), Color(0.18, 0.85, 0.82), Color(0.20, 0.92, 0.86))
				_dynamic_root.add_child(holo)
				_spin_nodes.append(holo)


func _spawn_zone_interactables(location_id: String, _wv: Dictionary) -> void:
	var list: Array = _state_sync.get_zone_interactables(location_id)
	for entry in list:
		var pos_arr: Array = entry.get("pos", [0.0, 1.0, -3.0])
		var node := InteractableNode.new()
		node.position = Vector3(float(pos_arr[0]), float(pos_arr[1]), float(pos_arr[2]))
		var kind := str(entry.get("kind", "lore"))
		var mesh: Mesh
		var albedo: Color
		var em: Color
		if kind == "system":
			var bm := BoxMesh.new()
			bm.size = Vector3(1.1, 1.5, 0.8)
			mesh = bm
			albedo = Color(0.86, 0.62, 0.22)
			em = Color(0.95, 0.68, 0.18)
		else:
			var pm := PrismMesh.new()
			pm.size = Vector3(0.9, 1.1, 0.9)
			mesh = pm
			albedo = Color(0.32, 0.82, 0.95)
			em = Color(0.22, 0.68, 0.92)

		var meta: Dictionary = entry.duplicate(true)
		meta["interact_type"] = kind
		node.configure(meta, mesh, albedo, em, "[%s]\n%s" % [kind.to_upper(), str(entry.get("label", ""))], 1.5)
		node.interacted.connect(func(m: Dictionary): prop_interacted.emit(m))
		_dynamic_root.add_child(node)


func _spawn_scheduled_npcs(scheduled_npcs: Array) -> void:
	var count := scheduled_npcs.size()
	for i in range(count):
		var npc: Dictionary = scheduled_npcs[i]
		var npc_id := str(npc.get("id", ""))
		var full_def := _state_sync.get_npc_def(npc_id)
		var faction := str(full_def.get("faction_id", "valley_yeomen"))
		var angle := lerpf(-1.25, 1.25, float(i + 1) / float(count + 1))
		var pos := Vector3(sin(angle) * 5.6, 1.0, -cos(angle) * 2.2 + 1.4)

		var cap := CapsuleMesh.new()
		cap.radius = 0.42
		cap.height = 1.65
		var col := _faction_color(faction)
		var node := InteractableNode.new()
		node.position = pos
		var meta := {
			"interact_type": "npc",
			"npc_id": npc_id,
			"name": str(npc.get("name", npc_id)),
			"role": str(npc.get("role", "")),
		}
		node.configure(meta, cap, col, col * 0.25, "%s\n(%s)" % [meta["name"], meta["role"]], 1.65)
		node.interacted.connect(func(m: Dictionary): prop_interacted.emit(m))
		_dynamic_root.add_child(node)


func _spawn_transit_terminal(location_id: String, wv: Dictionary) -> void:
	var node := InteractableNode.new()
	node.position = Vector3(-6.2, 1.1, 3.8)
	var bm := CylinderMesh.new()
	bm.top_radius = 0.55
	bm.bottom_radius = 0.7
	bm.height = 2.0
	var em := Color(0.28, 0.92, 0.64) if bool(wv.get("founder_tram_unlocked", false)) else Color(0.45, 0.72, 0.95)
	var meta := {
		"interact_type": "transit",
		"location_id": location_id,
	}
	node.configure(meta, bm, Color(0.32, 0.42, 0.54), em, "[TRANSIT GATE]\nBulkheads & Modes", 1.7)
	node.interacted.connect(func(m: Dictionary): prop_interacted.emit(m))
	_dynamic_root.add_child(node)


func _faction_color(faction_id: String) -> Color:
	match faction_id:
		"valley_yeomen":
			return Color(0.68, 0.74, 0.30)
		"spine_monks":
			return Color(0.76, 0.84, 0.96)
		"hull_scavengers":
			return Color(0.92, 0.52, 0.26)
		"lock_brokers":
			return Color(0.84, 0.68, 0.32)
		"archive_remnant":
			return Color(0.32, 0.92, 0.88)
		_:
			return Color(0.75, 0.75, 0.78)


func _make_static_box(size: Vector3, pos: Vector3, albedo: Color, emission: Color = Color.BLACK, pulse: bool = false) -> MeshInstance3D:
	var mi := MeshInstance3D.new()
	var bm := BoxMesh.new()
	bm.size = size
	mi.mesh = bm
	mi.position = pos
	var mat := StandardMaterial3D.new()
	mat.albedo_color = albedo
	mat.roughness = 0.65
	if emission != Color.BLACK:
		mat.emission_enabled = true
		mat.emission = emission
		mat.emission_energy_multiplier = 1.35
		if pulse:
			_pulse_materials.append(mat)
	mi.material_override = mat
	return mi


func _make_static_cylinder(radius: float, height: float, pos: Vector3, albedo: Color, emission: Color = Color.BLACK, pulse: bool = false) -> MeshInstance3D:
	var mi := MeshInstance3D.new()
	var cm := CylinderMesh.new()
	cm.top_radius = radius
	cm.bottom_radius = radius
	cm.height = height
	mi.mesh = cm
	mi.position = pos
	var mat := StandardMaterial3D.new()
	mat.albedo_color = albedo
	mat.roughness = 0.55
	if emission != Color.BLACK:
		mat.emission_enabled = true
		mat.emission = emission
		mat.emission_energy_multiplier = 1.35
		if pulse:
			_pulse_materials.append(mat)
	mi.material_override = mat
	return mi


func _make_static_sphere(radius: float, pos: Vector3, albedo: Color, emission: Color = Color.BLACK, pulse: bool = false) -> MeshInstance3D:
	var mi := MeshInstance3D.new()
	var sm := SphereMesh.new()
	sm.radius = radius
	sm.height = radius * 2.0
	mi.mesh = sm
	mi.position = pos
	var mat := StandardMaterial3D.new()
	mat.albedo_color = albedo
	mat.roughness = 0.5
	if emission != Color.BLACK:
		mat.emission_enabled = true
		mat.emission = emission
		mat.emission_energy_multiplier = 1.4
		if pulse:
			_pulse_materials.append(mat)
	mi.material_override = mat
	return mi
