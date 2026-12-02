import React, { useEffect, useRef, useState } from "react";
import { api } from "../api.js";
import ReportView from "../components/ReportView.jsx";

const ACCEPT = ".pdf,.txt,.csv,.md,.png,.jpg,.jpeg,.webp,.bmp,.tif,.tiff";
const IMAGE_EXT = /\.(png|jpe?g|webp|bmp|tiff?)$/i;
const PREVIEW_MAX = 1400;

/**
 * A small JPEG of the chosen scan, made in the browser, so the picture can be
 * shown again when the report is opened later. It is displayed, never read.
 */
function previewDataUrl(file) {
  return new Promise((resolve) => {
    if (!file || !IMAGE_EXT.test(file.name)) {
      resolve("");
      return;
    }
    const url = URL.createObjectURL(file);
    const image = new Image();
    image.onload = () => {
      try {
        const scale = Math.min(1, PREVIEW_MAX / Math.max(image.width, image.height));
        const canvas = document.createElement("canvas");
        canvas.width = Math.max(1, Math.round(image.width * scale));
        canvas.height = Math.max(1, Math.round(image.height * scale));
        canvas.getContext("2d").drawImage(image, 0, 0, canvas.width, canvas.height);
        resolve(canvas.toDataURL("image/jpeg", 0.72));
      } catch (err) {
        resolve("");
      } finally {
        URL.revokeObjectURL(url);
      }
    };
    image.onerror = () => {
      URL.revokeObjectURL(url);
      resolve("");
    };
    image.src = url;
  });
}

