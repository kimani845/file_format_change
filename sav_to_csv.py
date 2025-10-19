import pyreadstat
import pandas as pd
import os

# Step 1: Define the data folder
data_folder = os.path.join(os.path.dirname(__file__), "data")

# === Step 2: Ensure folder exists ===
if not os.path.exists(data_folder):
    print(f"❌ Error: Folder '{data_folder}' does not exist.")
    exit(1)

# === Step 3: Get all .sav files in the folder ===
sav_files = [f for f in os.listdir(data_folder) if f.lower().endswith(".sav")]

if not sav_files:
    print(f"⚠️ No .sav files found in {data_folder}")
    exit(0)

# === Step 4: Process each .sav file ===
for sav_file in sav_files:
    input_path = os.path.join(data_folder, sav_file)
    output_path = os.path.join(data_folder, os.path.splitext(sav_file)[0] + ".csv")

    print(f"📂 Converting: {sav_file} → {os.path.basename(output_path)}")

    try:
        df, meta = pyreadstat.read_sav(input_path)
        df.to_csv(output_path, index=False, encoding='utf-8')
        print(f"✅ Saved: {output_path}")
    except Exception as e:
        print(f"❌ Failed to convert {sav_file}: {e}")

print("\n🎉 Conversion complete!")
# sav_to_csv.py