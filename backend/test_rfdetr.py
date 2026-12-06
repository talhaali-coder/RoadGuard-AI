
from rfdetr import RFDETRNano
import supervision as sv
import cv2
import time

MODEL_PATH = "models/rfdetr_nano/checkpoint_best_total.pth"
IMAGE_PATH = "uploads/pothole.png"
OUTPUT_PATH = "results/rfdetr_detection_result.jpg"

print("Loading RF-DETR Nano...")

model = RFDETRNano(
    pretrain_weights=MODEL_PATH,
    num_classes=4
)

print("Running detection...")

start_time = time.time()

detections = model.predict(
    IMAGE_PATH,
    threshold=0.25
)

elapsed_time = time.time() - start_time

image = cv2.imread(IMAGE_PATH)

box_annotator = sv.BoxAnnotator()
label_annotator = sv.LabelAnnotator()

labels = [
    f"{name} {confidence:.2f}"
    for name, confidence in zip(
        detections.data["class_name"],
        detections.confidence
    )
]

annotated_image = box_annotator.annotate(
    scene=image.copy(),
    detections=detections
)

annotated_image = label_annotator.annotate(
    scene=annotated_image,
    detections=detections,
    labels=labels
)

cv2.imwrite(OUTPUT_PATH, annotated_image)

print("\nDetection Results")
print("----------------------")
print("Total detections:", len(detections))
print("Inference time:", round(elapsed_time, 2), "seconds")
print("Saved image:", OUTPUT_PATH)

for label in labels:
    print("Detected:", label)
