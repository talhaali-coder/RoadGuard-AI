
import { useState } from "react";
import Sidebar from "./components/Sidebar";
import Dashboard from "./pages/Dashboard";
import Detection from "./pages/Detection.jsx";
import History from "./pages/History";
import Reports from "./pages/Reports";

function App() {
    const [activePage, setActivePage] = useState("Dashboard");

    return (
        <div className="app-layout">
            <Sidebar
                activePage={activePage}
                setActivePage={setActivePage}
            />

            <main className="main-content">
                {activePage === "Dashboard" && <Dashboard />}
                {activePage === "AI Detection" && <Detection />}
                {activePage === "History" && <History />}
                {activePage === "Reports" && <Reports />}

                {!["Dashboard", "AI Detection", "History", "Reports"].includes(activePage) && (
                    <div className="dashboard-page">
                        <h1>{activePage}</h1>
                        <p>This section will be implemented next.</p>
                    </div>
                )}
            </main>
        </div>
    );
}

export default App;
