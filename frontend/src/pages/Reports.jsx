
import { useEffect, useState } from "react";
import {
    BarChart,
    Bar,
    XAxis,
    YAxis,
    CartesianGrid,
    Tooltip,
    ResponsiveContainer,
    PieChart,
    Pie,
    Cell,
    Legend
} from "recharts";
import { FileBarChart, ScanSearch, AlertTriangle, Car } from "lucide-react";
import api from "../services/api";

const COLORS = ["#f59e0b", "#06b6d4"];

function Reports() {
    const [report, setReport] = useState(null);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState("");

    const fetchReports = async () => {
        try {
            setLoading(true);
            setError("");

            const response = await api.get("/api/analysis/reports");
            setReport(response.data);
        } catch (err) {
            setError("Unable to load reports.");
        } finally {
            setLoading(false);
        }
    };

    useEffect(() => {
        fetchReports();
    }, []);

    if (loading) return <div className="dashboard-page">Loading reports...</div>;
    if (error) return <div className="dashboard-page">{error}</div>;
    if (!report) return null;

    const stats = [
        {
            title: "Total Analyses",
            value: report.summary.total_analyses,
            icon: ScanSearch,
            color: "blue"
        },
        {
            title: "Total Detections",
            value: report.summary.total_detections,
            icon: AlertTriangle,
            color: "orange"
        },
        {
            title: "Potholes",
            value: report.summary.total_potholes,
            icon: AlertTriangle,
            color: "purple"
        },
        {
            title: "Average Road Coverage",
            value: `${report.summary.average_road_coverage}%`,
            icon: Car,
            color: "green"
        }
    ];

    return (
        <div className="dashboard-page">
            <div className="page-heading">
                <div>
                    <span className="eyebrow">ANALYTICS</span>
                    <h1>Analysis Reports</h1>
                    <p>Road damage statistics and AI analysis performance.</p>
                </div>

                <button className="refresh-btn" onClick={fetchReports}>
                    <FileBarChart size={17} />
                    Refresh Reports
                </button>
            </div>

            <div className="stats-grid">
                {stats.map((stat) => {
                    const Icon = stat.icon;

                    return (
                        <div className="stat-card" key={stat.title}>
                            <div className={`stat-icon ${stat.color}`}>
                                <Icon size={22} />
                            </div>

                            <p>{stat.title}</p>
                            <h2>{stat.value}</h2>
                        </div>
                    );
                })}
            </div>

            <div className="reports-grid">
                <div className="report-card">
                    <h3>Damage Distribution</h3>
                    <p>Detected potholes versus cracks.</p>

                    <div className="chart-container">
                        <ResponsiveContainer width="100%" height="100%">
                            <PieChart>
                                <Pie
                                    data={report.damage_distribution}
                                    dataKey="value"
                                    nameKey="name"
                                    cx="50%"
                                    cy="50%"
                                    outerRadius={105}
                                    label
                                >
                                    {report.damage_distribution.map((entry, index) => (
                                        <Cell
                                            key={entry.name}
                                            fill={COLORS[index % COLORS.length]}
                                        />
                                    ))}
                                </Pie>
                                <Tooltip />
                                <Legend />
                            </PieChart>
                        </ResponsiveContainer>
                    </div>
                </div>

                <div className="report-card">
                    <h3>Analysis Activity</h3>
                    <p>Daily analysis and detection counts.</p>

                    <div className="chart-container">
                        <ResponsiveContainer width="100%" height="100%">
                            <BarChart data={report.activity}>
                                <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                                <XAxis dataKey="date" stroke="#94a3b8" />
                                <YAxis stroke="#94a3b8" allowDecimals={false} />
                                <Tooltip />
                                <Legend />
                                <Bar
                                    dataKey="analyses"
                                    name="Analyses"
                                    fill="#06b6d4"
                                    radius={[5, 5, 0, 0]}
                                />
                                <Bar
                                    dataKey="detections"
                                    name="Detections"
                                    fill="#f59e0b"
                                    radius={[5, 5, 0, 0]}
                                />
                            </BarChart>
                        </ResponsiveContainer>
                    </div>
                </div>
            </div>
        </div>
    );
}

export default Reports;
