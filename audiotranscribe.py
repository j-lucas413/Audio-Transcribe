import os
from faster_whisper import WhisperModel

# Load a fast, highly accurate model (runs on CPU or NVIDIA/Apple GPU)
model = WhisperModel("small", device="cpu", compute_type="int8")

audio_dir = r"Path_to_your_audio_files"  # Update this path to your audio files folder

for file in os.listdir(audio_dir):
    if file.endswith(".mp3"):
        file_path = os.path.join(audio_dir, file)
        print(f"Transcribing {file}...")
        
        segments, info = model.transcribe(file_path, beam_size=5)
        
        # Save output with matching file name
        txt_path = os.path.splitext(file_path)[0] + ".txt"
        with open(txt_path, "w", encoding="utf-8") as f:
            for segment in segments:
                f.write(segment.text + "\n")