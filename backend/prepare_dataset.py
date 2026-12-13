
from pathlib import Path
import shutil

# Original downloaded dataset
SOURCE = Path(
    r"D:\vp1\backend\dataset_source\Custom Bangladeshi E-Waste Image Dataset for Objec\E-Waste Dataset (2)"
)

# New processed dataset
OUTPUT = Path(r"D:\vp1\backend\dataset_processed")

# Original class ID -> New EcoWise class ID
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

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp"}

def prepare_split(split):
    image_dir = SOURCE / split / "images"
    label_dir = SOURCE / split / "labels"

    output_images = OUTPUT / split / "images"
    output_labels = OUTPUT / split / "labels"

    output_images.mkdir(parents=True, exist_ok=True)
    output_labels.mkdir(parents=True, exist_ok=True)

    image_count = 0
    annotation_count = 0
    skipped_count = 0
    missing_label_count = 0

    if not image_dir.exists() or not label_dir.exists():
        print(f"\nSkipping {split}: images or labels folder not found.")
        return

    for image_path in image_dir.iterdir():
        if image_path.suffix.lower() not in IMAGE_EXTENSIONS:
            continue

        label_path = label_dir / f"{image_path.stem}.txt"

        if not label_path.exists():
            missing_label_count += 1
            continue

        converted_lines = []

        with label_path.open("r", encoding="utf-8") as file:
            for line in file:
                parts = line.strip().split()

                if len(parts) != 5:
                    continue

                try:
                    original_id = int(parts[0])
                    coordinates = [float(value) for value in parts[1:]]
                except ValueError:
                    continue

                if original_id not in CLASS_MAPPING:
                    continue

                new_id = CLASS_MAPPING[original_id]

                converted_line = (
                    f"{new_id} "
                    + " ".join(str(value) for value in coordinates)
                )

                converted_lines.append(converted_line)

        # Skip images with no remaining supported classes
        if not converted_lines:
            skipped_count += 1
            continue

        shutil.copy2(image_path, output_images / image_path.name)

        output_label_path = output_labels / f"{image_path.stem}.txt"
        output_label_path.write_text(
            "\n".join(converted_lines) + "\n",
            encoding="utf-8"
        )

        image_count += 1
        annotation_count += len(converted_lines)

    print(f"\n{split.upper()} SUMMARY")
    print(f"Images copied: {image_count}")
    print(f"Annotations converted: {annotation_count}")
    print(f"Images skipped (no supported classes): {skipped_count}")
    print(f"Images without label files: {missing_label_count}")


def create_data_yaml():
    yaml_content = f"""path: {OUTPUT.as_posix()}
train: train/images
val: valid/images
test: test/images

nc: 6
names: {CLASS_NAMES}
"""

    (OUTPUT / "data.yaml").write_text(
        yaml_content,
        encoding="utf-8"
    )


if __name__ == "__main__":
    if not SOURCE.exists():
        raise FileNotFoundError(f"Source dataset not found: {SOURCE}")

    OUTPUT.mkdir(parents=True, exist_ok=True)

    for split_name in ["train", "valid", "test"]:
        prepare_split(split_name)

    create_data_yaml()

    print("\nDataset preparation completed.")
    print(f"Processed dataset location: {OUTPUT}")
    print(f"YOLO configuration: {OUTPUT / 'data.yaml'}")
