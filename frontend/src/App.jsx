import React, { useEffect, useState } from "react";
import { api, clearToken, getLang, getToken, setLang as persistLang } from "./api.js";
import Login from "./pages/Login.jsx";
import Dashboard from "./pages/Dashboard.jsx";
import Analyze from "./pages/Analyze.jsx";
import Reports from "./pages/Reports.jsx";
import ReportDetail from "./pages/ReportDetail.jsx";
import Trends from "./pages/Trends.jsx";
import Compare from "./pages/Compare.jsx";
import Ask from "./pages/Ask.jsx";
import Library from "./pages/Library.jsx";

const NAV = [
  { key: "dashboard", label: "Dashboard", path: "/", icon: "grid" },
  { key: "analyze", label: "Analyze report", path: "/analyze", icon: "upload" },
  { key: "reports", label: "My reports", path: "/reports", icon: "file" },
  { key: "compare", label: "Compare reports", path: "/compare", icon: "compare" },
  { key: "trends", label: "Trends", path: "/trends", icon: "chart" },
  { key: "ask", label: "Ask your report", path: "/ask", icon: "chat" },
  { key: "library", label: "Test library", path: "/library", icon: "book" },
];

const TITLES = {
  dashboard: "Overview",
  analyze: "Analyze a report",
  reports: "My reports",
  detail: "Report breakdown",
  compare: "Compare two reports",
  trends: "Marker trends",
  ask: "Ask your report",
  library: "Test library",
};

const LANGUAGES = [
  { code: "en", label: "English" },
  { code: "hi", label: "हिन्दी" },
  { code: "or", label: "ଓଡ଼ିଆ" },
];

function Icon({ name }) {
  const paths = {
    grid: <><rect x="3" y="3" width="7" height="7" rx="2" /><rect x="14" y="3" width="7" height="7" rx="2" /><rect x="3" y="14" width="7" height="7" rx="2" /><rect x="14" y="14" width="7" height="7" rx="2" /></>,
    upload: <><path d="M12 16V4" /><path d="m7 9 5-5 5 5" /><path d="M4 16v2a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-2" /></>,
    file: <><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z" /><path d="M14 3v5h5" /><path d="M9 13h6M9 17h4" /></>,
    chart: <><path d="M4 19V5" /><path d="M4 19h16" /><path d="m7 15 4-5 3 3 5-7" /></>,
    compare: <><path d="M4 7h10" /><path d="m11 4 3 3-3 3" /><path d="M20 17H10" /><path d="m13 14-3 3 3 3" /></>,
    chat: <><path d="M21 12a8 8 0 0 1-11.6 7.1L4 21l1.9-5.4A8 8 0 1 1 21 12z" /><path d="M9 11h6M9 15h4" /></>,
    book: <><path d="M4 5a2 2 0 0 1 2-2h13v18H6a2 2 0 0 1-2-2z" /><path d="M8 7h7M8 11h7" /></>,
    logout: <><path d="M15 4h3a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2h-3" /><path d="M10 8l-4 4 4 4" /><path d="M6 12h10" /></>,
    globe: <><circle cx="12" cy="12" r="9" /><path d="M3 12h18" /><path d="M12 3a15 15 0 0 1 0 18a15 15 0 0 1 0-18z" /></>,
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
  if (parts[0] === "ask" && parts[1]) return { page: "ask", id: parts[1] };
  const match = NAV.find((item) => item.path === `/${parts[0]}`);
  return { page: match ? match.key : "dashboard", id: null };
}

export default function App() {
  const [route, setRoute] = useState(parseHash());
  const [user, setUser] = useState(null);
  const [checking, setChecking] = useState(true);
  const [lang, setLangState] = useState(getLang());

  useEffect(() => {
    if (!getToken()) {
      setChecking(false);
      return;
    }
    api
      .me()
      .then((payload) => setUser(payload.user))
      .catch(() => clearToken())
      .finally(() => setChecking(false));
  }, []);

  useEffect(() => {
    const onChange = () => {
      setRoute(parseHash());
      window.scrollTo({ top: 0, behavior: "smooth" });
    };
    const onSignedOut = () => setUser(null);
    window.addEventListener("hashchange", onChange);
    window.addEventListener("medilens:signed-out", onSignedOut);
    return () => {
      window.removeEventListener("hashchange", onChange);
      window.removeEventListener("medilens:signed-out", onSignedOut);
    };
  }, []);

  const navigate = (path) => {
    window.location.hash = path;
  };

  const changeLang = (code) => {
    persistLang(code);
    setLangState(code);
  };

  const signOut = async () => {
    try {
      await api.logout();
    } catch {
      /* token may already be gone */
    }
    clearToken();
    setUser(null);
    window.location.hash = "/";
  };

  if (checking) {
    return (
      <div className="boot-screen">
        <span className="spinner" />
        <p className="muted small">Opening your workspace…</p>
      </div>
    );
  }

  if (!user) {
    return <Login onSignedIn={setUser} />;
  }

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
          <div className="user-chip">
            <span className="avatar">{(user.name || user.email || "?").slice(0, 1).toUpperCase()}</span>
            <span className="user-meta">
              <strong>{user.name}</strong>
              <small>{user.email}</small>
            </span>
            <button className="icon-btn" title="Sign out" onClick={signOut}>
              <Icon name="logout" />
            </button>
          </div>
          <p className="disclaimer-mini">
            MediLens explains reports. It is not a diagnosis and does not replace a doctor.
          </p>
        </div>
      </aside>

      <main className="main">
        <header className="topbar">
          <div>
            <p className="eyebrow">Personal health workspace</p>
            <h1>{TITLES[route.page] || "Overview"}</h1>
          </div>
          <div className="topbar-actions">
            <label className="lang-select" title="Explanation language">
              <Icon name="globe" />
              <select value={lang} onChange={(event) => changeLang(event.target.value)}>
                {LANGUAGES.map((item) => (
                  <option key={item.code} value={item.code}>{item.label}</option>
                ))}
              </select>
            </label>
            <button className="btn btn-primary" onClick={() => navigate("/analyze")}>
              <Icon name="upload" />
              New analysis
            </button>
          </div>
        </header>

        <div className="content">
          {route.page === "dashboard" && <Dashboard navigate={navigate} lang={lang} />}
          {route.page === "analyze" && <Analyze navigate={navigate} lang={lang} />}
          {route.page === "reports" && <Reports navigate={navigate} lang={lang} />}
          {route.page === "detail" && <ReportDetail id={route.id} navigate={navigate} lang={lang} />}
          {route.page === "compare" && <Compare navigate={navigate} lang={lang} />}
          {route.page === "trends" && <Trends navigate={navigate} lang={lang} />}
          {route.page === "ask" && <Ask navigate={navigate} lang={lang} initialId={route.id} />}
          {route.page === "library" && <Library lang={lang} />}
        </div>
      </main>
    </div>
  );
}
