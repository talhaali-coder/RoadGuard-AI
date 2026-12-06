# RoadGuard AI

### Intelligent Road Damage Detection & Road Segmentation

RoadGuard AI is a computer vision application designed to detect road damage and segment road surfaces from uploaded images. It combines pretrained deep-learning models with a web-based interface to help visualize and analyze road conditions.

## Features

- **Road Damage Detection:** Detects longitudinal cracks, transverse cracks, alligator cracks, and potholes.
- **Road Segmentation:** Identifies road regions in images using a pretrained segmentation model.
- **Visual Results:** Displays detected damage, confidence scores, and segmentation results.
- **Analysis History:** Saves previous image analyses in a local SQLite database.
- **Reports & Analytics:** Displays analysis statistics and road coverage information.
- **REST API:** Provides backend endpoints through FastAPI.
- **CPU Inference:** Designed to run without requiring a dedicated GPU.

## Technology Stack

| Component         | Technology              |
| ----------------- | ----------------------- |
| Frontend          | React, Vite, JavaScript |
| Backend           | Python, FastAPI         |
| Object Detection  | YOLO26s RDD, YOLOv8     |
| Road Segmentation | SegFormer-B0            |
| Image Processing  | OpenCV, NumPy           |
| Database          | SQLite, SQLAlchemy      |
| Visualization     | Recharts                |
| API Communication | Axios                   |

## AI Models

RoadGuard AI uses pretrained models for different computer vision tasks:

| Model                | Purpose                         |
| -------------------- | ------------------------------- |
| YOLO26s RDD          | Road crack and damage detection |
| YOLOv8 Pothole Model | Dedicated pothole detection     |
| SegFormer-B0         | Road surface segmentation       |

### Model Sources

- [YOLO26s RDD Base – Hugging Face](https://huggingface.co/TamAko783/YOLO26s_RDD_Base)
- [Pothole-Finetuned-YOLOv8 – Hugging Face](https://huggingface.co/Harisanth/Pothole-Finetuned-YOLOv8)
- [SegFormer-B0 Cityscapes – Hugging Face](https://huggingface.co/nvidia/segformer-b0-finetuned-cityscapes-1024-1024)

**Important:** Model weights are not included in this repository because of their file size. Download the required weights from their respective model repositories and place them in the paths expected by the backend configuration. Review each model's license and usage conditions before redistribution or commercial use.

## Project Structure

```text
RoadGuard-AI/
│
├── backend/
│   ├── app/
│   │   ├── routes/
│   │   ├── services/
│   │   ├── utils/
│   │   ├── database.py
│   │   ├── main.py
│   │   └── models.py
│   ├── uploads/
│   ├── results/
│   ├── requirements.txt
│   └── test_*.py
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── services/
│   │   ├── App.jsx
│   │   └── index.css
│   ├── package.json
│   └── vite.config.js
│
├── .gitignore
└── README.md
```

## Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/talhaali-coder/RoadGuard-AI.git
cd RoadGuard-AI
```

### 2. Backend Setup

Open a terminal:

```bash
cd backend
```

Create and activate a Python virtual environment.

**Windows PowerShell:**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Download and configure the required pretrained model weights using the model sources above.

Start the backend:

```bash
python -m uvicorn app.main:app --reload
```

Backend API:

`http://127.0.0.1:8000`

Interactive API documentation:

`http://127.0.0.1:8000/docs`

### 3. Frontend Setup

Open another terminal:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Start the frontend:

```bash
npm run dev
```

Open the local Vite URL shown in your terminal, normally:

`http://localhost:5173`

## API Endpoints

| Method | Endpoint                | Description                  |
| ------ | ----------------------- | ---------------------------- |
| POST   | `/api/analysis/image`   | Analyze an uploaded image    |
| GET    | `/api/analysis/history` | Retrieve analysis history    |
| GET    | `/api/analysis/reports` | Retrieve analysis statistics |
| GET    | `/api/analysis/test`    | Test the analysis API        |

## System Requirements

- Windows, Linux, or macOS
- Python 3.12 recommended
- Node.js and npm
- 8 GB RAM minimum; 16 GB recommended
- Internet connection for initial dependency and model downloads
- Dedicated GPU is optional

## Project Goals

The main objective of RoadGuard AI is to demonstrate how computer vision and pretrained deep-learning models can support automated road-condition analysis.

The project combines object detection, semantic segmentation, image processing, backend API development, and frontend visualization in one application.

## License & Attribution

This repository contains the application source code. Third-party pretrained models remain subject to their respective licenses and terms. Refer to the linked model repositories for their latest licensing information.

## Author

**Talha Ali**

Computer Vision Project — RoadGuard AI