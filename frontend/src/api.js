const TOKEN_KEY = "medilens.token";
const LANG_KEY = "medilens.lang";

export function getToken() {
  return window.localStorage.getItem(TOKEN_KEY) || "";
}

export function setToken(token) {
  if (token) window.localStorage.setItem(TOKEN_KEY, token);
  else window.localStorage.removeItem(TOKEN_KEY);
}

export function clearToken() {
  window.localStorage.removeItem(TOKEN_KEY);
}

export function getLang() {
  return window.localStorage.getItem(LANG_KEY) || "en";
}

export function setLang(lang) {
  window.localStorage.setItem(LANG_KEY, lang);
}

async function request(path, options = {}) {
  const headers = { ...(options.headers || {}) };
  const token = getToken();
  if (token) headers.Authorization = `Bearer ${token}`;

  const response = await fetch(path, { ...options, headers });
  const isJson = (response.headers.get("content-type") || "").includes("application/json");
  const payload = isJson ? await response.json() : await response.text();

  if (response.status === 401 && !path.startsWith("/api/auth/")) {
    clearToken();
    window.dispatchEvent(new Event("medilens:signed-out"));
  }
  if (!response.ok) {
    const message = typeof payload === "object" ? payload.detail : payload;
    throw new Error(message || `Request failed (${response.status})`);
  }
  return payload;
}

const json = (body) => ({
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify(body),
});

export const api = {
  health: () => request("/api/health"),
  me: () => request("/api/auth/me"),
  login: (email, password) => request("/api/auth/login", json({ email, password })),
  register: (name, email, password) => request("/api/auth/register", json({ name, email, password })),
  demo: () => request("/api/auth/demo", { method: "POST" }),
  logout: () => request("/api/auth/logout", { method: "POST" }),

  stats: () => request("/api/stats"),
  reports: () => request("/api/reports"),
  report: (id, lang = "en") => request(`/api/reports/${id}?lang=${encodeURIComponent(lang)}`),
  removeReport: (id) => request(`/api/reports/${id}`, { method: "DELETE" }),
  trends: () => request("/api/trends"),
  tests: (lang = "en") => request(`/api/tests?lang=${encodeURIComponent(lang)}`),
  samples: () => request("/api/samples"),
  sampleText: (id) => request(`/api/samples/${id}`),
  loadSample: (id, lang = "en") =>
    request(`/api/samples/${id}/load?lang=${encodeURIComponent(lang)}`, { method: "POST" }),
  education: () => request("/api/education"),
  ask: (id, question, lang = "en") =>
    request(`/api/reports/${id}/ask`, json({ question, lang })),
  compare: (left, right) => request(`/api/compare?left=${left}&right=${right}`),

  analyzeFile: (file, patientName, lang = "en", image = "") => {
    const form = new FormData();
    form.append("file", file);
    if (patientName) form.append("patient_name", patientName);
    form.append("lang", lang);
    if (image) form.append("image", image);
    return request("/api/reports/analyze", { method: "POST", body: form });
  },
  analyzeText: (text, patientName, lang = "en") =>
    request(
      "/api/reports/text",
      json({ text, patient_name: patientName || null, lang })
    ),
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

export function statusLabel(status, labels) {
  if (labels && labels[status]) return labels[status];
  if (status === "critical") return "Urgent";
  if (status === "high") return "High";
  if (status === "low") return "Low";
  return "Normal";
}
