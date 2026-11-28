import React from "react";
import { formatValue, statusLabel } from "../api.js";

export function StatusPill({ status, labels }) {
  return <span className={`pill pill-${status}`}>{statusLabel(status, labels)}</span>;
}

export default function ReportView({ report, onDelete, onAsk }) {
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
        <div className="report-hero-actions">
          {onAsk && (
            <button className="btn btn-soft" onClick={onAsk}>
              Ask about this report
            </button>
          )}
          {onDelete && (
            <button className="btn btn-ghost danger" onClick={() => onDelete(report.id)}>
              Delete report
            </button>
          )}
        </div>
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
                        <StatusPill status={row.status} labels={report.status_labels} />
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

      {(report.missing?.length > 0 || report.ambiguous?.length > 0) && (
        <section className="grid-2 coverage-grid">
          {report.missing?.length > 0 && (
            <article className="card coverage-card">
              <div className="card-head">
                <h3>Not tested in this report</h3>
                <span className="badge-soft">{report.missing.length}</span>
              </div>
              <p className="muted small">
                These common screening markers were not reported here. That is not a finding — it
                only means the laboratory did not measure them.
              </p>
              <div className="chips wrap">
                {report.missing.map((item) => (
                  <span key={item.test_key} className="chip ghost">{item.name}</span>
                ))}
              </div>
            </article>
          )}

          {report.ambiguous?.length > 0 && (
            <article className="card coverage-card">
              <div className="card-head">
                <h3>Values we could not read</h3>
                <span className="badge-soft">{report.ambiguous.length}</span>
              </div>
              <p className="muted small">
                These lines mention a known marker but no usable number, so they were left out of
                the analysis instead of being guessed.
              </p>
              <ul className="ambiguous-list">
                {report.ambiguous.map((item, index) => (
                  <li key={index}>
                    <strong>{item.name}</strong>
                    <span className="muted small"> — {item.reason}</span>
                    <code>{item.line}</code>
                  </li>
                ))}
              </ul>
            </article>
          )}
        </section>
      )}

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
