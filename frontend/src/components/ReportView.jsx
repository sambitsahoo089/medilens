import React from "react";
import { formatValue, statusLabel } from "../api.js";
import { t } from "../strings.js";
import ImagingReport from "./ImagingReport.jsx";

export function StatusPill({ status, labels }) {
  return <span className={`pill pill-${status}`}>{statusLabel(status, labels)}</span>;
}

export default function ReportView({ report, onDelete, onAsk, lang = "en" }) {
  const [openRow, setOpenRow] = React.useState(null);
  const [showRaw, setShowRaw] = React.useState(false);
  const copy = report?.lang || lang;

  if (!report) return null;

  // A typed CT/MRI report has no marker table: it is explained section by section.
  if (report.kind === "imaging" && report.imaging) {
    return <ImagingReport report={report} copy={copy} onDelete={onDelete} />;
  }

  return (
    <div className="report-view">
      <section className="report-hero card">
        <div className="report-hero-main">
          <div className="report-meta">
            <span className="chip">{report.filename}</span>
            {report.report_date && (
              <span className="chip ghost">{t(copy, "report_date", { date: report.report_date })}</span>
            )}
            {report.patient?.name && (
              <span className="chip ghost">{t(copy, "patient", { name: report.patient.name })}</span>
            )}
            {report.patient?.age && (
              <span className="chip ghost">{t(copy, "age_yrs", { age: report.patient.age })}</span>
            )}
            {report.patient?.sex && <span className="chip ghost">{report.patient.sex}</span>}
          </div>
          <h2>{report.summary}</h2>
          <div className="metric-row">
            <div className="metric">
              <strong>{report.total_tests}</strong>
              <span>{t(copy, "markers_read")}</span>
            </div>
            <div className="metric">
              <strong className={report.abnormal_count ? "text-warn" : ""}>{report.abnormal_count}</strong>
              <span>{t(copy, "outside_range")}</span>
            </div>
            <div className="metric">
              <strong className={report.critical_count ? "text-alert" : ""}>{report.critical_count}</strong>
              <span>{t(copy, "urgent")}</span>
            </div>
          </div>
        </div>
        <div className="report-hero-actions">
          {onAsk && (
            <button className="btn btn-soft" onClick={onAsk}>
              {t(copy, "ask_button")}
            </button>
          )}
          {onDelete && (
            <button className="btn btn-ghost danger" onClick={() => onDelete(report.id)}>
              {t(copy, "delete_button")}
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
          <h3>{t(copy, "breakdown_title")}</h3>
          <p className="muted">{t(copy, "breakdown_hint")}</p>
        </div>
        <div className="table-wrap">
          <table className="marker-table">
            <thead>
              <tr>
                <th>{t(copy, "col_marker")}</th>
                <th>{t(copy, "col_result")}</th>
                <th>{t(copy, "col_reference")}</th>
                <th>{t(copy, "col_status")}</th>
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

      {report.points?.length > 0 && (
        <section className="card report-points">
          <div className="card-head">
            <div>
              <h3>{t(copy, "points_title")}</h3>
              <p className="muted small">{t(copy, "points_caption")}</p>
            </div>
            <span className="badge-soft">{report.points.length}</span>
          </div>
          <ul className="point-list">
            {report.points.map((point, index) => (
              <li key={index}>
                <span className="point-bullet" aria-hidden="true" />
                <p>{point}</p>
              </li>
            ))}
          </ul>
        </section>
      )}

      {(report.missing?.length > 0 || report.ambiguous?.length > 0) && (
        <section className="grid-2 coverage-grid">
          {report.missing?.length > 0 && (
            <article className="card coverage-card">
              <div className="card-head">
                <h3>{t(copy, "missing_title")}</h3>
                <span className="badge-soft">{report.missing.length}</span>
              </div>
              <p className="muted small">{t(copy, "missing_body")}</p>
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
                <h3>{t(copy, "ambiguous_title")}</h3>
                <span className="badge-soft">{report.ambiguous.length}</span>
              </div>
              <p className="muted small">{t(copy, "ambiguous_body")}</p>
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
            <h3>{t(copy, "source_title")}</h3>
            <button className="btn btn-ghost" onClick={() => setShowRaw(!showRaw)}>
              {t(copy, showRaw ? "hide_text" : "show_text")}
            </button>
          </div>
          {showRaw && <pre className="raw-text">{report.raw_text}</pre>}
        </section>
      )}
    </div>
  );
}
