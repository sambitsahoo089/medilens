import React from "react";
import { t } from "../strings.js";
import ScanViewer from "./ScanViewer.jsx";

// Services that read a scan someone sends them. MediLens links to them but is
// not connected to any of them, and quotes their site only as a starting point.
const SECOND_OPINIONS = [
  {
    name: "5C SecondRead",
    url: "https://secondread.5cnetwork.com/",
    meta: "Board-certified radiologists · 24–48 hours · from ₹5,000",
  },
  {
    name: "TeleradiologyHub",
    url: "https://www.teleradiologyhub.com/second-opinion",
    meta: "Choose your radiologist · results usually within 2–12 hours",
  },
  {
    name: "Picture This (Mumbai)",
    url: "https://www.picture-this.in/second-opinion-2",
    meta: "Subspecialist review · 3–4 working days",
  },
  {
    name: "Yashoda Hospitals",
    url: "https://www.yashodahospitals.com/radiology-second-opinion",
    meta: "Hospital radiology second opinion · upload online",
  },
];

/**
 * A typed CT/MRI report, explained.
 *
 * The scan pictures are never read. What is shown is the radiologist's own
 * Findings and Impression text, with the difficult words explained in the
 * chosen language, followed by the reminder that this is not a diagnosis.
 */
export default function ImagingReport({ report, copy, onDelete }) {
  const [showRaw, setShowRaw] = React.useState(false);
  const scan = report.imaging;
  if (!scan) return null;

  const labels = scan.labels;

  return (
    <div className="report-view">
      <section className="report-hero card">
        <div className="report-hero-main">
          <div className="report-meta">
            <span className="chip">{report.filename}</span>
            <span className="chip ghost">{scan.modality}</span>
            {report.report_date && (
              <span className="chip ghost">{t(copy, "report_date", { date: report.report_date })}</span>
            )}
            {report.patient?.name && (
              <span className="chip ghost">{t(copy, "patient", { name: report.patient.name })}</span>
            )}
            {report.patient?.age && (
              <span className="chip ghost">{t(copy, "age_yrs", { age: report.patient.age })}</span>
            )}
          </div>
          <h2>{scan.headline}</h2>
          <p className="muted small">{labels.subtitle}</p>
        </div>
        <div className="report-hero-actions">
          {onDelete && (
            <button className="btn btn-ghost danger" onClick={() => onDelete(report.id)}>
              {t(copy, "delete_button")}
            </button>
          )}
        </div>
      </section>

      <section className="insight-grid">
        <article className="insight insight-warning">
          <h4>{labels.notice_title}</h4>
          <p>{scan.notice}</p>
        </article>
      </section>

      {(scan.clinical || scan.technique) && (
        <section className="grid-2 coverage-grid">
          {scan.clinical && (
            <article className="card coverage-card">
              <div className="card-head">
                <h3>{labels.clinical}</h3>
              </div>
              <p className="muted small">{scan.clinical}</p>
            </article>
          )}
          {scan.technique && (
            <article className="card coverage-card">
              <div className="card-head">
                <h3>{labels.technique}</h3>
              </div>
              <p className="muted small">{scan.technique}</p>
            </article>
          )}
        </section>
      )}

      {report.image && <ScanViewer src={report.image} labels={labels} />}

      <section className="card report-points">
        <div className="card-head">
          <div>
            <h3>{labels.findings}</h3>
            {scan.fallback && <p className="muted small">{labels.fallback}</p>}
          </div>
          <span className="badge-soft">{scan.findings.length}</span>
        </div>
        {scan.findings.length === 0 ? (
          <p className="muted small">{labels.empty_findings}</p>
        ) : (
          <ul className="point-list">
            {scan.findings.map((line, index) => (
              <li key={index}>
                <span className="point-bullet" aria-hidden="true" />
                <div>
                  <p>{line.text}</p>
                  {line.notes.map((note, noteIndex) => (
                    <p key={noteIndex} className="muted small">
                      → {note}
                    </p>
                  ))}
                </div>
              </li>
            ))}
          </ul>
        )}
      </section>

      <section className="card report-points">
        <div className="card-head">
          <div>
            <h3>{labels.impression}</h3>
          </div>
          <span className="badge-soft">{scan.impression.length}</span>
        </div>
        {scan.impression.length === 0 ? (
          <p className="muted small">{labels.empty_impression}</p>
        ) : (
          <ul className="point-list">
            {scan.impression.map((line, index) => (
              <li key={index}>
                <span className="point-bullet" aria-hidden="true" />
                <div>
                  <p>
                    <strong>{line.text}</strong>
                  </p>
                  {line.notes.map((note, noteIndex) => (
                    <p key={noteIndex} className="muted small">
                      → {note}
                    </p>
                  ))}
                </div>
              </li>
            ))}
          </ul>
        )}
      </section>

      {scan.terms.length > 0 && (
        <section className="card">
          <div className="card-head">
            <h3>{labels.terms}</h3>
            <span className="badge-soft">{scan.terms.length}</span>
          </div>
          <ul className="point-list">
            {scan.terms.map((term) => (
              <li key={term.key}>
                <span className="point-bullet" aria-hidden="true" />
                <p>
                  <strong>{term.term}</strong> — {term.plain}
                </p>
              </li>
            ))}
          </ul>
        </section>
      )}

      <section className="card">
        <div className="card-head">
          <h3>{labels.questions}</h3>
        </div>
        <ul className="point-list">
          {scan.questions.map((question, index) => (
            <li key={index}>
              <span className="point-bullet" aria-hidden="true" />
              <p>{question}</p>
            </li>
          ))}
        </ul>
      </section>

      <section className="card">
        <div className="card-head">
          <h3>{labels.opinion_title}</h3>
        </div>
        <p className="muted small">{labels.opinion_body}</p>
        <ul className="point-list">
          {SECOND_OPINIONS.map((service) => (
            <li key={service.name}>
              <span className="point-bullet" aria-hidden="true" />
              <p>
                <a className="link-btn" href={service.url} target="_blank" rel="noopener noreferrer">
                  {service.name} →
                </a>
                <br />
                <span className="muted small">{service.meta}</span>
              </p>
            </li>
          ))}
        </ul>
        <p className="muted tiny">{labels.opinion_note}</p>
      </section>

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
