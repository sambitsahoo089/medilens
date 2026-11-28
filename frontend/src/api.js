const BASE = "";

async function request(path, options = {}) {
  const response = await fetch(`${BASE}${path}`, options);
  const isJson = (response.headers.get("content-type") || "").includes("application/json");
  const payload = isJson ? await response.json() : await response.text();
  if (!response.ok) {
    const message = typeof payload === "object" ? payload.detail : payload;
    throw new Error(message || `Request failed (${response.status})`);
  }
  return payload;
}

export const api = {
  health: () => request("/api/health"),
  stats: () => request("/api/stats"),
  reports: () => request("/api/reports"),
  report: (id) => request(`/api/reports/${id}`),
  removeReport: (id) => request(`/api/reports/${id}`, { method: "DELETE" }),
  trends: () => request("/api/trends"),
  tests: () => request("/api/tests"),
  samples: () => request("/api/samples"),
  sampleText: (id) => request(`/api/samples/${id}`),
  loadSample: (id) => request(`/api/samples/${id}/load`, { method: "POST" }),
  education: () => request("/api/education"),
  analyzeFile: (file, patientName) => {
    const form = new FormData();
    form.append("file", file);
    if (patientName) form.append("patient_name", patientName);
    return request("/api/reports/analyze", { method: "POST", body: form });
  },
  analyzeText: (text, patientName) =>
    request("/api/reports/text", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ text, patient_name: patientName || null }),
    }),
};

export function formatDate(value) {
  if (!value) return "–";
  const date = new Date(value);
  if (Number.isNaN(date.getTime())) return value;
  return date.toLocaleDateString(undefined, {
    day: "2-digit",
    month: "short",
    year: "numeric",
  });
}

export function formatValue(value) {
  if (value === null || value === undefined) return "–";
  const numeric = Number(value);
  if (Number.isNaN(numeric)) return String(value);
  return Number.isInteger(numeric) ? numeric.toLocaleString() : numeric.toFixed(2).replace(/0$/, "");
}

export function statusLabel(status) {
  if (status === "critical") return "Urgent";
  if (status === "high") return "High";
  if (status === "low") return "Low";
  return "Normal";
}
