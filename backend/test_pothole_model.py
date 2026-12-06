
from pathlib import Path
from ultralytics import YOLO
import cv2
import csv
import time

model = YOLO("models/pothole_detector/best.pt")

upload_dir = Path("uploads")
output_dir = Path("results/pothole_model")

output_dir.mkdir(parents=True, exist_ok=True)

images = sorted(
    p for p in upload_dir.iterdir()
    if p.suffix.lower() in {".jpg", ".jpeg", ".png", ".webp"}
)

report = []

for image_path in images:
    print(f"\nTesting: {image_path.name}")

    start = time.time()

    result = model.predict(
        source=str(image_path),
        conf=0.10,
        device="cpu",
        verbose=False
    )[0]

    elapsed = time.time() - start

    cv2.imwrite(
        str(output_dir / f"{image_path.stem}_pothole.jpg"),
        result.plot()
    )

    if len(result.boxes) == 0:
        print("No pothole detected.")
        report.append([image_path.name, "No detection", 0, round(elapsed, 3)])

    for box in result.boxes:
        confidence = float(box.conf[0])

        print("Pothole confidence:", round(confidence, 4))

        report.append([
            image_path.name,
            "Pothole",
            round(confidence, 4),
            round(elapsed, 3)
        ])

    print("Inference time:", round(elapsed, 3), "seconds")

with open(output_dir / "report.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Image", "Detection", "Confidence", "Inference Time"])
    writer.writerows(report)

print("\nPOTHOLE MODEL TEST COMPLETED")
print("Images tested:", len(images))
print("Results:", output_dir)
