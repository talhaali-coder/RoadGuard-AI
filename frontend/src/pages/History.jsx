
import { useEffect, useState } from "react";
import api from "../services/api";
import { History as HistoryIcon, RefreshCw } from "lucide-react";

function History() {
    const [records, setRecords] = useState([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState("");

    const fetchHistory = async () => {
        try {
            setLoading(true);
            setError("");

            const response = await api.get("/api/analysis/history");
            setRecords(response.data);
        } catch (err) {
            setError("Unable to load analysis history.");
        } finally {
            setLoading(false);
        }
    };

    useEffect(() => {
        fetchHistory();
    }, []);

    return (
        <div className="page-container">
            <div className="page-header">
                <div>
                    <h1>Analysis History</h1>
                    <p>Review your previously analyzed road images.</p>
                </div>

                <button className="refresh-btn" onClick={fetchHistory}>
                    <RefreshCw size={17} />
                    Refresh
                </button>
            </div>

            {loading ? (
                <p>Loading history...</p>
            ) : error ? (
                <p>{error}</p>
            ) : records.length === 0 ? (
                <div className="empty-state">
                    <HistoryIcon size={40} />
                    <h3>No analysis records yet</h3>
                    <p>Analyze a road image to see its results here.</p>
                </div>
            ) : (
                <div className="history-table-wrapper">
                    <table className="history-table">
                        <thead>
                            <tr>
                                <th>ID</th>
                                <th>Filename</th>
                                <th>Detections</th>
                                <th>Potholes</th>
                                <th>Cracks</th>
                                <th>Road Coverage</th>
                                <th>Date</th>
                            </tr>
                        </thead>

                        <tbody>
                            {records.map((record) => (
                                <tr key={record.id}>
                                    <td>#{record.id}</td>
                                    <td>{record.filename}</td>
                                    <td>{record.total_detections}</td>
                                    <td>{record.pothole_count}</td>
                                    <td>{record.crack_count}</td>
                                    <td>{record.road_percentage}%</td>
                                    <td>
                                        {record.created_at
                                            ? new Date(record.created_at).toLocaleString()
                                            : "—"}
                                    </td>
                                </tr>
                            ))}
                        </tbody>
                    </table>
                </div>
            )}
        </div>
    );
}

export default History;
