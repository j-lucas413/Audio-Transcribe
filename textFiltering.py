import os
import re

# --- CONFIGURATION ---
TARGET_DIRECTORY = r"C:\Users\lukej\Desktop\audio test\Promos\Transcribed"

# Add the specific wording or phrases you are hunting for here
KEYWORDS = [
   "stream us",
    "Stream us",
    "Stream Us"
]
# ---------------------

def search_and_print_files(directory, keywords):
    # Compile regex patterns for clean, case-insensitive whole-word matching
    patterns = [re.compile(rf"\b{re.escape(keyword)}\b", re.IGNORECASE) for keyword in keywords]
    
    matched_files_count = 0
    total_files_processed = 0

    print(f"Scanning transcripts in: {directory}")
    print(f"Target wording: {keywords}")
    print("=" * 60)

    if not os.path.exists(directory):
        print(f"Error: The directory '{directory}' does not exist.")
        return

    # Iterate through the folder
    for filename in sorted(os.listdir(directory)):
        if filename.endswith(".txt"):
            total_files_processed += 1
            file_path = os.path.join(directory, filename)
            file_matches = []
            
            try:
                with open(file_path, "r", encoding="utf-8") as file:
                    for line_num, line in enumerate(file, 1):
                        clean_line = line.strip()
                        
                        # Check if any of the keywords are in this line
                        for keyword, pattern in zip(keywords, patterns):
                            if pattern.search(clean_line):
                                file_matches.append((line_num, keyword, clean_line))
                
                # If this specific file had matches, print it clearly
                if file_matches:
                    matched_files_count += 1
                    print(f"\n📂 FILE MATCH FOUND: {filename}")
                    print("-" * 60)
                    for line_num, kw, text in file_matches:
                        print(f"  [Line {line_num}] (Found '{kw}'): {text}")
                    print("-" * 60)
                                
            except Exception as e:
                print(f"Error reading {filename}: {e}")

    print("\n" + "=" * 60)
    print(f"Scan complete. Found {matched_files_count} file(s) containing your target wording out of {total_files_processed} total files.")

if __name__ == "__main__":
    search_and_print_files(TARGET_DIRECTORY, KEYWORDS)