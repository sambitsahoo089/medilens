import React, { useEffect, useMemo, useState } from "react";
import { api, formatValue } from "../api.js";

export default function Library({ lang = "en" }) {
  const [data, setData] = useState(null);
  const [query, setQuery] = useState("");
  const [category, setCategory] = useState("All");
  const [error, setError] = useState("");

  useEffect(() => {
    api.tests(lang).then(setData).catch((err) => setError(err.message));
  }, [lang]);

  const categories = useMemo(() => ["All", ...(data?.categories || [])], [data]);

  const tests = useMemo(() => {
    if (!data) return [];
    return data.tests.filter((test) => {
      const matchesCategory = category === "All" || test.category === category;
      const haystack = `${test.name} ${test.aliases.join(" ")}`.toLowerCase();
      return matchesCategory && (!query || haystack.includes(query.toLowerCase()));
    });
  }, [data, query, category]);

  if (error) return <div className="card empty-state"><h3>Could not load the library</h3><p>{error}</p></div>;
  if (!data) return <div className="card skeleton" style={{ height: 340 }} />;

  return (
    <div className="library-page">
      <div className="toolbar card">
        <input
          className="search"
          placeholder="Search a test, e.g. LDL, TSH, ferritin"
          value={query}
          onChange={(event) => setQuery(event.target.value)}
        />
        <div className="chips">
          {categories.map((item) => (
            <button
              key={item}
              className={category === item ? "chip-btn active" : "chip-btn"}
              onClick={() => setCategory(item)}
            >
              {item}
            </button>
          ))}
        </div>
      </div>

      <p className="muted small result-count">
        {tests.length} test{tests.length === 1 ? "" : "s"} · reference intervals shown are typical adult values
      </p>

      <div className="library-grid">
        {tests.map((test) => (
          <article key={test.key} className="card test-card">
            <div className="test-card-head">
              <h3>{test.local_name || test.name}</h3>
              {test.local_name && test.local_name !== test.name && (
                <p className="muted tiny">{test.name}</p>
              )}
              <span className="badge-soft">{test.category}</span>
            </div>
            <p className="test-range">
              {formatValue(test.low)}–{formatValue(test.high)} <span className="muted">{test.unit}</span>
            </p>
            <p className="muted small">{test.about}</p>
            <div className="test-notes">
              <p><span className="note-tag high">High</span> {test.high_note}</p>
              <p><span className="note-tag low">Low</span> {test.low_note}</p>
            </div>
            {test.sex_ranges && (
              <p className="muted tiny">
                Sex-specific interval applies: male {test.sex_ranges.male?.[0]}–{test.sex_ranges.male?.[1]},
                female {test.sex_ranges.female?.[0]}–{test.sex_ranges.female?.[1]}
              </p>
            )}
          </article>
        ))}
      </div>

      {tests.length === 0 && (
        <div className="card empty-state">
          <h3>No matching tests</h3>
          <p>Try a shorter search term.</p>
        </div>
      )}
    </div>
  );
}
