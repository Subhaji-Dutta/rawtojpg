import os
import rawpy
import imageio

# 🔹 Change folder path
FOLDER_PATH = r"C:\Users\Subhajit\Desktop\varanasi"

# 🔹 Choose output format: "jpg" or "png"
OUTPUT_FORMAT = "jpg"   # or "png"

converted_count = 0

for filename in os.listdir(FOLDER_PATH):
    if filename.lower().endswith(".cr2"):
        cr2_path = os.path.join(FOLDER_PATH, filename)
        output_path = os.path.join(
            FOLDER_PATH,
            os.path.splitext(filename)[0] + f".{OUTPUT_FORMAT}"
        )

        try:
            with rawpy.imread(cr2_path) as raw:
                rgb = raw.postprocess()
                imageio.imwrite(output_path, rgb)

            converted_count += 1
            print(f"Converted: {filename} → {os.path.basename(output_path)}")

        except Exception as e:
            print(f"Failed: {filename} | Error: {e}")

print(f"\n✅ Total files converted: {converted_count}")