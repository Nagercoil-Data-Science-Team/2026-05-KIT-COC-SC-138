from ultralytics import YOLO
import cv2
import os

# ==========================================================
# 1. LOAD YOLOV8 POSE MODEL
# ==========================================================
model = YOLO("yolov8n-pose.pt")  # or yolov8s-pose.pt / yolov8m-pose.pt

# ==========================================================
# 2. INPUT / OUTPUT FOLDERS
# ==========================================================
input_folder = "scenes"          # <-- folder containing videos
output_folder = "output_videos"  # <-- save results here

os.makedirs(output_folder, exist_ok=True)

valid_video_ext = (".mp4", ".avi", ".mov", ".mkv")

# ==========================================================
# 3. PROCESS EACH VIDEO
# ==========================================================
for video_name in os.listdir(input_folder):

    if not video_name.lower().endswith(valid_video_ext):
        continue

    video_path = os.path.join(input_folder, video_name)

    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        print(f"❌ Cannot open {video_name}")
        continue

    # Get video properties
    fps = int(cap.get(cv2.CAP_PROP_FPS))
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    output_path = os.path.join(output_folder, f"annotated_{video_name}")

    # Video writer
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))

    print(f"▶ Processing: {video_name}")

    # ======================================================
    # 4. FRAME-BY-FRAME PROCESSING
    # ======================================================
    while True:
        ret, frame = cap.read()
        if not ret:
            break

        # YOLOv8 Pose inference
        results = model(frame)

        # Auto skeleton + keypoints rendering
        annotated_frame = results[0].plot()

        # Write frame
        out.write(annotated_frame)

    cap.release()
    out.release()

    print(f"✅ Saved: {output_path}")

print("\n🎉 All videos processed successfully!")