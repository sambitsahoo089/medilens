import React, { useEffect, useState } from "react";
import { api } from "../api.js";
import ReportView from "../components/ReportView.jsx";
import { t } from "../strings.js";

export default function ReportDetail({ id, navigate, lang }) {
  const [report, setReport] = useState(null);
  const [error, setError] = useState("");

  useEffect(() => {
    setReport(null);
    setError("");
    api.report(id, lang).then(setReport).catch((err) => setError(err.message));
  }, [id, lang]);

  const remove = async (reportId) => {
    if (!window.confirm(t(lang, "delete_confirm"))) return;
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
        <h3>{t(lang, "unavailable_title")}</h3>
        <p>{error}</p>
        <button className="btn btn-ghost" onClick={() => navigate("/reports")}>
          {t(lang, "back_to_reports")}
        </button>
      </div>
    );
  }

  if (!report) return <div className="card skeleton" style={{ height: 340 }} />;

  return (
    <div className="detail-page">
      <button className="link-btn back" onClick={() => navigate("/reports")}>
        {t(lang, "back_all_reports")}
      </button>
      <ReportView
        report={report}
        lang={lang}
        onDelete={remove}
        onAsk={() => navigate(`/ask/${report.id}`)}
      />
    </div>
  );
}
