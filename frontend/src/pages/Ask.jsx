import React, { useEffect, useRef, useState } from "react";
import { api, formatDate } from "../api.js";

const STARTERS = [
  "Which values are outside range?",
  "What does hemoglobin mean?",
  "What is my health score?",
  "Which markers are urgent?",
  "What is missing from this report?",
];

export default function Ask({ lang, initialId }) {
  const [reports, setReports] = useState([]);
  const [reportId, setReportId] = useState(initialId ? Number(initialId) : null);
  const [messages, setMessages] = useState([]);
  const [question, setQuestion] = useState("");
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");
  const logRef = useRef(null);

  useEffect(() => {
    api
      .reports()
      .then((data) => {
        setReports(data);
        if (!initialId && data.length) setReportId(data[0].id);
      })
      .catch((err) => setError(err.message));
  }, [initialId]);

  useEffect(() => {
    setMessages([]);
  }, [reportId]);

  useEffect(() => {
    if (logRef.current) logRef.current.scrollTop = logRef.current.scrollHeight;
  }, [messages, busy]);

  const selected = reports.find((item) => item.id === reportId);

  const send = async (text) => {
    const value = (text || "").trim();
    if (!value || !reportId || busy) return;
    setError("");
    setQuestion("");
    setMessages((prev) => [...prev, { role: "user", text: value }]);
    setBusy(true);
    try {
      const reply = await api.ask(reportId, value, lang);
      setMessages((prev) => [
        ...prev,
        { role: "assistant", text: reply.answer, sources: reply.sources || [], suggestions: reply.suggestions || [] },
      ]);
    } catch (err) {
      setError(err.message);
    } finally {
      setBusy(false);
    }
  };

  if (error && reports.length === 0) {
    return (
      <div className="card empty-state">
        <h3>Could not open the assistant</h3>
        <p>{error}</p>
      </div>
    );
  }

  if (reports.length === 0) {
    return (
      <div className="card empty-state">
        <h3>Analyze a report first</h3>
        <p>Questions are answered from your own uploaded report, so there is nothing to read yet.</p>
        <a className="btn btn-primary" href="#/analyze">Analyze a report</a>
      </div>
    );
  }

  return (
    <div className="ask-page">
      <section className="card ask-side">
        <div className="card-head"><h3>Answering from</h3></div>
        <select
          className="wide-select"
          value={reportId || ""}
          onChange={(event) => setReportId(Number(event.target.value))}
        >
          {reports.map((item) => (
            <option key={item.id} value={item.id}>
              {item.filename.replace(/\.(txt|pdf)$/i, "")} · {formatDate(item.created_at)}
            </option>
          ))}
        </select>

        {selected && (
          <div className="ask-report-meta">
            <span className={`pill pill-${selected.abnormal_count ? "high" : "normal"}`}>
              {selected.total_tests} markers
            </span>
            <span className="muted small">{selected.abnormal_count} flagged</span>
            <span className="badge-soft">score {selected.health_score ?? "–"}</span>
          </div>
        )}

        <h4 className="ask-side-title">Try asking</h4>
        <div className="suggest-list">
          {STARTERS.map((item) => (
            <button key={item} className="chip-suggest" onClick={() => send(item)} disabled={busy}>
              {item}
            </button>
          ))}
        </div>

        <p className="muted tiny">
          Answers are retrieved from this report, its reference ranges and the MediLens test
          catalogue. Nothing is sent to an external AI service.
        </p>
      </section>

      <section className="card ask-main">
        <div className="card-head">
          <div>
            <h3>Ask your report</h3>
            <p className="muted small">
              {lang === "en"
                ? "Plain-language answers grounded in your own values"
                : "Answers in your selected language, based on this report"}
            </p>
          </div>
        </div>

        <div className="chat-log" ref={logRef}>
          {messages.length === 0 && (
            <div className="chat-intro">
              <p className="muted">
                Ask about any marker in this report, for example “What does LDL mean?” or “Which
                values are high?”. I will quote your own result and its reference range.
              </p>
            </div>
          )}

          {messages.map((message, index) => (
            <div key={index} className={`bubble bubble-${message.role}`}>
              <p>{message.text}</p>
              {message.sources?.length > 0 && (
                <ul className="source-list">
                  {message.sources.map((source, sIndex) => (
                    <li key={sIndex}>
                      <strong>{source.label}</strong>
                      {source.detail ? <span> — {source.detail}</span> : null}
                    </li>
                  ))}
                </ul>
              )}
            </div>
          ))}

          {busy && (
            <div className="bubble bubble-assistant bubble-pending">
              <span className="spinner" /> Reading your report…
            </div>
          )}
        </div>

        {error && <div className="alert error">{error}</div>}

        <form
          className="ask-form"
          onSubmit={(event) => {
            event.preventDefault();
            send(question);
          }}
        >
          <input
            value={question}
            onChange={(event) => setQuestion(event.target.value)}
            placeholder="e.g. Is my vitamin D low?"
            disabled={busy}
          />
          <button className="btn btn-primary" type="submit" disabled={busy || !question.trim()}>
            Ask
          </button>
        </form>
      </section>
    </div>
  );
}
