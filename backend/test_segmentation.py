
from app.services.segmentation_service import segment_road
import cv2

image_path = "uploads/pothole.png"

result = segment_road(image_path)

cv2.imwrite(
    "results/road_segmentation.jpg",
    result["segmented_image"]
)

cv2.imwrite(
    "results/road_mask.jpg",
    result["road_mask"]
)

print("ROAD SEGMENTATION RESULTS")
print("-------------------------")
print("Road detected:", result["road_detected"])
print("Road coverage:", result["road_percentage"], "%")
print("Segmented image saved!")
