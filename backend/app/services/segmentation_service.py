
from transformers import SegformerImageProcessor, SegformerForSemanticSegmentation
from pathlib import Path
from PIL import Image
import torch
import cv2
import numpy as np

MODEL_NAME = "nvidia/segformer-b0-finetuned-cityscapes-1024-1024"

processor = SegformerImageProcessor.from_pretrained(MODEL_NAME)

model = SegformerForSemanticSegmentation.from_pretrained(
    MODEL_NAME
)

model.eval()
model.to("cpu")


def segment_road(image_path: str):
    image = Image.open(image_path).convert("RGB")
    original = np.array(image)

    inputs = processor(images=image, return_tensors="pt")

    with torch.no_grad():
        outputs = model(**inputs)

    logits = outputs.logits

    upsampled = torch.nn.functional.interpolate(
        logits,
        size=(original.shape[0], original.shape[1]),
        mode="bilinear",
        align_corners=False
    )

    prediction = upsampled.argmax(dim=1)[0].cpu().numpy()

    # Cityscapes class ID 0 = road
    road_mask = (prediction == 0).astype(np.uint8) * 255

    overlay = original.copy()
    overlay[road_mask == 255] = (
    overlay[road_mask == 255] * 0.75
    + np.array([0, 255, 0]) * 0.25
).astype(np.uint8)

    boundary = cv2.Canny(road_mask, 50, 150)
    overlay[boundary > 0] = [255, 0, 0]

    return {
        "road_detected": bool(np.any(road_mask)),
        "road_percentage": round(
            float(np.mean(road_mask > 0) * 100), 2
        ),
        "road_mask": road_mask,
        "segmented_image": cv2.cvtColor(
            overlay, cv2.COLOR_RGB2BGR
        )
    }
