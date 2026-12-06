
import {
    Activity,
    AlertTriangle,
    Car,
    ScanSearch
} from "lucide-react";

function Dashboard() {
    const stats = [
        {
            title: "Total Analyses",
            value: "0",
            icon: ScanSearch,
            color: "blue"
        },
        {
            title: "Damage Detected",
            value: "0",
            icon: AlertTriangle,
            color: "orange"
        },
        {
            title: "Road Coverage",
            value: "0%",
            icon: Car,
            color: "green"
        },
        {
            title: "System Status",
            value: "Online",
            icon: Activity,
            color: "purple"
        }
    ];

    return (
        <div className="dashboard-page">
            <div className="page-heading">
                <div>
                    <span className="eyebrow">OVERVIEW</span>
                    <h1>Dashboard</h1>
                    <p>Monitor road conditions and AI detection activity.</p>
                </div>

                <div className="live-status">
                    <span className="status-dot"></span>
                    All systems operational
                </div>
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

            <div className="welcome-card">
                <div>
                    <span className="eyebrow">ROADGUARD AI PLATFORM</span>
                    <h2>Intelligent Road Monitoring</h2>
                    <p>
                        Detect potholes, identify road cracks and analyze
                        road surfaces using computer vision.
                    </p>
                </div>

                <ScanSearch size={90} strokeWidth={1.2} />
            </div>
        </div>
    );
}

export default Dashboard;