export default function Analyze({ navigate, lang = "en" }) {
  const [mode, setMode] = useState("file");
  const [file, setFile] = useState(null);
  const [preview, setPreview] = useState("");
  const [text, setText] = useState("");
  const [patientName, setPatientName] = useState("");
  const [dragging, setDragging] = useState(false);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");
  const [result, setResult] = useState(null);
  const [samples, setSamples] = useState([]);
  const inputRef = useRef(null);

  useEffect(() => {
    api.samples().then(setSamples).catch(() => {});
  }, []);

  useEffect(() => () => {
    if (preview) URL.revokeObjectURL(preview);
  }, [preview]);

  const pickFile = (chosen) => {
    setError("");
    setResult(null);
    setFile(chosen || null);
    if (preview) URL.revokeObjectURL(preview);
    setPreview(chosen && IMAGE_EXT.test(chosen.name) ? URL.createObjectURL(chosen) : "");
  };

  const runAnalysis = async () => {
    setError("");
    setResult(null);
    if (mode === "file" && !file) {
      setError("Choose a PDF, image or text file first, or use the paste tab.");
      return;
    }
    if (mode === "paste" && text.trim().length < 20) {
      setError("Paste at least a few lines of the report.");
      return;
    }
    setBusy(true);
    try {
      const image = mode === "file" ? await previewDataUrl(file) : "";
      const report =
        mode === "file"
          ? await api.analyzeFile(file, patientName.trim(), lang, image)
          : await api.analyzeText(text, patientName.trim(), lang);
      setResult(report);
      window.scrollTo({ top: 0, behavior: "smooth" });
    } catch (err) {
      setError(err.message);
    } finally {
      setBusy(false);
    }
  };

  const loadSample = async (id) => {
    setBusy(true);
    setError("");
    setResult(null);
    try {
      const report = await api.loadSample(id, lang);
      setResult(report);
      window.scrollTo({ top: 0, behavior: "smooth" });
    } catch (err) {
      setError(err.message);
    } finally {
      setBusy(false);
    }
  };

  const useSampleText = async (id) => {
    try {
      const data = await api.sampleText(id);
      setMode("paste");
      setText(data.text);
      setError("");
      setResult(null);
    } catch (err) {
      setError(err.message);
    }
  };

  return (
    <div className="analyze-page">
      {!result && (
        <div className="grid-2 align-start">
          <section className="card">
            <div className="tabs">
              <button className={mode === "file" ? "tab active" : "tab"} onClick={() => setMode("file")}>
                Upload file
              </button>
              <button className={mode === "paste" ? "tab active" : "tab"} onClick={() => setMode("paste")}>
                Paste text
              </button>
            </div>

            {mode === "file" ? (
              <div
                className={`dropzone ${dragging ? "dragging" : ""} ${file ? "has-file" : ""}`}
                onDragOver={(event) => {
                  event.preventDefault();
                  setDragging(true);
                }}
                onDragLeave={() => setDragging(false)}
                onDrop={(event) => {
                  event.preventDefault();
                  setDragging(false);
                  const dropped = event.dataTransfer.files?.[0];
                  if (dropped) pickFile(dropped);
                }}
                onClick={() => inputRef.current?.click()}
              >
                <input
                  ref={inputRef}
                  type="file"
                  accept={ACCEPT}
                  hidden
                  onChange={(event) => pickFile(event.target.files?.[0])}
                />
                {preview ? (
                  <img className="dropzone-preview" src={preview} alt="Selected report preview" />
                ) : (
                  <span className="dropzone-icon">⬆</span>
                )}
                {file ? (
                  <>
                    <strong>{file.name}</strong>
                    <p className="muted small">{(file.size / 1024).toFixed(0)} KB — ready to analyse</p>
                    {IMAGE_EXT.test(file.name) && (
                      <p className="muted tiny">
                        Image report: the text is read with OCR, so a sharp, straight, well-lit photo
                        gives the best result.
                      </p>
                    )}
                  </>
                ) : (
                  <>
                    <strong>Drop your lab or CT/MRI report here</strong>
                    <p className="muted small">PDF, JPG/PNG photo, TXT or CSV · up to 10 MB</p>
                    <p className="muted tiny">
                      A scan report is explained from its typed Findings and Impression — the scan
                      pictures themselves are not analysed.
                    </p>
                    <p className="muted tiny">Tap to browse — phone photos of the report work too.</p>
                  </>
                )}
              </div>
            ) : (
              <div className="paste-wrap">
                <textarea
                  value={text}
                  onChange={(event) => setText(event.target.value)}
                  placeholder={"Hemoglobin 11.4 g/dL 13.5 - 17.5\nFasting Glucose 118 mg/dL 70 - 99\nTotal Cholesterol 242 mg/dL 0 - 200"}
                  rows={12}
                />
                <p className="muted small">
                  One test per line works best: name, value, unit, then the reference range.
                </p>
              </div>
            )}

            <div className="field">
              <label htmlFor="patient">Patient name (optional)</label>
              <input
                id="patient"
                value={patientName}
                onChange={(event) => setPatientName(event.target.value)}
                placeholder="Used only to label this report"
              />
            </div>

            {error && <div className="alert error">{error}</div>}

            <button className="btn btn-primary wide" onClick={runAnalysis} disabled={busy}>
              {busy ? <span className="spinner" /> : null}
              {busy ? "Reading your report…" : "Analyze report"}
            </button>

            <p className="muted tiny center">
              Files are processed on this server and stored against your account.
            </p>
          </section>

          <section className="card samples-card">
            {samples.length > 0 && (
              <>
                <div className="card-head">
                  <h3>Try a sample report</h3>
                </div>
                <p className="muted small">
                  No report handy? Load one of these to see exactly how MediLens reads and explains results.
                </p>
                <div className="sample-list">
                  {samples.map((sample) => (
                    <article key={sample.id} className="sample-item">
                      <div>
                        <h4>{sample.title}</h4>
                        <p className="muted tiny">{sample.preview.replace(/\s+/g, " ").slice(0, 110)}…</p>
                      </div>
                      <div className="sample-actions">
                        <button className="btn btn-soft" onClick={() => loadSample(sample.id)} disabled={busy}>
                          Analyze
                        </button>
                        <button className="link-btn" onClick={() => useSampleText(sample.id)}>
                          Copy to paste
                        </button>
                      </div>
                    </article>
                  ))}
                </div>
              </>
            )}

            <div className="supported">
              <h4>Supported markers</h4>
              <p className="muted small">
                CBC, lipid profile, liver and kidney panels, electrolytes, thyroid, vitamins, iron
                studies and inflammation/cardiac markers — 43 tests in total.
              </p>
              <p className="muted small">
                CT and MRI reports are read too: MediLens explains the typed Findings and Impression
                in plain language. It does not look at the scan images.
              </p>
              <button className="link-btn" onClick={() => navigate("/library")}>
                See the full test library →
              </button>
            </div>
          </section>
        </div>
      )}

      {result && (
        <div className="result-wrap">
          <div className="result-banner">
            <div>
              <p className="eyebrow">Analysis complete</p>
              <h2>Here is what your report says</h2>
            </div>
            <div className="row-actions">
              <button className="btn btn-ghost" onClick={() => setResult(null)}>
                Analyse another
              </button>
              <button className="btn btn-primary" onClick={() => navigate(`/reports/${result.id}`)}>
                Save & open full report
              </button>
            </div>
          </div>
          <ReportView
            report={result}
            onAsk={() => navigate(`/ask/${result.id}`)}
          />
        </div>
      )}
    </div>
  );
}
