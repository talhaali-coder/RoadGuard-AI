from app.database import engine, Base
from app import models
from fastapi import FastAPI
from app.routes.analysis import router as analysis_router
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI(
    title="RoadGuard AI",
    description="AI-Powered Road Damage Detection System",
    version="1.0.0"
)

# Create database tables
Base.metadata.create_all(bind=engine)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(analysis_router)


@app.get("/")
def home():
    return {
        "message": "RoadGuard AI Backend is Running",
        "status": "success"
    }


@app.get("/api/health")
def health_check():
    return {
        "status": "healthy",
        "project": "RoadGuard AI"
    }
