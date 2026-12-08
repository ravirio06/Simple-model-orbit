# Milestone 4: A simple model orbit
# Generates the scene (or uses the supplied named 'Orbit' empty),
# keyframes its Z rotation at frames 1 (0 deg) and 121 (360 deg),
# sets interpolation to LINEAR, previews/renders frames 1-120, and saves a .blend.

import bpy
from mathutils import Vector
from math import radians
from pathlib import Path

scene = bpy.context.scene
scene.render.engine = 'BLENDER_EEVEE_NEXT'
scene.render.fps = 24
scene.frame_start = 1
scene.frame_end = 120

# 1. Locate the named 'Orbit' empty (or generate the scene with 'Orbit' rig + model)
rig = bpy.data.objects.get("Orbit")
if rig is None:
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete(use_global=False)

    # Studio ground
    bpy.ops.mesh.primitive_plane_add(size=12, location=(0, 0, 0))
    ground = bpy.context.object
    ground.name = "StudioGround"
    gmat = bpy.data.materials.new("GroundMat")
    gmat.use_nodes = True
    gmat.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.14, 0.17, 0.22, 1)
    ground.data.materials.append(gmat)

    # Simple model (low-poly crate/prop centered at origin)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 0.85))
    model = bpy.context.object
    model.name = "CrateModel"
    model.dimensions = (2.6, 1.8, 1.6)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    mmat = bpy.data.materials.new("HoneyOak")
    mmat.use_nodes = True
    mmat.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.45, 0.22, 0.08, 1)
    model.data.materials.append(mmat)

    # Named 'Orbit' empty + parented camera
    bpy.ops.object.empty_add(type='PLAIN_AXES', location=(0, 0, 0.9))
    rig = bpy.context.object
    rig.name = "Orbit"

    bpy.ops.object.camera_add(location=(4.6, -6.6, 4.0))
    cam = bpy.context.object
    cam.name = "OrbitCamera"
    scene.camera = cam
    cam.rotation_euler = (Vector((0, 0, 0.85)) - cam.location).to_track_quat('-Z', 'Y').to_euler()
    cam.data.type = 'ORTHO'
    cam.data.ortho_scale = 5.6
    bpy.context.view_layer.update()
    cam_world = cam.matrix_world.copy()
    cam.parent = rig
    cam.matrix_world = cam_world

    # Soft lighting
    bpy.ops.object.light_add(type='AREA', location=(2.0, -4.0, 6.0))
    bpy.context.object.data.energy = 850
    bpy.ops.object.light_add(type='AREA', location=(-4.0, 2.0, 4.0))
    bpy.context.object.data.energy = 350

# Clear prior rotation animation on Orbit
if rig.animation_data and rig.animation_data.action:
    for fc in list(rig.animation_data.action.fcurves):
        if fc.data_path == "rotation_euler":
            rig.animation_data.action.fcurves.remove(fc)

# 2. Keyframe Z rotation at frames 1 and 121
rig.rotation_mode = 'XYZ'
rig.rotation_euler.z = 0.0
rig.keyframe_insert(data_path="rotation_euler", index=2, frame=1)

rig.rotation_euler.z = radians(360.0)
rig.keyframe_insert(data_path="rotation_euler", index=2, frame=121)

# 3. Set rotation interpolation to LINEAR and preview frames 1-120
if rig.animation_data and rig.animation_data.action:
    for fcurve in rig.animation_data.action.fcurves:
        if fcurve.data_path == "rotation_euler":
            for kp in fcurve.keyframe_points:
                kp.interpolation = 'LINEAR'

# 4. Save .blend and render low-resolution clip (frames 1-120)
out_dir = Path(bpy.data.filepath).parent if bpy.data.filepath else Path.home()
blend_path = str(out_dir / "simple_model_orbit.blend")
bpy.ops.wm.save_as_mainfile(filepath=blend_path)

scene.render.resolution_x = 640
scene.render.resolution_y = 512
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = 'FFMPEG'
scene.render.ffmpeg.format = 'MPEG4'
scene.render.ffmpeg.codec = 'H264'
scene.render.filepath = str(out_dir / "simple_model_orbit_clip.mp4")

scene.frame_set(1)
bpy.ops.render.render(animation=True)
print("Milestone 4 complete:", blend_path, scene.render.filepath)
