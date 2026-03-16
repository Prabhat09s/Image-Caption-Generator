# main.py

from inference.predict import generate_caption
import os

# Folder containing all images
image_folder = "images"

# Optional: store results in a file
output_file = "captions.txt"

with open(output_file, "w", encoding="utf-8") as f:
    for image_file in os.listdir(image_folder):
        # Only process image files
        if image_file.lower().endswith((".jpg", ".jpeg", ".png")):
            path = os.path.join(image_folder, image_file)
            try:
                caption = generate_caption(path)
                print(f"Image: {image_file}")
                print(f"Caption: {caption}\n")
                # Save to file
                f.write(f"{image_file}\t{caption}\n")
            except Exception as e:
                print(f"Failed to process {image_file}: {e}")