
from pathlib import Path
from collections import Counter
import math

SOURCE = Path(
    r"D:\vp1\backend\dataset_source\Custom Bangladeshi E-Waste Image Dataset for Objec\E-Waste Dataset (2)"
)

SPLITS = ["train", "valid", "test"]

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


def validate_split(split):
    label_dir = SOURCE / split / "labels"

    stats = Counter()
    errors = []

    for file_path in label_dir.glob("*.txt"):
        lines = file_path.read_text(encoding="utf-8").splitlines()

        for line_number, line in enumerate(lines, start=1):
            parts = line.split()

            if not parts:
                continue

            try:
                values = [float(value) for value in parts]
            except ValueError:
                stats["malformed"] += 1
                errors.append(
                    f"{file_path.name}:{line_number} - Non-numeric value"
                )
                continue

            class_value = values[0]

            if not math.isfinite(class_value) or not class_value.is_integer():
                stats["invalid_class"] += 1
                errors.append(
                    f"{file_path.name}:{line_number} - Invalid class ID"
                )
                continue

            class_id = int(class_value)

            if not 0 <= class_id < len(CLASS_NAMES):
                stats["invalid_class"] += 1
                errors.append(
                    f"{file_path.name}:{line_number} - Class ID out of range"
                )
                continue

            coordinates = values[1:]

            if not all(math.isfinite(v) for v in coordinates):
                stats["non_finite"] += 1
                errors.append(
                    f"{file_path.name}:{line_number} - Non-finite coordinate"
                )
                continue

            if not all(0 <= v <= 1 for v in coordinates):
                stats["out_of_range"] += 1
                errors.append(
                    f"{file_path.name}:{line_number} - Coordinate outside [0, 1]"
                )
                continue

            if len(parts) == 5:
                x, y, width, height = coordinates

                if width <= 0 or height <= 0:
                    stats["invalid_bbox"] += 1
                    errors.append(
                        f"{file_path.name}:{line_number} - Invalid bbox dimensions"
                    )
                    continue

                stats["valid_bbox"] += 1

            elif len(parts) >= 7 and len(parts) % 2 == 1:
                if len(coordinates) < 6:
                    stats["invalid_polygon"] += 1
                    continue

                stats["valid_polygon"] += 1

            else:
                stats["invalid_format"] += 1
                errors.append(
                    f"{file_path.name}:{line_number} - Invalid annotation format"
                )

    print(f"\n{'=' * 60}")
    print(f"{split.upper()} DATASET VALIDATION")
    print("=" * 60)

    for key in [
        "valid_bbox",
        "valid_polygon",
        "malformed",
        "invalid_class",
        "non_finite",
        "out_of_range",
        "invalid_bbox",
        "invalid_polygon",
        "invalid_format",
    ]:
        print(f"{key}: {stats[key]}")

    print(f"\nTotal errors: {len(errors)}")

    if errors:
        print("\nFirst 10 errors:")
        for error in errors[:10]:
            print(error)


for split in SPLITS:
    validate_split(split)
