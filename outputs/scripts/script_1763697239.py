import bpy
import math
import random

# Clean slate
if bpy.context.active_object and bpy.context.active_object.mode == 'EDIT':
    bpy.ops.object.mode_set(mode='OBJECT')
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)

# Create a pyramid
bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=2.0, depth=3.0)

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
bpy.context.scene.render.filepath = r"C:/prompt_blender_minimal/outputs/images/render_1763697239.png"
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
