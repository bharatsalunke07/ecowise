
from pathlib import Path
import shutil
from collections import Counter

# --------------------------------------------------
# 1. DATASET PATHS
# --------------------------------------------------

SOURCE = Path(
    r"D:\vp1\backend\dataset_source\Custom Bangladeshi E-Waste Image Dataset for Objec\E-Waste Dataset (2)"
)

OUTPUT = Path(r"D:\vp1\backend\dataset_processed_v2")

SPLITS = ["train", "valid", "test"]

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}

# --------------------------------------------------
# 2. ORIGINAL CLASS TO NEW CLASS MAPPING
# --------------------------------------------------

CLASS_MAPPING = {
    1: 0,   # Glass_Waste -> Glass
    2: 1,   # Keyboard -> E-Waste
    3: 1,   # Light_Bulb -> E-Waste
    5: 2,   # Metal_Waste -> Metal
    6: 1,   # Mobile -> E-Waste
    7: 1,   # Mouse -> E-Waste
    8: 3,   # Organic_Waste -> Organic
    9: 1,   # PCB -> E-Waste
    10: 4,  # Paper_Waste -> Paper
    11: 5,  # Plastic_Waste -> Plastic
}

CLASS_NAMES = [
    "Glass",
    "E-Waste",
    "Metal",
    "Organic",
    "Paper",
    "Plastic",
]

# --------------------------------------------------
# 3. CONVERT ANNOTATION TO YOLO BOUNDING BOX
# --------------------------------------------------

def convert_annotation(parts):
    """
    Converts either:
    - YOLO bounding box annotation
    - YOLO segmentation polygon annotation

    Returns normalized YOLO bounding box coordinates.
    """

    values = [float(value) for value in parts]

    original_class = int(values[0])

    if original_class not in CLASS_MAPPING:
        return None

    coordinates = values[1:]

    # Existing YOLO bounding box
    if len(parts) == 5:
        x_center, y_center, width, height = coordinates

    # YOLO segmentation polygon
    elif len(parts) >= 7 and len(parts) % 2 == 1:
        x_values = coordinates[0::2]
        y_values = coordinates[1::2]

        x_min = min(x_values)
        x_max = max(x_values)
        y_min = min(y_values)
        y_max = max(y_values)

        x_center = (x_min + x_max) / 2
        y_center = (y_min + y_max) / 2
        width = x_max - x_min
        height = y_max - y_min

    else:
        raise ValueError("Unsupported annotation format")

    new_class = CLASS_MAPPING[original_class]

    # Clip bounding box to normalized image boundaries
    x_min = max(0.0, x_center - width / 2)
    y_min = max(0.0, y_center - height / 2)
    x_max = min(1.0, x_center + width / 2)
    y_max = min(1.0, y_center + height / 2)

    new_x_center = (x_min + x_max) / 2
    new_y_center = (y_min + y_max) / 2
    new_width = x_max - x_min
    new_height = y_max - y_min

    if new_width <= 0 or new_height <= 0:
        raise ValueError("Invalid converted bounding box")

    return (
        new_class,
        new_x_center,
        new_y_center,
        new_width,
        new_height,
    )


# --------------------------------------------------
# 4. PROCESS DATASET
# --------------------------------------------------

def prepare_split(split):
    source_images = SOURCE / split / "images"
    source_labels = SOURCE / split / "labels"

    output_images = OUTPUT / split / "images"
    output_labels = OUTPUT / split / "labels"

    output_images.mkdir(parents=True, exist_ok=True)
    output_labels.mkdir(parents=True, exist_ok=True)

    counts = Counter()

    for image_path in sorted(source_images.iterdir()):

        if not image_path.is_file():
            continue

        if image_path.suffix.lower() not in IMAGE_EXTENSIONS:
            continue

        label_path = source_labels / f"{image_path.stem}.txt"

        if not label_path.exists():
            counts["missing_labels"] += 1
            continue

        converted_lines = []

        with label_path.open("r", encoding="utf-8") as file:
            for line in file:
                parts = line.split()

                if not parts:
                    continue

                try:
                    original_class = int(parts[0])
                except ValueError:
                    raise ValueError(
                        f"Invalid class ID in {label_path.name}: {line}"
                    )

                if original_class not in CLASS_MAPPING:
                    counts["excluded_annotations"] += 1
                    continue

                result = convert_annotation(parts)

                if result is None:
                    counts["excluded_annotations"] += 1
                    continue

                new_class, x, y, width, height = result

                converted_lines.append(
                    f"{new_class} {x:.6f} {y:.6f} "
                    f"{width:.6f} {height:.6f}"
                )

                if len(parts) == 5:
                    counts["converted_bbox"] += 1
                else:
                    counts["converted_polygon"] += 1

        if not converted_lines:
            counts["skipped_images"] += 1
            continue

        shutil.copy2(
            image_path,
            output_images / image_path.name
        )

        output_label_path = output_labels / f"{image_path.stem}.txt"

        output_label_path.write_text(
            "\n".join(converted_lines) + "\n",
            encoding="utf-8"
        )

        counts["processed_images"] += 1
        counts["processed_annotations"] += len(converted_lines)

    return counts


# --------------------------------------------------
# 5. MAIN EXECUTION
# --------------------------------------------------

def main():

    print("=" * 65)
    print("ECOWISE - DATASET PREPARATION VERSION 2")
    print("=" * 65)

    if not SOURCE.exists():
        raise FileNotFoundError(f"Source dataset not found: {SOURCE}")

    if OUTPUT.exists() and any(OUTPUT.iterdir()):
        raise FileExistsError(
            f"Output folder is not empty: {OUTPUT}\n"
            "Rename or remove it before running this script."
        )

    OUTPUT.mkdir(parents=True, exist_ok=True)

    total = Counter()

    for split in SPLITS:

        print(f"\nProcessing {split.upper()} dataset...")

        result = prepare_split(split)
        total.update(result)

        for key, value in result.items():
            print(f"{key}: {value}")

    # --------------------------------------------------
    # 6. CREATE YOLO DATA CONFIGURATION
    # --------------------------------------------------

    yaml_content = f"""path: {OUTPUT.as_posix()}
train: train/images
val: valid/images
test: test/images

nc: {len(CLASS_NAMES)}
names: {CLASS_NAMES}
"""

    (OUTPUT / "data.yaml").write_text(
        yaml_content,
        encoding="utf-8"
    )

    # --------------------------------------------------
    # 7. FINAL SUMMARY
    # --------------------------------------------------

    print("\n" + "=" * 65)
    print("DATASET PREPARATION COMPLETED")
    print("=" * 65)

    for key, value in total.items():
        print(f"{key}: {value}")

    print("\nFinal classes:")

    for index, name in enumerate(CLASS_NAMES):
        print(f"{index}: {name}")

    print(f"\nNew dataset location: {OUTPUT}")
    print(f"YOLO configuration: {OUTPUT / 'data.yaml'}")


if __name__ == "__main__":
    main()
