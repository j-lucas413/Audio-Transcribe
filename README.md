# Audio Transcription & Keyword Search Pipeline

An automated pipeline built with Python and GitHub Actions that automatically transcribes uploaded audio files using `faster-whisper` and stores output text transcripts in a designated directory. Includes a keyword filtering utility to search through transcript contents.

---

## Repository Structure

```text
.
├── .github/
│   └── workflows/
│       └── transcribe.yml    # GitHub Actions workflow
├── audio/                    # Upload audio files (.mp3) here
├── transcripts/              # Output directory for generated transcripts (.txt)
├── transcribe.py             # Audio transcription script (Whisper)
├── textFiltering.py          # Keyword search and transcript scanning script
├── requirements.txt          # Python dependencies
└── README.md                 # Project documentation
```

---

## Quick Start

### 1. Prerequisites

* Python 3.10 or higher
* [FFmpeg](https://ffmpeg.org/) (required by `faster-whisper` for audio processing)

### 2. Installation

Clone the repository and install the dependencies:

```bash
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name
pip install -r requirements.txt
```

---

## Usage

### Option A: Automatic Transcription via GitHub Actions (Recommended)

1. Drop your `.mp3` files into the `audio/` directory.
2. Commit and push the changes to GitHub:
   ```bash
   git add audio/
   git commit -m "add: new audio files for transcription"
   git push origin main
   ```
3. The GitHub Actions workflow will automatically run, transcribe the files using CPU inference, and commit the newly created `.txt` files directly back to the `transcripts/` folder.

> **Note:** GitHub enforces a 100 MB per file limit. For larger audio files, consider lowering the bitrate or enabling Git LFS.

---

### Option B: Local Execution

#### 1. Generate Transcripts
To process audio files locally on your machine, run:

```bash
python transcribe.py
```

* Reads `.mp3` files from `./audio/`
* Transcribes using the `small` Whisper model (`int8` quantization on CPU)
* Skips files that have already been transcribed
* Outputs `.txt` files to `./transcripts/`

#### 2. Search Transcripts for Keywords
To search existing transcript files for specific terms or phrases:

1. Open `textFiltering.py` and update the `KEYWORDS` list:
   ```python
   KEYWORDS = [
       "security",
       "network",
       "configuration"
   ]
   ```
2. Execute the search script:
   ```bash
   python textFiltering.py
   ```

---

## Configuration & Customization

* **Change Whisper Model:** Open `transcribe.py` and adjust `WhisperModel("small", ...)` to `"tiny"`, `"base"`, `"medium"`, or `"large-v3"` depending on performance and precision needs.
* **GPU Acceleration:** If running locally on an NVIDIA GPU, update `transcribe.py`:
  ```python
  model = WhisperModel("small", device="cuda", compute_type="float16")
  ```

---
