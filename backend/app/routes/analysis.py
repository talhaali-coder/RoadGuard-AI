
from fastapi import APIRouter, UploadFile, File, HTTPException, Depends
from pathlib import Path
from sqlalchemy.orm import Session

import cv2
import base64
import uuid

from app.database import get_db
from app.models import AnalysisHistory
from app.services.detection_service import detect_road_damage
from app.services.segmentation_service import segment_road

router = APIRouter(prefix="/api/analysis", tags=["Image Analysis"])

BASE_DIR = Path(__file__).resolve().parents[2]
UPLOAD_DIR = BASE_DIR / "uploads"
UPLOAD_DIR.mkdir(exist_ok=True)


@router.post("/image")
async def analyze_image(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):

    if not file.content_type or not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="Please upload an image.")

    image_path = UPLOAD_DIR / f"{uuid.uuid4().hex}_{Path(file.filename).name}"

    try:
        contents = await file.read()

        if not contents:
            raise HTTPException(status_code=400, detail="Uploaded file is empty.")

        image_path.write_bytes(contents)

        detection_result = detect_road_damage(str(image_path))
        segmentation_result = segment_road(str(image_path))

        combined_image = cv2.addWeighted(
            detection_result["annotated_image"],
            0.55,
            segmentation_result["segmented_image"],
            0.45,
            0
        )

        success, encoded_image = cv2.imencode(".jpg", combined_image)

        if not success:
            raise HTTPException(status_code=500, detail="Could not encode result image.")

        image_base64 = base64.b64encode(
            encoded_image.tobytes()
        ).decode("utf-8")

        pothole_count = sum(
            1 for d in detection_result["detections"]
            if d["damage_type"] == "Pothole"
        )

        crack_count = sum(
            1 for d in detection_result["detections"]
            if d["damage_type"] != "Pothole"
        )

        history = AnalysisHistory(
            filename=file.filename,
            total_detections=detection_result["total_detections"],
            pothole_count=pothole_count,
            crack_count=crack_count,
            road_detected="Yes" if segmentation_result["road_detected"] else "No",
            road_percentage=segmentation_result["road_percentage"]
        )

        db.add(history)
        db.commit()
        db.refresh(history)

        return {
            "success": True,
            "analysis_id": history.id,
            "filename": file.filename,
            "total_detections": detection_result["total_detections"],
            "detections": detection_result["detections"],
            "road_detected": segmentation_result["road_detected"],
            "road_percentage": segmentation_result["road_percentage"],
            "combined_image": image_base64
        }

    finally:
        if image_path.exists():
            image_path.unlink()


@router.get("/test")
def test_analysis():
    return {"message": "Analysis router is working"}


@router.get("/history")
def get_analysis_history(db: Session = Depends(get_db)):

    records = (
        db.query(AnalysisHistory)
        .order_by(AnalysisHistory.created_at.desc())
        .all()
    )

    return [
        {
            "id": record.id,
            "filename": record.filename,
            "total_detections": record.total_detections,
            "pothole_count": record.pothole_count,
            "crack_count": record.crack_count,
            "road_detected": record.road_detected,
            "road_percentage": record.road_percentage,
            "created_at": record.created_at
        }
        for record in records
    ]
    
@router.get("/reports")
def get_analysis_reports(db: Session = Depends(get_db)):

    records = (
        db.query(AnalysisHistory)
        .order_by(AnalysisHistory.created_at.asc())
        .all()
    )

    total_analyses = len(records)
    total_potholes = sum(r.pothole_count or 0 for r in records)
    total_cracks = sum(r.crack_count or 0 for r in records)

    average_road_coverage = (
        round(sum(r.road_percentage or 0 for r in records) / total_analyses, 2)
        if total_analyses else 0
    )

    damage_distribution = [
        {"name": "Potholes", "value": total_potholes},
        {"name": "Cracks", "value": total_cracks}
    ]

    activity = {}

    for record in records:
        if record.created_at:
            date = record.created_at.strftime("%Y-%m-%d")

            if date not in activity:
                activity[date] = {
                    "date": date,
                    "analyses": 0,
                    "detections": 0
                }

            activity[date]["analyses"] += 1
            activity[date]["detections"] += record.total_detections or 0

    return {
        "summary": {
            "total_analyses": total_analyses,
            "total_potholes": total_potholes,
            "total_cracks": total_cracks,
            "total_detections": total_potholes + total_cracks,
            "average_road_coverage": average_road_coverage
        },
        "damage_distribution": damage_distribution,
        "activity": list(activity.values())
    }

    