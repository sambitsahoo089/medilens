import React, { useEffect, useState } from "react";
import { api, formatDate, formatValue } from "../api.js";

export default function Compare({ navigate, lang }) {
  const [reports, setReports] = useState([]);
  const [left, setLeft] = useState(null);
  const [right, setRight] = useState(null);
  const [data, setData] = useState(null);
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);

  useEffect(() => {
    api
      .reports()
      .then((list) => {
        setReports(list);
        if (list.length >= 2) {
          setRight(list[0].id);
          setLeft(list[1].id);
        }
      })
      .catch((err) => setError(err.message));
  }, []);

  useEffect(() => {
    if (!left || !right || left === right) {
      setData(null);
      return;
    }
    setBusy(true);
    setError("");
    api
      .compare(left, right)
      .then(setData)
      .catch((err) => setError(err.message))
      .finally(() => setBusy(false));
  }, [left, right]);

  if (reports.length < 2) {
    return (
      <div className="card empty-state">
        <h3>Two reports needed</h3>
        <p>
          Comparison shows how each marker moved between two reports. Analyze a second report —
          a follow-up or a sample — and it will appear here.
        </p>
        <a className="btn btn-primary" href="#/analyze">Analyze a report</a>
      </div>
    );
  }

  return (
    <div className="compare-page">
      <section className="card compare-picker">
        <div className="picker-field">
          <label>Earlier report</label>
          <select value={left || ""} onChange={(event) => setLeft(Number(event.target.value))}>
            {reports.map((item) => (
              <option key={item.id} value={item.id}>
                {item.filename.replace(/\.(txt|pdf)$/i, "")} · {formatDate(item.created_at)}
              </option>
            ))}
          </select>
        </div>
        <div className="picker-arrow">→</div>
        <div className="picker-field">
          <label>Later report</label>
          <select value={right || ""} onChange={(event) => setRight(Number(event.target.value))}>
            {reports.map((item) => (
              <option key={item.id} value={item.id}>
                {item.filename.replace(/\.(txt|pdf)$/i, "")} · {formatDate(item.created_at)}
              </option>
            ))}
          </select>
        </div>
      </section>

      {left === right && <div className="alert error">Pick two different reports to compare.</div>}
      {error && <div className="alert error">{error}</div>}

      {busy && <div className="card skeleton" style={{ height: 240 }} />}

      {data && !busy && (
        <>
          <div className="grid-2 compare-head">
            <article className="card compare-card">
              <p className="muted small">Earlier · {formatDate(data.left.created_at)}</p>
              <h3>{data.left.filename.replace(/\.(txt|pdf)$/i, "")}</h3>
              <div className="metric-row">
                <div className="metric">
                  <strong>{data.left.health_score ?? "–"}</strong>
                  <span>score</span>
                </div>
                <div className="metric">
                  <strong className={data.left.abnormal_count ? "text-warn" : ""}>{data.left.abnormal_count}</strong>
                  <span>outside range</span>
                </div>
                <div className="metric">
                  <strong>{data.left.total_tests}</strong>
                  <span>markers</span>
                </div>
              </div>
              <button className="link-btn" onClick={() => navigate(`/reports/${data.left.id}`)}>
                Open report →
              </button>
            </article>

            <article className="card compare-card">
              <p className="muted small">Later · {formatDate(data.right.created_at)}</p>
              <h3>{data.right.filename.replace(/\.(txt|pdf)$/i, "")}</h3>
              <div className="metric-row">
                <div className="metric">
                  <strong>{data.right.health_score ?? "–"}</strong>
                  <span>score</span>
                </div>
                <div className="metric">
                  <strong className={data.right.abnormal_count ? "text-warn" : ""}>{data.right.abnormal_count}</strong>
                  <span>outside range</span>
                </div>
                <div className="metric">
                  <strong>{data.right.total_tests}</strong>
                  <span>markers</span>
                </div>
              </div>
              <button className="link-btn" onClick={() => navigate(`/reports/${data.right.id}`)}>
                Open report →
              </button>
            </article>
          </div>

          <section className="card score-delta-card">
            <span className={`delta big ${data.score_delta > 0 ? "up" : data.score_delta < 0 ? "down" : ""}`}>
              {data.score_delta > 0 ? "▲" : data.score_delta < 0 ? "▼" : "•"} {Math.abs(data.score_delta)} points
            </span>
            <p className="muted small">
              Health score change between these two reports.
              {data.score_delta > 0
                ? " Things moved in a reassuring direction."
                : data.score_delta < 0
                ? " Some markers moved further outside their ranges."
                : " The overall picture is unchanged."}
            </p>
          </section>

          <section className="card">
            <div className="card-head">
              <h3>Marker by marker</h3>
              <p className="muted small">{data.shared.length} markers present in both reports</p>
            </div>
            <div className="table-wrap">
              <table className="marker-table compare-table">
                <thead>
                  <tr>
                    <th>Marker</th>
                    <th>Earlier</th>
                    <th>Later</th>
                    <th>Change</th>
                    <th>Direction</th>
                  </tr>
                </thead>
                <tbody>
                  {data.shared.map((row) => (
                    <tr key={row.test_key}>
                      <td>
                        <div className="marker-name">{row.name}</div>
                        <div className="marker-cat">
                          reference {formatValue(row.low)}–{formatValue(row.high)} {row.unit}
                        </div>
                      </td>
                      <td className="mono">
                        {formatValue(row.left.value)} <span className="unit">{row.unit}</span>
                        <div className={`pill pill-${row.left.status}`}>{row.left.status === "critical" ? "Urgent" : row.left.status}</div>
                      </td>
                      <td className="mono">
                        {formatValue(row.right.value)} <span className="unit">{row.unit}</span>
                        <div className={`pill pill-${row.right.status}`}>{row.right.status === "critical" ? "Urgent" : row.right.status}</div>
                      </td>
                      <td className={`mono ${row.delta > 0 ? "text-warn" : row.delta < 0 ? "text-good" : ""}`}>
                        {row.delta > 0 ? "+" : ""}
                        {formatValue(row.delta)}
                      </td>
                      <td>
                        {row.improved === null || row.improved === undefined ? (
                          <span className="muted small">–</span>
                        ) : row.improved ? (
                          <span className="tag good">better</span>
                        ) : (
                          <span className="tag bad">worse</span>
                        )}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>

            {(data.only_left.length > 0 || data.only_right.length > 0) && (
              <div className="coverage-note">
                {data.only_left.length > 0 && (
                  <p className="muted small">
                    Only in the earlier report: {data.only_left.join(", ")}
                  </p>
                )}
                {data.only_right.length > 0 && (
                  <p className="muted small">
                    Only in the later report: {data.only_right.join(", ")}
                  </p>
                )}
              </div>
            )}
          </section>
        </>
      )}
    </div>
  );
}
