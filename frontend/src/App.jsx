import React, { useEffect, useState } from "react";
import Dashboard from "./pages/Dashboard.jsx";
import Analyze from "./pages/Analyze.jsx";
import Reports from "./pages/Reports.jsx";
import ReportDetail from "./pages/ReportDetail.jsx";
import Trends from "./pages/Trends.jsx";
import Library from "./pages/Library.jsx";

const NAV = [
  { key: "dashboard", label: "Dashboard", path: "/", icon: "grid" },
  { key: "analyze", label: "Analyze report", path: "/analyze", icon: "upload" },
  { key: "reports", label: "My reports", path: "/reports", icon: "file" },
  { key: "trends", label: "Trends", path: "/trends", icon: "chart" },
  { key: "library", label: "Test library", path: "/library", icon: "book" },
];

function Icon({ name }) {
  const paths = {
    grid: <><rect x="3" y="3" width="7" height="7" rx="2" /><rect x="14" y="3" width="7" height="7" rx="2" /><rect x="3" y="14" width="7" height="7" rx="2" /><rect x="14" y="14" width="7" height="7" rx="2" /></>,
    upload: <><path d="M12 16V4" /><path d="m7 9 5-5 5 5" /><path d="M4 16v2a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-2" /></>,
    file: <><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z" /><path d="M14 3v5h5" /><path d="M9 13h6M9 17h4" /></>,
    chart: <><path d="M4 19V5" /><path d="M4 19h16" /><path d="m7 15 4-5 3 3 5-7" /></>,
    book: <><path d="M4 5a2 2 0 0 1 2-2h13v18H6a2 2 0 0 1-2-2z" /><path d="M8 7h7M8 11h7" /></>,
    trash: <><path d="M3 6h18" /><path d="M8 6V4h8v2" /><path d="M6 6l1 14h10l1-14" /></>,
    arrow: <><path d="M5 12h14" /><path d="m13 6 6 6-6 6" /></>,
  };
  return (
    <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
      {paths[name] || null}
    </svg>
  );
}

function parseHash() {
  const raw = window.location.hash.replace(/^#/, "") || "/";
  const parts = raw.split("/").filter(Boolean);
  if (parts.length === 0) return { page: "dashboard", id: null };
  if (parts[0] === "reports" && parts[1]) return { page: "detail", id: parts[1] };
  const match = NAV.find((item) => item.path === `/${parts[0]}`);
  return { page: match ? match.key : "dashboard", id: null };
}

export default function App() {
  const [route, setRoute] = useState(parseHash());

  useEffect(() => {
    const onChange = () => {
      setRoute(parseHash());
      window.scrollTo({ top: 0, behavior: "smooth" });
    };
    window.addEventListener("hashchange", onChange);
    return () => window.removeEventListener("hashchange", onChange);
  }, []);

  const navigate = (path) => {
    window.location.hash = path;
  };

  const activeKey = route.page === "detail" ? "reports" : route.page;

  return (
    <div className="app-shell">
      <aside className="sidebar">
        <button className="brand" onClick={() => navigate("/")}>
          <span className="brand-mark">
            <svg viewBox="0 0 32 32" width="26" height="26" aria-hidden="true">
              <circle cx="16" cy="16" r="13" fill="none" stroke="currentColor" strokeWidth="2" opacity="0.35" />
              <circle cx="16" cy="16" r="8" fill="none" stroke="currentColor" strokeWidth="2" />
              <circle cx="16" cy="16" r="2.6" fill="currentColor" />
              <path d="M25 25l4 4" stroke="currentColor" strokeWidth="2.6" strokeLinecap="round" />
            </svg>
          </span>
          <span>
            <strong>MEDILENS</strong>
            <small>Lab reports, decoded</small>
          </span>
        </button>

        <nav className="nav">
          {NAV.map((item) => (
            <button
              key={item.key}
              className={`nav-item ${activeKey === item.key ? "active" : ""}`}
              onClick={() => navigate(item.path)}
            >
              <Icon name={item.icon} />
              <span>{item.label}</span>
            </button>
          ))}
        </nav>

        <div className="sidebar-foot">
          <p className="disclaimer-mini">
            MediLens explains reports. It is not a diagnosis and does not replace a doctor.
          </p>
        </div>
      </aside>

      <main className="main">
        <header className="topbar">
          <div>
            <p className="eyebrow">Personal health workspace</p>
            <h1>
              {route.page === "dashboard" && "Overview"}
              {route.page === "analyze" && "Analyze a report"}
              {route.page === "reports" && "My reports"}
              {route.page === "detail" && "Report breakdown"}
              {route.page === "trends" && "Marker trends"}
              {route.page === "library" && "Test library"}
            </h1>
          </div>
          <button className="btn btn-primary" onClick={() => navigate("/analyze")}>
            <Icon name="upload" />
            New analysis
          </button>
        </header>

        <div className="content">
          {route.page === "dashboard" && <Dashboard navigate={navigate} />}
          {route.page === "analyze" && <Analyze navigate={navigate} />}
          {route.page === "reports" && <Reports navigate={navigate} />}
          {route.page === "detail" && <ReportDetail id={route.id} navigate={navigate} />}
          {route.page === "trends" && <Trends navigate={navigate} />}
          {route.page === "library" && <Library />}
        </div>
      </main>
    </div>
  );
}
