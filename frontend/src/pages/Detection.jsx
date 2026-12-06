
import { useState } from "react";
import {
    Upload,
    ScanSearch,
    Image as ImageIcon,
    LoaderCircle,
    AlertTriangle,
    CheckCircle2,
    Map,
    Trash2
} from "lucide-react";
import { analyzeRoadImage } from "../services/api";

function Detection() {
    const [file, setFile] = useState(null);
    const [preview, setPreview] = useState("");
    const [result, setResult] = useState(null);
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState("");

    const handleFile = (selectedFile) => {
        if (!selectedFile) return;

        if (!selectedFile.type.startsWith("image/")) {
            setError("Please select a valid image.");
            return;
        }

        setFile(selectedFile);
        setPreview(URL.createObjectURL(selectedFile));
        setResult(null);
        setError("");
    };

    const handleAnalyze = async () => {
        if (!file) {
            setError("Please upload a road image first.");
            return;
        }

        setLoading(true);
        setError("");
        setResult(null);

        try {
            const data = await analyzeRoadImage(file);
            setResult(data);
        } catch (err) {
            setError(
                err.response?.data?.detail ||
                "Analysis failed. Please check that the backend is running."
            );
        } finally {
            setLoading(false);
        }
    };

    const clearImage = () => {
        if (preview) URL.revokeObjectURL(preview);

        setFile(null);
        setPreview("");
        setResult(null);
        setError("");
    };

    return (
        <div className="detection-page">
            <div className="page-heading">
                <div>
                    <span className="eyebrow">COMPUTER VISION ENGINE</span>
                    <h1>AI Road Detection</h1>
                    <p>Upload a road image and analyze its condition using AI.</p>
                </div>

                <div className="live-status">
                    <span className="status-dot"></span>
                    AI Engine Ready
                </div>
            </div>

            <div className="model-info-grid">
                <div className="model-info">
                    <ScanSearch size={20} />
                    <div>
                        <strong>YOLO26s RDD</strong>
                        <span>Road crack detection</span>
                    </div>
                </div>

                <div className="model-info">
                    <AlertTriangle size={20} />
                    <div>
                        <strong>YOLOv8</strong>
                        <span>Pothole detection</span>
                    </div>
                </div>

                <div className="model-info">
                    <Map size={20} />
                    <div>
                        <strong>SegFormer-B0</strong>
                        <span>Road segmentation</span>
                    </div>
                </div>
            </div>

            <div className="detection-layout">
                <section className="panel upload-panel">
                    <div className="panel-heading">
                        <div>
                            <h2>Upload Road Image</h2>
                            <p>Select an image to begin analysis</p>
                        </div>
                        <ImageIcon size={22} />
                    </div>

                    {!preview ? (
                        <label className="upload-zone">
                            <input
                                type="file"
                                accept="image/*"
                                onChange={(e) => handleFile(e.target.files?.[0])}
                                hidden
                            />
                            <div className="upload-icon">
                                <Upload size={30} />
                            </div>
                            <h3>Drop your image here</h3>
                            <p>or click to browse your files</p>
                            <span>JPG, JPEG, PNG supported</span>
                        </label>
                    ) : (
                        <div className="preview-container">
                            <img src={preview} alt="Uploaded road preview" />
                            <div className="preview-caption">
                                <span>{file?.name}</span>
                                <button onClick={clearImage} title="Remove image">
                                    <Trash2 size={17} />
                                </button>
                            </div>
                        </div>
                    )}

                    {error && (
                        <div className="error-message">
                            <AlertTriangle size={17} />
                            {error}
                        </div>
                    )}

                    <button
                        className="analyze-button"
                        onClick={handleAnalyze}
                        disabled={!file || loading}
                    >
                        {loading ? (
                            <>
                                <LoaderCircle className="spin" size={19} />
                                Analyzing Image...
                            </>
                        ) : (
                            <>
                                <ScanSearch size={19} />
                                Analyze Road Image
                            </>
                        )}
                    </button>

                    <p className="upload-note">
                        All three AI models will process your uploaded image.
                    </p>
                </section>

                <section className="panel result-panel">
                    <div className="panel-heading">
                        <div>
                            <h2>Analysis Results</h2>
                            <p>AI-generated road condition report</p>
                        </div>
                        <CheckCircle2 size={22} />
                    </div>

                    {!result ? (
                        <div className="empty-results">
                            <div className="empty-icon">
                                <ScanSearch size={34} />
                            </div>
                            <h3>Waiting for Analysis</h3>
                            <p>
                                Upload an image and start analysis to see
                                road damage and segmentation results.
                            </p>
                        </div>
                    ) : (
                        <div className="results-content">
                            <div className="result-stat-grid">
                                <div className="result-stat">
                                    <span>Total Damage</span>
                                    <strong>{result.total_detections}</strong>
                                </div>

                                <div className="result-stat">
                                    <span>Road Detected</span>
                                    <strong className={result.road_detected ? "good" : "bad"}>
                                        {result.road_detected ? "Yes" : "No"}
                                    </strong>
                                </div>

                                <div className="result-stat">
                                    <span>Road Coverage</span>
                                    <strong>{result.road_percentage}%</strong>
                                </div>
                            </div>

                            <div className="damage-list">
                                <h3>Detected Damage</h3>

                                {result.detections.length === 0 ? (
                                    <p className="no-damage">
                                        No road damage was detected in this image.
                                    </p>
                                ) : (
                                    result.detections.map((item, index) => (
                                        <div className="damage-item" key={index}>
                                            <div>
                                                <strong>{item.damage_type}</strong>
                                                <span>{item.source_model}</span>
                                            </div>
                                            <span className="confidence">
                                                {(item.confidence * 100).toFixed(1)}%
                                            </span>
                                        </div>
                                    ))
                                )}
                            </div>
                        </div>
                    )}
                </section>
            </div>

            {result && (
                <section className="panel output-panel">
                    <div className="panel-heading">
                        <div>
                            <h2>Combined AI Visualization</h2>
                            <p>Road segmentation and damage detection overlay</p>
                        </div>
                        <CheckCircle2 size={22} />
                    </div>

                    <img
                        className="combined-image"
                        src={`data:image/jpeg;base64,${result.combined_image}`}
                        alt="Combined road analysis result"
                    />
                </section>
            )}
        </div>
    );
}

export default Detection;
