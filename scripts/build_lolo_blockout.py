# Blender Python: provisional Lolo blockout
# Run: blender --background --python scripts/build_lolo_blockout.py
# This is a proportion-study scaffold only. It is NOT a replacement for the approved 2D reference.
# Once characters/references/lolo-approved-2d.png is added, adjust proportions and costume details against it.

import bpy
import math
from mathutils import Vector

# Start in a new scene only; this script is intended for a fresh Blender file.
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)
for datablocks in (bpy.data.meshes, bpy.data.curves, bpy.data.materials, bpy.data.cameras, bpy.data.lights):
    pass

def mat(name, color, roughness=0.72):
    m = bpy.data.materials.new(name)
    m.diffuse_color = (*color, 1.0)
    m.roughness = roughness
    return m

ORANGE = mat("Fox Orange", (0.88, 0.29, 0.075))
CREAM = mat("Warm Cream", (0.96, 0.87, 0.70))
BROWN = mat("Deep Warm Brown", (0.20, 0.105, 0.055))
PLAID = mat("Plaid Brown Base", (0.34, 0.22, 0.13))
DARK = mat("Eye and Nose", (0.045, 0.025, 0.018), 0.28)
WHITE = mat("Shirt", (0.92, 0.90, 0.82))
RED = mat("Tie", (0.48, 0.075, 0.045))
GOLD = mat("Brass", (0.72, 0.46, 0.13), 0.32)

def uv(name, loc, scale, material, collection="LOLO | Body"):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=16, location=loc)
    o = bpy.context.object
    o.name = name
    o.scale = scale
    bpy.ops.object.shade_smooth()
    o.data.materials.append(material)
    return o

def cone(name, loc, radius1, radius2, depth, material, rotation=(0,0,0)):
    bpy.ops.mesh.primitive_cone_add(vertices=32, radius1=radius1, radius2=radius2, depth=depth, location=loc, rotation=rotation)
    o = bpy.context.object
    o.name = name
    o.data.materials.append(material)
    return o

# Coordinates: character faces -Y; Z is up.
uv("Body | torso", (0, 0, 1.25), (0.48, 0.34, 0.66), ORANGE)
uv("Body | cream chest", (0, -0.305, 1.28), (0.30, 0.075, 0.43), CREAM)
uv("Head | orange", (0, -0.02, 2.22), (0.72, 0.52, 0.68), ORANGE)
uv("Head | cream muzzle", (0, -0.49, 2.03), (0.39, 0.19, 0.25), CREAM)
uv("Head | nose", (0, -0.665, 2.10), (0.075, 0.055, 0.055), DARK)

# Ears: upright, slightly outward.
for side, x in (("L",-0.43),("R",0.43)):
    cone(f"Ear {side} | outer", (x, -0.005, 2.91), 0.23, 0.035, 0.72, ORANGE, (0, math.radians(-8 if x<0 else 8), 0))
    uv(f"Ear {side} | inner", (x, -0.19, 2.88), (0.105, 0.035, 0.26), CREAM)

# Eyes and brows.
for side, x in (("L",-0.27),("R",0.27)):
    uv(f"Eye {side} | white", (x, -0.485, 2.30), (0.145, 0.075, 0.19), WHITE)
    uv(f"Eye {side} | pupil", (x, -0.55, 2.29), (0.075, 0.045, 0.11), DARK)
    uv(f"Eye {side} | glint", (x-0.025, -0.59, 2.34), (0.025, 0.018, 0.032), WHITE)

# Limbs.
for side, x in (("L",-0.28),("R",0.28)):
    uv(f"Arm {side}", (x*1.8, -0.015, 1.43), (0.16, 0.17, 0.43), ORANGE)
    uv(f"Hand {side}", (x*1.8, -0.04, 1.08), (0.15, 0.15, 0.15), CREAM)
    uv(f"Leg {side}", (x, 0.015, 0.55), (0.19, 0.20, 0.38), ORANGE)
    uv(f"Foot {side}", (x, -0.10, 0.25), (0.22, 0.30, 0.14), BROWN)

# Tail curves upward behind character.
bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=16, location=(0.48, 0.30, 0.92))
tail = bpy.context.object
tail.name = "Tail | orange"
tail.scale = (0.24, 0.62, 0.25)
tail.rotation_euler[1] = math.radians(-28)
tail.data.materials.append(ORANGE)
uv("Tail | cream tip", (0.68, 0.72, 1.12), (0.20, 0.20, 0.19), CREAM)

# Shirt, tie, and simple detective coat silhouette.
uv("Costume | shirt front", (0, -0.365, 1.63), (0.24, 0.055, 0.31), WHITE)
uv("Costume | tie knot", (0, -0.435, 1.83), (0.075, 0.035, 0.075), RED)
uv("Costume | tie", (0, -0.438, 1.62), (0.075, 0.035, 0.19), RED)

# Cap brim and crown; plaid is represented by brown base material pending reference-guided detailing.
uv("Detective cap | crown", (0, -0.02, 2.78), (0.60, 0.48, 0.22), PLAID)
uv("Detective cap | brim", (0, -0.39, 2.69), (0.58, 0.28, 0.07), BROWN)

# Satchel.
uv("Satchel | body", (0.48, -0.31, 1.36), (0.20, 0.11, 0.25), BROWN)
uv("Satchel | clasp", (0.48, -0.425, 1.38), (0.055, 0.025, 0.055), GOLD)

# Magnifying glass as separate prop near right hand.
bpy.ops.mesh.primitive_torus_add(major_radius=0.13, minor_radius=0.025, major_segments=32, minor_segments=10, location=(0.62, -0.36, 1.04), rotation=(math.radians(90),0,0))
glass = bpy.context.object
glass.name = "Prop | magnifying glass ring"
glass.data.materials.append(GOLD)
bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.025, depth=0.28, location=(0.62, -0.36, 0.84))
handle = bpy.context.object
handle.name = "Prop | magnifying glass handle"
handle.data.materials.append(BROWN)

# Camera and lighting for a front three-quarter preview.
bpy.ops.object.camera_add(location=(4.8, -8.5, 3.2))
cam = bpy.context.object
cam.name = "Camera | character preview"
target = Vector((0, 0, 1.65))
cam.rotation_euler = (target - cam.location).to_track_quat('-Z', 'Y').to_euler()
cam.data.lens = 55
bpy.context.scene.camera = cam

bpy.ops.object.light_add(type='AREA', location=( -3.5, -4.5, 6.0))
key = bpy.context.object
key.name = "Light | key"
key.data.energy = 650
key.data.shape = 'DISK'
key.data.size = 5

bpy.ops.object.light_add(type='AREA', location=(4.0, 1.5, 4.0))
fill = bpy.context.object
fill.name = "Light | fill"
fill.data.energy = 350
fill.data.size = 4

scene = bpy.context.scene
scene.render.engine = 'BLENDER_EEVEE_NEXT'
scene.render.resolution_x = 900
scene.render.resolution_y = 900
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = 'PNG'
scene.render.filepath = "//lolo_blockout_preview.png"
scene.world.color = (0.12, 0.12, 0.12)

# Save a new project file; does not overwrite any existing project.
out = bpy.path.abspath("//lolo_blockout.blend")
bpy.ops.wm.save_as_mainfile(filepath=out)
print("Saved provisional Lolo blockout to:", out)
