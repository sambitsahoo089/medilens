import React, { useState } from "react";
import { api, setToken } from "../api.js";
import heroArt from "../assets/hero-3d.webp";

export default function Login({ onSignedIn }) {
  const [mode, setMode] = useState("signin");
  const [name, setName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [busy, setBusy] = useState("");
  const [error, setError] = useState("");

  const finish = (payload) => {
    setToken(payload.token);
    onSignedIn(payload.user);
  };

  const submit = async (event) => {
    event.preventDefault();
    setError("");
    setBusy("form");
    try {
      const payload =
        mode === "signin"
          ? await api.login(email.trim(), password)
          : await api.register(name.trim(), email.trim(), password);
      finish(payload);
    } catch (err) {
      setError(err.message);
    } finally {
      setBusy("");
    }
  };

  const demo = async () => {
    setError("");
    setBusy("demo");
    try {
      finish(await api.demo());
    } catch (err) {
      setError(err.message);
    } finally {
      setBusy("");
    }
  };

  return (
    <div className="auth-page">
      <section className="auth-hero">
        <div className="auth-brand">
          <span className="brand-mark">
            <svg viewBox="0 0 32 32" width="30" height="30" aria-hidden="true">
              <circle cx="16" cy="16" r="13" fill="none" stroke="currentColor" strokeWidth="2" opacity="0.35" />
              <circle cx="16" cy="16" r="8" fill="none" stroke="currentColor" strokeWidth="2" />
              <circle cx="16" cy="16" r="2.6" fill="currentColor" />
              <path d="M25 25l4 4" stroke="currentColor" strokeWidth="2.6" strokeLinecap="round" />
            </svg>
          </span>
          <div>
            <strong>MEDILENS</strong>
            <small>Lab reports, decoded</small>
          </div>
        </div>

        <h1>
          Your lab report,
          <br />
          in language you understand.
        </h1>
        <p className="auth-lead">
          Upload a PDF, get every marker explained, follow how your numbers change over time, and
          ask questions about your own report — in English, हिन्दी or ଓଡ଼ିଆ.
        </p>

        <ul className="auth-points">
          <li><span>1</span> Upload or paste a lab report</li>
          <li><span>2</span> See flagged values, ranges and plain explanations</li>
          <li><span>3</span> Compare reports and track trends over time</li>
        </ul>

        <figure className="auth-visual" aria-hidden="true">
          <img src={heroArt} alt="" />
          <div className="auth-art">
            <div className="art-card a1"><span>Hemoglobin</span><strong>11.4</strong><em>low</em></div>
            <div className="art-card a2"><span>LDL</span><strong>168</strong><em>high</em></div>
            <div className="art-card a3"><span>HbA1c</span><strong>6.2</strong><em>high</em></div>
          </div>
        </figure>

        <p className="auth-disclaimer">
          MediLens explains reports. It is not a diagnosis and never replaces a doctor.
        </p>
      </section>

      <section className="auth-card">
        <div className="auth-card-head">
          <h2>{mode === "signin" ? "Welcome back" : "Create your workspace"}</h2>
          <p className="muted small">Your reports and history stay private to your account.</p>
        </div>

        <div className="tabs">
          <button
            type="button"
            className={mode === "signin" ? "tab active" : "tab"}
            onClick={() => { setMode("signin"); setError(""); }}
          >
            Sign in
          </button>
          <button
            type="button"
            className={mode === "signup" ? "tab active" : "tab"}
            onClick={() => { setMode("signup"); setError(""); }}
          >
            Create account
          </button>
        </div>

        <form onSubmit={submit} className="auth-form">
          {mode === "signup" && (
            <div className="field">
              <label htmlFor="auth-name">Full name</label>
              <input
                id="auth-name"
                value={name}
                onChange={(event) => setName(event.target.value)}
                placeholder="Ananya Mohapatra"
                autoComplete="name"
                required
              />
            </div>
          )}

          <div className="field">
            <label htmlFor="auth-email">Email</label>
            <input
              id="auth-email"
              type="email"
              value={email}
              onChange={(event) => setEmail(event.target.value)}
              placeholder="you@example.com"
              autoComplete="email"
              required
            />
          </div>

          <div className="field">
            <label htmlFor="auth-password">Password</label>
            <input
              id="auth-password"
              type="password"
              value={password}
              onChange={(event) => setPassword(event.target.value)}
              placeholder={mode === "signup" ? "At least 8 characters" : "Your password"}
              autoComplete={mode === "signup" ? "new-password" : "current-password"}
              minLength={mode === "signup" ? 8 : undefined}
              required
            />
          </div>

          {error && <div className="alert error">{error}</div>}

          <button className="btn btn-primary wide" type="submit" disabled={busy === "form"}>
            {busy === "form" ? <span className="spinner" /> : null}
            {mode === "signin" ? "Sign in" : "Create my account"}
          </button>
        </form>

        <div className="auth-divider"><span>or</span></div>

        <button className="btn btn-soft wide" onClick={demo} disabled={busy === "demo"} type="button">
          {busy === "demo" ? <span className="spinner" /> : null}
          Explore the demo workspace
        </button>
        <p className="muted tiny center">
          The demo account is preloaded with three sample reports, so you can try everything
          without uploading anything.
        </p>
      </section>
    </div>
  );
}
