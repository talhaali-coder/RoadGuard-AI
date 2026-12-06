
from ultralytics import YOLO
from pathlib import Path
import cv2

BASE_DIR = Path(__file__).resolve().parents[2]

CRACK_MODEL_PATH = BASE_DIR / "models" / "yolo26s_rdd" / "YOLO26s_RDD_Base.pt"
POTHOLE_MODEL_PATH = BASE_DIR / "models" / "pothole_detector" / "best.pt"

crack_model = YOLO(str(CRACK_MODEL_PATH))
pothole_model = YOLO(str(POTHOLE_MODEL_PATH))

CRACK_CLASSES = {
    0: "Longitudinal Crack",
    1: "Transverse Crack",
    2: "Alligator Crack"
}


def calculate_iou(box1, box2):
    x1 = max(box1["x1"], box2["x1"])
    y1 = max(box1["y1"], box2["y1"])
    x2 = min(box1["x2"], box2["x2"])
    y2 = min(box1["y2"], box2["y2"])

    intersection = max(0, x2 - x1) * max(0, y2 - y1)

    area1 = (
        (box1["x2"] - box1["x1"]) *
        (box1["y2"] - box1["y1"])
    )

    area2 = (
        (box2["x2"] - box2["x1"]) *
        (box2["y2"] - box2["y1"])
    )

    union = area1 + area2 - intersection

    if union <= 0:
        return 0

    return intersection / union


def remove_duplicate_potholes(detections, iou_threshold=0.25):
    potholes = [
        d for d in detections
        if d["damage_type"] == "Pothole"
    ]

    other_detections = [
        d for d in detections
        if d["damage_type"] != "Pothole"
    ]

    potholes.sort(
        key=lambda d: d["confidence"],
        reverse=True
    )

    filtered_potholes = []

    for candidate in potholes:
        candidate_box = candidate["bounding_box"]

        duplicate = False

        for kept in filtered_potholes:
            kept_box = kept["bounding_box"]

            if calculate_iou(candidate_box, kept_box) > iou_threshold:
                duplicate = True
                break

        if not duplicate:
            filtered_potholes.append(candidate)

    return other_detections + filtered_potholes


def detect_road_damage(image_path: str):
    image = cv2.imread(str(image_path))

    if image is None:
        raise ValueError("Could not read input image")

    detections = []

    crack_results = crack_model.predict(
        source=image,
        conf=0.25,
        iou=0.45,
        device="cpu",
        verbose=False
    )[0]

    for box in crack_results.boxes:
        class_id = int(box.cls[0])

        if class_id not in CRACK_CLASSES:
            continue

        confidence = float(box.conf[0])
        x1, y1, x2, y2 = map(int, box.xyxy[0].tolist())

        detections.append({
            "class_id": class_id,
            "damage_type": CRACK_CLASSES[class_id],
            "confidence": round(confidence, 4),
            "source_model": "YOLO26s RDD",
            "bounding_box": {
                "x1": x1, "y1": y1,
                "x2": x2, "y2": y2
            }
        })

    pothole_results = pothole_model.predict(
        source=image,
        conf=0.28,
        iou=0.45,
        device="cpu",
        verbose=False
    )[0]

    for box in pothole_results.boxes:
        confidence = float(box.conf[0])
        x1, y1, x2, y2 = map(int, box.xyxy[0].tolist())

        detections.append({
            "class_id": 3,
            "damage_type": "Pothole",
            "confidence": round(confidence, 4),
            "source_model": "Pothole-Finetuned-YOLOv8",
            "bounding_box": {
                "x1": x1, "y1": y1,
                "x2": x2, "y2": y2
            }
        })

    detections = remove_duplicate_potholes(detections)

    
# Draw all detections on one image

    # Draw all detections on one image
    annotated_image = image.copy()

    for detection in detections:
        box = detection["bounding_box"]
        is_pothole = detection["damage_type"] == "Pothole"

        color = (0, 165, 255) if is_pothole else (0, 220, 0)

        label = (
            f"{detection['damage_type']} "
            f"{detection['confidence']:.2f}"
        )

        x1, y1 = box["x1"], box["y1"]
        x2, y2 = box["x2"], box["y2"]

        cv2.rectangle(
            annotated_image,
            (x1, y1),
            (x2, y2),
            color,
            2
        )

        font = cv2.FONT_HERSHEY_SIMPLEX
        font_scale = 0.55
        thickness = 2

        (text_width, text_height), baseline = cv2.getTextSize(
            label, font, font_scale, thickness
        )

        label_y = max(y1, text_height + 10)

        cv2.rectangle(
            annotated_image,
            (x1, label_y - text_height - 8),
            (min(x1 + text_width + 8, image.shape[1]), label_y + baseline),
            color,
            -1
        )

        cv2.putText(
            annotated_image,
            label,
            (x1 + 4, label_y - 4),
            font,
            font_scale,
            (255, 255, 255),
            thickness
        )

    return {
        "total_detections": len(detections),
        "detections": detections,
        "annotated_image": annotated_image
    }
