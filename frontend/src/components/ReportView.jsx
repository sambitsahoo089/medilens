import React from "react";
import { formatValue, statusLabel } from "../api.js";

export function StatusPill({ status }) {
  return <span className={`pill pill-${status}`}>{statusLabel(status)}</span>;
}

export default function ReportView({ report, onDelete }) {
  const [openRow, setOpenRow] = React.useState(null);
  const [showRaw, setShowRaw] = React.useState(false);

  if (!report) return null;

  return (
    <div className="report-view">
      <section className="report-hero card">
        <div className="report-hero-main">
          <div className="report-meta">
            <span className="chip">{report.filename}</span>
            {report.report_date && <span className="chip ghost">Report date {report.report_date}</span>}
            {report.patient?.name && <span className="chip ghost">Patient {report.patient.name}</span>}
            {report.patient?.age && <span className="chip ghost">{report.patient.age} yrs</span>}
            {report.patient?.sex && <span className="chip ghost">{report.patient.sex}</span>}
          </div>
          <h2>{report.summary}</h2>
          <div className="metric-row">
            <div className="metric">
              <strong>{report.total_tests}</strong>
              <span>markers read</span>
            </div>
            <div className="metric">
              <strong className={report.abnormal_count ? "text-warn" : ""}>{report.abnormal_count}</strong>
              <span>outside range</span>
            </div>
            <div className="metric">
              <strong className={report.critical_count ? "text-alert" : ""}>{report.critical_count}</strong>
              <span>urgent</span>
            </div>
          </div>
        </div>
        {onDelete && (
          <button className="btn btn-ghost danger" onClick={() => onDelete(report.id)}>
            Delete report
          </button>
        )}
      </section>

      {report.insights?.length > 0 && (
        <section className="insight-grid">
          {report.insights.map((insight, index) => (
            <article key={index} className={`insight insight-${insight.level}`}>
              <h4>{insight.title}</h4>
              <p>{insight.body}</p>
            </article>
          ))}
        </section>
      )}

      <section className="card">
        <div className="card-head">
          <h3>Marker breakdown</h3>
          <p className="muted">Tap any row for the plain-language explanation.</p>
        </div>
        <div className="table-wrap">
          <table className="marker-table">
            <thead>
              <tr>
                <th>Marker</th>
                <th>Result</th>
                <th>Reference</th>
                <th>Status</th>
              </tr>
            </thead>
            <tbody>
              {report.results.map((row) => {
                const open = openRow === row.id;
                return (
                  <React.Fragment key={row.id}>
                    <tr className={`row-${row.status} ${open ? "open" : ""}`} onClick={() => setOpenRow(open ? null : row.id)}>
                      <td>
                        <div className="marker-name">{row.name}</div>
                        <div className="marker-cat">{row.category}</div>
                      </td>
                      <td className="mono">
                        {formatValue(row.value)} <span className="unit">{row.unit}</span>
                      </td>
                      <td className="mono muted">
                        {formatValue(row.low)}–{formatValue(row.high)}
                      </td>
                      <td>
                        <StatusPill status={row.status} />
                      </td>
                    </tr>
                    {open && (
                      <tr className="detail-row">
                        <td colSpan={4}>
                          <p className="detail-about">{row.explanation}</p>
                          <p className="detail-tips">{row.tips}</p>
                        </td>
                      </tr>
                    )}
                  </React.Fragment>
                );
              })}
            </tbody>
          </table>
        </div>
      </section>

      {report.raw_text && (
        <section className="card">
          <div className="card-head">
            <h3>Source text</h3>
            <button className="btn btn-ghost" onClick={() => setShowRaw(!showRaw)}>
              {showRaw ? "Hide" : "Show"} extracted text
            </button>
          </div>
          {showRaw && <pre className="raw-text">{report.raw_text}</pre>}
        </section>
      )}
    </div>
  );
}
