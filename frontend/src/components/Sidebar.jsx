
import {
    LayoutDashboard,
    ScanSearch,
    History,
    FileBarChart,
    Settings,
    ShieldCheck
} from "lucide-react";

function Sidebar({ activePage, setActivePage }) {
    const navigation = [
        { name: "Dashboard", icon: LayoutDashboard },
        { name: "AI Detection", icon: ScanSearch },
        { name: "History", icon: History },
        { name: "Reports", icon: FileBarChart },
        { name: "Settings", icon: Settings }
    ];

    return (
        <aside className="sidebar">
            <div className="brand">
                <div className="brand-icon">
                    <ShieldCheck size={25} />
                </div>
                <div>
                    <h2>RoadGuard</h2>
                    <span>INTELLIGENCE SYSTEM</span>
                </div>
            </div>

            <p className="nav-label">MAIN MENU</p>

            <nav>
                {navigation.map((item) => {
                    const Icon = item.icon;

                    return (
                        <button
                            key={item.name}
                            className={`nav-item ${activePage === item.name ? "active" : ""
                                }`}
                            onClick={() => setActivePage(item.name)}
                        >
                            <Icon size={19} />
                            <span>{item.name}</span>
                        </button>
                    );
                })}
            </nav>

            <div className="sidebar-footer">
                <div className="status-dot"></div>
                <span>AI Engine Connected</span>
            </div>
        </aside>
    );
}

export default Sidebar;
