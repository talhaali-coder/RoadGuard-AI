
from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.sql import func

from app.database import Base


class AnalysisHistory(Base):
    __tablename__ = "analysis_history"

    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String, nullable=False)
    total_detections = Column(Integer, default=0)
    pothole_count = Column(Integer, default=0)
    crack_count = Column(Integer, default=0)
    road_detected = Column(String, default="Yes")
    road_percentage = Column(Float, default=0.0)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
