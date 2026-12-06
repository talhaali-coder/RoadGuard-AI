
from pathlib import Path
from ultralytics import YOLO
import cv2
import csv
import time

MODEL_PATH = "models/yolo26s_rdd/YOLO26s_RDD_Base.pt"
UPLOAD_DIR = Path("uploads")
OUTPUT_DIR = Path("results/yolo26s_rdd")

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

model = YOLO(MODEL_PATH)

image_extensions = {".jpg", ".jpeg", ".png", ".webp"}

images = sorted(
    path for path in UPLOAD_DIR.iterdir()
    if path.suffix.lower() in image_extensions
)

results = []

print("\nYOLO26s ROAD DAMAGE DETECTION")
print("--------------------------------")

for image_path in images:
    print(f"\nTesting: {image_path.name}")

    start = time.time()

    prediction = model.predict(
        source=str(image_path),
        conf=0.25,
        device="cpu",
        verbose=False
    )[0]

    inference_time = time.time() - start

    annotated_image = prediction.plot()

    output_path = OUTPUT_DIR / f"{image_path.stem}_yolo26s.jpg"
    cv2.imwrite(str(output_path), annotated_image)

    if len(prediction.boxes) == 0:
        results.append([
            image_path.name,
            "No detection",
            0,
            round(inference_time, 3)
        ])

        print("No damage detected.")

    for box in prediction.boxes:
        class_id = int(box.cls[0])
        confidence = float(box.conf[0])
        class_name = model.names[class_id]

        results.append([
            image_path.name,
            class_name,
            round(confidence, 4),
            round(inference_time, 3)
        ])

        print("Damage:", class_name)
        print("Confidence:", round(confidence, 4))

    print("Inference time:", round(inference_time, 3), "seconds")

csv_path = OUTPUT_DIR / "yolo26s_report.csv"

with csv_path.open("w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow([
        "Image",
        "Detected Class",
        "Confidence",
        "Inference Time (seconds)"
    ])
    writer.writerows(results)

print("\n================================")
print("YOLO26s TEST COMPLETED")
print("================================")
print("Images tested:", len(images))
print("Annotated images:", OUTPUT_DIR)
print("CSV report:", csv_path)
