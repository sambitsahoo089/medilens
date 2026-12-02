import React, { useEffect, useState } from "react";
import { api, formatDate } from "../api.js";
import ScoreRing from "../components/ScoreRing.jsx";
import welcomeArt from "../assets/welcome-3d.webp";

export default function Dashboard({ navigate }) {
  const [stats, setStats] = useState(null);
  const [reports, setReports] = useState([]);
  const [education, setEducation] = useState([]);
  const [error, setError] = useState("");

  useEffect(() => {
    Promise.all([api.stats(), api.reports(), api.education()])
      .then(([statsData, reportsData, educationData]) => {
        setStats(statsData);
        setReports(reportsData);
        setEducation(educationData);
      })
      .catch((err) => setError(err.message));
  }, []);

  if (error) {
    return (
      <div className="card empty-state">
        <h3>We could not load your dashboard</h3>
        <p>{error}</p>
        <button className="btn btn-primary" onClick={() => window.location.reload()}>Retry</button>
      </div>
    );
  }

  if (!stats) return <SkeletonDashboard />;

  const latest = reports[0];
  const empty = stats.reports === 0;

  return (
    <div className="dashboard">
      {empty ? (
        <section className="card welcome">
          <div>
            <p className="eyebrow">Start here</p>
            <h2>Turn your next lab report into plain language</h2>
            <p className="lead">
              Upload a PDF or paste the result text. MediLens reads the values, compares each one with
              its reference range and explains what the flags mean — no medical background needed.
            </p>
            <div className="row-actions">
              <button className="btn btn-primary" onClick={() => navigate("/analyze")}>
                Analyze a report
              </button>
              <button className="btn btn-ghost" onClick={() => navigate("/library")}>
                Browse supported tests
              </button>
            </div>
          </div>
          <figure className="welcome-art">
            <img src={welcomeArt} alt="Illustration of a blood sample vial, a lab report and a stethoscope" />
            <figcaption>Reads ranges, flags and trends for you</figcaption>
          </figure>
        </section>
      ) : (
        <>
          <div className="grid-stats">
            <article className="card stat-card score-card">
              <ScoreRing score={stats.latest_score} size={120} />
              <div>
                <p className="muted small">Latest report</p>
                <h3>{latest ? latest.filename.replace(/\.(txt|pdf)$/i, "") : "–"}</h3>
                <p className="muted small">{latest ? formatDate(latest.created_at) : ""}</p>
                {latest && (
                  <button className="link-btn" onClick={() => navigate(`/reports/${latest.id}`)}>
                    Open breakdown →
                  </button>
                )}
              </div>
            </article>

            <article className="card stat-card">
              <span className="stat-icon">📄</span>
              <strong className="stat-value">{stats.reports}</strong>
              <p className="muted small">reports analysed</p>
            </article>

            <article className="card stat-card">
              <span className="stat-icon">🧪</span>
              <strong className="stat-value">{stats.results}</strong>
              <p className="muted small">markers interpreted</p>
            </article>

            <article className="card stat-card">
              <span className="stat-icon">⚠️</span>
              <strong className="stat-value text-warn">{stats.abnormal}</strong>
              <p className="muted small">values outside range</p>
            </article>
          </div>

          <div className="grid-2">
            <section className="card">
              <div className="card-head">
                <h3>Recent reports</h3>
                <button className="link-btn" onClick={() => navigate("/reports")}>View all</button>
              </div>
              <ul className="report-list">
                {reports.slice(0, 4).map((report) => (
                  <li key={report.id}>
                    <button className="report-row" onClick={() => navigate(`/reports/${report.id}`)}>
                      <span className={`dot dot-${scoreTone(report.health_score)}`} />
                      <span className="report-row-main">
                        <strong>{report.filename.replace(/\.(txt|pdf)$/i, "")}</strong>
                        <small>
                          {formatDate(report.created_at)}
                          {report.source === "imaging"
                            ? " · CT/MRI report · text explained"
                            : ` · ${report.total_tests} markers · ${report.abnormal_count} flagged`}
                        </small>
                      </span>
                      <span className="report-row-score">
                        {report.source === "imaging" ? "CT/MRI" : report.health_score ?? "–"}
                      </span>
                    </button>
                  </li>
                ))}
              </ul>
            </section>

            <section className="card">
              <div className="card-head">
                <h3>Recurring flags</h3>
                <span className="badge-soft">all reports</span>
              </div>
              {stats.top_abnormal.length === 0 ? (
                <p className="muted">No flags recorded yet.</p>
              ) : (
                <ul className="flag-list">
                  {stats.top_abnormal.map((item) => (
                    <li key={item.name}>
                      <span>{item.name}</span>
                      <span className="bar">
                        <i style={{ width: `${Math.min(100, item.occurrences * 25)}%` }} />
                      </span>
                      <span className="muted small">×{item.occurrences}</span>
                    </li>
                  ))}
                </ul>
              )}
            </section>
          </div>
        </>
      )}

      <section className="card">
        <div className="card-head">
          <h3>How to read your numbers</h3>
        </div>
        <div className="education-grid">
          {education.map((item) => (
            <article key={item.title} className="education-item">
              <h4>{item.title}</h4>
              <p>{item.body}</p>
            </article>
          ))}
        </div>
      </section>
    </div>
  );
}

function scoreTone(score) {
  if (score === null || score === undefined) return "neutral";
  if (score >= 85) return "good";
  if (score >= 65) return "warn";
  return "alert";
}

function SkeletonDashboard() {
  return (
    <div className="dashboard">
      <div className="grid-stats">
        {[0, 1, 2, 3].map((index) => (
          <div key={index} className="card skeleton" style={{ height: 148 }} />
        ))}
      </div>
      <div className="grid-2">
        <div className="card skeleton" style={{ height: 260 }} />
        <div className="card skeleton" style={{ height: 260 }} />
      </div>
    </div>
  );
}
