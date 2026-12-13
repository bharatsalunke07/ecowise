
from pathlib import Path
from collections import Counter

DATASET = Path(r"D:\vp1\backend\dataset_processed_v2")

CLASS_NAMES = [
    "Glass",
    "E-Waste",
    "Metal",
    "Organic",
    "Paper",
    "Plastic",
]

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}

overall_valid = True

for split in ["train", "valid", "test"]:

    image_dir = DATASET / split / "images"
    label_dir = DATASET / split / "labels"

    images = {
        f.stem for f in image_dir.iterdir()
        if f.is_file() and f.suffix.lower() in IMAGE_EXTENSIONS
    }

    labels = {
        f.stem for f in label_dir.glob("*.txt")
    }

    missing_labels = images - labels
    orphan_labels = labels - images

    class_counts = Counter()
    errors = []

    for label_file in label_dir.glob("*.txt"):

        for line_number, line in enumerate(
            label_file.read_text(encoding="utf-8").splitlines(),
            start=1
        ):

            parts = line.split()

            if not parts:
                continue

            if len(parts) != 5:
                errors.append(
                    f"{label_file.name}:{line_number} - Expected 5 fields"
                )
                continue

            try:
                class_id = int(parts[0])
                coordinates = [float(x) for x in parts[1:]]
            except ValueError:
                errors.append(
                    f"{label_file.name}:{line_number} - Invalid numeric value"
                )
                continue

            if not 0 <= class_id < len(CLASS_NAMES):
                errors.append(
                    f"{label_file.name}:{line_number} - Invalid class ID"
                )
                continue

            if not all(0 <= value <= 1 for value in coordinates):
                errors.append(
                    f"{label_file.name}:{line_number} - Coordinate out of range"
                )
                continue

            x, y, width, height = coordinates

            if width <= 0 or height <= 0:
                errors.append(
                    f"{label_file.name}:{line_number} - Invalid dimensions"
                )
                continue

            class_counts[class_id] += 1

    print(f"\n{'=' * 55}")
    print(f"{split.upper()} DATASET")
    print("=" * 55)

    print("Images:", len(images))
    print("Label files:", len(labels))
    print("Missing labels:", len(missing_labels))
    print("Orphan labels:", len(orphan_labels))
    print("Validation errors:", len(errors))

    print("\nClass distribution:")

    for class_id, class_name in enumerate(CLASS_NAMES):
        print(f"{class_name}: {class_counts[class_id]}")

    if missing_labels:
        print("Missing label examples:", sorted(missing_labels)[:5])

    if orphan_labels:
        print("Orphan label examples:", sorted(orphan_labels)[:5])

    if errors:
        overall_valid = False
        print("\nFirst 10 errors:")
        for error in errors[:10]:
            print(error)

    if missing_labels or orphan_labels:
        overall_valid = False

print("\n" + "=" * 55)

if overall_valid:
    print("RESULT: DATASET VALIDATION PASSED")
else:
    print("RESULT: DATASET VALIDATION FAILED")

print("=" * 55)
