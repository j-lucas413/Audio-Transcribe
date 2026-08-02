import os
from faster_whisper import WhisperModel

def run_transcription():
    # Load model (small / CPU for standard GitHub Actions runner)
    model = WhisperModel("small", device="cpu", compute_type="int8")

    audio_dir = "audio"
    output_dir = "transcripts"

    os.makedirs(output_dir, exist_ok=True)

    if not os.path.exists(audio_dir):
        print(f"Audio directory '{audio_dir}' not found.")
        return

    for file in os.listdir(audio_dir):
        if file.lower().endswith(".mp3"):
            file_path = os.path.join(audio_dir, file)
            base_name = os.path.splitext(file)[0]
            txt_path = os.path.join(output_dir, f"{base_name}.txt")

            # Skip transcribing if transcript already exists
            if os.path.exists(txt_path):
                print(f"Skipping {file} (transcript already exists)")
                continue

            print(f"Transcribing {file}...")
            segments, info = model.transcribe(file_path, beam_size=5)

            with open(txt_path, "w", encoding="utf-8") as f:
                for segment in segments:
                    f.write(segment.text.strip() + "\n")
            print(f"Saved: {txt_path}")

if __name__ == "__main__":
    run_transcription()