
from pathlib import Path
from collections import Counter, defaultdict

LABEL_DIR = Path(
    r"D:\vp1\backend\dataset_source\Custom Bangladeshi E-Waste Image Dataset for Objec\E-Waste Dataset (2)\train\labels"
)

CLASS_NAMES = [
    "Battery_Waste",
    "Glass_Waste",
    "Keyboard",
    "Light_Bulb",
    "Medical_Waste",
    "Metal_Waste",
    "Mobile",
    "Mouse",
    "Organic_Waste",
    "PCB",
    "Paper_Waste",
    "Plastic_Waste",
]

stats = defaultdict(Counter)

for file_path in LABEL_DIR.glob("*.txt"):
    for line in file_path.read_text(encoding="utf-8").splitlines():
        parts = line.split()

        if not parts:
            continue

        try:
            class_id = int(parts[0])
        except ValueError:
            continue

        if class_id < 0 or class_id >= len(CLASS_NAMES):
            continue

        if len(parts) == 5:
            annotation_type = "bbox"
        elif len(parts) > 5 and len(parts) % 2 == 1:
            annotation_type = "segmentation"
        else:
            annotation_type = "other"

        stats[class_id][annotation_type] += 1

print("\nTRAIN ANNOTATION FORMAT BY CLASS")
print("-" * 75)

for class_id, class_name in enumerate(CLASS_NAMES):
    bbox = stats[class_id]["bbox"]
    segmentation = stats[class_id]["segmentation"]
    other = stats[class_id]["other"]

    print(
        f"{class_id} - {class_name}: "
        f"bbox={bbox}, "
        f"segmentation={segmentation}, "
        f"other={other}"
    )
