import cv2
import os

def capture_10_images_with_margin(video_path, output_folder='captured_frames', margin_sec=30):
    # 1. 동영상 파일 열기
    cap = cv2.VideoCapture(video_path)
    
    if not cap.isOpened():
        print("Error: 동영상 파일을 열 수 없습니다.")
        return

    # 2. 영상 정보 가져오기
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    fps = cap.get(cv2.CAP_PROP_FPS)  # 초당 프레임 수
    
    if fps == 0:
        print("Error: FPS 정보를 가져올 수 없습니다.")
        return

    # 3. 마진(Margin) 프레임 계산
    margin_frames = int(margin_sec * fps)
    
    # 4. 캡처 시작점과 끝점 설정
    start_frame = margin_frames
    end_frame = total_frames - margin_frames

    # [예외 처리] 영상이 너무 짧은 경우 (예: 1분 미만)
    if start_frame >= end_frame:
        print(f"Warning: 영상 길이가 너무 짧아({total_frames/fps:.1f}초) 마진을 적용하지 않습니다.")
        start_frame = 0
        end_frame = total_frames

    # 5. 저장할 폴더 생성
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
    
    # 6. 유효 구간 내에서 10등분 간격 계산
    valid_duration_frames = end_frame - start_frame
    interval = valid_duration_frames / 10  # 소수점 계산을 위해 나눗셈

    print(f"분석 구간: {start_frame/fps:.1f}초 ~ {end_frame/fps:.1f}초 (총 길이: {total_frames/fps:.1f}초)")

    # 7. 캡처 루프
    for i in range(10):
        # 캡처할 프레임 위치 계산 (시작점 + (순서 * 간격))
        current_frame_idx = int(start_frame + (i * interval))
        
        # 해당 위치로 이동
        cap.set(cv2.CAP_PROP_POS_FRAMES, current_frame_idx)
        
        ret, frame = cap.read()
        
        if ret:
            # 시간 정보(초) 계산 (파일 이름에 시간 표시)
            timestamp = current_frame_idx / fps
            file_name = f"{output_folder}/frame_{i}_sec_{int(timestamp)}.jpg"
            
            cv2.imwrite(file_name, frame)
            print(f"저장됨: {file_name}")
        else:
            print(f"Skipped: {i}번째 프레임 읽기 실패")

    cap.release()
    print("완료!")

# ==========================================
# 실행
# ==========================================
video_file = "mv.mp4"  # 파일 경로 수정 필요
capture_10_images_with_margin(video_file, margin_sec=30)