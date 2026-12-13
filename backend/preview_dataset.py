
from pathlib import Path
import cv2

DATASET = Path(r"D:\vp1\backend\dataset_processed")
OUTPUT = Path(r"D:\vp1\backend\dataset_preview")

CLASS_NAMES = {
    0: "Glass",
    1: "E-Waste",
    2: "Metal",
    3: "Organic",
    4: "Paper",
    5: "Plastic",
}

IMAGE_EXTENSIONS = [".jpg", ".jpeg", ".png", ".webp"]

OUTPUT.mkdir(parents=True, exist_ok=True)

train_images = DATASET / "train" / "images"
train_labels = DATASET / "train" / "labels"

for class_id, class_name in CLASS_NAMES.items():

    found = False

    for label_file in sorted(train_labels.glob("*.txt")):

        lines = label_file.read_text(encoding="utf-8").splitlines()

        matching_lines = [
            line for line in lines
            if line.split() and line.split()[0] == str(class_id)
        ]

        if not matching_lines:
            continue

        image_path = None

        for extension in IMAGE_EXTENSIONS:
            candidate = train_images / f"{label_file.stem}{extension}"
            if candidate.exists():
                image_path = candidate
                break

        if image_path is None:
            continue

        image = cv2.imread(str(image_path))

        if image is None:
            continue

        height, width = image.shape[:2]

        for line in matching_lines:
            _, x, y, box_w, box_h = map(float, line.split())

            x1 = int((x - box_w / 2) * width)
            y1 = int((y - box_h / 2) * height)
            x2 = int((x + box_w / 2) * width)
            y2 = int((y + box_h / 2) * height)

            cv2.rectangle(image, (x1, y1), (x2, y2), (0, 255, 0), 2)
            cv2.putText(
                image,
                class_name,
                (x1, max(y1 - 10, 20)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 0),
                2
            )

        output_path = OUTPUT / f"{class_name.replace('-', '_')}.jpg"
        cv2.imwrite(str(output_path), image)

        print(f"Created: {output_path}")
        print(f"Source image: {image_path}")
        print(f"Source label: {label_file}")
        print(f"Original annotation: {matching_lines}")
        found = True
        break

    if not found:
        print(f"No training sample found for {class_name}")

print("\nVisual preview generation completed.")
