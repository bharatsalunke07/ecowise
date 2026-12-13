
from pathlib import Path
import random
import cv2

DATASET = Path(r"D:\vp1\backend\dataset_processed_v2")
OUTPUT = Path(r"D:\vp1\backend\dataset_preview_v2")

CLASS_NAMES = [
    "Glass",
    "E-Waste",
    "Metal",
    "Organic",
    "Paper",
    "Plastic",
]

COLORS = [
    (255, 100, 50),
    (50, 200, 255),
    (100, 255, 100),
    (255, 150, 200),
    (200, 200, 50),
    (150, 100, 255),
]

random.seed(42)


def preview_split(split, sample_count=12):

    image_dir = DATASET / split / "images"
    label_dir = DATASET / split / "labels"
    output_dir = OUTPUT / split

    output_dir.mkdir(parents=True, exist_ok=True)

    image_paths = list(image_dir.glob("*"))

    selected = random.sample(
        image_paths,
        min(sample_count, len(image_paths))
    )

    for image_path in selected:

        image = cv2.imread(str(image_path))

        if image is None:
            print("Could not read:", image_path.name)
            continue

        height, width = image.shape[:2]

        label_path = label_dir / f"{image_path.stem}.txt"

        if not label_path.exists():
            continue

        with label_path.open("r", encoding="utf-8") as file:

            for line in file:
                parts = line.split()

                if len(parts) != 5:
                    continue

                class_id = int(parts[0])
                x_center, y_center, box_width, box_height = map(
                    float, parts[1:]
                )

                x1 = int((x_center - box_width / 2) * width)
                y1 = int((y_center - box_height / 2) * height)
                x2 = int((x_center + box_width / 2) * width)
                y2 = int((y_center + box_height / 2) * height)

                color = COLORS[class_id]

                cv2.rectangle(
                    image,
                    (x1, y1),
                    (x2, y2),
                    color,
                    2
                )

                cv2.putText(
                    image,
                    CLASS_NAMES[class_id],
                    (x1, max(y1 - 8, 20)),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6,
                    color,
                    2
                )

        output_path = output_dir / f"preview_{image_path.name}"

        cv2.imwrite(str(output_path), image)

        print("Saved:", output_path)


if __name__ == "__main__":

    for split in ["train", "valid", "test"]:
        print(f"\nGenerating {split.upper()} previews...")
        preview_split(split)

    print("\nPreview generation completed!")
    print("Preview folder:", OUTPUT)
