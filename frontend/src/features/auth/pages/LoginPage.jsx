import { useState } from "react";
import { Navigate, useNavigate } from "react-router-dom";

import { useAuth } from "../../../app/AuthProvider";
import styles from "./LoginPage.module.css";

export function LoginPage() {
  const { account, login, loading } = useAuth();
  const navigate = useNavigate();
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);

  if (!loading && account) return <Navigate to="/" replace />;

  async function submit(event) {
    
    event.preventDefault();
    setBusy(true);
    setError("");
    
    try {
      await login({ email, password });
      navigate("/", { replace: true });
    } catch (reason) {
      setError(reason.message);
    } finally {
      setBusy(false);
    }
  }

  return (
    <main className={styles.screen}>
      <section className={styles.panel} aria-labelledby="login-title">
        <p className={styles.kicker}>Plataforma de Gestão - Coletivo Preta Velha</p>
        <h1 id="login-title">
          Bom ter você
          <br />
          de volta.
        </h1>
        <p className={styles.description}>Entre com seu e-mail e senha para continuar.</p>
        <form className={styles.form} onSubmit={submit}>
          <label>
            E-mail
            <input
              type="email"
              autoComplete="username"
              value={email}
              onChange={(event) => setEmail(event.target.value)}
              required
            />
          </label>
          <label>
            Senha
            <input
              type="password"
              autoComplete="current-password"
              value={password}
              onChange={(event) => setPassword(event.target.value)}
              required
            />
          </label>
          {error && (
            <p className={styles.error} role="alert">
              {error}
            </p>
          )}
          <button className="button buttonPrimary" disabled={busy}>
            {busy ? "Entrando…" : "Entrar"}
          </button>
        </form>
      </section>
    </main>
  );
}
