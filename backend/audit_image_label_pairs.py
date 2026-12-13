
from pathlib import Path

SOURCE = Path(
    r"D:\vp1\backend\dataset_source\Custom Bangladeshi E-Waste Image Dataset for Objec\E-Waste Dataset (2)"
)

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}

for split in ["train", "valid", "test"]:
    image_dir = SOURCE / split / "images"
    label_dir = SOURCE / split / "labels"

    images = {
        file.stem
        for file in image_dir.iterdir()
        if file.is_file() and file.suffix.lower() in IMAGE_EXTENSIONS
    }

    labels = {
        file.stem
        for file in label_dir.glob("*.txt")
    }

    missing_labels = sorted(images - labels)
    orphan_labels = sorted(labels - images)

    print(f"\n{split.upper()} SPLIT")
    print("-" * 45)
    print("Images:", len(images))
    print("Label files:", len(labels))
    print("Images without labels:", len(missing_labels))
    print("Labels without images:", len(orphan_labels))

    if missing_labels:
        print("Missing label examples:", missing_labels[:5])

    if orphan_labels:
        print("Orphan label examples:", orphan_labels[:5])
