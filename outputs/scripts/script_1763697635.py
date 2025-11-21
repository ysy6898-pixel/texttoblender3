import bpy
import math
import random

# Delete all existing objects
if bpy.context.active_object and bpy.context.active_object.mode == 'EDIT':
    bpy.ops.object.mode_set(mode='OBJECT')
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)

# Create a simple person model
def create_person(x, y, z):
    # Body
    bpy.ops.mesh.primitive_cube_add(size=1, location=(x, y, z))
    body = bpy.context.active_object
    body.scale = (0.5, 1, 0.5)
    
    # Head
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.3, location=(x, y+1, z+0.6))
    head = bpy.context.active_object
    
    # Left Arm
    bpy.ops.mesh.primitive_cube_add(size=0.2, location=(x-0.4, y-0.2, z+0.5))
    left_arm = bpy.context.active_object
    left_arm.rotation_euler[1] = math.pi / 4
    
    # Right Arm
    bpy.ops.mesh.primitive_cube_add(size=0.2, location=(x+0.4, y-0.2, z+0.5))
    right_arm = bpy.context.active_object
    right_arm.rotation_euler[1] = -math.pi / 4
    
    # Left Leg
    bpy.ops.mesh.primitive_cube_add(size=0.3, location=(x-0.2, y-1.5, z+0.3))
    left_leg = bpy.context.active_object
    left_leg.rotation_euler[0] = math.pi / 6
    
    # Right Leg
    bpy.ops.mesh.primitive_cube_add(size=0.3, location=(x+0.2, y-1.5, z+0.3))
    right_leg = bpy.context.active_object
    right_leg.rotation_euler[0] = -math.pi / 6
    
# Create multiple people
for i in range(3):
    create_person(i*2, 0, 0)

import bpy
import os

# 1. 렌더링 엔진 설정 (Eevee)
bpy.context.scene.render.engine = 'BLENDER_EEVEE_NEXT'

# 2. 기존 카메라/조명 삭제
if bpy.context.object and bpy.context.object.mode != 'OBJECT':
    bpy.ops.object.mode_set(mode='OBJECT')
bpy.ops.object.select_all(action='DESELECT')

for obj in bpy.data.objects:
    if obj.type in ['CAMERA', 'LIGHT']:
        bpy.data.objects.remove(obj, do_unlink=True)

# 3. 카메라 추가 (bpy.data 방식)
cam_data = bpy.data.cameras.new("RenderCam")
cam_obj = bpy.data.objects.new("RenderCam", cam_data)
bpy.context.scene.collection.objects.link(cam_obj)
bpy.context.scene.camera = cam_obj

cam_obj.location = (7, -7, 6)
cam_obj.rotation_euler = (0.9, 0, 0.785)

# 4. 조명 추가
light_data = bpy.data.lights.new("SunLight", type='SUN')
light_data.energy = 5
light_obj = bpy.data.objects.new("SunLight", light_data)
bpy.context.scene.collection.objects.link(light_obj)
light_obj.location = (5, 5, 10)

# 5. 파일 저장 설정
bpy.context.scene.render.filepath = r"C:/prompt_blender_minimal/outputs/images/render_1763697635.png"
bpy.context.scene.render.resolution_x = 800
bpy.context.scene.render.resolution_y = 600
bpy.context.scene.render.image_settings.file_format = 'PNG'

# 6. 렌더링 실행 (사진 찍기)
print(">>> RENDER START")
try:
    bpy.ops.render.render(write_still=True)
    print(">>> RENDER SUCCESS")
except Exception as e:
    print(f">>> RENDER ERROR: {e}")
