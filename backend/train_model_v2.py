
from pathlib import Path
from ultralytics import YOLO

# --------------------------------------------------
# 1. PROJECT CONFIGURATION
# --------------------------------------------------

BASE_DIR = Path(r"D:\vp1\backend")

DATASET_CONFIG = BASE_DIR / "dataset_processed_v2" / "data.yaml"

MODEL_NAME = "yolo11n.pt"

# New output directory - previous model remains untouched
PROJECT_DIR = "ecowise_v2"
RUN_NAME = "waste_detector"

# --------------------------------------------------
# 2. TRAINING CONFIGURATION
# --------------------------------------------------

EPOCHS = 50
IMAGE_SIZE = 640
BATCH_SIZE = 4
PATIENCE = 15
DEVICE = "cpu"
WORKERS = 0

# --------------------------------------------------
# 3. MAIN TRAINING FUNCTION
# --------------------------------------------------

def main():

    print("=" * 65)
    print("ECOWISE - YOLO11n MODEL TRAINING V2")
    print("=" * 65)

    if not DATASET_CONFIG.exists():
        raise FileNotFoundError(
            f"Dataset configuration not found: {DATASET_CONFIG}"
        )

    print("\nDataset:", DATASET_CONFIG)
    print("Base model:", MODEL_NAME)
    print("Epochs:", EPOCHS)
    print("Image size:", IMAGE_SIZE)
    print("Batch size:", BATCH_SIZE)
    print("Device:", DEVICE)
    print("Output project:", PROJECT_DIR)
    print("Run name:", RUN_NAME)

    print("\nLoading pretrained YOLO11n model...")

    model = YOLO(MODEL_NAME)

    print("\nStarting training...\n")

    results = model.train(
        data=str(DATASET_CONFIG),
        epochs=EPOCHS,
        imgsz=IMAGE_SIZE,
        batch=BATCH_SIZE,
        device=DEVICE,
        workers=WORKERS,
        patience=PATIENCE,
        project=PROJECT_DIR,
        name=RUN_NAME,
        exist_ok=False,
        pretrained=True,
        plots=True,
        save=True,
        verbose=True
    )

    print("\n" + "=" * 65)
    print("TRAINING COMPLETED")
    print("=" * 65)

    print("\nTraining results:", results)

    print(
        "\nBest model location:",
        BASE_DIR / "runs" / "detect" / PROJECT_DIR /
        RUN_NAME / "weights" / "best.pt"
    )

    print(
        "\nLast model location:",
        BASE_DIR / "runs" / "detect" / PROJECT_DIR /
        RUN_NAME / "weights" / "last.pt"
    )


if __name__ == "__main__":
    main()
