import React, { useEffect, useState } from "react";
import { api } from "../api.js";
import ReportView from "../components/ReportView.jsx";

export default function ReportDetail({ id, navigate, lang }) {
  const [report, setReport] = useState(null);
  const [error, setError] = useState("");

  useEffect(() => {
    setReport(null);
    setError("");
    api.report(id, lang).then(setReport).catch((err) => setError(err.message));
  }, [id, lang]);

  const remove = async (reportId) => {
    if (!window.confirm("Delete this report and its results? This cannot be undone.")) return;
    try {
      await api.removeReport(reportId);
      navigate("/reports");
    } catch (err) {
      setError(err.message);
    }
  };

  if (error) {
    return (
      <div className="card empty-state">
        <h3>Report unavailable</h3>
        <p>{error}</p>
        <button className="btn btn-ghost" onClick={() => navigate("/reports")}>
          Back to reports
        </button>
      </div>
    );
  }

  if (!report) return <div className="card skeleton" style={{ height: 340 }} />;

  return (
    <div className="detail-page">
      <button className="link-btn back" onClick={() => navigate("/reports")}>
        ← All reports
      </button>
      <ReportView
        report={report}
        onDelete={remove}
        onAsk={() => navigate(`/ask/${report.id}`)}
      />
    </div>
  );
}
