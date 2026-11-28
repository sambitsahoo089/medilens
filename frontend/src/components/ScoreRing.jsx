import React from "react";

export default function ScoreRing({ score, size = 132, label = "Health score" }) {
  const radius = size / 2 - 10;
  const circumference = 2 * Math.PI * radius;
  const value = score === null || score === undefined ? 0 : Math.max(0, Math.min(100, score));
  const offset = circumference - (value / 100) * circumference;
  const tone = value >= 85 ? "good" : value >= 65 ? "warn" : "alert";

  return (
    <div className={`score-ring ${tone}`} style={{ width: size, height: size }}>
      <svg width={size} height={size} viewBox={`0 0 ${size} ${size}`}>
        <circle className="ring-track" cx={size / 2} cy={size / 2} r={radius} />
        <circle
          className="ring-value"
          cx={size / 2}
          cy={size / 2}
          r={radius}
          strokeDasharray={circumference}
          strokeDashoffset={offset}
          transform={`rotate(-90 ${size / 2} ${size / 2})`}
        />
      </svg>
      <div className="ring-label">
        <strong>{score === null || score === undefined ? "–" : Math.round(value)}</strong>
        <span>{label}</span>
      </div>
    </div>
  );
}
