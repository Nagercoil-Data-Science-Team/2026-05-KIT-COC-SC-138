from gtts import gTTS
import os
import subprocess
import imageio_ffmpeg

# ==========================================================
# GET FFMPEG PATH (NO SYSTEM INSTALL NEEDED)
# ==========================================================
ffmpeg_path = imageio_ffmpeg.get_ffmpeg_exe()

# ==========================================================
# FOLDERS
# ==========================================================
input_folder = "scenes"
output_folder = "videos_with_audio"

os.makedirs(output_folder, exist_ok=True)

# ==========================================================
# MANUAL SUBTITLES
# ==========================================================
subtitles = {
    "scene_10.mp4": "I am very angry about this situation.",
    "scene_11.mp4": "Why are you not answering me?",
    "scene_12.mp4": "This is really disappointing.",
    "scene_13.mp4": "I feel very sad today.",
    "scene_14.mp4": "Everything is going well.",
    "scene_15.mp4": "Please listen to me carefully.",
    "scene_16.mp4": "I am excited for the future."
}

# ==========================================================
# TEXT → AUDIO
# ==========================================================
def text_to_audio(text, audio_path):
    tts = gTTS(text=text, lang='en')
    tts.save(audio_path)

# ==========================================================
# MERGE AUDIO + VIDEO
# ==========================================================
def merge_audio_video(video_path, audio_path, output_path):
    command = [
        ffmpeg_path,   # ✅ FIXED HERE
        "-i", video_path,
        "-i", audio_path,
        "-c:v", "copy",
        "-c:a", "aac",
        "-shortest",
        output_path,
        "-y"
    ]

    subprocess.run(command, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

# ==========================================================
# PROCESS
# ==========================================================
for video_name, text in subtitles.items():

    video_path = os.path.join(input_folder, video_name)

    if not os.path.exists(video_path):
        print(f"❌ Missing: {video_name}")
        continue

    print(f"\n▶ Processing: {video_name}")

    audio_path = "temp_audio.mp3"
    output_path = os.path.join(output_folder, video_name)

    # Generate audio
    text_to_audio(text, audio_path)

    # Merge audio + video
    merge_audio_video(video_path, audio_path, output_path)

    print(f"✅ Done: {video_name}")

# Cleanup
if os.path.exists("temp_audio.mp3"):
    os.remove("temp_audio.mp3")

print("\n🎉 ALL VIDEOS NOW HAVE AUDIO!")