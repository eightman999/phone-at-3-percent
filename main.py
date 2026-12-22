import os

TEXT = "At 3% I could save myself, but sure, let me spend my last electrons opening your camera roll one final time."

output_dir = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)

with open(os.path.join(output_dir, "entry.txt"), "w") as f:
    f.write(TEXT + "\n")
