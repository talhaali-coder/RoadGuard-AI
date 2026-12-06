
from pathlib import Path
from ultralytics import YOLO
from rfdetr import RFDETRNano
import supervision as sv
import cv2
import csv
import time

YOLO_PATH = "models/road_damage_yolov8s.pt"
RFDETR_PATH = "models/rfdetr_nano/checkpoint_best_total.pth"

UPLOAD_DIR = Path("uploads")
OUTPUT_DIR = Path("results/model_comparison")

YOLO_DIR = OUTPUT_DIR / "yolov8s"
RFDETR_DIR = OUTPUT_DIR / "rfdetr_nano"

YOLO_DIR.mkdir(parents=True, exist_ok=True)
RFDETR_DIR.mkdir(parents=True, exist_ok=True)

image_extensions = {".jpg", ".jpeg", ".png", ".webp"}

images = sorted(
    path for path in UPLOAD_DIR.iterdir()
    if path.suffix.lower() in image_extensions
)

print("Loading YOLOv8s...")
yolo_model = YOLO(YOLO_PATH)

print("Loading RF-DETR Nano...")
rfdetr_model = RFDETRNano(
    pretrain_weights=RFDETR_PATH,
    num_classes=4
)

results = []

for image_path in images:
    print(f"\nTesting: {image_path.name}")

    image = cv2.imread(str(image_path))

    if image is None:
        print("Could not read image. Skipping.")
        continue

    # YOLOv8s detection
    start = time.time()

    yolo_result = yolo_model.predict(
        source=str(image_path),
        conf=0.25,
        device="cpu",
        verbose=False
    )[0]

    yolo_time = time.time() - start

    yolo_annotated = yolo_result.plot()

    cv2.imwrite(
        str(YOLO_DIR / f"{image_path.stem}_yolo.jpg"),
        yolo_annotated
    )

    if len(yolo_result.boxes) == 0:
        results.append([
            image_path.name, "YOLOv8s",
            "No detection", 0, round(yolo_time, 3)
        ])

    for box in yolo_result.boxes:
        class_id = int(box.cls[0])
        confidence = float(box.conf[0])
        class_name = yolo_model.names[class_id]

        results.append([
            image_path.name,
            "YOLOv8s",
            class_name,
            round(confidence, 4),
            round(yolo_time, 3)
        ])

    # RF-DETR detection
    start = time.time()

    rf_detections = rfdetr_model.predict(
        str(image_path),
        threshold=0.25
    )

    rf_time = time.time() - start

    labels = [
        f"{name} {confidence:.2f}"
        for name, confidence in zip(
            rf_detections.data["class_name"],
            rf_detections.confidence
        )
    ]

    annotated = sv.BoxAnnotator().annotate(
        scene=image.copy(),
        detections=rf_detections
    )

    annotated = sv.LabelAnnotator().annotate(
        scene=annotated,
        detections=rf_detections,
        labels=labels
    )

    cv2.imwrite(
        str(RFDETR_DIR / f"{image_path.stem}_rfdetr.jpg"),
        annotated
    )

    if len(rf_detections) == 0:
        results.append([
            image_path.name, "RF-DETR Nano",
            "No detection", 0, round(rf_time, 3)
        ])

    for name, confidence in zip(
        rf_detections.data["class_name"],
        rf_detections.confidence
    ):
        results.append([
            image_path.name,
            "RF-DETR Nano",
            name,
            round(float(confidence), 4),
            round(rf_time, 3)
        ])

    print(
        f"YOLO: {len(yolo_result.boxes)} detections "
        f"({yolo_time:.2f}s)"
    )

    print(
        f"RF-DETR: {len(rf_detections)} detections "
        f"({rf_time:.2f}s)"
    )

# Save CSV report
csv_path = OUTPUT_DIR / "comparison_report.csv"

with csv_path.open("w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    writer.writerow([
        "Image",
        "Model",
        "Detected Class",
        "Confidence",
        "Inference Time (seconds)"
    ])

    writer.writerows(results)

print("\n================================")
print("MODEL COMPARISON COMPLETED")
print("================================")
print("Images tested:", len(images))
print("YOLO results:", YOLO_DIR)
print("RF-DETR results:", RFDETR_DIR)
print("CSV report:", csv_path)
