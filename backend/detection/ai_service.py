
from pathlib import Path

from ultralytics import YOLO


# Path to the trained YOLO model
BASE_DIR = Path(__file__).resolve().parent

MODEL_PATH = BASE_DIR / "ml_models" / "waste_detector.pt"

# Load the model once when this service is imported
if not MODEL_PATH.exists():
    raise FileNotFoundError(
        f"Trained waste detection model not found: {MODEL_PATH}"
    )

model = YOLO(str(MODEL_PATH))


def predict_waste(image_path):
    """
    Predict the waste category from an uploaded image.
    """

    results = model.predict(
        source=str(image_path),
        imgsz=640,
        conf=0.20,
        device="cpu",
        verbose=False
    )

    result = results[0]

    if result.boxes is None or len(result.boxes) == 0:
        return {
            "detected": False,
            "category": None,
            "confidence": None,
            "detections": []
        }

    detections = []

    for box in result.boxes:
        class_id = int(box.cls[0].item())
        confidence = float(box.conf[0].item())

        detections.append({
            "category": model.names[class_id],
            "confidence": round(confidence * 100, 2)
        })

    # Select the highest-confidence detection
    best_detection = max(
        detections,
        key=lambda item: item["confidence"]
    )

    return {
        "detected": True,
        "category": best_detection["category"],
        "confidence": best_detection["confidence"],
        "detections": detections
    }
