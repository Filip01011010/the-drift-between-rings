class_name InteractableNode
extends StaticBody3D
## Tap-to-Interact 3D Prop, Lore Clue, Ship System, Transit Gate, or Scheduled NPC Avatar.
## Automatically triggered by `hybrid_touch_controller.gd` when tapped or clicked in 3D space.

signal interacted(meta: Dictionary)

var meta: Dictionary = {}


func configure(
	node_meta: Dictionary,
	mesh_res: Mesh,
	albedo: Color,
	emission: Color,
	label_text: String,
	label_y: float = 1.65
) -> void:
	meta = node_meta

	var mesh_inst := MeshInstance3D.new()
	mesh_inst.mesh = mesh_res
	var mat := StandardMaterial3D.new()
	mat.albedo_color = albedo
	mat.roughness = 0.45
	if emission != Color.BLACK:
		mat.emission_enabled = true
		mat.emission = emission
		mat.emission_energy_multiplier = 1.4
	mesh_inst.material_override = mat
	add_child(mesh_inst)

	var col := CollisionShape3D.new()
	var shape := CylinderShape3D.new()
	shape.radius = 0.85
	shape.height = 2.0
	col.shape = shape
	add_child(col)

	var lbl := Label3D.new()
	lbl.text = label_text
	lbl.position = Vector3(0.0, label_y, 0.0)
	lbl.billboard = BaseMaterial3D.BILLBOARD_ENABLED
	lbl.font_size = 26
	lbl.outline_size = 6
	lbl.modulate = Color(0.96, 0.98, 1.0, 1.0)
	add_child(lbl)


func on_player_interact() -> void:
	interacted.emit(meta)
