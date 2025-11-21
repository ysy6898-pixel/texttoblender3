import subprocess
import os

# [경로 확인] r"..." 안에 경로가 정확해야 합니다.
BLENDER_PATH = r"C:\Program Files\Blender Foundation\Blender 4.5\blender.exe"

def run_blender_script(script_path, output_image_path):
    # 1. 블렌더 실행 파일 확인
    if not os.path.exists(BLENDER_PATH):
        return False, "블렌더 경로가 틀렸습니다. 파일이 없어요."

    try:
        print("🚀 블렌더 실행 (subprocess 리스트 방식)...")
        
        # [핵심 해결책]
        # 명령어를 하나의 긴 문장이 아니라, [프로그램, 옵션, 파일] 리스트로 쪼개서 줍니다.
        # 이렇게 하면 'Program Files' 사이의 빈칸 때문에 에러가 나는 일이 100% 사라집니다.
        cmd = [BLENDER_PATH, "--python", script_path]
        
        # subprocess.Popen을 리스트와 함께 사용하면
        # 1. 빈칸 문제 해결
        # 2. 블렌더 켜놓고 웹서버는 안 기다림 (로딩 안 걸림)
        subprocess.Popen(cmd)
        
        return True, "Blender Launched Successfully"

    except Exception as e:
        print(f"에러 발생: {e}")
        return False, str(e)