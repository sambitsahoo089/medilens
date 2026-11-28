import React, { useEffect, useMemo, useState } from "react";
import { api, formatDate, formatValue } from "../api.js";

export default function Trends({ navigate }) {
  const [series, setSeries] = useState(null);
  const [activeKey, setActiveKey] = useState(null);
  const [error, setError] = useState("");

  useEffect(() => {
    api.trends().then((data) => {
      setSeries(data);
      if (data.length) setActiveKey(data[0].test_key);
    }).catch((err) => setError(err.message));
  }, []);

  const active = useMemo(
    () => (series || []).find((item) => item.test_key === activeKey) || (series || [])[0],
    [series, activeKey]
  );

  if (error) {
    return <div className="card empty-state"><h3>Could not load trends</h3><p>{error}</p></div>;
  }

  if (!series) return <div className="card skeleton" style={{ height: 320 }} />;

  if (series.length === 0) {
    return (
      <div className="card empty-state">
        <h3>No trends yet</h3>
        <p>Trends appear once at least one report has been analysed. Two or more reports draw a line.</p>
        <button className="btn btn-primary" onClick={() => navigate("/analyze")}>Analyze a report</button>
      </div>
    );
  }

  return (
    <div className="trends-page grid-2 align-start">
      <section className="card list-card">
        <div className="card-head"><h3>Markers</h3></div>
        <ul className="marker-pick">
          {series.map((item) => (
            <li key={item.test_key}>
              <button
                className={item.test_key === active?.test_key ? "pick active" : "pick"}
                onClick={() => setActiveKey(item.test_key)}
              >
                <span>
                  <strong>{item.name}</strong>
                  <small className="muted">{item.points.length} reading{item.points.length > 1 ? "s" : ""}</small>
                </span>
                <span className="pick-value">
                  {formatValue(item.points[item.points.length - 1].value)}
                  <small className="muted"> {item.unit}</small>
                </span>
              </button>
            </li>
          ))}
        </ul>
      </section>

      <section className="card chart-card">
        <div className="card-head">
          <div>
            <h3>{active.name} over time</h3>
            <p className="muted small">
              Reference {formatValue(active.low)}–{formatValue(active.high)} {active.unit}
            </p>
          </div>
          {active.change !== null && (
            <span className={`delta ${active.change > 0 ? "up" : active.change < 0 ? "down" : ""}`}>
              {active.change > 0 ? "▲" : active.change < 0 ? "▼" : "•"} {formatValue(Math.abs(active.change))}{" "}
              {active.unit}
            </span>
          )}
        </div>

        <LineChart series={active} />

        <div className="reading-list">
          {active.points.map((point) => (
            <button key={`${point.report_id}-${point.date}`} className="reading" onClick={() => navigate(`/reports/${point.report_id}`)}>
              <span className="muted small">{formatDate(point.date)}</span>
              <strong>{formatValue(point.value)} {active.unit}</strong>
              <span className={`pill pill-${point.status}`}>{point.status === "critical" ? "Urgent" : point.status}</span>
            </button>
          ))}
        </div>
      </section>
    </div>
  );
}

function LineChart({ series }) {
  const width = 620;
  const height = 260;
  const pad = { top: 24, right: 24, bottom: 34, left: 46 };
  const points = series.points;
  const values = points.map((p) => p.value);
  const low = series.low ?? Math.min(...values);
  const high = series.high ?? Math.max(...values);
  const spread = Math.max(high - low, Math.abs(Math.max(...values, high)) * 0.15, 1);
  const min = Math.min(...values, low) - spread * 0.25;
  const max = Math.max(...values, high) + spread * 0.25;

  const x = (index) =>
    pad.left + (points.length === 1 ? (width - pad.left - pad.right) / 2 : (index / (points.length - 1)) * (width - pad.left - pad.right));
  const y = (value) => pad.top + ((max - value) / (max - min)) * (height - pad.top - pad.bottom);

  const path = points.map((p, i) => `${i === 0 ? "M" : "L"}${x(i)},${y(p.value)}`).join(" ");
  const bandTop = y(high);
  const bandBottom = y(low);

  const ticks = [min, (min + max) / 2, max];

  return (
    <svg className="line-chart" viewBox={`0 0 ${width} ${height}`} role="img" aria-label={`${series.name} trend`}>
      <rect
        x={pad.left}
        y={bandTop}
        width={width - pad.left - pad.right}
        height={Math.max(bandBottom - bandTop, 2)}
        className="band"
      />
      {ticks.map((tick) => (
        <g key={tick}>
          <line x1={pad.left} x2={width - pad.right} y1={y(tick)} y2={y(tick)} className="grid-line" />
          <text x={pad.left - 10} y={y(tick) + 4} textAnchor="end" className="axis-text">
            {Number(tick).toFixed(1)}
          </text>
        </g>
      ))}
      {points.length > 1 && <path d={path} className="line" />}
      {points.map((point, index) => (
        <g key={index}>
          <circle cx={x(index)} cy={y(point.value)} r="6" className={`dot-${point.status}`} />
          <text x={x(index)} y={height - 10} textAnchor="middle" className="axis-text">
            {formatDate(point.date).replace(/\s\d{4}$/, "")}
          </text>
        </g>
      ))}
    </svg>
  );
}
