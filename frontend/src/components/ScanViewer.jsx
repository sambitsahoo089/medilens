import React, { useEffect, useRef, useState } from "react";

/**
 * The scan picture, shown — never read.
 *
 * The patient can zoom, move, rotate and change brightness and contrast, so
 * the picture can be looked at together with the doctor. Nothing here is
 * analysed and nothing here says what the picture shows.
 */
export default function ScanViewer({ src, labels }) {
  const [zoom, setZoom] = useState(1);
  const [rotate, setRotate] = useState(0);
  const [brightness, setBrightness] = useState(100);
  const [contrast, setContrast] = useState(100);
  const [offset, setOffset] = useState({ x: 0, y: 0 });
  const [full, setFull] = useState(false);
  const drag = useRef(null);

  const reset = () => {
    setZoom(1);
    setRotate(0);
    setBrightness(100);
    setContrast(100);
    setOffset({ x: 0, y: 0 });
  };

  const startDrag = (event) => {
    drag.current = { x: event.clientX, y: event.clientY, ox: offset.x, oy: offset.y };
    event.currentTarget.setPointerCapture?.(event.pointerId);
  };

  const moveDrag = (event) => {
    if (!drag.current) return;
    setOffset({
      x: drag.current.ox + (event.clientX - drag.current.x),
      y: drag.current.oy + (event.clientY - drag.current.y),
    });
  };

  const endDrag = () => {
    drag.current = null;
  };

  useEffect(() => {
    if (!full) return undefined;
    const onKey = (event) => {
      if (event.key === "Escape") setFull(false);
    };
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, [full]);

  const filter = `brightness(${brightness}%) contrast(${contrast}%)`;
  const transform = `translate(${offset.x}px, ${offset.y}px) scale(${zoom}) rotate(${rotate}deg)`;

  return (
    <section className="card scan-viewer">
      <div className="card-head">
        <h3>{labels.viewer_title}</h3>
        <div className="row-actions">
          <button className="btn btn-ghost" onClick={reset}>
            {labels.viewer_reset}
          </button>
          <button className="btn btn-soft" onClick={() => setFull(true)}>
            {labels.viewer_full}
          </button>
        </div>
      </div>
      <p className="muted small">{labels.viewer_note}</p>

      <div
        className="scan-stage"
        onPointerDown={startDrag}
        onPointerMove={moveDrag}
        onPointerUp={endDrag}
        onPointerCancel={endDrag}
      >
        <img
          src={src}
          alt={labels.viewer_title}
          draggable={false}
          style={{ transform, filter }}
        />
      </div>
      <p className="muted tiny">{labels.viewer_hint}</p>

      <div className="scan-controls">
        <label>
          <span>{labels.viewer_zoom}</span>
          <input
            type="range"
            min="1"
            max="4"
            step="0.1"
            value={zoom}
            onChange={(event) => setZoom(Number(event.target.value))}
          />
        </label>
        <label>
          <span>{labels.viewer_brightness}</span>
          <input
            type="range"
            min="40"
            max="180"
            step="1"
            value={brightness}
            onChange={(event) => setBrightness(Number(event.target.value))}
          />
        </label>
        <label>
          <span>{labels.viewer_contrast}</span>
          <input
            type="range"
            min="40"
            max="220"
            step="1"
            value={contrast}
            onChange={(event) => setContrast(Number(event.target.value))}
          />
        </label>
        <button className="btn btn-ghost" onClick={() => setRotate((rotate + 90) % 360)}>
          {labels.viewer_rotate}
        </button>
      </div>

      {full && (
        <div
          className="scan-full"
          role="dialog"
          aria-label={labels.viewer_title}
          onClick={() => setFull(false)}
        >
          <button className="btn btn-ghost scan-full-close" onClick={() => setFull(false)}>
            {labels.viewer_close}
          </button>
          <img
            src={src}
            alt={labels.viewer_title}
            style={{ filter }}
            onClick={(event) => event.stopPropagation()}
          />
        </div>
      )}
    </section>
  );
}
