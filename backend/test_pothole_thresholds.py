
from ultralytics import YOLO

model = YOLO("models/yolo26s_rdd/YOLO26s_RDD_Base.pt")

image_path = "uploads/pothole.png"

for threshold in [0.10, 0.15, 0.20, 0.25]:
    results = model.predict(
        source=image_path,
        conf=threshold,
        device="cpu",
        verbose=False
    )[0]

    print(f"\nConfidence threshold: {threshold}")
    print("Detections:", len(results.boxes))

    for box in results.boxes:
        class_id = int(box.cls[0])
        confidence = float(box.conf[0])

        print(
            model.names[class_id],
            round(confidence, 4)
        )
