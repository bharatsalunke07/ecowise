
from ultralytics import YOLO

def main():
    print("Starting EcoWise waste detection model training...")

    # Load pretrained YOLO11 Nano model
    model = YOLO("yolo11n.pt")

    # Train on the processed EcoWise dataset
    results = model.train(
        data="dataset_processed/data.yaml",
        epochs=50,
        imgsz=640,
        batch=4,
        device="cpu",
        workers=0,
        patience=15,
        project="runs/ecowise",
        name="waste_detector",
        exist_ok=True,
        pretrained=True,
        plots=True
    )

    print("\nTraining completed successfully!")
    print("Model training results:", results)
    print(
        "\nBest model location:",
        "runs/ecowise/waste_detector/weights/best.pt"
    )

if __name__ == "__main__":
    main()
