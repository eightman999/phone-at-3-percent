import os

TEXT = "I am at 3 percent, so if I die mid-sentence, tell my charger I always loved its cable most when it bent--"

output_dir = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)

with open(os.path.join(output_dir, "entry.txt"), "w") as f:
    f.write(TEXT + "\n")
