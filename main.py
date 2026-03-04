import os
import tkinter as tk
from tkinter import filedialog, messagebox
from moviepy.editor import VideoFileClip
import moviepy.video.fx.all as vfx

def make_even(n):
    """
    H.264 코덱 오류 방지를 위해 홀수를 짝수로 보정 (단 1픽셀)
    """
    return int(n) if n % 2 == 0 else int(n) + 1

def compress_video_fast():
    root = tk.Tk()
    root.withdraw()
    
    file_path = filedialog.askopenfilename(
        title="동영상 고속 변환 (원본 해상도 유지)",
        filetypes=[("Video files", "*.avi *.mov *.mkv *.mp4 *.wmv *.MTS"), ("All files", "*.*")]
    )

    if not file_path:
        return

    clip = None

    try:
        file_dir, file_name = os.path.split(file_path)
        name, ext = os.path.splitext(file_name)
        # 파일명 뒤에 _fast를 붙여 구분
        output_path = os.path.join(file_dir, f"{name}_fast.mp4")

        print(f"로드 중: {file_name}")
        clip = VideoFileClip(file_path)

        # 1. 회전 처리 (세로 영상 대응)
        
        # 2. 원본 해상도 유지 및 짝수 보정
        # 원본 크기를 가져옵니다.
        original_w = clip.w
        original_h = clip.h
        
        # 코덱 호환성을 위해 짝수로만 맞춤 (리사이징 아님, 1픽셀 트리밍 혹은 패딩 개념)
        # target_w = make_even(original_w)
        # target_h = make_even(original_h)

        # # 짝수 보정이 필요한 경우에만 아주 미세하게 크기 조절
        # if target_w != original_w or target_h != original_h:
        #     print(f"코덱 호환을 위해 1픽셀 보정: {original_w}x{original_h} -> {target_w}x{target_h}")
        #     clip = clip.resize(newsize=(target_w, target_h))
        # else:
        #     print(f"원본 해상도 유지: {original_w}x{original_h}")

        # 3. 고속 압축 및 저장
        print("고속 변환 시작... (잠시만 기다려주세요)")
        
        clip.write_videofile(
            output_path, 
            codec='libx264', 
            audio_codec='aac',
            # [핵심] ultrafast: 압축 속도를 최우선으로 함
            preset='ultrafast', 
            # [핵심] crf 28: 화질을 살짝 타협하여 용량을 줄이고 속도를 높임 (기본값은 23)
            # 숫자가 낮을수록 고화질/대용량, 높을수록 저화질/소용량
            ffmpeg_params=['-crf', '28'], 
            threads=None  # None으로 설정하면 CPU 코어를 최대한 자동으로 사용
        )

        messagebox.showinfo("완료", f"빠른 변환 성공!\n저장 경로: {output_path}")

    except Exception as e:
        messagebox.showerror("오류", f"오류 발생:\n{e}")
        print(f"Error details: {e}")
    
    finally:
        if clip:
            clip.close()

if __name__ == "__main__":
    compress_video_fast()