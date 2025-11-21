import requests
import re

def generate_blender_script(user_prompt):
    url = "http://localhost:11434/api/generate"
    
    # [최적화된 시스템 프롬프트]
    # 1. 특정 도형 강요(Sphere 등)를 제거했습니다.
    # 2. 대신 "모든 도형은 면(Face)이 있어야 한다"는 원칙을 추가했습니다.
    # 3. "기존 물체 삭제"는 필수이므로 유지했습니다.
    
    system_prompt = """
    You are an expert Python programmer for Blender (bpy).
    Your goal is to generate a Python script to create the 3D object described by the user.

    [STRICT RULES]
    1. Start with `import bpy`, `math`, `random`.
    2. **MANDATORY**: Start the script by deleting ALL existing objects to provide a clean slate.
       Use this code block at the beginning:
       ```python
       if bpy.context.active_object and bpy.context.active_object.mode == 'EDIT':
           bpy.ops.object.mode_set(mode='OBJECT')
       bpy.ops.object.select_all(action='SELECT')
       bpy.ops.object.delete(use_global=False)
       ```
       
    3. **VISIBILITY**: When creating primitives (especially circles or planes), ensure they have faces.
       - Example: `bpy.ops.mesh.primitive_circle_add(fill_type='NGON')` (Important!)
       - Do not create invisible wireframes.
       
    4. **Interpreting Prompts**: 
       - If the user asks for complex objects (tree, car, house), combine basic primitives (cubes, cones, cylinders) to build them.
       
    5. **Output**: Return ONLY the Python code. No explanations, no markdown text.
    """

    full_prompt = f"{system_prompt}\n\nUser Request: {user_prompt}"

    payload = {
        "model": "qwen2.5-coder:7b",
        "prompt": full_prompt,
        "stream": False
    }

    try:
        print(f"Sending prompt to Ollama (Qwen2.5-Coder)...")
        response = requests.post(url, json=payload)
        response.raise_for_status()
        result = response.json()['response']
        
        # 잡담 제거 및 코드 추출 로직
        clean_code = re.sub(r"```python", "", result)
        clean_code = re.sub(r"```", "", clean_code)
        clean_code = clean_code.strip()
        
        # 'import bpy' 찾아서 그 앞의 잡담은 다 잘라내기
        if "import bpy" in clean_code:
            start_idx = clean_code.find("import bpy")
            clean_code = clean_code[start_idx:]
            
        return clean_code
        
    except Exception as e:
        print(f"Ollama Error: {e}")
        return None