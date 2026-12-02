import React, { useEffect, useMemo, useState } from "react";
import { api, formatDate } from "../api.js";

const FILTERS = [
  { key: "all", label: "All" },
  { key: "flagged", label: "Needs attention" },
  { key: "clean", label: "All normal" },
];

export default function Reports({ navigate }) {
  const [reports, setReports] = useState(null);
  const [query, setQuery] = useState("");
  const [filter, setFilter] = useState("all");
  const [error, setError] = useState("");

  useEffect(() => {
    api.reports().then(setReports).catch((err) => setError(err.message));
  }, []);

  const visible = useMemo(() => {
    if (!reports) return [];
    return reports.filter((report) => {
      const matchesQuery =
        !query ||
        report.filename.toLowerCase().includes(query.toLowerCase()) ||
        (report.patient?.name || "").toLowerCase().includes(query.toLowerCase());
      const isScan = report.source === "imaging";
      const matchesFilter =
        filter === "all" ||
        (filter === "flagged" && report.abnormal_count > 0) ||
        (filter === "clean" && report.abnormal_count === 0 && !isScan);
      return matchesQuery && matchesFilter;
    });
  }, [reports, query, filter]);

  if (error) {
    return <div className="card empty-state"><h3>Could not load reports</h3><p>{error}</p></div>;
  }

  if (!reports) return <div className="card skeleton" style={{ height: 320 }} />;

  return (
    <div className="reports-page">
      <div className="toolbar card">
        <input
          className="search"
          placeholder="Search by file or patient name"
          value={query}
          onChange={(event) => setQuery(event.target.value)}
        />
        <div className="segmented">
          {FILTERS.map((item) => (
            <button
              key={item.key}
              className={filter === item.key ? "seg active" : "seg"}
              onClick={() => setFilter(item.key)}
            >
              {item.label}
            </button>
          ))}
        </div>
      </div>

      {visible.length === 0 ? (
        <div className="card empty-state">
          <h3>{reports.length === 0 ? "No reports yet" : "Nothing matches that search"}</h3>
          <p>
            {reports.length === 0
              ? "Analyze your first lab report to see the breakdown here."
              : "Try a different name or filter."}
          </p>
          {reports.length === 0 && (
            <button className="btn btn-primary" onClick={() => navigate("/analyze")}>
              Analyze a report
            </button>
          )}
        </div>
      ) : (
        <div className="report-cards">
          {visible.map((report) => {
            const isScan = report.source === "imaging";
            return (
            <button key={report.id} className="card report-card" onClick={() => navigate(`/reports/${report.id}`)}>
              <div className="report-card-top">
                {isScan ? (
                  <span className="score-badge neutral">CT/MRI</span>
                ) : (
                  <span className={`score-badge ${tone(report.health_score)}`}>{report.health_score ?? "–"}</span>
                )}
                <div>
                  <h3>{report.filename.replace(/\.(txt|pdf|csv)$/i, "")}</h3>
                  <p className="muted small">
                    {formatDate(report.created_at)}
                    {report.patient?.name ? ` · ${report.patient.name}` : ""}
                  </p>
                </div>
              </div>
              <div className="report-card-stats">
                {isScan ? (
                  <span className="muted">Scan report — Findings and Impression explained</span>
                ) : (
                  <>
                    <span>{report.total_tests} markers</span>
                    <span className={report.abnormal_count ? "text-warn" : "muted"}>
                      {report.abnormal_count} flagged
                    </span>
                    {report.critical_count > 0 && (
                      <span className="text-alert">{report.critical_count} urgent</span>
                    )}
                  </>
                )}
              </div>
              <p className="report-card-summary">{report.summary}</p>
            </button>
            );
          })}
        </div>
      )}
    </div>
  );
}

function tone(score) {
  if (score === null || score === undefined) return "neutral";
  if (score >= 85) return "good";
  if (score >= 65) return "warn";
  return "alert";
}
