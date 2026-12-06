
from app.services.detection_service import detect_road_damage
import cv2

image_path = "uploads/road_test04.jpg"

result = detect_road_damage(image_path)

print("\nROAD DAMAGE DETECTION RESULTS")
print("--------------------------------")

print("Total detections:", result["total_detections"])

for detection in result["detections"]:
    print("\nDamage:", detection["damage_type"])
    print("Confidence:", detection["confidence"])
    print("Bounding Box:", detection["bounding_box"])

cv2.imwrite(
    "results/road_detection_result.jpg",
    result["annotated_image"]
)

print("\nAnnotated image saved successfully!")
print("Location: results/road_detection_result.jpg")
