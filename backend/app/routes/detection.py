
from fastapi import APIRouter, UploadFile, File, HTTPException
from app.services.detection_service import detect_road_damage
from pathlib import Path
import shutil
import uuid
import cv2

router = APIRouter(prefix="/api/detection", tags=["Road Damage Detection"])

BASE_DIR = Path(__file__).resolve().parents[2]
UPLOAD_DIR = BASE_DIR / "uploads"
RESULT_DIR = BASE_DIR / "results"

UPLOAD_DIR.mkdir(exist_ok=True)
RESULT_DIR.mkdir(exist_ok=True)


@router.post("/image")
async def detect_image(file: UploadFile = File(...)):

    if not file.content_type or not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="Please upload a valid image.")

    extension = Path(file.filename or "").suffix.lower()

    if extension not in [".jpg", ".jpeg", ".png", ".webp"]:
        raise HTTPException(status_code=400, detail="Unsupported image format.")

    unique_id = uuid.uuid4().hex

    input_path = UPLOAD_DIR / f"{unique_id}{extension}"
    output_path = RESULT_DIR / f"{unique_id}_result.jpg"

    try:
        with input_path.open("wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        result = detect_road_damage(str(input_path))

        cv2.imwrite(str(output_path), result["annotated_image"])

        return {
            "success": True,
            "total_detections": result["total_detections"],
            "detections": result["detections"],
            "result_image": f"/api/detection/result/{output_path.name}"
        }

    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))

    finally:
        await file.close()
        if input_path.exists():
            input_path.unlink()


@router.get("/result/{filename}")
def get_result(filename: str):
    from fastapi.responses import FileResponse

    if not filename.endswith("_result.jpg") or Path(filename).name != filename:
        raise HTTPException(status_code=400, detail="Invalid filename.")

    path = RESULT_DIR / filename

    if not path.is_file():
        raise HTTPException(status_code=404, detail="Result image not found.")

    return FileResponse(path, media_type="image/jpeg")
