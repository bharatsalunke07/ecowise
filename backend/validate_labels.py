
from pathlib import Path

DATASET = Path(r"D:\vp1\backend\dataset_processed")

SPLITS = ["train", "valid", "test"]
NUMBER_OF_CLASSES = 6

total_labels = 0
total_annotations = 0
invalid_labels = 0
invalid_annotations = 0

for split in SPLITS:
    label_dir = DATASET / split / "labels"

    split_labels = 0
    split_annotations = 0

    for label_file in label_dir.glob("*.txt"):
        split_labels += 1
        total_labels += 1

        for line_number, line in enumerate(
            label_file.read_text(encoding="utf-8").splitlines(), start=1
        ):
            parts = line.split()

            if len(parts) != 5:
                print(f"Invalid format: {label_file.name}, line {line_number}")
                invalid_annotations += 1
                continue

            try:
                class_id = int(parts[0])
                x, y, width, height = map(float, parts[1:])
            except ValueError:
                print(f"Invalid values: {label_file.name}, line {line_number}")
                invalid_annotations += 1
                continue

            if (
                class_id < 0
                or class_id >= NUMBER_OF_CLASSES
                or not all(0 <= value <= 1 for value in [x, y, width, height])
                or width <= 0
                or height <= 0
                or x - width / 2 < 0
                or y - height / 2 < 0
                or x + width / 2 > 1
                or y + height / 2 > 1
            ):
                print(f"Invalid annotation: {label_file.name}, line {line_number}")
                invalid_annotations += 1
                continue

            split_annotations += 1
            total_annotations += 1

    print(f"\n{split.upper()} RESULTS")
    print(f"Label files checked: {split_labels}")
    print(f"Valid annotations: {split_annotations}")

print("\nFINAL VALIDATION")
print(f"Total label files: {total_labels}")
print(f"Total valid annotations: {total_annotations}")
print(f"Invalid annotations: {invalid_annotations}")

if invalid_annotations == 0:
    print("SUCCESS: All annotations passed validation.")
else:
    print("WARNING: Please review the invalid annotations.")
